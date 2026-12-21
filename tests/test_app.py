from server.app import app, root, health


def test_root_endpoint():
    assert root() == {"message": "Nutrition Tracker API работает!"}


def test_health_endpoint():
    assert health() == {"status": "ok"}


def test_required_routes_exist():
    routes = {
        route.path
        for route in app.routes
        if hasattr(route, "path")
    }

    assert "/" in routes
    assert "/health" in routes
