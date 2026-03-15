from app.data.repositories.request_repository import RequestRepository


def send_linkup_request(request: dict):
    return RequestRepository().send_request(request)