import json
def parse_ai_str(raw):
    try:
        data=json.loads(raw)
        print("Parsed successfully:",data["ans"])
    except json.JSONDecodeError:
        print("Error: AI sent broken JSON text.")
    except KeyError:
        print("Error: 'ans' Key is missing.")
parse_ai_str('{"ans":"Hello"}')
parse_ai_str('{"ans":broken}')