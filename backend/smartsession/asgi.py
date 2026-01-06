"""
ASGI config for smartsession project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/asgi/
"""

import os
from channels.routing import ProtocolTypeRouter, URLRouter
from django.core.asgi import get_asgi_application
import monitor.routing

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smartsession.settings')

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": URLRouter(
        monitor.routing.websocket_urlpatterns
    ),
})
