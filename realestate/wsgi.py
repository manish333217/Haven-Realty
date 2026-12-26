# Application entry point used by the WSGI/ASGI server.
import os
from django.core.wsgi import get_wsgi_application
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "realestate.settings")
application = get_wsgi_application()
