import subprocess
import os
import shutil
import sys

# Add project root to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def run_command(command, cwd=None):
    print(f"\n--- EXECUTING: {command} ---")
    try:
        subprocess.run(command, shell=True, check=True, cwd=cwd, text=True)
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False

def ship_meta():
    print("🚀 INITIALIZING META-BUILD: INSIDE THE VAULT\n")

    # 1. SKIP SCOUT (Data already injected)
    print("--- STEP 1: LOADING INTERNAL META-DATA [COMPLETED] ---")

    # 2. RUN SCRIPTER AGENT
    if not run_command("python src/agents/scripter_agent.py"):
        sys.exit(1)

    # 3. GENERATE VOICEOVER
    from src.content_engine.voiceover_engine import generate_voiceover
    if not generate_voiceover("data/final_video_script.json", "data/voiceover.mp3"):
        print("Voiceover failed.")

    # 4. SYNC & RENDER
    shutil.copy("data/final_video_script.json", "src/content_engine/visuals/src/final_video_script.json")
    visuals_dir = os.path.join(os.getcwd(), "src", "content_engine", "visuals")
    run_command("npm run build", cwd=visuals_dir)

    # 5. STITCH
    local_ffmpeg = os.path.join(os.getcwd(), "ffmpeg.exe")
    video_input = os.path.join(visuals_dir, "out", "video.mp4")
    final_output = "data/video_02_vault_inside.mp4"
    
    stitch_cmd = f'"{local_ffmpeg}" -y -i "{video_input}" -i "data/voiceover.mp3" -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -shortest "{final_output}"'
    run_command(stitch_cmd)

    # 6. DISTRIBUTION
    run_command("python src/agents/distribution_agent.py")

    print(f"\n✅ META-BUILD COMPLETE: {final_output}")

if __name__ == "__main__":
    ship_meta()
