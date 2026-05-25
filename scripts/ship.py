import subprocess
import os
import shutil
import sys
import argparse
import json
from datetime import datetime

# Add project root to sys.path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def run_command(command, cwd=None):
    """Utility to run shell commands and print output."""
    print(f"\n--- EXECUTING: {command} ---")
    try:
        subprocess.run(command, shell=True, check=True, cwd=cwd, text=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error during execution: {e}")
        return False

def check_dependencies():
    """Verify that all required system tools are installed."""
    print("--- PRE-FLIGHT CHECK: VERIFYING DEPENDENCIES ---")
    dependencies = {
        "node": "node --version",
        "npm": "npm --version",
        "ffmpeg": "ffmpeg -version"
    }
    
    # Check for local ffmpeg as well
    local_ffmpeg = os.path.join(os.getcwd(), "ffmpeg.exe")
    if os.path.exists(local_ffmpeg):
        dependencies["ffmpeg"] = f'"{local_ffmpeg}" -version'
        print(f"Using local ffmpeg found at: {local_ffmpeg}")

    missing = []
    for name, cmd in dependencies.items():
        try:
            subprocess.run(cmd, shell=True, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"✅ {name.upper()} detected.")
        except (subprocess.CalledProcessError, FileNotFoundError):
            print(f"❌ {name.upper()} NOT FOUND.")
            missing.append(name)
    
    if missing:
        print(f"\nFATAL: Missing dependencies: {', '.join(missing)}")
        print("Please install the missing tools and try again.")
        return False
    
    # Check for GITHUB_TOKEN in env
    if not os.getenv("GITHUB_TOKEN"):
        print("⚠️ WARNING: GITHUB_TOKEN not found in environment. Scout Agent may use fallback simulation.")
        
    return True

def ship_automated_series(topic=None, project_id=None):
    """
    The Dynamic Orchestrator: From Research to MP4.
    If topic is None, it triggers DISCOVERY mode.
    If project_id is None, it generates a timestamped ID.
    """
    # 1. Automatic ID Generation
    if not project_id:
        project_id = f"arch_{datetime.now().strftime('%Y%m%d_%H%M')}"
    
    # 2. Topic Handling
    mode = "TARGETED" if topic else "DISCOVERY"
    search_topic = topic if topic else "DISCOVERY"

    print(f"🚀 INITIALIZING AGENTIC.ARCH SHIP SEQUENCE")
    print(f"MODE: {mode}")
    print(f"PROJECT ID: {project_id}\n")

    if not check_dependencies():
        sys.exit(1)

    # Define project-specific paths
    project_dir = os.path.abspath(os.path.join("data", "projects", project_id))
    os.makedirs(project_dir, exist_ok=True)
    
    research_path = os.path.join(project_dir, "research.json")
    script_path = os.path.join(project_dir, "script.json")
    voiceover_path = os.path.join(project_dir, "voiceover.mp3")
    final_output = os.path.join(project_dir, f"broadcast_{project_id}.mp4")

    # 1. RUN SCOUT AGENT (Research)
    scout_cmd = f'python src/agents/scout_agent.py --topic "{search_topic}" --out_path "{research_path}"'
    if not run_command(scout_cmd):
        sys.exit(1)

    # If in DISCOVERY mode, we extract the discovered topic from the research file
    if mode == "DISCOVERY":
        try:
            with open(research_path, "r") as f:
                res_data = json.load(f)
                discovered_topic = res_data.get("topic", "Autonomous Discovery")
                print(f"✨ AUTO-DISCOVERED TOPIC: {discovered_topic.upper()}")
        except Exception as e:
            print(f"Error reading discovered topic: {e}")

    # 2. RUN SCRIPTER AGENT (Narrative)
    scripter_cmd = f'python src/agents/scripter_agent.py --in_path "{research_path}" --out_path "{script_path}"'
    if not run_command(scripter_cmd):
        sys.exit(1)

    # 3. GENERATE VOICEOVER
    print("\n--- STARTING VOICEOVER GENERATION (Edge TTS) ---")
    from src.content_engine.voiceover_engine import generate_voiceover
    if not generate_voiceover(script_path, voiceover_path):
        print("⚠️ Voiceover generation failed.")
        sys.exit(1)

    # 4. SYNC ASSETS TO VISUAL ENGINE
    print("\n--- SYNCING ASSETS TO VISUAL ENGINE ---")
    shutil.copy(script_path, "src/content_engine/visuals/src/final_video_script.json")

    # 5. RENDER VIDEO
    print("\n--- STARTING REMOTION RENDER ---")
    visuals_dir = os.path.join(os.getcwd(), "src", "content_engine", "visuals")
    if not run_command("npm run build", cwd=visuals_dir):
        sys.exit(1)

    # 6. STITCH AUDIO AND VIDEO
    print("\n--- STITCHING FINAL BROADCAST ASSET ---")
    video_input = os.path.join(visuals_dir, "out", "video.mp4")
    
    local_ffmpeg = os.path.join(os.getcwd(), "ffmpeg.exe")
    ffmpeg_cmd = "ffmpeg"
    if os.path.exists(local_ffmpeg):
        ffmpeg_cmd = f'"{local_ffmpeg}"'

    if os.path.exists(voiceover_path):
        stitch_cmd = f'{ffmpeg_cmd} -y -i "{video_input}" -i "{voiceover_path}" -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -shortest "{final_output}"'
        if run_command(stitch_cmd):
            print(f"\n✅ BROADCAST READY: {final_output}")
        else:
            print("\n⚠️ Stitching failed. Check FFmpeg installation.")
    else:
        print("\n⚠️ Voiceover missing. Skipping stitch.")

    # 7. GENERATE DISTRIBUTION ASSETS
    print("\n--- STARTING DISTRIBUTION ASSET GENERATION ---")
    dist_package_path = os.path.join(project_dir, "distribution_package.json")
    dist_cmd = f'python src/agents/distribution_agent.py --in_research "{research_path}" --in_script "{script_path}" --out_path "{dist_package_path}"'
    if not run_command(dist_cmd):
        print("⚠️ Distribution asset generation failed. Continuing...")

    print(f"\n✅ SHIP SEQUENCE COMPLETE FOR PROJECT {project_id}!")
    print(f"Final Video: {final_output}")
    print(f"Social Assets: {dist_package_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Agentic.Arch Multi-Video Orchestrator")
    parser.add_argument("--topic", type=str, help="Central theme (optional, triggers DISCOVERY if omitted)")
    parser.add_argument("--id", type=str, help="Unique Project ID (optional, generates timestamped ID if omitted)")
    
    args = parser.parse_args()
    ship_automated_series(args.topic, args.id)
