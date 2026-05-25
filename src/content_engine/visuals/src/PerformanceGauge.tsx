import React from 'react';
import { AbsoluteFill, useCurrentFrame, interpolate, spring } from 'remotion';

export const PerformanceGauge: React.FC<{ data: any }> = ({ data }) => {
  const frame = useCurrentFrame();
  const value = data.value || 75;
  const accentColor = data.color || '#58a6ff';

  const needleRotation = spring({
    frame,
    fps: 30,
    config: { stiffness: 100 },
  });

  const rotation = interpolate(needleRotation, [0, 1], [-90, 90]);

  return (
    <AbsoluteFill style={{ justifyContent: 'center', alignItems: 'center', color: 'white', fontFamily: 'monospace' }}>
      <div style={{ fontSize: '40px', marginBottom: '40px' }}>STRESS_TEST // LOAD_FACTOR</div>
      
      <div style={{ position: 'relative', width: '400px', height: '200px', overflow: 'hidden' }}>
        {/* Semi-circle Gauge */}
        <div style={{ 
          width: '400px', height: '400px', 
          borderRadius: '50%', 
          border: '20px solid #161b22',
          borderTopColor: accentColor,
          borderRightColor: accentColor,
          transform: 'rotate(-45deg)'
        }} />
        
        {/* Needle */}
        <div style={{ 
          position: 'absolute', 
          bottom: '0', left: '50%', 
          width: '4px', height: '180px', 
          backgroundColor: '#ff7b72',
          transformOrigin: 'bottom center',
          transform: `translateX(-50%) rotate(${rotation}deg)`,
          boxShadow: '0 0 15px #ff7b72'
        }} />
      </div>
      
      <div style={{ fontSize: '60px', marginTop: '40px', color: accentColor, fontWeight: 'bold' }}>
        {Math.round(needleRotation * value)}%
      </div>
      <div style={{ color: '#8b949e', marginTop: '10px' }}>LOGIC_STABILITY_INDEX</div>
    </AbsoluteFill>
  );
};
