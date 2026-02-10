# Sourced from https://git.sr.ht/~oliviabanks/forku/tree/main/item/bot/tavlo_qr.py

import os

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from PIL import Image, ImageDraw
from pyzbar.pyzbar import decode

from .CacheTools import flagged_cache_ttl

load_dotenv()
USER_AGENT = os.environ.get("USER_AGENT", "python-requests/2.31.0")


@flagged_cache_ttl(maxsize=128, ttl=90)
def extract_qr_url(url: str) -> str:
    r = requests.get(url, headers={"User-Agent": USER_AGENT})
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")

    container = soup.find("div", class_="qr-code-container")
    assert container is not None, "No div with class 'qr-code-container' found"
    svg = container.find("svg")  # type: ignore
    assert svg is not None, "No SVG found in the QR code container"

    rects = svg.find_all("rect")  # type: ignore
    rect_data = []
    max_x, max_y = 0, 0
    for rect in rects:
        x = int(rect.get("x", 0))  # type: ignore
        y = int(rect.get("y", 0))  # type: ignore
        w = int(rect.get("width", 0))  # type: ignore
        h = int(rect.get("height", 0))  # type: ignore
        rect_data.append((x, y, w, h))
        max_x = max(max_x, x + w)
        max_y = max(max_y, y + h)

    img = Image.new("L", (max_x, max_y), 255)
    draw = ImageDraw.Draw(img)
    for x, y, w, h in rect_data:
        draw.rectangle([x, y, x + w - 1, y + h - 1], fill=0)

    decoded = decode(img)
    if not decoded:
        raise ValueError("QR code could not be decoded")

    return decoded[0].data.decode("utf-8")
