from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError


class Crawl4aiProvider(ToolProvider):
    
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        try:
            # Import required dependencies for validation
            import httpx
            
            # Check if server_url is provided
            server_url = credentials.get('server_url')
            if not server_url:
                raise ToolProviderCredentialValidationError("Server URL is required")
            
            # Validate URL format
            if not server_url.startswith(('http://', 'https://')):
                raise ToolProviderCredentialValidationError("Server URL must start with http:// or https://")
            
            # Get optional API token
            api_token = credentials.get('api_token')
            
            # Test connection to the crawl4ai service
            headers = {}
            if api_token:
                headers['Authorization'] = f'Bearer {api_token}'
                
            with httpx.Client(timeout=10.0, headers=headers) as client:
                # Try to connect to the /health endpoint or a basic endpoint
                health_url = f"{server_url.rstrip('/')}/health"
                response = client.get(health_url)
                
                # If health endpoint doesn't exist, try the base URL
                if response.status_code == 404:
                    response = client.get(server_url)
                
                # Check if service is reachable (200-399 range is acceptable)
                if response.status_code >= 400:
                    raise ToolProviderCredentialValidationError(f"Failed to connect to crawl4ai service: HTTP {response.status_code}")
                    
        except httpx.TimeoutException:
            raise ToolProviderCredentialValidationError("Connection timeout: Unable to reach crawl4ai service")
        except httpx.ConnectError:
            raise ToolProviderCredentialValidationError("Connection failed: Unable to connect to crawl4ai service")
        except Exception as e:
            if isinstance(e, ToolProviderCredentialValidationError):
                raise
            raise ToolProviderCredentialValidationError(f"Credential validation failed: {str(e)}")

    #########################################################################################
    # If OAuth is supported, uncomment the following functions.
    # Warning: please make sure that the sdk version is 0.4.2 or higher.
    #########################################################################################
    # def _oauth_get_authorization_url(self, redirect_uri: str, system_credentials: Mapping[str, Any]) -> str:
    #     """
    #     Generate the authorization URL for crawl4ai OAuth.
    #     """
    #     try:
    #         """
    #         IMPLEMENT YOUR AUTHORIZATION URL GENERATION HERE
    #         """
    #     except Exception as e:
    #         raise ToolProviderOAuthError(str(e))
    #     return ""
        
    # def _oauth_get_credentials(
    #     self, redirect_uri: str, system_credentials: Mapping[str, Any], request: Request
    # ) -> Mapping[str, Any]:
    #     """
    #     Exchange code for access_token.
    #     """
    #     try:
    #         """
    #         IMPLEMENT YOUR CREDENTIALS EXCHANGE HERE
    #         """
    #     except Exception as e:
    #         raise ToolProviderOAuthError(str(e))
    #     return dict()

    # def _oauth_refresh_credentials(
    #     self, redirect_uri: str, system_credentials: Mapping[str, Any], credentials: Mapping[str, Any]
    # ) -> OAuthCredentials:
    #     """
    #     Refresh the credentials
    #     """
    #     return OAuthCredentials(credentials=credentials, expires_at=-1)
