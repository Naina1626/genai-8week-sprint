import json
profile = {
    "Name":"Naina",
    "Degree":"AIML",
    "Skills":["Python","Sql","AI"],
    "Target_roles":["Gen Ai Engineer","AI Developer"]
}
for skill in profile["Skills"]:
    print("-",skill)
print("\nJSON Output:")
json_output=json.dumps(profile,indent=2)
print(json_output)
