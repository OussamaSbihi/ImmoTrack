from django.shortcuts import render, redirect
from ImmoTrackApp.neo4j_dashboard import get_projects_for_user, get_notifications

def dashboard_view(request):
    if not request.session.get("user_id"):
        return redirect("login")

    role = request.session["role"]
    uid = request.session["user_id"]

    projects = get_projects_for_user(uid, role)
    notifications = get_notifications(uid)

    return render(request, "dashboard.html", {
        "role": role,
        "projects": projects,
        "notifications": notifications
    })
