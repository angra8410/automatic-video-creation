import { registerRoot } from 'remotion';
import { Composition } from 'remotion';
import { CodeWalkthrough } from './CodeWalkthrough';
import videoScript from './final_video_script.json';

const FPS = 30;
const totalDurationFrames = videoScript.reduce((acc, section) => acc + (section.duration_estimate * FPS), 0);

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="CodeWalkthrough"
        component={CodeWalkthrough}
        durationInFrames={totalDurationFrames}
        fps={FPS}
        width={1920}
        height={1080}
      />
    </>
  );
};

registerRoot(RemotionRoot);
