'use client';

import { motion } from 'framer-motion';
import { Sparkles } from 'lucide-react';

type Props = {
  title?: string;
  children: React.ReactNode;
  variant?: 'system' | 'quest' | 'boss' | 'levelup';
  className?: string;
};

const variantStyles = {
  system:  { border: 'rgba(139, 92, 246, 0.5)', glow: 'rgba(139, 92, 246, 0.25)', label: 'SYSTEM NOTIFICATION', icon: Sparkles, iconColor: '#a78bfa' },
  quest:   { border: 'rgba(34, 197, 94, 0.6)',  glow: 'rgba(34, 197, 94, 0.25)',  label: 'QUEST COMPLETE',     icon: Sparkles, iconColor: '#4ade80' },
  boss:    { border: 'rgba(239, 68, 68, 0.6)',  glow: 'rgba(239, 68, 68, 0.25)',  label: 'BOSS FIGHT',         icon: Sparkles, iconColor: '#f87171' },
  levelup: { border: 'rgba(251, 191, 36, 0.7)', glow: 'rgba(251, 191, 36, 0.3)',  label: 'LEVEL UP!',          icon: Sparkles, iconColor: '#fbbf24' },
};

export function SystemNotification({ title, children, variant = 'system', className = '' }: Props) {
  const s = variantStyles[variant];
  const Icon = s.icon;

  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.95, y: 10 }}
      animate={{ opacity: 1, scale: 1, y: 0 }}
      transition={{ duration: 0.5, ease: [0.16, 1, 0.3, 1] }}
      className={`relative overflow-hidden rounded-lg p-4 ${className}`}
      style={{
        background: 'linear-gradient(135deg, rgba(15, 12, 30, 0.9) 0%, rgba(30, 20, 60, 0.85) 100%)',
        border: `1px solid ${s.border}`,
        boxShadow: `0 0 30px ${s.glow}, inset 0 1px 0 rgba(255,255,255,0.05)`,
      }}
    >
      <div
        className="absolute top-0 left-0 h-px w-full"
        style={{ background: `linear-gradient(90deg, transparent, ${s.border}, transparent)` }}
      />
      <div
        className="absolute -top-12 -right-12 w-32 h-32 rounded-full opacity-20 blur-2xl"
        style={{ background: s.iconColor }}
      />

      <div className="flex items-start gap-3 relative">
        <Icon size={18} style={{ color: s.iconColor }} className="mt-1 shrink-0 animate-pulse" />
        <div className="flex-1 min-w-0">
          <div
            className="text-[10px] font-bold tracking-[3px] mb-2"
            style={{ color: s.iconColor }}
          >
            {title || s.label}
          </div>
          <div className="text-sm leading-relaxed text-foreground/90">
            {children}
          </div>
        </div>
      </div>
    </motion.div>
  );
}
