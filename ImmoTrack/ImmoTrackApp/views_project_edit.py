from django.shortcuts import render, redirect
from ImmoTrackApp.neo4j_driver import Neo4jDriver
from ImmoTrackApp.neo4j_project_update import update_project
from ImmoTrackApp.neo4j_dashboard import notify_users

def edit_project(request, project_id):
    if request.session.get("role") != "ADMIN":
        return redirect("login")

    driver = Neo4jDriver.get_driver()

    if request.method == "POST":
        update_project(
            project_id,
            request.POST["status"],
            request.POST["budget"],
            request.POST["start"],
            request.POST["end"],
        )

        notify_users(project_id, "Project was updated")
        return redirect("dashboard")

    with driver.session() as session:
        project = session.run("""
        MATCH (p:Project {id:$id}) RETURN p
        """, id=project_id).single()["p"]

    return render(request, "admin/edit_project.html", {"project": project})
