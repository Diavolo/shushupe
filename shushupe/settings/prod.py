import sentry_sdk
from sentry_sdk.integrations.django import DjangoIntegration

from .common import *  # noqa

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = False

# https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/#csrf-cookie-secure
CSRF_COOKIE_SECURE = True

# https://docs.djangoproject.com/en/5.2/ref/settings/#secure-hsts-include-subdomains
SECURE_HSTS_INCLUDE_SUBDOMAINS = True

# https://docs.djangoproject.com/en/5.2/ref/settings/#secure-hsts-preload
SECURE_HSTS_PRELOAD = True

# https://docs.djangoproject.com/en/5.2/ref/settings/#secure-hsts-seconds
SECURE_HSTS_SECONDS = 3600

# https://docs.djangoproject.com/en/5.2/ref/settings/#secure-referrer-policy
SECURE_REFERRER_POLICY = 'same-origin'

# https://docs.djangoproject.com/en/5.2/ref/settings/#secure-ssl-redirect
SECURE_SSL_REDIRECT = True

# https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/#session-cookie-secure
SESSION_COOKIE_SECURE = True

# https://docs.sentry.io/platforms/python/guides/django/#configure
sentry_sdk.init(
    dsn=str(SECRETS['sentry']),
    integrations=[DjangoIntegration()],

    # Set traces_sample_rate to 1.0 to capture 100%
    # of transactions for performance monitoring.
    # We recommend adjusting this value in production,
    traces_sample_rate=1.0,

    # Associate authenticated users with errors (django.contrib.auth).
    # sentry-sdk 3 removed send_default_pii; user info is collected via
    # data_collection and defaults to True.
    data_collection={
        "user_info": True,
    },
)
