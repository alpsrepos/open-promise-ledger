"""Shared by the two API scripts: reads the published lists and names the companies."""
import json, re, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def slug(name):
    s = unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

def published():
    """The two public lists, exactly as the site shows them."""
    d = ROOT / 'docs' / 'data'
    return json.load(open(d / 'bonds.json')), json.load(open(d / 'ai-read.json'))
