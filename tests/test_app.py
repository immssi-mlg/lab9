import sys
import os

# Добавляем корневую папку проекта в пути поиска Python
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app

def test_health_status():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200

def test_health_body():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.get_json() == {"status": "ok"}
