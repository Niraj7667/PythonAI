import requests , json , base64
import os
from dotenv import load_dotenv, find_dotenv
_ = load_dotenv(find_dotenv()) # read local .env file
hf_api_key = os.environ['HF_API_KEY']

def get_completion(inputs , parameter=None , ENDPOINT_URL =os.environ['HF_API_SUMMARY_BASE']):
    headers = {
        "Authorization" : f"Bearer {hf_api_key}",
        "content-Type": "application/json"
    }
    data = {"inputs": inputs}
    if parameter is not None:
        data.update({"parameters":parameter})
    
    response = requests.request("POST",
                                ENDPOINT_URL,
                                headers=headers,
                                data=json.dumps(data))
    
    return json.loads(response.content.decode("utf-8"))


def get_completionner(inputs , parameter=None , ENDPOINT_URL =os.environ['HF_NER_BASE']):
    headers = {
        "Authorization" : f"Bearer {hf_api_key}",
        "content-Type": "application/json"
    }
    data = {"inputs": inputs}
    if parameter is not None:
        data.update({"parameters":parameter})
    
    response = requests.request("POST",
                                ENDPOINT_URL,
                                headers=headers,
                                data=json.dumps(data))
    
    return json.loads(response.content.decode("utf-8"))

#image captioning
def get_completionITT(inputs , parameter=None , ENDPOINT_URL =os.environ['HF_API_CHAT_BASE']):
    headers = {
        "Authorization" : f"Bearer {hf_api_key}",
        "Content-Type": "application/json"
    }
    
    # inputs is the base64 string
    data = {
        "model": "Qwen/Qwen2.5-VL-7B-Instruct",
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "Describe this image in one sentence."},
                    {
                        "type": "image_url", 
                        "image_url": {
                            "url": f"data:image/png;base64,{inputs}"
                        }
                    }
                ]
            }
        ],
        "max_tokens": 100
    }
    
    if parameter is not None:
        data.update(parameter) # Merging parameters if any, though structure differs
    
    response = requests.post(ENDPOINT_URL, headers=headers, json=data)
    
    response_json = response.json()
    
    # Adapt response to match expected format: [{'generated_text': 'caption'}]
    if 'choices' in response_json and len(response_json['choices']) > 0:
        content = response_json['choices'][0]['message']['content']
        return [{'generated_text': content}]
    else:
        return [{'generated_text': 'Error: Could not generate caption.'}]


def text_to_image(prompt, ENDPOINT_URL = os.environ['HF_API_Text_to_Image']):
    headers = {
        "Authorization": f"Bearer {hf_api_key}",
        "Accept": "image/png"
    }

    response = requests.post(
        ENDPOINT_URL,
        headers=headers,
        json={"inputs": prompt}
    )

    if response.status_code != 200:
        with open("debug_gen_image.txt", "w") as f:
             f.write(f"Error: {response.status_code}\n{response.content.decode('utf-8')}")
        return None

    # Optional: still save to file for debugging
    with open("output.png", "wb") as f:
        f.write(response.content)
        
    return base64.b64encode(response.content).decode('utf-8')
