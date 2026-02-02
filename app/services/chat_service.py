from app.models.conversation_summary import ConversationSummary
from app.models.conversation import Conversation
from app.services.ai_client import call_ai
from app.services.ticket_service import create_ticket

def get_conversation_memory(db, user_id, limit=6):
    return (
        db.query(Conversation)
        .filter(Conversation.user_id == user_id)
        .order_by(Conversation.created_at.desc())
        .limit(limit)
        .all()[::-1]   # oldest → newest
    )

def build_context_prompt(memory, current_message):
    prompt = "You are a professional AI customer support agent.\n\n"

    for convo in memory:
        prompt += f"User: {convo.message}\n"
        prompt += f"Assistant: {convo.ai_response}\n"

    prompt += f"User: {current_message}\nAssistant:"
    return prompt

def summarize_conversation(messages):
    summary_prompt = [
        {
            "role": "system",
            "content": (
                "Summarize the following customer conversation in 3-4 sentences. "
                "Focus on the user's issue, intent, and important details."
            )
        }
    ]

    summary_prompt.extend(messages)

    return call_ai(summary_prompt)

def get_summary(db, user_id):
    return (
        db.query(ConversationSummary)
        .filter(ConversationSummary.user_id == user_id)
        .first()
    )
    
def update_summary(db, user_id, recent_messages):
    existing = get_summary(db, user_id)

    messages = [
        {
            "role": "system",
            "content": (
                "Summarize the conversation briefly. "
                "Keep important user issues, intent, order IDs, and context."
            )
        }
    ]

    if existing:
        messages.append({
            "role": "system",
            "content": f"Existing summary: {existing.summary}"
        })

    messages.extend(recent_messages)

    new_summary = call_ai(messages)

    if existing:
        existing.summary = new_summary
    else:
        db.add(ConversationSummary(
            user_id=user_id,
            summary=new_summary
        ))

    db.commit()
    
def is_low_confidence(ai_reply: str) -> bool:
    low_confidence_phrases = [
        "not sure",
        "i don't know",
        "cannot help",
        "can't help",
        "unsure",
        "need human",
        "contact support",
        "escalate",
        "no information",
        "unable to"
    ]

    ai_reply_lower = ai_reply.lower()
    return any(phrase in ai_reply_lower for phrase in low_confidence_phrases)


def handle_chat(db, user, message):
    # 1. Save user message
    user_msg = Conversation(
        user_id=user.id,
        role="user",
        content=message
    )
    db.add(user_msg)
    db.commit()

    # 2. Fetch short-term memory (recent messages)
    memory = get_conversation_memory(db, user.id)

    # 🔹 NEW STEP A: Load long-term summary
    summary_row = get_summary(db, user.id)

    # 3. Build AI prompt
    messages = [
        {
            "role": "system",
            "content": (
                "You are a professional AI customer support assistant. "
                "Be polite, clear, and helpful. Ask follow-up questions if needed."
            )
        }
    ]

    # 🔹 NEW STEP B: Inject summary into prompt
    if summary_row:
        messages.append({
            "role": "system",
            "content": f"Conversation summary so far: {summary_row.summary}"
        })

    # Existing memory logic (UNCHANGED)
    for msg in memory:
        messages.append({
            "role": msg.role,
            "content": msg.content
        })

    # 4. Call AI
    try:
        ai_reply = call_ai(messages)
    except Exception:
        ai_reply = "Sorry, I am having trouble right now. Please try again later."
        
    if is_low_confidence(ai_reply):
        ticket = create_ticket(
            db=db,
            user_id=user.id,
            issue=message
        )
        # print("DEBUG: Ticket created with ID =", ticket.id)

    # 5. Save AI reply
    ai_msg = Conversation(
        user_id=user.id,
        role="assistant",
        content=ai_reply
    )
    db.add(ai_msg)
    db.commit()

    # 🔹 NEW STEP C: Update summary every 4 messages
    total_msgs = (
        db.query(Conversation)
        .filter(Conversation.user_id == user.id)
        .count()
    )

    if total_msgs % 4 == 0:
        recent_for_summary = [
            {"role": m.role, "content": m.content}
            for m in memory
        ]
        update_summary(db, user.id, recent_for_summary)

    return ai_reply


