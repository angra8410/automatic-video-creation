import React from 'react';
import { AbsoluteFill, useCurrentFrame, interpolate, spring } from 'remotion';

export const MetricDashboard: React.FC<{ data: any }> = ({ data }) => {
  const frame = useCurrentFrame();
  
  // Data points for the bars (simulated for the demo)
  const metrics = [
    { label: 'Latency (ms)', value: data.latency || 450, color: '#ff7b72', max: 1000 },
    { label: 'Token ROI', value: data.roi || 85, color: '#7ee787', max: 100 },
    { label: 'Throughput', value: data.throughput || 12, color: '#d2a8ff', max: 20 },
  ];

  return (
    <AbsoluteFill style={{ padding: '80px', backgroundColor: '#0d1117', color: 'white', fontFamily: 'monospace' }}>
      <div style={{ fontSize: '48px', marginBottom: '60px', borderBottom: '2px solid #30363d', paddingBottom: '20px' }}>
        SYSTEM_BENCHMARK // {data.target?.toUpperCase()}
      </div>

      <div style={{ display: 'flex', flexDirection: 'column', gap: '50px' }}>
        {metrics.map((m, i) => {
          const barWidth = spring({
            frame: frame - (i * 10),
            fps: 30,
            config: { stiffness: 60 },
          });

          return (
            <div key={i} style={{ width: '100%' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '10px', fontSize: '24px' }}>
                <span>{m.label}</span>
                <span style={{ color: m.color }}>{m.value}</span>
              </div>
              <div style={{ height: '30px', width: '100%', backgroundColor: '#161b22', borderRadius: '15px', overflow: 'hidden', border: '1px solid #30363d' }}>
                <div style={{ 
                  height: '100%', 
                  width: `${(m.value / m.max) * barWidth * 100}%`, 
                  backgroundColor: m.color,
                  boxShadow: `0 0 20px ${m.color}66`
                }} />
              </div>
            </div>
          );
        })}
      </div>

      <div style={{ position: 'absolute', bottom: '80px', right: '80px', textAlign: 'right', color: '#8b949e', fontSize: '18px' }}>
        * B2B ARCHITECTURAL VALIDATION COMPLETE
      </div>
    </AbsoluteFill>
  );
};
