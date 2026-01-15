from django.urls import path

from ImmoTrackApp.views_auth import login_view, register_view, logout_view
from ImmoTrackApp.views_admin import validate_users, approve_user
from ImmoTrackApp.views_admin import validate_users, approve_user, reject_user
from ImmoTrackApp.views_project import create_project_view, assign_project, assign
from ImmoTrackApp.views_dashboard import dashboard_view
from ImmoTrackApp.views_project_edit import edit_project
from ImmoTrackApp.views_profile import edit_profile
from ImmoTrackApp.views_admin_panel import admin_panel
from ImmoTrackApp.views_admin_inspect import inspect_projects,inspect_project,delete_project,delete_user
from ImmoTrackApp.views_admin_inspect import reassign_user, unassign_user
from ImmoTrackApp.views_admin_inspect import cleanup_project_assignments

from ImmoTrackApp.views_admin_users import inspect_users

urlpatterns = [

    # -----------------
    # AUTH
    # -----------------
    path("login/", login_view, name="login"),
    path("register/", register_view, name="register"),
    path("logout/", logout_view, name="logout"),

    # -----------------
    # USER AREA
    # -----------------
    path("dashboard/", dashboard_view, name="dashboard"),
    path("profile/", edit_profile, name="profile"),

    # -----------------
    # ADMIN PANEL
    # -----------------
    path("admin/panel/", admin_panel, name="admin_panel"),

    # User validation
    path("admin/validate/", validate_users, name="validate_users"),
    path("admin/approve/<str:user_id>/", approve_user, name="approve_user"),
    path("admin/reject/<str:user_id>/", reject_user, name="reject_user"),
    path("admin/users/", inspect_users, name="inspect_users"),
    # -----------------
    # PROJECT MANAGEMENT
    # -----------------
    path("admin/create-project/", create_project_view, name="create_project"),
    path("admin/assign/", assign_project, name="assign_project"),
    path("admin/link/", assign, name="link"),
    path("admin/edit-project/<str:project_id>/", edit_project, name="edit_project"),

    # -----------------
    # PROJECT INSPECTOR
    # ⚠️ ORDER MATTERS
    # -----------------
    path("admin/inspect/", inspect_projects, name="inspect_projects"),
    path("admin/inspect/<str:project_id>/", inspect_project, name="inspect_project"),

    # -----------------
    # DELETE OPERATIONS
    # -----------------
    path("admin/delete-project/<str:project_id>/", delete_project, name="delete_project"),
    path("admin/delete-user/<str:user_id>/", delete_user, name="delete_user"),
    path("admin/reassign/<str:project_id>/<str:user_id>/<str:new_role>/", reassign_user, name="reassign_user"),
    path("admin/cleanup-assignments/<str:project_id>/", cleanup_project_assignments, name="cleanup_assignments"),
    path("admin/unassign/<str:project_id>/<str:user_id>/", unassign_user, name="unassign_user"),
]
