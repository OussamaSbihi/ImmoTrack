from django.urls import path, include
from django.shortcuts import redirect
from django.conf import settings
from django.conf.urls.static import static


# Root URL → redirect to login page
def root_redirect(request):
    return redirect("login")


urlpatterns = [
    path("", root_redirect),                 # http://127.0.0.1:8000/ → /login
    path("", include("ImmoTrackApp.urls")),  # All app routes
]

# Serve uploaded profile photos
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
