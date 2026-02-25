import ollama

response = ollama.chat(
    model='llava:7b',
    messages=[
        {
            "role": "system",
            "content": "You are a describer of image"
        },
        {
            "role": "user",
            "content": "Describe this image",
            "images": ["cat.jpg"]
        }
    ]
)

print(response['message']['content'])
