def route_query(query: str):
    routing_rules = {
        "leave": "HR Team",
        "salary": "Finance Team",
        "benefits": "HR Team",
        "project": "Project Management Team"
    }

    for keyword, team in routing_rules.items():
        if keyword in query.lower():
            return team
    return None
