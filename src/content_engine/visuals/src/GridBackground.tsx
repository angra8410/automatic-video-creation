import React from 'react';
import { AbsoluteFill, useCurrentFrame, interpolate } from 'remotion';

export const GridBackground: React.FC<{ color: string }> = ({ color }) => {
  const frame = useCurrentFrame();
  const shift = (frame % 50) * (50 / 50);

  return (
    <AbsoluteFill style={{ zIndex: -1, backgroundColor: '#05070a' }}>
      {/* Dynamic Grid */}
      <div style={{
        position: 'absolute',
        inset: 0,
        backgroundImage: `linear-gradient(${color}22 2px, transparent 2px), linear-gradient(90deg, ${color}22 2px, transparent 2px)`,
        backgroundSize: '60px 60px',
        backgroundPosition: `0px ${shift}px`,
        opacity: 0.8
      }} />
      
      {/* Scanline Effect */}
      <div style={{
        position: 'absolute',
        inset: 0,
        background: `linear-gradient(rgba(18, 16, 16, 0) 50%, rgba(0, 0, 0, 0.25) 50%), linear-gradient(90deg, rgba(255, 0, 0, 0.06), rgba(0, 255, 0, 0.02), rgba(0, 0, 255, 0.06))`,
        backgroundSize: '100% 4px, 3px 100%',
        pointerEvents: 'none',
        zIndex: 2
      }} />

      {/* Main Glow */}
      <div style={{
        position: 'absolute',
        inset: 0,
        background: `radial-gradient(circle at center, ${color}33 0%, transparent 80%)`
      }} />
    </AbsoluteFill>
  );
};
