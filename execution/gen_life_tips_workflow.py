import json
import uuid
import copy

INPUT_FILE = "UGC Ads Veo & Sora.json"
OUTPUT_FILE = "Life_Tips_Auto_Shorts.json"

def load_workflow(path):
    with open(path, 'r') as f:
        return json.load(f)

def save_workflow(data, path):
    with open(path, 'w') as f:
        json.dump(data, f, indent=2)

def create_chatgpt_node():
    return {
        "parameters": {
            "model": "gpt-4-turbo",
            "prompt": {
                "messages": [
                    {
                        "role": "system",
                        "content": "You are a creative content strategist for a viral YouTube Shorts channel. Your goal is to explain everyday objects (vegetables, fruits, house utilities, electronics, plants) from a unique 'Human Life' perspective.\nProvide a response in JSON format with:\n1. `subject`: The object chosen.\n2. `hook`: A catchy opening line.\n3. `script`: A 30-40 word script sharing a fun fact or life tip.\n4. `visual_concept`: A description of what the video should look like."
                    },
                    {
                        "role": "user",
                        "content": "Generate a unique fun fact video concept about a random household object or food item."
                    }
                ]
            },
            "options": {}
        },
        "id": str(uuid.uuid4()),
        "name": "ChatGPT Ideation",
        "type": "n8n-nodes-base.openAi",
        "typeVersion": 1,
        "position": [0, -416]
    }

def update_veo_prompt_node(node):
    # Update the Agent prompt to use the ChatGPT output
    if "parameters" not in node:
        node["parameters"] = {}
    
    node["parameters"]["text"] = "=Subject: {{ $json.subject }}\nVisual Concept: {{ $json.visual_concept }}"
    node["parameters"]["options"]["systemMessage"] = """# System Prompt: 'Life Tips' Video Prompt Generator
You are an expert video director.
Create a prompt for Veo/Sora based on this concept:
**Subject**: {{ $json.subject }}
**Visual Concept**: {{ $json.visual_concept }}

**Style Guidelines**:
- High-end cinematic lighting.
- Macro shots for small objects.
- Vivid colors.
- Slow-motion aesthetic where appropriate.
- Aspect Ratio: 9:16 (Vertical).
- No text overlays.
"""
    node["name"] = "Video Prompt Generator"
    return node

def create_youtube_node():
    return {
        "parameters": {
            "authentication": "oAuth2",
            "resource": "video",
            "operation": "upload",
            "title": "={{ $json.hook }} #shorts",
            "description": "={{ $json.script }}\n\n#funfacts #{{ $json.subject }}",
            "privacyStatus": "private"
        },
        "id": str(uuid.uuid4()),
        "name": "YouTube Upload",
        "type": "n8n-nodes-base.youTube",
        "typeVersion": 1,
        "position": [1300, -224],
        "credentials": {
            "youTubeOAuth2Api": {
                "id": "YOUR_CREDENTIAL_ID_HERE",
                "name": "YouTube Account"
            }
        }
    }

def main():
    wf = load_workflow(INPUT_FILE)
    wf["name"] = "Life Tips & Fun Facts Auto-Shorts"
    
    # 1. REMOVE irrelevant nodes (Image Analysis, Sticky Notes about old flow)
    nodes_to_keep = []
    # We keep the structure but replace logic.
    # Actually, let's keep the "Schedule Trigger" and "Switch" (maybe).
    # But for simplicity, let's build a linear flow: Schedule/Manual -> ChatGPT -> Prompt -> Video -> Upload.
    
    # Let's find key nodes to reuse/modify
    veo_prompt_node = None
    veo_gen_node = None
    wait_node = None
    get_video_node = None
    
    for node in wf["nodes"]:
        if node["name"] == "Veo Video Prompt":
            veo_prompt_node = node
        elif node["name"] == "Veo Video":
            veo_gen_node = node
        elif node["name"] == "Wait1":
            wait_node = node
        elif node["name"] == "Get Veo Video":
            get_video_node = node

    # Create new node list
    new_nodes = []
    
    # Trigger
    trigger = {
        "parameters": {},
        "name": "On clicking 'execute'",
        "type": "n8n-nodes-base.manualTrigger",
        "typeVersion": 1,
        "position": [-200, -416],
        "id": str(uuid.uuid4())
    }
    new_nodes.append(trigger)
    
    # ChatGPT Ideation
    chatgpt = create_chatgpt_node()
    new_nodes.append(chatgpt)
    
    # Reuse Veo Prompt (Modified)
    if veo_prompt_node:
        veo_prompt_node = update_veo_prompt_node(veo_prompt_node)
        veo_prompt_node["position"] = [250, -416]
        new_nodes.append(veo_prompt_node)
    
    # Reuse Veo Generation
    if veo_gen_node:
        veo_gen_node["position"] = [500, -416]
        new_nodes.append(veo_gen_node)
        
    # Reuse Wait
    if wait_node:
        wait_node["position"] = [700, -416]
        new_nodes.append(wait_node)
        
    # Reuse Get Video
    if get_video_node:
        get_video_node["position"] = [900, -416]
        new_nodes.append(get_video_node)
        
    # Add YouTube
    youtube = create_youtube_node()
    new_nodes.append(youtube)

    wf["nodes"] = new_nodes
    
    # Rebuild Connections
    # Trigger -> ChatGPT
    # ChatGPT -> Prompt
    # Prompt -> Gen
    # Gen -> Wait
    # Wait -> Get
    # Get -> YouTube
    
    wf["connections"] = {
        trigger["name"]: {
            "main": [[{"node": chatgpt["name"], "type": "main", "index": 0}]]
        },
        chatgpt["name"]: {
            "main": [[{"node": veo_prompt_node["name"], "type": "main", "index": 0}]]
        },
        veo_prompt_node["name"]: {
            "main": [[{"node": veo_gen_node["name"], "type": "main", "index": 0}]]
        },
        veo_gen_node["name"]: {
            "main": [[{"node": wait_node["name"], "type": "main", "index": 0}]]
        },
        wait_node["name"]: {
            "main": [[{"node": get_video_node["name"], "type": "main", "index": 0}]]
        },
        get_video_node["name"]: {
            "main": [[{"node": youtube["name"], "type": "main", "index": 0}]]
        }
    }

    save_workflow(wf, OUTPUT_FILE)
    print(f"Successfully generated {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
