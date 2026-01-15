from ImmoTrackApp.neo4j_driver import Neo4jDriver

def update_project(project_id, status, budget, start, end):
    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        session.run("""
        MATCH (p:Project {id:$id})
        SET p.status=$status,
            p.budget=$budget,
            p.start_date=$start,
            p.end_date=$end
        """, id=project_id, status=status, budget=budget, start=start, end=end)
