"""Package initialization for the Customer Accounts microservice."""

import sys
from flask import Flask
from flask_cors import CORS
from flask_talisman import Talisman
from service import config
from service.models import db

app = Flask(__name__)
app.config.from_object(config)

# Configure security headers and CORS policies
talisman = Talisman(app, force_https=app.config["FORCE_HTTPS"])
CORS(app)

db.init_app(app)

from service import routes  # noqa: F401, E402
from service.common import error_handlers  # noqa: F401, E402

try:
    with app.app_context():
        db.create_all()
except Exception as error:  # pylint: disable=broad-except
    app.logger.critical("%s: Cannot continue", error)
    sys.exit(4)

app.logger.info("Service initialized!")
