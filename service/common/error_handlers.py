"""Error handlers for HTTP and data validation errors."""

from flask import jsonify
from service import app
from service.common import status
from service.models import DataValidationError


def _error_response(status_code, error_name, message):
    """Build a consistent JSON error payload."""
    return (
        jsonify(
            status=status_code,
            error=error_name,
            message=str(message),
        ),
        status_code,
    )


@app.errorhandler(DataValidationError)
def request_validation_error(error):
    """Handle data validation errors with HTTP 400."""
    return _error_response(status.HTTP_400_BAD_REQUEST, "Bad Request", error)


@app.errorhandler(status.HTTP_400_BAD_REQUEST)
def bad_request(error):
    """Handle malformed requests with HTTP 400."""
    return _error_response(status.HTTP_400_BAD_REQUEST, "Bad Request", error)


@app.errorhandler(status.HTTP_404_NOT_FOUND)
def not_found(error):
    """Handle missing resources with HTTP 404."""
    return _error_response(status.HTTP_404_NOT_FOUND, "Not Found", error)


@app.errorhandler(status.HTTP_405_METHOD_NOT_ALLOWED)
def method_not_allowed(error):
    """Handle unsupported HTTP methods with HTTP 405."""
    return _error_response(
        status.HTTP_405_METHOD_NOT_ALLOWED, "Method Not Allowed", error
    )


@app.errorhandler(status.HTTP_415_UNSUPPORTED_MEDIA_TYPE)
def mediatype_not_supported(error):
    """Handle unsupported media types with HTTP 415."""
    return _error_response(
        status.HTTP_415_UNSUPPORTED_MEDIA_TYPE, "Unsupported Media Type", error
    )


@app.errorhandler(status.HTTP_500_INTERNAL_SERVER_ERROR)
def internal_server_error(error):
    """Handle unexpected server failures with HTTP 500."""
    return _error_response(
        status.HTTP_500_INTERNAL_SERVER_ERROR, "Internal Server Error", error
    )
