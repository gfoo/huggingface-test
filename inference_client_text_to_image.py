import os
import time
from huggingface_hub import InferenceClient

client = InferenceClient()

image = client.text_to_image(
    prompt="A serene lake surrounded by mountains at sunset, photorealistic style",
    model="black-forest-labs/FLUX.1-dev",
)

# Save the generated image
image.save(f"generated_image_{time.strftime('%Y%m%d_%H%M%S')}.png")

# python inference_client_text_to_image.py
