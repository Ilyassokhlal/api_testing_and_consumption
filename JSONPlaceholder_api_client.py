import requests
import json

class APIClient:
    """A simple API client - similar to how you'd organixe a Postman collection."""

    def __init__(self, base_url, headers=None):
        self.base_url = base_url.rstrip("/")
        self.default_headers = headers or {}

    def request(self, method, path, **kwargs):
        """Make a request and return a formatted result."""
        url = f"{self.base_url}{path}"

        # Merge default headers with any request-specific headers
        headers = {**self.default_headers, **kwargs.pop("headers", {})}

        response = requests.request(method, url, headers=headers, **kwargs)

        return {
            "status": response.status_code,
            "reason": response.reason,
            "time_ms": response.elapsed.total_seconds()*1000,
            "data": response.json() if response.text else None,
            "headers": dict(response.headers),
        }
    
    def get (self, path, **kwargs):
        return self.request("GET", path, **kwargs)
    
    def post (self, path, **kwargs):
        return self.request("POST", path, **kwargs)
    
    def put (self, path, **kwargs):
        return self.request("PUT", path, **kwargs)
    
    def patch (self, path, **kwargs):
        return self.request("PATCH", path, **kwargs)

    def delete (self, path, **kwargs):
        return self.request("DELETE", path, **kwargs)
    

class JSONPlaceholderClient(APIClient):
    def __init__(self):
        super().__init__("https://jsonplaceholder.typicode.com")
    
    def get_user(self, user_id):
        """Get a specific user's profile"""
        result = self.get(f"/users/{user_id}")
        return result
    
    def get_user_posts(self, user_id):
        """Get all posts by a specific user"""
        result = self.get(f"/posts?userId={user_id}")
        return result
    
    def create_post(self, user_id, title, body):
        """Create a new post for a user"""
        result = self.post("/posts", json={
            "title": title,
            "body": body,
            "userId": user_id
        })
        return result


    def search_posts(self, query):
        """Search posts by title (client-side filtering)."""
        result = self.get("/posts")
        matches = [post for post in result['data'] if query.lower() in post['title'].lower()]
        return matches


