from app import app


def test_home_page():
    app.config["TESTING"] = True

    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200

    data = response.get_json()

    assert data["message"] == "Multi-Environment Deployment Successful"
    assert data["environment"] in [
        "development",
        "staging",
        "production"
    ]


def test_health_check():
    app.config["TESTING"] = True

    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200

    data = response.get_json()

    assert data["status"] == "healthy"


def test_application_version():
    app.config["TESTING"] = True

    client = app.test_client()
    response = client.get("/")

    data = response.get_json()

    assert data["version"] == "1.0.0"
