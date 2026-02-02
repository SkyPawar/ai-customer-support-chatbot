from app.models.conversation import Conversation
from app.services.ai_client import call_ai

def get_conversation_memory(db, user_id, limit=5):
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


def handle_chat(db, user, message: str) -> str:
    # 1️⃣ Fetch last 5 conversations
    history = (
        db.query(Conversation)
        .filter(Conversation.user_id == user.id)
        .order_by(Conversation.id.desc())
        .limit(5)
        .all()
    )

    # 2️⃣ Convert to LLM messages format
    messages = [
        {"role": "system", "content": "You are a helpful customer support assistant."}
    ]

    for conv in reversed(history):
        messages.append({"role": "user", "content": conv.user_message})
        messages.append({"role": "assistant", "content": conv.ai_response})

    messages.append({"role": "user", "content": message})

    # 3️⃣ Call real AI
    ai_reply = call_ai(messages)

    # 4️⃣ Save conversation
    conv = Conversation(
        user_id=user.id,
        user_message=message,
        ai_response=ai_reply
    )
    db.add(conv)
    db.commit()

    return ai_reply
