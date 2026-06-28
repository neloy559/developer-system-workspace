'use client';

import { motion } from 'framer-motion';
import { useHunterStore } from '@/lib/hunter-store';
import { GATES, ARCS, TOTAL_XP } from '@/lib/gates-data';
import { TrendingUp, Award, Target, Clock, Zap } from 'lucide-react';

export function StatsView() {
  const { xp, completedGates, unlockedSkills, hunterName, getRank } = useHunterStore();
  const { rank, title } = getRank();

  const completionByArc = ARCS.map(arc => {
    const arcGates = GATES.filter(g => g.arc === arc.num);
    const completed = arcGates.filter(g => completedGates.includes(g.id)).length;
    return {
      arc,
      completed,
      total: arcGates.length,
      percent: Math.round((completed / arcGates.length) * 100),
    };
  });

  return (
    <div className="space-y-8">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <h2 className="text-2xl md:text-3xl font-bold text-foreground mb-2">
          Hunter Statistics
        </h2>
        <p className="text-sm text-foreground/60">
          Track your journey through The Developer System.
        </p>
      </motion.div>

      {/* Top stats */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
        <BigStat icon={<Zap size={20} />} label="Total XP" value={xp.toLocaleString()} color="violet" />
        <BigStat icon={<Award size={20} />} label="Current Rank" value={rank} color="amber" />
        <BigStat icon={<Target size={20} />} label="Gates Cleared" value={`${completedGates.length} / ${GATES.length}`} color="cyan" />
        <BigStat icon={<TrendingUp size={20} />} label="Journey Complete" value={`${Math.round((completedGates.length / GATES.length) * 100)}%`} color="rose" />
      </div>

      {/* Title card */}
      <motion.div
        initial={{ opacity: 0, scale: 0.95 }}
        animate={{ opacity: 1, scale: 1 }}
        transition={{ delay: 0.1 }}
        className="system-window rounded-xl p-6 text-center"
      >
        <div className="text-[10px] font-bold tracking-[3px] text-violet-300 mb-2">
          CURRENT TITLE
        </div>
        <div className="text-3xl font-bold shimmer-text mb-1">{title}</div>
        <div className="text-sm text-foreground/60">
          {hunterName}, Hunter of the Developer System
        </div>
      </motion.div>

      {/* Progress by arc */}
      <div>
        <h3 className="text-lg font-bold text-foreground mb-4">Progress by Arc</h3>
        <div className="space-y-3">
          {completionByArc.map(({ arc, completed, total, percent }, i) => (
            <motion.div
              key={arc.num}
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: i * 0.05 }}
              className="flex items-center gap-4"
            >
              <div className="flex items-center gap-2 w-40 shrink-0">
                <div
                  className="w-1 h-6 rounded-full"
                  style={{ background: arc.color }}
                />
                <div>
                  <div className="text-xs font-bold text-foreground">{arc.name}</div>
                  <div className="text-[10px] text-foreground/50">{arc.num}/7</div>
                </div>
              </div>

              <div className="flex-1 h-3 rounded-full bg-violet-950/40 overflow-hidden border border-violet-500/20">
                <motion.div
                  initial={{ width: 0 }}
                  animate={{ width: `${percent}%` }}
                  transition={{ duration: 0.8, ease: 'easeOut', delay: i * 0.05 }}
                  className="h-full rounded-full"
                  style={{
                    background: `linear-gradient(90deg, ${arc.color}, ${arc.color}cc)`,
                    boxShadow: `0 0 8px ${arc.color}80`,
                  }}
                />
              </div>

              <div className="w-20 text-right text-xs font-mono text-foreground/70 shrink-0">
                {completed}/{total}
              </div>
            </motion.div>
          ))}
        </div>
      </div>

      {/* Final goal */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.3 }}
        className="system-window rounded-xl p-6"
      >
        <div className="flex items-center justify-between flex-wrap gap-4">
          <div>
            <div className="text-[10px] font-bold tracking-[3px] text-amber-300 mb-1">
              FINAL GOAL
            </div>
            <div className="text-lg font-bold text-foreground">
              Shadow Monarch — SSS+ (MAX)
            </div>
            <div className="text-xs text-foreground/60 mt-1">
              Clear all 46 gates to reach maximum rank.
            </div>
          </div>
          <div className="text-right">
            <div className="text-2xl font-bold font-mono text-amber-300">
              {xp.toLocaleString()} / {TOTAL_XP.toLocaleString()}
            </div>
            <div className="text-[10px] text-foreground/50 font-mono">
              XP EARNED
            </div>
          </div>
        </div>
      </motion.div>
    </div>
  );
}

function BigStat({ icon, label, value, color }: { icon: React.ReactNode; label: string; value: string; color: 'violet' | 'amber' | 'cyan' | 'rose' }) {
  const colorMap = {
    violet: { text: 'text-violet-300', bg: 'bg-violet-500/10', border: 'border-violet-500/30' },
    amber:  { text: 'text-amber-300',  bg: 'bg-amber-500/10',  border: 'border-amber-500/30' },
    cyan:   { text: 'text-cyan-300',   bg: 'bg-cyan-500/10',   border: 'border-cyan-500/30' },
    rose:   { text: 'text-rose-300',   bg: 'bg-rose-500/10',   border: 'border-rose-500/30' },
  };
  const c = colorMap[color];
  return (
    <div className={`rounded-xl border p-4 ${c.bg} ${c.border}`}>
      <div className={`${c.text} mb-2`}>{icon}</div>
      <div className="text-2xl font-bold text-foreground font-mono">{value}</div>
      <div className="text-[10px] text-foreground/50 uppercase tracking-wider mt-1">{label}</div>
    </div>
  );
}
