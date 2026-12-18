ai_res={
    "model":"gemini-flash",
    "choices":[{"message":{"role":"assistant","content":"Hello! How can i help you?"}}],
    "token_used":18
}
msg=ai_res["choices"][0]["message"]["content"]
tokens=ai_res["token_used"]
print("Response:",msg)
print("Token used:",tokens)