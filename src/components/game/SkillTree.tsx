'use client';

import { motion } from 'framer-motion';
import { useHunterStore } from '@/lib/hunter-store';
import { GATES, ARCS } from '@/lib/gates-data';
import { Star, Lock } from 'lucide-react';

export function SkillTree() {
  const { unlockedSkills, completedGates, openGate } = useHunterStore();

  return (
    <div className="space-y-8">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <h2 className="text-2xl md:text-3xl font-bold text-foreground mb-2 flex items-center gap-3">
          <Star className="text-amber-300" fill="currentColor" />
          Skill Tree
        </h2>
        <p className="text-sm text-foreground/60">
          {unlockedSkills.length} of {GATES.length} skills unlocked. Each gate cleared grants a new skill.
        </p>
      </motion.div>

      {ARCS.map((arc, arcIdx) => {
        const arcGates = GATES.filter(g => g.arc === arc.num);
        return (
          <motion.div
            key={arc.num}
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: arcIdx * 0.1 }}
          >
            <div className="flex items-center gap-3 mb-4">
              <div
                className="w-1 h-8 rounded-full"
                style={{ background: arc.color, boxShadow: `0 0 12px ${arc.color}` }}
              />
              <div>
                <div
                  className="text-[10px] font-bold tracking-[3px]"
                  style={{ color: arc.color }}
                >
                  ARC {arc.num}
                </div>
                <h3 className="text-lg font-bold text-foreground">{arc.name}</h3>
              </div>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3">
              {arcGates.map((gate, i) => {
                const unlocked = unlockedSkills.includes(gate.skill);
                const completed = completedGates.includes(gate.id);

                return (
                  <motion.button
                    key={gate.id}
                    initial={{ opacity: 0, scale: 0.9 }}
                    animate={{ opacity: 1, scale: 1 }}
                    transition={{ delay: i * 0.05 }}
                    whileHover={unlocked ? { scale: 1.03, y: -2 } : {}}
                    onClick={() => unlocked && openGate(gate.id)}
                    disabled={!unlocked}
                    className="relative overflow-hidden rounded-xl p-4 text-left transition-all"
                    style={{
                      background: unlocked
                        ? `linear-gradient(135deg, ${gate.arcColor}25, rgba(15,12,30,0.7))`
                        : 'rgba(15, 12, 30, 0.4)',
                      border: unlocked
                        ? `1px solid ${gate.arcColor}80`
                        : '1px solid rgba(100,100,130,0.15)',
                      cursor: unlocked ? 'pointer' : 'not-allowed',
                      opacity: unlocked ? 1 : 0.4,
                    }}
                  >
                    {unlocked && (
                      <div
                        className="absolute -top-8 -right-8 w-24 h-24 rounded-full blur-2xl opacity-30"
                        style={{ background: gate.arcColor }}
                      />
                    )}

                    <div className="relative z-10">
                      <div className="flex items-center justify-between mb-2">
                        <span
                          className="text-[10px] font-mono font-bold"
                          style={{ color: unlocked ? gate.arcColor : 'rgba(150,150,180,0.5)' }}
                        >
                          SKILL #{String(gate.id).padStart(2, '0')}
                        </span>
                        {unlocked ? (
                          <Star
                            size={14}
                            style={{ color: gate.arcColor }}
                            fill="currentColor"
                            className="drop-shadow"
                          />
                        ) : (
                          <Lock size={12} className="text-foreground/30" />
                        )}
                      </div>

                      <div
                        className={`text-sm font-bold mb-1 ${unlocked ? 'text-foreground' : 'text-foreground/40'}`}
                      >
                        {gate.skill}
                      </div>
                      <div className="text-xs text-foreground/50 mb-2">
                        {gate.title}
                      </div>
                      {completed && (
                        <div className="text-[10px] font-mono text-amber-300/80">
                          +{gate.xp} XP earned
                        </div>
                      )}
                    </div>
                  </motion.button>
                );
              })}
            </div>
          </motion.div>
        );
      })}
    </div>
  );
}
