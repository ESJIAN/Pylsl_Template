from src.pylsl_learning.app import create_app


def test_api_prefix_routing() -> None:
    app = create_app()
    client = app.test_client()
    resp = client.get("/api/health")
    assert resp.status_code == 200
