from ImmoTrackApp.neo4j_driver import Neo4jDriver


def get_projects_for_user(user_id, role):
    driver = Neo4jDriver.get_driver()

    with driver.session() as session:

        # ADMIN sees all READY projects
        if role == "ADMIN":
            return session.run("""
            MATCH (p:Project {is_ready:true})
            RETURN p
            """).data()

        # Other roles see only their READY linked projects
        rel_map = {
            "PROMOTEUR": "A_COMMANDE",
            "ARCHITECTE": "A_DESIGNE",
            "SOUS_TRAITANT": "TRAVAILLE_SUR"
        }

        rel = rel_map.get(role)

        return session.run(f"""
        MATCH (u:User {{id:$uid}})-[:{rel}]->(p:Project {{is_ready:true}})
        RETURN p
        """, uid=user_id).data()


def notify_users(project_id, message):
    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        session.run("""
        MATCH (u)-[]->(p:Project {id:$pid})
        CREATE (n:Notification {
            id: randomUUID(),
            message: $msg,
            date: datetime(),
            read:false
        })
        MERGE (u)-[:HAS_NOTIFICATION]->(n)
        """, pid=project_id, msg=message)


def get_notifications(user_id):
    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        return session.run("""
        MATCH (u:User {id:$uid})-[:HAS_NOTIFICATION]->(n)
        RETURN n ORDER BY n.date DESC
        """, uid=user_id).data()
