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

    def process_search_result(self, result: Dict[str, Any]) -> Optional[Dict[str, str]]:
        """Extract mod profile data from a Modrinth search result entry.
        
        Returns dict with: name, description, game_version, loader, loader_version,
        mcversion, jar_url, checksum if available.
        """
        if not result or "projectId" not in result:
            return None
        
        # Get project details for more info
        project = self.get_project(result["projectId"])
        
        # Extract version info - pick the latest release version
        versions = project.get("versions", [])
        release_versions = [v for v in versions if v.get("releaseType") == "release"]
        
        # Get the first release version's download URL
        download_url = None
        if release_versions:
            # Try to find the latest version file
            latest_version = release_versions[0]
            files = latest_version.get("files", [])
            if files:
                download_url = files[0].get("url")
        
        # Get game version from version metadata
        game_version = None
        if release_versions:
            # Game version is typically in the version ID or metadata
            game_version = release_versions[0].get("id", "unknown")
        
        # Get loader from project tags or main file attributes
        loader = None
        tags = project.get("tags", [])
        for tag in tags:
            if tag.get("type") == "loader":
                loader = tag.get("slug")
                break
        
        # Extract loader_version from version metadata (versionNumber)
        loader_version = None
        if release_versions:
            latest_version = release_versions[0]
            loader_version = latest_version.get("versionNumber")
        
        # mcversion is typically the same as game_version for Minecraft mods
        mcversion = game_version
        
        # Get basic project info
        name = project.get("title", result.get("title", "Unknown"))
        description = project.get("description", None)
        
        # Extract checksum from first file if available
        checksum = None
        if files and len(files) > 0:
            checksum = files[0].get("hashes", {}).get("sha512")
        
        return {
            "name": name,
            "description": description,
            "game_version": game_version or "unknown",
            "loader": loader or "unknown",
            "loader_version": loader_version,
            "mcversion": mcversion,
            "jar_url": download_url,
            "checksum": checksum,
        }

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

    async def process_search_result(self, result: Dict[str, Any]) -> Optional[Dict[str, str]]:
        """Extract mod profile data from a Modrinth search result entry."""
        if not result or "projectId" not in result:
            return None
        
        # Get project details for more info
        project = await self.get_project(result["projectId"])
        
        # Extract version info - pick the latest release version
        versions = project.get("versions", [])
        release_versions = [v for v in versions if v.get("releaseType") == "release"]
        
        # Get the first release version's download URL
        download_url = None
        if release_versions:
            latest_version = release_versions[0]
            files = latest_version.get("files", [])
            if files:
                download_url = files[0].get("url")
        
        # Get game version from version metadata
        game_version = None
        if release_versions:
            game_version = release_versions[0].get("id", "unknown")
        
        # Get loader from project tags
        loader = None
        tags = project.get("tags", [])
        for tag in tags:
            if tag.get("type") == "loader":
                loader = tag.get("slug")
                break
        
        # Get basic project info
        name = project.get("title", result.get("title", "Unknown"))
        description = project.get("description", None)
        
        # Extract checksum from first file if available
        checksum = None
        if files and len(files) > 0:
            checksum = files[0].get("hashes", {}).get("sha512")
        
        return {
            "name": name,
            "description": description,
            "game_version": game_version or "unknown",
            "loader": loader or "unknown",
            "jar_url": download_url,
            "checksum": checksum,
        }

    async def close(self):
        """Close the underlying HTTP client."""
        await self._client.aclose()
