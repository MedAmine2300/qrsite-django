import os
import sys

# Add the project root to the path so that 'qrsite' module can be found
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "qrsite.settings")

app = get_wsgi_application()
