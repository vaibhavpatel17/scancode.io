# SPDX-License-Identifier: Apache-2.0
#
# http://nexb.com and https://github.com/aboutcode-org/scancode.io
# The ScanCode.io software is licensed under the Apache License version 2.0.
# Data generated with ScanCode.io is provided as-is without warranties.
# ScanCode is a trademark of nexB Inc.
#
# You may not use this software except in compliance with the License.
# You may obtain a copy of the License at: http://apache.org/licenses/LICENSE-2.0
# Unless required by applicable law or agreed to in writing, software distributed
# under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR
# CONDITIONS OF ANY KIND, either express or implied. See the License for the
# specific language governing permissions and limitations under the License.
#
# Data Generated with ScanCode.io is provided on an "AS IS" BASIS, WITHOUT WARRANTIES
# OR CONDITIONS OF ANY KIND, either express or implied. No content created from
# ScanCode.io should be considered or used as legal advice. Consult an Attorney
# for any legal advice.
#
# ScanCode.io is a free software code scanning tool from nexB Inc. and others.
# Visit https://github.com/aboutcode-org/scancode.io for support and download.

import sys  #it is built in python module provides info about python intrepretr and how the program was started
import tempfile #helps to create temprorary files and directories
#Later, we find:
#tempfile.mkdtemp()
#This creates a temporary directory for running tests.

from pathlib import Path  #pathlib is built in module and path is the class inside pathlib
import environ#it helps to read congiguartion values from .env files 

PROJECT_DIR = environ.Path(__file__) - 1  
#__file__ means tells the path of the current file in the form of string
#environ.Path==>converts it into actual oath object where we can perform operations 
#-1 tells us to one directory level above 

ROOT_DIR = PROJECT_DIR - 1
#PROJECT_DIR points inside the scancodeio folder.
#ROOT_DIR points to the parent folder, scancode.io.
#- First - 1: Go up from settings.py to scancodeio/.
#- Second - 1: Go up from scancodeio/ to scancode.io/.


# True if running tests through `./manage test`
IS_TESTS = "test" in sys.argv #find if test string is available in arguement file and returns true or false

# Environment

ENV_FILE = "/etc/scancodeio/.env"
if not Path(ENV_FILE).exists():
    ENV_FILE = ROOT_DIR(".env") #Django uses a .env file located in the repository's root directory instead.

# Do not use local .env environment when running the tests.
if IS_TESTS:
    ENV_FILE=# This prevents the settings file from loading the .env file which has config values during tests.  

env = environ.Env()#creates environment confug object
#environ.env==>creates a tool to access the values from the .env files 
environ.Env.read_env(ENV_FILE) #reads the value from the selected .env files


# Security

SECRET_KEY = env.str("SECRET_KEY", default="")#used for cryptographic signing of things such as session data
#return empty string string if the env varibale is not provided 
#retrieve the secretkey as string 


ALLOWED_HOSTS = env.list(
    "ALLOWED_HOSTS",
    default=[".localhost", "127.0.0.1", "[::1]", "host.docker.internal", "172.17.0.1"],
)
#tells which hostnames or IP address are allowed to serve teh application 

CSRF_TRUSTED_ORIGINS = env.list("CSRF_TRUSTED_ORIGINS", default=[])
#tells which external origins django trusts 
#CROSS SITE REQUEST FORGERY 
#CSRF stands for Cross-Site Request Forgery.

#Imagine:
#1. You log into a website.
#2. Your browser stores your login session.
#3. You visit a malicious website.
#4. That website tries to make your browser submit an unwanted request to the website where you're logged in.
#CSRF protection helps prevent these unauthorised requests.
#That's why Django has settings such as CSRF_TRUSTED_ORIGINS.




# SECURITY WARNING: don't run with debug turned on in production
DEBUG = env.bool("SCANCODEIO_DEBUG", default=False)

SCANCODEIO_REQUIRE_AUTHENTICATION = env.bool(
    "SCANCODEIO_REQUIRE_AUTHENTICATION", default=False
)

SECURE_CONTENT_TYPE_NOSNIFF = env.bool("SECURE_CONTENT_TYPE_NOSNIFF", default=True)

X_FRAME_OPTIONS = env.str("X_FRAME_OPTIONS", default="DENY")

SESSION_COOKIE_SECURE = env.bool("SESSION_COOKIE_SECURE", default=True)

CSRF_COOKIE_SECURE = env.bool("CSRF_COOKIE_SECURE", default=True)

# ``security.W004`` SECURE_HSTS_SECONDS and ``security.W008`` SECURE_SSL_REDIRECT
# are handled by the web server.
SILENCED_SYSTEM_CHECKS = ["security.W004", "security.W008"]

# ScanCode.io

SCANCODEIO_LOG_LEVEL = env.str("SCANCODEIO_LOG_LEVEL", "INFO")

# Application definition

INSTALLED_APPS = [ #tells DJANGO which which applicatiosn are a part of this project and this is python list 
    # Local apps
    # Must come before Third-party apps for proper templates override
    "scanpipe", #this is scancodes won application used for scanning pipeline functionality 
    # Django built-in
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.admin",
    "django.contrib.humanize",


    # Third-party apps
    #the below are one which are developed outside django but are added as dependencies
    "crispy_forms",
    "crispy_bootstrap3",  # required for the djangorestframework browsable API
    "django_filters",
    "rest_framework", #helps building rest API's
    "django_rq",
    "django_probes",
    "django_htmx",
]

#MIIDLEWARE is a component that processes HTTP requests and responses as they pass through DJANGO
#Think of middleware as a security checkpoint at an airport so that it can perform checks before the request reaches the view.
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "django_htmx.middleware.HtmxMiddleware",
    "scancodeio.middleware.TimezoneMiddleware",
]

ROOT_URLCONF = "scancodeio.urls"
#Django needs to know where to look to find the URL patterns that handle these requests.
#ROOT_URLCONF tells Django:Use the urls.py file inside the scancodeio package to find the application's URL routes

WSGI_APPLICATION = "scancodeio.wsgi.application" #WSGI==>web server gateway interface
#it is standard interface for the browser to communicate with the web application 
#it only provdies the entry point but doesnt decide which page we should see 
#ascancode.io is the package, wsgi is the python module and application the an object or the variable in he file wsgi.py
#in python not only the functions are callable bit some objects can also be called 

SECURE_PROXY_SSL_HEADER = env.tuple(
    "SECURE_PROXY_SSL_HEADER", default=("HTTP_X_FORWARDED_PROTO", "https")
)

# Database
#this tells django how to connect to its database
DATABASES = {
    "default": {
        "ENGINE": env.str("SCANCODEIO_DB_ENGINE", "django.db.backends.postgresql"),
        "HOST": env.str("SCANCODEIO_DB_HOST", "localhost"),
        "NAME": env.str("SCANCODEIO_DB_NAME", "scancodeio"),
        "USER": env.str("SCANCODEIO_DB_USER", "scancodeio"),
        "PASSWORD": env.str("SCANCODEIO_DB_PASSWORD", "scancodeio"),
        "PORT": env.str("SCANCODEIO_DB_PORT", "5432"),
        "ATOMIC_REQUESTS": True,
    }
}
#engine==>which database system to use(postgreSQL)
#host==>where is database server located at , name==>database name...
DEFAULT_AUTO_FIELD = "django.db.models.AutoField"
#AutoField creates an automatically incrementing integer primary key by default for models that don't explicitly define one.

# Forms and filters

FILTERS_EMPTY_CHOICE_LABEL = env.str("FILTERS_EMPTY_CHOICE_LABEL", default="All")

# Templates
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
        #Django can discover HTML files inside scanpipe/templates/ when APP_DIRS=True.
        "OPTIONS": {
            "debug": DEBUG,
            "context_processors": [  #it makes certain nformation available to the templates automattically 
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "django.template.context_processors.request",
            ],
        },
    },
]

# Login

LOGIN_REDIRECT_URL = "project_list"
#once the user logs in, he will be directed to the pojects page by default 

# Passwords

AUTH_PASSWORD_VALIDATORS = [ #rules for setting the password, AUTH_PASSWORD_VALIDATORS tells Django which password validation rules to apply.
    {
        "NAME": (
            "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"
        ),
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
        "OPTIONS": {
            "min_length": env.int("SCANCODEIO_PASSWORD_MIN_LENGTH", default=12),
    },
        },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]

# Testing

if IS_TESTS: #Only execute the following code when Django is running in test mode.
    from django.core.management.utils import get_random_secret_key

    SECRET_KEY = get_random_secret_key()  #This generates a random secret key for the test environment. 
    SCANPIPE = {
        # Do not pollute the workspace while running the tests.
        "WORKSPACE_LOCATION": tempfile.mkdtemp(), #creates a temporary directory.
        "SCAN_FILE_TIMEOUT": 120,
        "POLICIES_FILE": None,
    }
    SCANCODEIO_REQUIRE_AUTHENTICATION = True #t controls whether ScanCode.io requires authentication, Here, it is explicitly set to True during tests.
    # The default password hasher is rather slow by design.
    # Using a faster hashing algorithm in the testing context to speed up the run.
    PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
#This tells Django to use the MD5 password hasher in this testing configuration.
#MD5 is much faster than Django's normal secure password-hashing algorithms, so tests can execute faster.


# Debug toolbar

DEBUG_TOOLBAR = env.bool("SCANCODEIO_DEBUG_TOOLBAR", default=False)
if DEBUG and DEBUG_TOOLBAR and not IS_TESTS:
    INSTALLED_APPS.append("debug_toolbar")
    MIDDLEWARE.append("debug_toolbar.middleware.DebugToolbarMiddleware")
    DEBUG_TOOLBAR_CONFIG = {"SHOW_TOOLBAR_CALLBACK": lambda request: True}

# Logging
#logging means recording messages about happnes inside an application and it is a python dictionary
LOGGING = { 
    "version": 1,
    "disable_existing_loggers": False, #this tells pythons logging congig, not to disable the existing users 
    "formatters": { #formatter controls how the log message looks when it is being displayed 
        "simple": {
            "format": "{levelname} {message}",
            "style": "{",
        },
    },
    "handlers": {  #handler controls where the log message goes 
    #there are two types of handlers 1.null==>discards the message 2.console sends the log message to the console using streamHandler 
        "null": {
            "class": "logging.NullHandler",
        },
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "simple",
        },
    },
    "loggers": { #generates the log messages 
        "scanpipe": {
            "handlers": ["null"] if IS_TESTS else ["console"], #this is pythons ternary operator 
            #- If IS_TESTS is True, use the null handler, becuase ScanCode.io suppresses these
            # logger messages so the test output isn't flooded with application logs.
            #- Otherwise, use the console handler
            "level": SCANCODEIO_LOG_LEVEL,
            "propagate": False,
        },
        "django": {
            "handlers": ["null"] if IS_TESTS else ["console"],
            "propagate": False,
        },
        # Set SCANCODEIO_LOG_LEVEL=DEBUG to display all SQL queries in the console.
        This logger handles messages from Django's database backend.
        "django.db.backends": {
            "level": SCANCODEIO_LOG_LEVEL,
        },
    },
}

# Instead of sending out real emails the console backend just writes the emails
# that would be sent to the standard output.
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# Internationalization

LANGUAGE_CODE = "en-us"

FORMAT_MODULE_PATH = ["scancodeio.formats"]

TIME_ZONE = env.str("TIME_ZONE", default="UTC")

USE_I18N = True

USE_TZ = True

# Static files (CSS, JavaScript, Images)

STATIC_URL = "/static/" #defines URL prefix used to reference static files 

#Specifies the destination directory where Django collects static files when you run:
STATIC_ROOT = env.str("STATIC_ROOT", default="/var/scancodeio/static/")

STATICFILES_DIRS = [
    PROJECT_DIR("static"),
]

# Third-party apps
#CRISPY FORMS ==>contorls the layout and styling of django forms 
CRISPY_TEMPLATE_PACK = "bootstrap3"

# Job Queue
#it is part of backend, RQ is teh python library that manages the jobs in the queues, Redis is where teh queue data is stored 
#With Redis and RQ
#1. User A uploads a project.
#2. Django submits a scanning job to Redis through RQ.
#3. Django can respond that the scan has been submitted.
#4. An RQ worker performs the scan separately.
#5. User B can submit another project while User A's scan is running.


RQ_QUEUES = {  #it follows FIFO order
        "HOST": env.str("SCANCODEIO_RQ_REDIS_HOST", default="localhost"),
        "PORT": env.str("SCANCODEIO_RQ_REDIS_PORT", default="6379"),
        "DB": env.int("SCANCODEIO_RQ_REDIS_DB", default=0),
    "default": {
        "USERNAME": env.str("SCANCODEIO_RQ_REDIS_USERNAME", default=None),



        "PASSWORD": env.str("SCANCODEIO_RQ_REDIS_PASSWORD", default=""),
        "DEFAULT_TIMEOUT": env.int("SCANCODEIO_RQ_REDIS_DEFAULT_TIMEOUT", default=360),
        # Enable SSL for Redis connections when deploying ScanCode.io in environments
        # where Redis is hosted on a separate system (e.g., cloud deployment or remote
        # Redis server) to secure data in transit.
        "SSL": env.bool("SCANCODEIO_RQ_REDIS_SSL", default=False),
    },
}

# Runtime async mode is accessed via scanpipe_settings.ASYNC
if not env.bool("SCANCODEIO_ASYNC", default=False): #if the condition is false run the following code 
    for queue_config in RQ_QUEUES.values():  #since PYTHON is a DYNAMICALLY TYPED LANGUAGE we dont need to mention the data type 
        #in python .values() means returns all the values stored inside the dictionary 
        queue_config["ASYNC"] = False

# ClamAV virus scan CLAMAV is an antivirus engine ,ClamAV can inspect files for known malware signatures
CLAMD_USE_TCP = env.bool("CLAMD_USE_TCP", default=True) #uses TCP to communicate with clamAV 
CLAMD_TCP_ADDR = env.str("CLAMD_TCP_ADDR", default="clamav")

# REST API

API_TOKEN_MODEL = "scanpipe.APIToken"  # noqa: S105
#Imagine an external Python application wants to access ScanCode.io.
#This tells the application which Django model represents API tokens.
#Instead of logging in through a browser every time, it can authenticate using an API token.
#An API token is a credential used to identify and authenticate an API client.
#scanpipe is DJANGO application  and APItoken is model inside that application 


REST_FRAMEWORK = {  #this is a python dictionary for setting of the DRF
    "DEFAULT_AUTHENTICATION_CLASSES": ("aboutcode.api_auth.APITokenAuthentication",), #responsible for checking API tokens 
    "DEFAULT_PERMISSION_CLASSES": ("rest_framework.permissions.IsAuthenticated",),
    "DEFAULT_RENDERER_CLASSES": ( # A render determines the format in which the API response data is presented 
        "rest_framework.renderers.JSONRenderer", #The external application will commonly consume JSON.
        "rest_framework.renderers.BrowsableAPIRenderer",
        "rest_framework.renderers.AdminRenderer",
    ),
    "DEFAULT_FILTER_BACKENDS": (
        "django_filters.rest_framework.DjangoFilterBackend",
        "rest_framework.filters.SearchFilter",
    ),
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination", #helps to convert larger projects into smaller projects 
    "PAGE_SIZE": env.int("SCANCODEIO_REST_API_PAGE_SIZE", default=50),  #how many recoreds are there in a page
    "UPLOADED_FILES_USE_URL": False,
}

if not SCANCODEIO_REQUIRE_AUTHENTICATION: #if authentication is not required 
    REST_FRAMEWORK["DEFAULT_PERMISSION_CLASSES"] = (
        "rest_framework.permissions.AllowAny", #the requester doesnt need to be verified 
# VulnerableCode integration
    )

#INTEGRATIONS, relying on the external sources to instead f mplementing everything on its own 
VULNERABLECODE_URL = env.str("VULNERABLECODE_URL", default="").rstrip("/")
VULNERABLECODE_USER = env.str("VULNERABLECODE_USER", default="")
VULNERABLECODE_PASSWORD = env.str("VULNERABLECODE_PASSWORD", default="")
VULNERABLECODE_API_KEY = env.str("VULNERABLECODE_API_KEY", default="")
VULNERABLECODE_USER_AGENT = env.str(
    "VULNERABLECODE_USER_AGENT", default="VCIO_API_AGENT"
)

# PurlDB integration 
#PURL is the standard way for indentifying a software package 

PURLDB_URL = env.str("PURLDB_URL", default="").rstrip("/")
PURLDB_USER = env.str("PURLDB_USER", default="")
PURLDB_PASSWORD = env.str("PURLDB_PASSWORD", default="")
PURLDB_API_KEY = env.str("PURLDB_API_KEY", default="")

# MatchCode.io integration

MATCHCODEIO_URL = env.str("MATCHCODEIO_URL", default="").rstrip("/")
MATCHCODEIO_USER = env.str("MATCHCODEIO_USER", default="")
MATCHCODEIO_PASSWORD = env.str("MATCHCODEIO_PASSWORD", default="")
MATCHCODEIO_API_KEY = env.str("MATCHCODEIO_API_KEY", default="")

# SCANOSS integration

SCANOSS_URL = env.str("SCANOSS_URL", default="").rstrip("/")
SCANOSS_API_KEY = env.str("SCANOSS_API_KEY", default="")
SCANOSS_PY_VERSION = env.str("SCANOSS_PY_VERSION", default="")

# FederatedCode integration

FEDERATEDCODE_GIT_ACCOUNT_URL = env.str(
    "FEDERATEDCODE_GIT_ACCOUNT_URL", default=""
).rstrip("/")
FEDERATEDCODE_GIT_SERVICE_TOKEN = env.str("FEDERATEDCODE_GIT_SERVICE_TOKEN", default="")
FEDERATEDCODE_GIT_SERVICE_NAME = env.str("FEDERATEDCODE_GIT_SERVICE_NAME", default="")
FEDERATEDCODE_GIT_SERVICE_EMAIL = env.str("FEDERATEDCODE_GIT_SERVICE_EMAIL", default="")
