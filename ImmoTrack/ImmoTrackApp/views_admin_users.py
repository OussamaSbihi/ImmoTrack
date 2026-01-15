from django.shortcuts import render, redirect
from ImmoTrackApp.neo4j_driver import Neo4jDriver

def inspect_users(request):
    if request.session.get("role") != "ADMIN":
        return redirect("login")

    role = request.GET.get("role")

    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        if role:
            users = session.run("""
            MATCH (u:User {role:$role})
            RETURN u ORDER BY u.email
            """, role=role).data()
        else:
            users = session.run("""
            MATCH (u:User)
            RETURN u ORDER BY u.role, u.email
            """).data()

    return render(request, "admin/inspect_users.html", {
        "users": users,
        "selected_role": role,
        "current_user_id": request.session.get("user_id")
    })
