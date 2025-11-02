import uuid
lookup_table = {}
def tokenize(data):
    token = str(uuid.uuid4())  
    lookup_table[token] = data
    return token
def reverse_tokenize(token):
    return lookup_table.get(token, "Token not found")
original_email = "john.doe@example.com"
tokenized_email = tokenize(original_email)
print(f"Original Email: {original_email}")
print(f"Tokenized Email: {tokenized_email}")
retrieved_email = reverse_tokenize(tokenized_email)
print(f"Retrieved Email: {retrieved_email}")
