from django.shortcuts import render, redirect
from ImmoTrackApp.neo4j_driver import Neo4jDriver

def edit_profile(request):
    if not request.session.get("user_id"):
        return redirect("login")

    uid = request.session["user_id"]
    driver = Neo4jDriver.get_driver()

    if request.method == "POST":
        name = request.POST["full_name"]
        photo = request.FILES.get("photo")

        photo_path = ""
        if photo:
            path = f"media/{uid}_{photo.name}"
            with open(path, "wb+") as f:
                for chunk in photo.chunks():
                    f.write(chunk)
            photo_path = "/" + path

        with driver.session() as session:
            session.run("""
            MATCH (u:User {id:$id})
            SET u.full_name=$name,
                u.photo=$photo
            """, id=uid, name=name, photo=photo_path)

        return redirect("dashboard")

    with driver.session() as session:
        user = session.run("MATCH (u:User {id:$id}) RETURN u", id=uid).single()["u"]

    return render(request, "profile.html", {"user": user})
