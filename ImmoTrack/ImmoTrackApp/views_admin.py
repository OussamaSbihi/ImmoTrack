from django.shortcuts import render, redirect
from ImmoTrackApp.neo4j_driver import Neo4jDriver
from django.http import JsonResponse

def validate_users(request):
    if request.session.get("role") != "ADMIN":
        return redirect("login")

    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        users = session.run("""
        MATCH (u:User {is_active:false})
        RETURN u
        """).data()

    return render(request, "admin/validate.html", {"users": users})


def approve_user(request, user_id):
    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        session.run("""
        MATCH (u:User {id:$id})
        SET u.is_active = true
        """, id=user_id)
    return redirect("validate_users")


def reject_user(request, user_id):
    # Expecting POST from admin UI; return JSON
    if request.method != 'POST':
        return JsonResponse({'success': False, 'error': 'Invalid method'}, status=405)

    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        # Remove the user and any relationships
        session.run("""
        MATCH (u:User {id:$id})
        DETACH DELETE u
        """, id=user_id)

    return JsonResponse({'success': True})
