from JSONPlaceholder_api_client import JSONPlaceholderClient

api = JSONPlaceholderClient()

# 1. Get user 5's profile and print their name and city

user = api.get_user(5)
print(f"City: {user['data']['address']['city']}")

# 2. Get user 5's posts and print the count

user = api.get_user_posts(5)
print(f"{len(user['data'])} posts found!")


# 3. Create a new post and print the returned ID

post = api.create_post(1, "Test Title", "Test Body")
print(f"Created the post with the id #{post['data']['id']}")

# Search for posts with "qui" in the title and print how many match

posts = api.search_posts("qui")
print(f"{len(posts)} posts found that matched 'qui'!")