'use client';

import { motion } from 'framer-motion';
import { useHunterStore } from '@/lib/hunter-store';
import { GATES, ARCS, type Gate } from '@/lib/gates-data';
import { Lock, Check, ChevronRight } from 'lucide-react';

type Props = {
  onOpenGate: (gateId: number) => void;
};

export function GateMap({ onOpenGate }: Props) {
  const { completedGates } = useHunterStore();

  return (
    <div className="space-y-8">
      {ARCS.map((arc, arcIndex) => {
        const arcGates = GATES.filter(g => g.arc === arc.num);
        const arcCompleted = arcGates.filter(g => completedGates.includes(g.id)).length;

        return (
          <motion.section
            key={arc.num}
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, delay: arcIndex * 0.1 }}
          >
            {/* Arc header */}
            <div className="flex items-center gap-4 mb-4">
              <div
                className="w-1 h-12 rounded-full"
                style={{ background: arc.color, boxShadow: `0 0 16px ${arc.color}` }}
              />
              <div className="flex-1">
                <div className="flex items-center gap-2 flex-wrap">
                  <span
                    className="text-[10px] font-bold tracking-[3px]"
                    style={{ color: arc.color }}
                  >
                    ARC {arc.num} OF 7
                  </span>
                  <span className="text-foreground/30 text-xs">·</span>
                  <span className="text-xs text-foreground/50">{arcCompleted} / {arcGates.length} cleared</span>
                </div>
                <h3 className="text-xl md:text-2xl font-bold text-foreground mt-0.5">
                  {arc.name}
                </h3>
                <p className="text-xs text-foreground/50 mt-0.5">{arc.subtitle}</p>
              </div>
            </div>

            {/* Gates grid */}
            <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 gap-3">
              {arcGates.map((gate, i) => (
                <GateCard
                  key={gate.id}
                  gate={gate}
                  completed={completedGates.includes(gate.id)}
                  locked={isLocked(gate, completedGates)}
                  onClick={() => onOpenGate(gate.id)}
                  index={i}
                />
              ))}
            </div>
          </motion.section>
        );
      })}
    </div>
  );
}

function isLocked(gate: Gate, completed: number[]): boolean {
  // First gate is never locked
  if (gate.id === 1) return false;
  // Otherwise, the previous gate must be completed
  return !completed.includes(gate.id - 1);
}

type CardProps = {
  gate: Gate;
  completed: boolean;
  locked: boolean;
  onClick: () => void;
  index: number;
};

function GateCard({ gate, completed, locked, onClick, index }: CardProps) {
  return (
    <motion.button
      initial={{ opacity: 0, scale: 0.9 }}
      animate={{ opacity: 1, scale: 1 }}
      transition={{ duration: 0.3, delay: index * 0.04 }}
      whileHover={!locked ? { scale: 1.04, y: -2 } : {}}
      whileTap={!locked ? { scale: 0.98 } : {}}
      onClick={onClick}
      disabled={locked}
      className="gate-button relative overflow-hidden rounded-xl p-4 text-left group"
      style={{
        background: completed
          ? `linear-gradient(135deg, rgba(${hexToRgb(gate.arcColor)}, 0.25) 0%, rgba(15, 12, 30, 0.7) 100%)`
          : locked
            ? 'rgba(15, 12, 30, 0.5)'
            : `linear-gradient(135deg, rgba(20, 16, 38, 0.8) 0%, rgba(30, 20, 60, 0.4) 100%)`,
        border: completed
          ? `1px solid ${gate.arcColor}`
          : locked
            ? '1px solid rgba(100, 100, 130, 0.15)'
            : '1px solid rgba(139, 92, 246, 0.3)',
        cursor: locked ? 'not-allowed' : 'pointer',
        opacity: locked ? 0.5 : 1,
      }}
    >
      {/* Glow on hover for available gates */}
      {!locked && !completed && (
        <div
          className="absolute inset-0 opacity-0 group-hover:opacity-100 transition-opacity duration-300"
          style={{ background: `radial-gradient(circle at 50% 0%, ${gate.arcColor}30, transparent 70%)` }}
        />
      )}

      <div className="relative z-10">
        {/* Gate number */}
        <div className="flex items-center justify-between mb-2">
          <span
            className="text-[10px] font-mono font-bold tracking-wider"
            style={{ color: completed ? gate.arcColor : 'rgba(180, 180, 200, 0.6)' }}
          >
            GATE {String(gate.id).padStart(2, '0')}
          </span>
          {completed && (
            <Check size={14} style={{ color: gate.arcColor }} className="drop-shadow" />
          )}
          {locked && (
            <Lock size={12} className="text-foreground/30" />
          )}
        </div>

        {/* Title */}
        <div
          className={`text-sm font-semibold leading-tight mb-2 ${
            locked ? 'text-foreground/40' : 'text-foreground'
          }`}
        >
          {gate.title}
        </div>

        {/* Footer */}
        <div className="flex items-center justify-between mt-3">
          <span
            className="text-[10px] font-mono"
            style={{ color: completed ? gate.arcColor : 'rgba(150, 150, 180, 0.7)' }}
          >
            +{gate.xp} XP
          </span>
          {!locked && (
            <ChevronRight size={12} className="text-foreground/40 group-hover:text-violet-300 group-hover:translate-x-0.5 transition-all" />
          )}
        </div>
      </div>

      {/* Completed ribbon */}
      {completed && (
        <div
          className="absolute top-0 right-0 px-2 py-0.5 text-[9px] font-bold tracking-wider rounded-bl-lg"
          style={{ background: gate.arcColor, color: '#0a0a14' }}
        >
          CLEARED
        </div>
      )}
    </motion.button>
  );
}

function hexToRgb(hex: string): string {
  const cleaned = hex.replace('#', '');
  const r = parseInt(cleaned.slice(0, 2), 16);
  const g = parseInt(cleaned.slice(2, 4), 16);
  const b = parseInt(cleaned.slice(4, 6), 16);
  return `${r}, ${g}, ${b}`;
}
