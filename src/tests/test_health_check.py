from .. import main
from httpx2 import ASGITransport, AsyncClient
from unittest.mock import AsyncMock, patch
import pytest

@pytest.mark.asyncio
async def test_health_check():
    with patch.object(main, "client") as mock_client: 
        mock_client.admin.command = AsyncMock(return_value={"ok": 1})
        async with AsyncClient(
            transport=ASGITransport(app=main.app), base_url="http://test"
        ) as ac:
            response = await ac.get("/")
            data = response.json()
    assert response.status_code == 200
    assert data.get("status") == "healthy"
    assert data.get("database") == "healthy"

#@pytest.mark.asyncio
#async def test_health_check_unhealthy():
#    mock_client = MagicMock()
#    mock_client.admin.command = AsyncMock(side_effect=Exception("Connection refused"))
#    async with AsyncClient(
#        transport=ASGITransport(app=app), base_url="http://test"
#    ) as ac:
#        response = await ac.get("/")
#        data = response.json()
#        print(data)
#    assert data.get("status") == "unhealthy"
#    assert data.get("database") == "unhealthy"
