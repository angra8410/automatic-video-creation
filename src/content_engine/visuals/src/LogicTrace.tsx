import React from 'react';
import { AbsoluteFill, useCurrentFrame, interpolate, spring, useVideoConfig } from 'remotion';

export const LogicTrace: React.FC<{ data: any }> = ({ data }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const accentColor = data.color || '#58a6ff';
  
  const steps = data.steps || [
    { label: 'INPUT_INGEST', status: 'COMPLETE' },
    { label: 'LOGIC_PARSE', status: 'ACTIVE' },
    { label: 'STRATEGY_GEN', status: 'PENDING' },
    { label: 'OUTPUT_STITCH', status: 'PENDING' }
  ];

  return (
    <AbsoluteFill style={{ 
      justifyContent: 'center', 
      alignItems: 'center', 
      fontFamily: 'monospace',
      color: 'white'
    }}>
      {/* Logic Core Container */}
      <div style={{
        width: '700px',
        backgroundColor: '#161b2288',
        padding: '60px',
        borderRadius: '20px',
        border: `1px solid ${accentColor}33`,
        backdropFilter: 'blur(10px)',
        boxShadow: `0 0 60px ${accentColor}11`,
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center'
      }}>
        <div style={{ fontSize: '28px', marginBottom: '40px', color: accentColor, letterSpacing: '2px' }}>
          [ EXECUTION_TRACE // {data.target?.toUpperCase() || 'SYSTEM'} ]
        </div>

        <div style={{ display: 'flex', flexDirection: 'column', width: '100%' }}>
          {steps.map((step: any, i: number) => {
            const entrySpring = spring({
              frame: frame - (i * 15),
              fps,
              config: { stiffness: 100 }
            });

            const isActive = (frame / fps) > (i * 1.2) && (frame / fps) < ((i + 1) * 1.2);
            const isComplete = (frame / fps) >= ((i + 1) * 1.2);

            return (
              <div key={i} style={{ 
                position: 'relative',
                display: 'flex', 
                alignItems: 'center', 
                gap: '25px',
                height: '70px',
                opacity: entrySpring,
                transform: `translateX(${interpolate(entrySpring, [0, 1], [-30, 0])}px)`
              }}>
                {/* Status Indicator Unit */}
                <div style={{ position: 'relative', width: '30px', display: 'flex', justifyContent: 'center' }}>
                    <div style={{ 
                        width: '18px', 
                        height: '18px', 
                        borderRadius: '50%',
                        backgroundColor: isComplete ? '#7ee787' : (isActive ? accentColor : '#0d1117'),
                        border: `2px solid ${isActive ? '#ffffff' : (isComplete ? '#7ee787' : '#30363d')}`,
                        boxShadow: isActive ? `0 0 20px ${accentColor}` : 'none',
                        zIndex: 2
                    }} />
                    
                    {/* Connection Line (Anchored to this unit) */}
                    {i < steps.length - 1 && (
                        <div style={{ 
                            position: 'absolute',
                            top: '18px',
                            width: '2px',
                            height: '52px',
                            backgroundColor: isComplete ? '#7ee78744' : '#30363d',
                            zIndex: 1
                        }} />
                    )}
                </div>

                <div style={{ 
                  fontSize: '22px', 
                  color: isComplete ? '#7ee787' : (isActive ? '#ffffff' : '#484f58'),
                  fontWeight: isActive ? 'bold' : 'normal',
                  letterSpacing: '1px'
                }}>
                  {step.label}
                </div>

                {isActive && (
                  <div style={{ 
                    fontSize: '16px', 
                    color: accentColor, 
                    marginLeft: 'auto',
                    border: `1px solid ${accentColor}`,
                    padding: '2px 10px',
                    borderRadius: '4px',
                    animation: 'pulse 1s infinite'
                  }}>
                    COMPUTING_NODE_{i}
                  </div>
                )}
                {isComplete && (
                  <div style={{ fontSize: '16px', color: '#7ee787', marginLeft: 'auto' }}>
                    STABLE_ROI
                  </div>
                )}
              </div>
            );
          })}
        </div>
      </div>

      <style>{`
        @keyframes pulse {
          0% { opacity: 0.5; box-shadow: 0 0 0px ${accentColor}; }
          50% { opacity: 1; box-shadow: 0 0 10px ${accentColor}; }
          100% { opacity: 0.5; box-shadow: 0 0 0px ${accentColor}; }
        }
      `}</style>
    </AbsoluteFill>
  );
};
