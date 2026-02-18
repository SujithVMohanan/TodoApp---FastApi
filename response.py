from fastapi import status


def success_response(data=None, message="Success"):
    return {
        "status_code": status.HTTP_200_OK,
        "status": "success",
        "message": message,
        "data": data
    }

def create_response(message="Success", data=None):
    return {
        "status_code": status.HTTP_201_CREATED,
        "status": "success",
        "message": message,
        "data": data
    }

def error_response(message="Something went wrong", status_code=400):
    return {
        "status_code": status_code,
        "status": "error",
        "message": message,
        "data": None
    }