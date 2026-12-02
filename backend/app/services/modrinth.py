from typing import Optional, Dict, Any, List
import httpx
from fastapi import HTTPException

MODRINTH_API_BASE = "https://api.modrinth.com/v2"


class ModrinthClient:
    """Client for Modrinth API v2 (sync)."""

    def __init__(self, timeout: float = 30.0):
        self._client = httpx.Client(timeout=timeout)

    def _request(self, method: str, endpoint: str, **kwargs) -> Any:
        url = f"{MODRINTH_API_BASE}{endpoint}"
        response = self._client.request(method, url, **kwargs)
        response.raise_for_status()
        return response.json()

    def get_project(self, project_id: str) -> Dict[str, Any]:
        """Fetch a Modrinth project by ID."""
        return self._request("GET", f"/project/{project_id}")

    def get_project_by_slug(self, slug: str) -> Dict[str, Any]:
        """Fetch a Modrinth project by slug."""
        return self._request("GET", f"/project/slug/{slug}")

    def get_version(self, project_id: str, version_id: str) -> Dict[str, Any]:
        """Fetch a specific version of a project."""
        return self._request("GET", f"/project/{project_id}/version/{version_id}")

    def search_mods(self, query: str, filters: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Search for mods on Modrinth."""
        params = {"query": query}
        if filters:
            params.update(filters)
        return self._request("GET", "/search", params=params)

    def get_mod_versions(self, project_id: str) -> List[Dict[str, Any]]:
        """Get all versions for a project."""
        data = self.get_project(project_id)
        return data.get("versions", [])

    def close(self):
        """Close the underlying HTTP client."""
        self._client.close()


class ModrinthClientAsync:
    """Client for Modrinth API v2 (async)."""

    def __init__(self, timeout: float = 30.0):
        self._client = httpx.AsyncClient(timeout=timeout)

    async def _request(self, method: str, endpoint: str, **kwargs) -> Any:
        url = f"{MODRINTH_API_BASE}{endpoint}"
        response = await self._client.request(method, url, **kwargs)
        response.raise_for_status()
        return response.json()

    async def get_project(self, project_id: str) -> Dict[str, Any]:
        """Fetch a Modrinth project by ID."""
        return await self._request("GET", f"/project/{project_id}")

    async def get_project_by_slug(self, slug: str) -> Dict[str, Any]:
        """Fetch a Modrinth project by slug."""
        return await self._request("GET", f"/project/slug/{slug}")

    async def get_version(self, project_id: str, version_id: str) -> Dict[str, Any]:
        """Fetch a specific version of a project."""
        return await self._request("GET", f"/project/{project_id}/version/{version_id}")

    async def search_mods(self, query: str, filters: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Search for mods on Modrinth."""
        params = {"query": query}
        if filters:
            params.update(filters)
        return await self._request("GET", "/search", params=params)

    async def close(self):
        """Close the underlying HTTP client."""
        await self._client.aclose()
