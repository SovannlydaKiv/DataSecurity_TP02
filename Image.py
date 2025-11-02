import uuid
lookup_table = {}
def tokenize(data):
    token = str(uuid.uuid4())

    with open(data, 'rb') as image:
        lookup_table[token] = image.read()
    return token

def reverse_tokenize(token):
    image_data = lookup_table.get(token)
    with open("retrieved_image.jpg", 'wb') as image_file:
        image_file.write(image_data)
    return "retrieved_image.jpg"

original_image = "image2.jpg"
tokenized_image = tokenize(original_image)
print(f"Original Image: {original_image}")
print(f"Tokenized Image: {tokenized_image}")
retrieved_image = reverse_tokenize(tokenized_image)
print(f"Retrieved Image: {retrieved_image}")