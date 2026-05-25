import os
import json
import asyncio
import edge_tts

def generate_voiceover(script_path: str, output_path: str):
    """
    Takes the compiled JSON script and generates a high-quality free voiceover using Microsoft Edge TTS.
    """
    print(f"--- VOICEOVER: GENERATING FREE NEURAL AUDIO FROM {script_path} ---")
    
    # Load the script
    try:
        with open(script_path, "r") as f:
            script_data = json.load(f)
    except Exception as e:
        print(f"Error loading script: {e}")
        return False

    # Combine all section text into one narrative
    full_text = " ".join([section["text"] for section in script_data])
    
    # Select a professional, high-authority voice
    # 'en-US-GuyNeural' is a solid, clear male voice.
    voice = "en-US-GuyNeural"
    
    async def amain() -> None:
        communicate = edge_tts.Communicate(full_text, voice)
        await communicate.save(output_path)

    try:
        asyncio.run(amain())
        print(f"Neural Voiceover successfully saved to: {output_path}")
        return True
    except Exception as e:
        print(f"Error generating neural voiceover: {e}")
        return False

if __name__ == "__main__":
    # Test run
    generate_voiceover("data/final_video_script.json", "data/voiceover.mp3")

if __name__ == "__main__":
    # Test run
    generate_voiceover("data/final_video_script.json", "data/voiceover.mp3")
