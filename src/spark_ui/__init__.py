from splent_framework.app_factory import create_splent_app
from splent_framework.configuration.configuration import get_app_version


def create_app(config_name=None):
    # No profile named: the framework follows SPLENT_ENV (dev, prod, test).
    # APP_VERSION: the version running, for the footer to say.
    return create_splent_app(
        __name__, config_name, extra_context={"APP_VERSION": get_app_version()}
    )
