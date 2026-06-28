'use client';

import { motion } from 'framer-motion';
import { useHunterStore } from '@/lib/hunter-store';
import { GATES, TOTAL_XP } from '@/lib/gates-data';
import { Crown, Zap, Star, Trophy } from 'lucide-react';

export function HunterProfile() {
  const { hunterName, xp, completedGates, unlockedSkills, getRank, getProgressPercent } = useHunterStore();
  const { rank, title } = getRank();
  const progress = getProgressPercent();
  const completedCount = completedGates.length;

  // XP needed for next rank
  const xpThresholds = [0, 100, 400, 700, 1000, 1300, 1700, 2200, 2800, 3500, 4500, 5500, 6500];
  const currentIndex = xpThresholds.findIndex(t => xp >= t);
  const nextThreshold = xpThresholds[currentIndex + 1] || TOTAL_XP;
  const prevThreshold = xpThresholds[currentIndex] || 0;
  const xpInCurrentRank = xp - prevThreshold;
  const xpForNextRank = nextThreshold - prevThreshold;
  const rankProgress = Math.min(100, (xpInCurrentRank / xpForNextRank) * 100);

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.6 }}
      className="system-window rounded-2xl p-6 md:p-8 relative overflow-hidden"
    >
      {/* Background glow */}
      <div className="absolute -top-20 -right-20 w-64 h-64 rounded-full bg-violet-500/20 blur-3xl" />
      <div className="absolute -bottom-20 -left-20 w-48 h-48 rounded-full bg-indigo-500/15 blur-3xl" />

      <div className="relative z-10">
        {/* Header */}
        <div className="flex items-start justify-between flex-wrap gap-4 mb-6">
          <div>
            <div className="text-[10px] tracking-[4px] text-violet-300/70 font-bold mb-1">
              HUNTER PROFILE
            </div>
            <h2 className="text-2xl md:text-3xl font-bold text-foreground">
              {hunterName}
            </h2>
            <div className="flex items-center gap-2 mt-1">
              <span className="text-violet-300 text-sm font-medium">{title}</span>
              <span className="text-foreground/30">·</span>
              <span className="text-foreground/60 text-sm">The Developer System</span>
            </div>
          </div>

          {/* Rank badge */}
          <div className="relative">
            <div
              className="w-20 h-20 md:w-24 md:h-24 rounded-full flex items-center justify-center relative animate-glow-pulse"
              style={{
                background: 'linear-gradient(135deg, rgba(139,92,246,0.3), rgba(99,102,241,0.15))',
                border: '2px solid rgba(139,92,246,0.6)',
              }}
            >
              <span className="text-2xl md:text-3xl font-bold text-violet-200">
                {rank}
              </span>
              <Crown
                size={16}
                className="absolute -top-2 left-1/2 -translate-x-1/2 text-amber-300"
                fill="currentColor"
              />
            </div>
          </div>
        </div>

        {/* Stats grid */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-3 mb-6">
          <StatCard icon={<Zap size={16} />} label="XP" value={xp.toLocaleString()} color="violet" />
          <StatCard icon={<Trophy size={16} />} label="Gates Cleared" value={`${completedCount} / ${GATES.length}`} color="amber" />
          <StatCard icon={<Star size={16} />} label="Skills Unlocked" value={`${unlockedSkills.length} / ${GATES.length}`} color="cyan" />
          <StatCard icon={<Crown size={16} />} label="Journey" value={`${progress}%`} color="rose" />
        </div>

        {/* XP bar */}
        <div>
          <div className="flex items-center justify-between mb-2">
            <span className="text-xs text-foreground/60 font-medium">RANK PROGRESS</span>
            <span className="text-xs text-violet-300 font-mono">
              {xp.toLocaleString()} / {nextThreshold.toLocaleString()} XP
            </span>
          </div>
          <div className="h-3 rounded-full bg-violet-950/60 overflow-hidden relative border border-violet-500/20">
            <motion.div
              initial={{ width: 0 }}
              animate={{ width: `${rankProgress}%` }}
              transition={{ duration: 0.8, ease: 'easeOut' }}
              className="h-full rounded-full relative"
              style={{
                background: 'linear-gradient(90deg, #8b5cf6, #6366f1, #8b5cf6)',
                backgroundSize: '200% 100%',
                animation: 'shimmer 3s linear infinite',
              }}
            >
              <div className="absolute inset-0 rounded-full" style={{ boxShadow: '0 0 10px rgba(139,92,246,0.8)' }} />
            </motion.div>
          </div>
          <div className="text-[10px] text-foreground/40 mt-1 font-mono">
            {rankProgress.toFixed(1)}% to next rank
          </div>
        </div>
      </div>
    </motion.div>
  );
}

function StatCard({ icon, label, value, color }: { icon: React.ReactNode; label: string; value: string; color: 'violet' | 'amber' | 'cyan' | 'rose' }) {
  const colorMap = {
    violet: 'text-violet-300 border-violet-500/30 bg-violet-500/5',
    amber:  'text-amber-300  border-amber-500/30  bg-amber-500/5',
    cyan:   'text-cyan-300   border-cyan-500/30   bg-cyan-500/5',
    rose:   'text-rose-300   border-rose-500/30   bg-rose-500/5',
  };
  return (
    <div className={`rounded-lg border p-3 ${colorMap[color]}`}>
      <div className="flex items-center gap-1.5 mb-1 opacity-80">
        {icon}
        <span className="text-[10px] tracking-wider font-medium uppercase">{label}</span>
      </div>
      <div className="text-lg md:text-xl font-bold text-foreground font-mono">
        {value}
      </div>
    </div>
  );
}
