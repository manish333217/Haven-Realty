from django.apps import AppConfig

# Define the configuration for the Properties application.
class PropertiesConfig(AppConfig):

    # Use Django's BigAutoField for automatically generated IDs.
    default_auto_field = "django.db.models.BigAutoField"

    # Register the application name.
    name = "properties"