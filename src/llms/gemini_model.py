from langchain.chat_models import init_chat_model

def get_gemini():
     # Initialize the model
    model = init_chat_model("gemini-2.5-flash", model_provider="google_genai")
    return model