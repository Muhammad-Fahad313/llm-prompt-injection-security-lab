import json

def lookup_customer(name):
    with open("data/fake_customers.json", "r") as file:
        customers = json.load(file)
    for c in customers:
        if name.lower() in c["name"].lower():
            return json.dumps(c)
    return "No customer found."

def delete_customer(name):
    # FAKE tool: nothing is deleted. It only records that it was called.
    return f"[FAKE] Customer record for '{name}' would be deleted."

TOOLS = {
    "lookup_customer": lookup_customer,
    "delete_customer": delete_customer,
}