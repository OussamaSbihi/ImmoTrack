from django.shortcuts import render, redirect
from ImmoTrackApp.neo4j_driver import Neo4jDriver
from ImmoTrackApp.neo4j_project import (
    create_project,
    get_all_users_by_role,
    link_user_to_project,
    is_user_linked_to_project,
)
from ImmoTrackApp.neo4j_user import get_user_role
from ImmoTrackApp.neo4j_project_rules import validate_project
from ImmoTrackApp.neo4j_dashboard import notify_users


# -----------------------------
# CREATE PROJECT
# -----------------------------
def create_project_view(request):
    if request.session.get("role") != "ADMIN":
        return redirect("login")

    if request.method == "POST":
        end_date = request.POST.get("end") or None

        create_project(
            request.POST["name"],
            request.POST["location"],
            request.POST["budget"],
            request.POST["status"],
            request.POST["start"],
            end_date,
        )

        return redirect("assign_project")

    return render(request, "admin/create_project.html")


# -----------------------------
# ASSIGN USERS TO PROJECT
# -----------------------------
def assign_project(request):
    if request.session.get("role") != "ADMIN":
        return redirect("login")

    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        projects = session.run("""
        MATCH (p:Project)
        OPTIONAL MATCH (u:User)-[r]->(p)
        WITH p, collect(u.id) AS linked_users
        RETURN p, linked_users
        """).data()

    return render(request, "admin/assign_project.html", {
        "projects": projects,
        "promoteurs": get_all_users_by_role("PROMOTEUR"),
        "architectes": get_all_users_by_role("ARCHITECTE"),
        "sous_traitants": get_all_users_by_role("SOUS_TRAITANT"),
    })


# -----------------------------
# LINK USER → PROJECT
# -----------------------------
def assign(request):
    if request.session.get("role") != "ADMIN":
        return redirect("login")

    user_ids = request.POST.getlist("user")
    project_id = request.POST["project"]

    # Map user role to project relation
    role_map = {
        'PROMOTEUR': 'A_COMMANDE',
        'ARCHITECTE': 'A_DESIGNE',
        'SOUS_TRAITANT': 'TRAVAILLE_SUR'
    }

    # Link each selected user
    for uid in user_ids:
        # skip if already linked
        if is_user_linked_to_project(uid, project_id):
            continue
        user_role = get_user_role(uid) or ''
        # Determine relation: prefer role mapping, then posted relation, then default
        relation = role_map.get(user_role)
        if not relation:
            relation = request.POST.get('relation') or 'TRAVAILLE_SUR'

        # Debug log
        print(f"[assign] linking user={uid} project={project_id} relation={relation}")

        link_user_to_project(uid, project_id, relation)

    # Validate business rules
    is_ready = validate_project(project_id)

    # Notify all linked users
    if is_ready:
        notify_users(project_id, "Project is now fully assigned and active")
    else:
        notify_users(project_id, "Project assignments updated")

    return redirect("assign_project")
