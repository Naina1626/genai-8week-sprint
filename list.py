models=["gemini-flash","gemini-pro"]
try:
    print(models[5])
except IndexError:
    print("Error: That model index does not exit.")