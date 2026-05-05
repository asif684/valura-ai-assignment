
def run(agent_name, classification):
    return {
        "implemented": False,
        "agent": agent_name,
        "intent": classification.intent,
        "entities": classification.entities,
        "message": "Agent not implemented in this build.",
    }