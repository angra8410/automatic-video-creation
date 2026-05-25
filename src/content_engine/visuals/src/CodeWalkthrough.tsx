import React from 'react';
import { AbsoluteFill, useVideoConfig, useCurrentFrame, interpolate, Sequence } from 'remotion';
import videoScript from './final_video_script.json';
import { MetricDashboard } from './MetricDashboard';
import { PerformanceGauge } from './PerformanceGauge';
import { GridBackground } from './GridBackground';
import { ArchitectAvatar } from './ArchitectAvatar';
import { LogicTrace } from './LogicTrace';

// Helper to generate a consistent color based on a string
const getAccentColor = (str: string) => {
  const colors = ['#58a6ff', '#7ee787', '#f0883e', '#d2a8ff', '#ff7b72', '#ffa657'];
  let hash = 0;
  for (let i = 0; i < str.length; i++) {
    hash = str.charCodeAt(i) + ((hash << 5) - hash);
  }
  return colors[Math.abs(hash) % colors.length];
};

export const CodeWalkthrough: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  
  // Pivot scale stays 1.0 for perfect alignment
  const pivotScale = 1.0; 

  let cumulativeFrames = 0;

  return (
    <AbsoluteFill style={{ 
        backgroundColor: '#0d1117', 
        color: '#e6edf3', 
        fontFamily: 'monospace',
        overflow: 'hidden'
    }}>
      {videoScript.map((section, index) => {
        const startFrame = cumulativeFrames;
        const durationFrames = section.duration_estimate * fps;
        cumulativeFrames += durationFrames;

        return (
          <Sequence key={index} from={startFrame} durationInFrames={durationFrames}>
            <Scene section={section} />
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};

const Scene: React.FC<{ section: any }> = ({ section }) => {
  const frame = useCurrentFrame();
  const opacity = interpolate(frame, [0, 15], [0, 1], { extrapolateRight: 'clamp' });
  const toolName = section.visual_data?.target || section.visual_data?.central_node || 'Agentic.Arch';
  const accentColor = getAccentColor(toolName);
  
  // Random layout selection based on section name to ensure variety
  const layoutType = section.visual_data?.layout || (section.section_name.length % 2 === 0 ? 'split' : 'centered');

  return (
    <AbsoluteFill style={{ padding: '60px', opacity }}>
      <GridBackground color={accentColor} />

      {/* Top Header */}
      <div style={{ display: 'flex', justifyContent: 'space-between', color: accentColor, fontSize: '18px', fontFamily: 'monospace', borderBottom: `1px solid ${accentColor}22`, paddingBottom: '10px' }}>
        <span>[ STATUS: {section.section_name.toUpperCase()} ]</span>
        <span>// {toolName.toUpperCase()} // BLPRNT_V1.0</span>
      </div>

      <div style={{ 
        display: 'flex', 
        flexDirection: layoutType === 'split' ? 'row' : 'column',
        justifyContent: 'center', 
        alignItems: 'center', 
        height: '80%', 
        gap: '40px',
        marginTop: '20px'
      }}>
        
        {/* VISUAL ELEMENT LAYER */}
        <div style={{ flex: 1, display: 'flex', justifyContent: 'center', alignItems: 'center', width: '100%' }}>
            {section.visual_cue === 'terminal_execution_zoom' && (
                <div style={{ width: '90%', backgroundColor: '#161b22ee', borderRadius: '12px', border: `1px solid ${accentColor}44`, padding: '30px', fontSize: '24px', color: '#7ee787', boxShadow: `0 20px 50px ${accentColor}22`, backdropFilter: 'blur(10px)' }}>
                <div style={{ color: '#8b949e', marginBottom: '15px', fontSize: '18px' }}>arch@factory:~$ {section.section_name === 'Technical Setup' ? 'git clone https://github.com/agentic-arch/superpowers.git' : (section.section_name === 'The Hook' ? 'npm install -g @agentic-arch/cli' : `python run_audit.sh --target=${toolName}`)}</div>
                {section.section_name === 'Technical Setup' ? (
                    <>
                        {frame > 40 && <div>[OK] Cloning repository into './superpowers'...</div>}
                        {frame > 80 && <div style={{ color: accentColor }}>arch@factory:~/superpowers$ docker-compose up -d --build</div>}
                        {frame > 160 && <div>[INFO] Building environment: 14/14 layers cached.</div>}
                        {frame > 240 && <div style={{ color: '#d2a8ff' }}>[SUCCESS] Logic-bridge active at http://localhost:8080</div>}
                        {frame > 300 && <div style={{ color: '#7ee787' }}>[INFO] System verification complete. Ready for agentic handoff.</div>}
                    </>
                ) : section.section_name === 'The Hook' ? (
                    <>
                        {frame > 40 && <div>[OK] Fetching package manifest...</div>}
                        {frame > 80 && <div style={{ color: accentColor }}>[INFO] Installing 142 dependencies...</div>}
                        {frame > 120 && <div>[DONE] CLI binary linked: /usr/local/bin/arch</div>}
                    </>
                ) : (
                    <>
                        {frame > 30 && <div>[OK] Initializing logic_stream...</div>}
                        {frame > 60 && <div style={{ color: accentColor }}>[INFO] Extracting {toolName} patterns...</div>}
                        {frame > 90 && <div>[DONE] ROI_SIGNAL: <span style={{ color: '#d2a8ff' }}>STABLE</span></div>}
                    </>
                )}
                </div>
            )}

            {section.visual_cue === 'logic_trace' && (
                <div style={{ width: '100%', transform: layoutType === 'split' ? 'scale(0.8)' : 'scale(1.1)' }}>
                    <LogicTrace data={{ ...section.visual_data, color: accentColor }} />
                </div>
            )}

            {section.visual_cue === 'performance_gauge' && (
                <div style={{ transform: layoutType === 'split' ? 'scale(0.8)' : 'scale(1.2)' }}>
                    <PerformanceGauge data={{ ...section.visual_data, color: accentColor }} />
                </div>
            )}

            {section.visual_cue === 'metric_dashboard' && (
                <div style={{ width: '100%', transform: layoutType === 'split' ? 'scale(0.7)' : 'scale(1)' }}>
                    <MetricDashboard data={section.visual_data} />
                </div>
            )}

            {section.visual_cue === 'meta_stack_reveal' && (
        <div style={{ textAlign: 'center', zIndex: 1, width: '100%' }}>
            <div style={{ fontSize: '32px', color: accentColor, marginBottom: '40px', textShadow: `0 0 20px ${accentColor}44` }}>[ THE_AGENTIC_VAULT_ARCHITECTURE ]</div>
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '20px', alignItems: 'center', padding: '20px' }}>
                <div style={{ border: `1px solid ${accentColor}`, padding: '20px', borderRadius: '8px', backgroundColor: '#161b22' }}>
                    <div style={{ fontSize: '12px', color: '#8b949e' }}>BRAIN</div>
                    <div style={{ fontSize: '18px', color: accentColor }}>LANGGRAPH_SWARM</div>
                </div>
                <div style={{ border: `1px solid ${accentColor}`, padding: '20px', borderRadius: '8px', backgroundColor: '#161b22' }}>
                    <div style={{ fontSize: '12px', color: '#8b949e' }}>VOICE</div>
                    <div style={{ fontSize: '18px', color: accentColor }}>EDGE_NEURAL_TTS</div>
                </div>
                <div style={{ border: `1px solid ${accentColor}`, padding: '20px', borderRadius: '8px', backgroundColor: '#161b22' }}>
                    <div style={{ fontSize: '12px', color: '#8b949e' }}>FACTORY</div>
                    <div style={{ fontSize: '18px', color: accentColor }}>REMOTION_REACT</div>
                </div>
                <div style={{ gridColumn: 'span 3', fontSize: '40px', color: accentColor, margin: '10px 0' }}>↓</div>
                <div style={{ gridColumn: 'span 3', border: `2px solid ${accentColor}`, padding: '30px', borderRadius: '12px', backgroundColor: '#161b22', boxShadow: `0 0 30px ${accentColor}44` }}>
                    <div style={{ fontSize: '14px', color: '#8b949e' }}>ORCHESTRATOR</div>
                    <div style={{ fontSize: '24px', color: accentColor, fontWeight: 'bold' }}>SHIP_PYTHON_V1.0</div>
                </div>
            </div>
        </div>
      )}

      {section.visual_cue === 'mermaid_diagram_reveal' && (
                <div style={{ textAlign: 'center' }}>
                    <div style={{ display: 'flex', gap: '20px', alignItems: 'center', transform: layoutType === 'split' ? 'scale(0.8)' : 'scale(1.2)' }}>
                        <div style={{ border: `1px solid ${accentColor}`, padding: '20px', borderRadius: '4px', backgroundColor: '#161b22' }}>RAW_DATA</div>
                        <div style={{ fontSize: '30px', color: accentColor }}>→</div>
                        <div style={{ border: `2px solid ${accentColor}`, padding: '25px', borderRadius: '4px', backgroundColor: '#161b22', boxShadow: `0 0 30px ${accentColor}33` }}>{toolName.toUpperCase()}</div>
                        <div style={{ fontSize: '30px', color: accentColor }}>→</div>
                        <div style={{ border: `1px solid ${accentColor}`, padding: '20px', borderRadius: '4px', backgroundColor: '#161b22' }}>VALUE_ADD</div>
                    </div>
                </div>
            )}
        </div>
      </div>

      {/* NARRATIVE/CAPTION LAYER (Subtitles) - Absolute Positioned at Bottom */}
      <div style={{ 
          position: 'absolute',
          bottom: '100px',
          left: '60px',
          right: '60px',
          display: 'flex', 
          justifyContent: 'center',
          alignItems: 'center',
          zIndex: 10
      }}>
          <div style={{ 
              width: '100%',
              textAlign: 'center',
              fontSize: '32px', 
              fontWeight: 'bold', 
              color: '#ffffff', 
              textShadow: '0 2px 10px rgba(0,0,0,0.9)',
              lineHeight: '1.4',
              backgroundColor: 'rgba(13, 17, 23, 0.9)',
              padding: '25px 40px',
              borderRadius: '16px',
              border: `1px solid ${accentColor}44`,
              boxShadow: `0 20px 50px rgba(0,0,0,0.8)`
          }}>
              {section.text}
          </div>
      </div>

      {/* ARCHITECT AVATAR UNIT */}
      <div style={{ position: 'absolute', bottom: '40px', right: '40px', zIndex: 11 }}>
        <ArchitectAvatar color={accentColor} />
      </div>
    </AbsoluteFill>
  );
};
