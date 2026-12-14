from SecureStorage import save_token, get_token, delete_token

TEST_TOKEN = "test-token-123456789"

# 1. Save
save_token(TEST_TOKEN)
print("Token saved.")

# 2. Retrieve
retrieved = get_token()
assert retrieved == TEST_TOKEN
print("Token retrieval successful.")

# 3. Delete
delete_token()
print("Token deleted.")

# 4. Verify deletion
assert get_token() is None
print("Deletion successful.")