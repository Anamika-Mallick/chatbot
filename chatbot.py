from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def chatbot():
    return {"name": "simple chatbot"}
def chatbot_response(user_input: str):
       user_input = user_input.lower()
       if "hello" in user_input:
           return "Hello! How can I help you today?"
       elif "how are you" in user_input:
           return "I'm just a chatbot, but I'm doing great! How about you?"
       else:
           return "I'm sorry, I didn't understand that."
@app.post("/chat")
def chat(user_input: dict):
    message = user_input.get("message")
    response = chatbot_response(message)
    return {
    "user":message,
    "response":response
    }