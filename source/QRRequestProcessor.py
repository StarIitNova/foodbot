import os
from enum import Enum

from .TavloQR import extract_qr_url


class QRRequestType(Enum):
    KAHLERT = 1
    PHC = 2


def build_response_string(location: str, link: str, cached: bool) -> str:
    return (
        f"<h3>{location} free food QR link</h3>"
        f'<p><a href="{link}">Click here for FREE FOOD!</a></p>'
        f"<p><b>Availability</b></p>"
        f"<p>While supplies last — don’t wait too long!</p>"
        f"<p><b>Location</b></p>"
        f"<p>{location}, University of Utah</p>"
        f'<p><small>{"Cached link" if cached else "Fresh link"}</small></p>'
    )


def generate_kahlert_response() -> str:
    link, cached = extract_qr_url(os.getenv("KAHLERT_TAVLO_QR"))

    return build_response_string("Kahlert Village", link, cached)


def generate_phc_response() -> str:
    link, cached = extract_qr_url(os.getenv("PHC_TAVLO_QR"))

    return build_response_string("Peterson Heritage Center", link, cached)


def qr_request_string_to_enum(request: str) -> QRRequestType:
    match request.lower():
        case "phc":
            return QRRequestType.PHC
        case "kahlert" | "kv":
            return QRRequestType.KAHLERT
        case _:
            pass

    return QRRequestType.KAHLERT


def process_food_request(request: QRRequestType) -> str:
    match request:
        case QRRequestType.KAHLERT:
            return generate_kahlert_response()
        case QRRequestType.PHC:
            return generate_phc_response()
        case _:
            return generate_kahlert_response()
