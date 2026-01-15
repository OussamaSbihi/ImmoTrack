from ImmoTrackApp.neo4j_driver import Neo4jDriver

def validate_project(project_id):
    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        res = session.run("""
        MATCH (p:Project {id:$pid})
        OPTIONAL MATCH (prom:User)-[:A_COMMANDE]->(p)
        OPTIONAL MATCH (arch:User)-[:A_DESIGNE]->(p)
        OPTIONAL MATCH (sub:User)-[:TRAVAILLE_SUR]->(p)
        RETURN 
          count(DISTINCT prom) AS promoteurs,
          count(DISTINCT arch) AS architectes,
          count(DISTINCT sub) AS sous_traitants
        """, pid=project_id).single()

        ready = (
            res["promoteurs"] == 1 and
            res["architectes"] >= 1 and
            res["sous_traitants"] >= 1
        )

        session.run("""
        MATCH (p:Project {id:$pid})
        SET p.is_ready = $ready
        """, pid=project_id, ready=ready)

        return ready
