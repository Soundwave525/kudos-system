
from backend.app import app
def test_feed():
    c=app.test_client()
    assert c.get("/kudos/feed").status_code==200
