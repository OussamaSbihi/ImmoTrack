from django.shortcuts import render, redirect
from ImmoTrackApp.neo4j_driver import Neo4jDriver


def admin_panel(request):
    if request.session.get("role") != "ADMIN":
        return redirect("login")

    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        projects_count = session.run(
            "MATCH (p:Project) RETURN count(p) AS cnt"
        ).single()["cnt"]
        inactive_users = session.run(
            "MATCH (u:User {is_active:false}) RETURN count(u) AS cnt"
        ).single()["cnt"]

        total_users = session.run(
            "MATCH (u:User) RETURN count(u) AS cnt"
        ).single()["cnt"]

        ready_projects = session.run(
            "MATCH (p:Project {is_ready:true}) RETURN count(p) AS cnt"
        ).single()["cnt"]

    return render(request, "admin/panel.html", {
        "total_projects": projects_count,
        "total_users": total_users,
        "pending_validations": inactive_users,
        "ready_projects": ready_projects,
    })

def inspect_projects(request):
    if request.session.get("role") != "ADMIN":
        return redirect("login")

    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        projects = session.run("""
        MATCH (p:Project)
        RETURN p
        """).data()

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
