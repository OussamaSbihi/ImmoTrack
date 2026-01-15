from ImmoTrackApp.neo4j_driver import Neo4jDriver

def create_project(name, location, budget, status, start_date, end_date):
    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        session.run("""
        CREATE (p:Project {
            id: randomUUID(),
            name: $name,
            location: $location,
            budget: $budget,
            status: $status,
            start_date: $start,
            end_date: $end
        })
        """, name=name, location=location, budget=budget,
             status=status, start=start_date, end=end_date)


def get_all_users_by_role(role):
    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        return session.run("""
        MATCH (u:User {role:$role, is_active:true})
        RETURN u
        """, role=role).data()


def link_user_to_project(user_id, project_id, relation):
    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        session.run(f"""
        MATCH (u:User {{id:$uid}}), (p:Project {{id:$pid}})
        MERGE (u)-[:{relation}]->(p)
        """, uid=user_id, pid=project_id)


def is_user_linked_to_project(user_id, project_id):
    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        res = session.run("""
        MATCH (u:User {id:$uid})-[r]->(p:Project {id:$pid})
        RETURN count(r) AS cnt
        """, uid=user_id, pid=project_id).single()
        return bool(res and res.get('cnt', 0) > 0)
