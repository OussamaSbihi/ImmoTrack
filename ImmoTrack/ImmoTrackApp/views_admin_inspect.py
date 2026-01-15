from django.shortcuts import render, redirect
from ImmoTrackApp.neo4j_driver import Neo4jDriver

def inspect_projects(request):
    if request.session.get("role") != "ADMIN":
        return redirect("login")

    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        projects = session.run("""
        MATCH (p:Project)
        RETURN p
        """).data()

    # extract Node objects for easier template access (each record is {'p': Node})
    projects = [rec["p"] for rec in projects]

    return render(request, "admin/inspect_projects.html", {"projects": projects})


def inspect_project(request, project_id):
    if request.session.get("role") != "ADMIN":
        return redirect("login")

    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        data = session.run("""
        MATCH (p:Project {id:$pid})
        OPTIONAL MATCH (prom:User)-[:A_COMMANDE]->(p)
        OPTIONAL MATCH (arch:User)-[:A_DESIGNE]->(p)
        OPTIONAL MATCH (sub:User)-[:TRAVAILLE_SUR]->(p)
        RETURN p,
               collect(DISTINCT prom) AS promoteurs,
               collect(DISTINCT arch) AS architectes,
               collect(DISTINCT sub) AS sous_traitants
        """, pid=project_id).single()

    return render(request, "admin/inspect_project.html", {
        "project": data["p"],
        "promoteurs": data["promoteurs"],
        "architectes": data["architectes"],
        "sous_traitants": data["sous_traitants"]
    })
def delete_project(request, project_id):
    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        session.run("""
        MATCH (p:Project {id:$pid})
        DETACH DELETE p
        """, pid=project_id)
    return redirect("inspect_projects")


def delete_user(request, user_id):
    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        session.run("""
        MATCH (u:User {id:$uid})
        DETACH DELETE u
        """, uid=user_id)
    return redirect("inspect_projects")


def unassign_user(request, project_id, user_id):
    if request.session.get("role") != "ADMIN":
        return redirect("login")

    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        session.run("""
        MATCH (u:User {id:$uid})-[r]->(p:Project {id:$pid})
        DELETE r
        """, uid=user_id, pid=project_id)

    return redirect('inspect_project', project_id=project_id)


def reassign_user(request, project_id, user_id, new_role):
    if request.session.get("role") != "ADMIN":
        return redirect("login")

    # map role string to relationship type
    role_map = {
        'PROMOTEUR': 'A_COMMANDE',
        'ARCHITECTE': 'A_DESIGNE',
        'SOUS_TRAITANT': 'TRAVAILLE_SUR'
    }

    rel = role_map.get(new_role)
    if not rel:
        return redirect('inspect_project', project_id=project_id)

    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        # remove any existing relationship(s) between this user and the project
        session.run("""
        MATCH (u:User {id:$uid})-[r]->(p:Project {id:$pid})
        DELETE r
        """, uid=user_id, pid=project_id)

        # create the new relationship
        # use MERGE to avoid duplicates
        session.run(f"""
        MATCH (u:User {{id:$uid}}), (p:Project {{id:$pid}})
        MERGE (u)-[:{rel}]->(p)
        """, uid=user_id, pid=project_id)

    return redirect('inspect_project', project_id=project_id)


def cleanup_project_assignments(request, project_id):
    if request.session.get("role") != "ADMIN":
        return redirect("login")

    role_map = {
        'PROMOTEUR': 'A_COMMANDE',
        'ARCHITECTE': 'A_DESIGNE',
        'SOUS_TRAITANT': 'TRAVAILLE_SUR'
    }

    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        users = session.run("""
        MATCH (u:User)-[r]->(p:Project {id:$pid})
        RETURN DISTINCT u.id AS uid, u.role AS role
        """, pid=project_id).data()

        for rec in users:
            uid = rec.get('uid')
            urole = (rec.get('role') or '').upper()
            rel = role_map.get(urole, 'TRAVAILLE_SUR')

            # delete existing relationships between this user and the project
            session.run("""
            MATCH (u:User {id:$uid})-[r]->(p:Project {id:$pid})
            DELETE r
            """, uid=uid, pid=project_id)

            # create single relationship according to role
            session.run(f"""
            MATCH (u:User {{id:$uid}}), (p:Project {{id:$pid}})
            MERGE (u)-[:{rel}]->(p)
            """, uid=uid, pid=project_id)

    return redirect('inspect_project', project_id=project_id)


