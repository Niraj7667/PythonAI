import os
import io
import base64
from dotenv import load_dotenv, find_dotenv
_ = load_dotenv(find_dotenv())

from endpoints import get_completion , get_completionner ,get_completionITT , text_to_image
import gradio as gr

def summarize(text):
    output = get_completion(text)
    return output[0]['summary_text']

def ner(text):
    output = get_completionner(text)
    return output

def image_to_base64_str(pil_image):
    byte_arr = io.BytesIO()
    pil_image.save(byte_arr, format='PNG')
    byte_arr = byte_arr.getvalue()
    return str(base64.b64encode(byte_arr).decode('utf-8'))

def base64_to_image(base64_str):
    byte_arr = base64.b64decode(base64_str)
    return Image.open(io.BytesIO(byte_arr))

def captioner(image):
    base64_image = image_to_base64_str(image)
    result = get_completionITT(base64_image)
    return result[0]['generated_text']

from PIL import Image, ImageDraw, ImageFont

def generate_image(prompt):
    output = text_to_image(prompt)
    if output is None:
        # Generate an error placeholder image
        img = Image.new('RGB', (512, 512), color=(73, 109, 137))
        d = ImageDraw.Draw(img)
        d.text((10, 256), "Error: Service Unavailable\n(Model return 404/410)\nCheck API/Model in .env", fill=(255, 255, 0))
        return img
    result_image = base64_to_image(output)
    return result_image

# demo = gr.Interface(
#     fn=summarize,
#     inputs=gr.Textbox(lines=5, label="Input Text"),
#     outputs=gr.Textbox(lines=5, label="Summary"),
#     title="Text Summarizer",
#     description="Enter text to summarize it",
# )

# demo = gr.Interface(
#     fn=ner,
#     inputs=gr.Textbox(lines=5, label="Input Text"),
#     outputs=gr.Textbox(lines=5, label="NER output"),
#     title="NER",
#     description="Enter text to NER it",
# )

# demo = gr.Interface(
#     fn=captioner,
#     inputs=gr.Image(label="Input Image", type="pil"),
#     outputs=gr.Textbox(lines=5, label="Image Caption"),
#     title="Image Captioning",
#     description="Upload an image to get its caption",
# )

demo = gr.Interface(
    fn=generate_image,
    inputs=gr.Textbox(lines=5, label="Input Text"),
    outputs=gr.Image(label="Generated Image", type="pil"),
    title="Text to Image",
    description="Enter text to generate an image",
)

if __name__ == "__main__":
    demo.launch()
