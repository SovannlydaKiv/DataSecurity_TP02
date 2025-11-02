import uuid
lookup_table = {}

def tokenize(data):
    token = str(uuid.uuid4())
    
    with open(data, 'rb') as audio:
        lookup_table[token] = audio.read()
    return token

def reverse_tokenize(token):
    audio_data = lookup_table.get(token)
    with open("retrieved_audio.mp3", 'wb') as audio_file:
        audio_file.write(audio_data)
    return "retrieved_audio.mp3"

original_audio = "2516.mp3"
tokenized_audio = tokenize(original_audio)
print(f"Original Audio: {original_audio}")
print(f"Tokenized Audio: {tokenized_audio}")
retrieved_audio = reverse_tokenize(tokenized_audio)
print(f"Retrieved Audio: {retrieved_audio}")