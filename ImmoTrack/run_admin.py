import os, django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ImmoTrack.settings")
django.setup()

from ImmoTrackApp.neo4j_schema import create_admin
create_admin()
