import app.api.routes.health as health_module


async def test_live(client):
    resp = await client.get("/api/v1/health/live")
    assert resp.status_code == 200
    assert resp.json() == {"status": "alive"}


async def test_ready_all_ok(client, monkeypatch):
    async def ok() -> None:
        return None

    monkeypatch.setitem(health_module.CHECKS, "database", ok)
    monkeypatch.setitem(health_module.CHECKS, "redis", ok)

    resp = await client.get("/api/v1/health/ready")
    assert resp.status_code == 200
    body = resp.json()
    assert body["status"] == "ready"
    assert body["checks"]["database"]["ok"] is True


async def test_ready_not_ready_when_dependency_down(client, monkeypatch):
    async def down() -> None:
        raise RuntimeError("connection refused")

    monkeypatch.setitem(health_module.CHECKS, "database", down)
    monkeypatch.setitem(health_module.CHECKS, "redis", down)

    resp = await client.get("/api/v1/health/ready")
    assert resp.status_code == 503
    body = resp.json()
    assert body["status"] == "not_ready"
    assert body["checks"]["database"]["ok"] is False
    assert "connection refused" in body["checks"]["database"]["detail"]
