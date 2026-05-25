import React from 'react';
import { useCurrentFrame, interpolate, spring, useVideoConfig } from 'remotion';

export const ArchitectAvatar: React.FC<{ color: string }> = ({ color }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Floating/Bobbing animation
  const bobbing = interpolate(
    Math.sin(frame / 15),
    [-1, 1],
    [0, -10]
  );

  // Scanning eye animation
  const scanPos = interpolate(
    Math.sin(frame / 20),
    [-1, 1],
    [10, 70]
  );

  // Entrance scale spring
  const scale = spring({
    frame,
    fps,
    config: { stiffness: 100 },
  });

  return (
    <div style={{
      width: '150px',
      height: '150px',
      position: 'relative',
      transform: `scale(${scale}) translateY(${bobbing}px)`,
      display: 'flex',
      justifyContent: 'center',
      alignItems: 'center',
    }}>
      {/* Robot Head / Frame */}
      <svg viewBox="0 0 100 100" style={{ width: '100%', height: '100%' }}>
        {/* Outer Hexagon/Octagon Frame */}
        <path
          d="M20,30 L50,15 L80,30 L80,70 L50,85 L20,70 Z"
          fill="none"
          stroke={color}
          strokeWidth="2"
          style={{ filter: `drop-shadow(0 0 5px ${color}aa)` }}
        />
        
        {/* Inner Technical Details */}
        <rect x="25" y="40" width="50" height="20" rx="2" fill="#161b22" stroke={`${color}44`} strokeWidth="1" />
        
        {/* Scanning Eye */}
        <rect 
          x={scanPos} 
          y="42" 
          width="20" 
          height="16" 
          rx="1" 
          fill={color} 
          style={{ opacity: 0.8, filter: `drop-shadow(0 0 8px ${color})` }} 
        />

        {/* Modular Dots */}
        <circle cx="30" cy="75" r="2" fill={color} />
        <circle cx="50" cy="75" r="2" fill={color} />
        <circle cx="70" cy="75" r="2" fill={color} />
        
        {/* Data lines */}
        <line x1="50" y1="15" x2="50" y2="5" stroke={color} strokeWidth="1" strokeDasharray="2,2" />
      </svg>
      
      {/* Label Tag */}
      <div style={{
        position: 'absolute',
        bottom: '-10px',
        backgroundColor: color,
        color: '#0d1117',
        fontSize: '10px',
        fontWeight: 'bold',
        padding: '2px 8px',
        borderRadius: '4px',
        fontFamily: 'monospace'
      }}>
        ARCH_UNIT_01
      </div>
    </div>
  );
};
