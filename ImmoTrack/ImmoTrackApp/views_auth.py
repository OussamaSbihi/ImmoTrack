from django.shortcuts import render, redirect
from ImmoTrackApp.neo4j_user import create_user, get_user_by_email
import bcrypt


def login_view(request):
    error = None

    if request.method == "POST":
        email = request.POST["email"]
        password = request.POST["password"]

        user = get_user_by_email(email)

        if not user:
            error = "Invalid credentials"
        elif not user["is_active"]:
            error = "Account not validated by admin"
        elif not bcrypt.checkpw(password.encode(), user["password"].encode()):
            error = "Invalid credentials"
        else:
            request.session["user_id"] = user["id"]
            request.session["role"] = user["role"]

            if user["role"] == "ADMIN":
                return redirect("admin_panel")
            else:
                return redirect("dashboard")

    return render(request, "auth/login.html", {"error": error})


def register_view(request):
    error = None
    success = None

    if request.method == "POST":
        full_name = request.POST["full_name"]
        email = request.POST["email"]
        password = request.POST["password"]
        role = request.POST.get("role", "").strip().upper()

        entreprise = request.POST.get("entreprise", "")
        domaine = request.POST.get("domaine", "")

        # If role not explicitly selected but domaine provided, assume sous-traitant
        if not role and domaine:
            role = 'SOUS_TRAITANT'

        # Validate role
        if role not in ("PROMOTEUR", "ARCHITECTE", "SOUS_TRAITANT"):
            error = "Please select a valid role."
            return render(request, "auth/register.html", {
                "error": error,
                "success": success
            })

        if get_user_by_email(email):
            error = "Email already exists"
        else:
            create_user(
                email=email,
                password=password,
                role=role,
                entreprise=entreprise,
                domaine=domaine,
                full_name=full_name
            )
            success = "Account created. Waiting for admin validation."

    return render(request, "auth/register.html", {
        "error": error,
        "success": success
    })


def logout_view(request):
    request.session.flush()
    return redirect("login")
