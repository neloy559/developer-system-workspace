'use client';

import { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { useHunterStore } from '@/lib/hunter-store';
import { HunterProfile } from '@/components/game/HunterProfile';
import { GateMap } from '@/components/game/GateMap';
import { GateDetail } from '@/components/game/GateDetail';
import { SkillTree } from '@/components/game/SkillTree';
import { StatsView } from '@/components/game/StatsView';
import { SystemNotification } from '@/components/game/SystemNotification';
import { Map, Star, BarChart3, Home as HomeIcon, RotateCcw, Edit2, Check, Sparkles } from 'lucide-react';

export default function Home() {
  const {
    currentView, currentGateId,
    setView, openGate, closeGate,
    hunterName, setHunterName,
    resetProgress,
    completedGates,
  } = useHunterStore();

  const [mounted, setMounted] = useState(false);
  const [showWelcome, setShowWelcome] = useState(false);
  const [editingName, setEditingName] = useState(false);
  const [nameInput, setNameInput] = useState('');
  const [showResetConfirm, setShowResetConfirm] = useState(false);

  // Avoid hydration mismatch — only show content after mount.
  // Show welcome screen only on first visit (no progress + default name).
  // We use a ref to ensure this runs exactly once on mount.
  const welcomeShownRef = useRef(false);
  useEffect(() => {
    // eslint-disable-next-line react-hooks/set-state-in-effect
    setMounted(true);
    if (welcomeShownRef.current) return;
    welcomeShownRef.current = true;
    // Defer to next tick to avoid setState during render
    Promise.resolve().then(() => {
      const store = useHunterStore.getState();
      if (store.completedGates.length === 0 && store.hunterName === 'Hunter') {
        setShowWelcome(true);
      }
    });
  }, []);

  // Don't render anything until mounted (prevents hydration mismatch with persisted state)
  if (!mounted) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-violet-300/60 text-sm font-mono animate-pulse">
          Initializing System...
        </div>
      </div>
    );
  }

  const startJourney = () => {
    if (nameInput.trim()) {
      setHunterName(nameInput.trim());
    }
    setShowWelcome(false);
  };

  const saveName = () => {
    if (nameInput.trim()) {
      setHunterName(nameInput.trim());
    }
    setEditingName(false);
  };

  // Welcome screen for first-time visitors
  if (showWelcome) {
    return <WelcomeScreen onContinue={startJourney} name={nameInput} setName={setNameInput} />;
  }

  return (
    <div className="min-h-screen flex flex-col">
      {/* ─── Top Navigation ─── */}
      <header className="sticky top-0 z-30 border-b border-violet-500/20 backdrop-blur-xl bg-background/80">
        <div className="max-w-7xl mx-auto px-4 md:px-6 h-14 flex items-center justify-between gap-4">
          {/* Logo */}
          <button
            onClick={() => setView('dashboard')}
            className="flex items-center gap-2.5 group"
          >
            <div className="relative">
              <div
                className="w-8 h-8 rounded-lg flex items-center justify-center"
                style={{
                  background: 'linear-gradient(135deg, #8b5cf6, #6366f1)',
                  boxShadow: '0 0 20px rgba(139,92,246,0.4)',
                }}
              >
                <Sparkles size={16} className="text-white" fill="currentColor" />
              </div>
            </div>
            <div className="hidden sm:block">
              <div className="text-[10px] font-bold tracking-[3px] text-violet-300/70">
                THE DEVELOPER SYSTEM
              </div>
              <div className="text-xs text-foreground/50 -mt-0.5">Hunter's Journey</div>
            </div>
          </button>

          {/* Nav tabs */}
          <nav className="flex items-center gap-1 bg-violet-950/30 rounded-lg p-1 border border-violet-500/20">
            <NavTab
              active={currentView === 'dashboard'}
              onClick={() => setView('dashboard')}
              icon={<HomeIcon size={14} />}
              label="Dashboard"
            />
            <NavTab
              active={currentView === 'skill-tree'}
              onClick={() => setView('skill-tree')}
              icon={<Star size={14} />}
              label="Skills"
            />
            <NavTab
              active={currentView === 'stats'}
              onClick={() => setView('stats')}
              icon={<BarChart3 size={14} />}
              label="Stats"
            />
          </nav>

          {/* Hunter name + reset */}
          <div className="flex items-center gap-2">
            {editingName ? (
              <div className="flex items-center gap-1">
                <input
                  autoFocus
                  value={nameInput}
                  onChange={(e) => setNameInput(e.target.value)}
                  onKeyDown={(e) => e.key === 'Enter' && saveName()}
                  placeholder="Hunter name"
                  className="w-32 px-2 py-1 text-xs bg-violet-950/40 border border-violet-500/40 rounded text-foreground placeholder:text-foreground/30 focus:outline-none focus:border-violet-400"
                />
                <button
                  onClick={saveName}
                  className="p-1.5 rounded text-emerald-300 hover:bg-emerald-500/10"
                >
                  <Check size={14} />
                </button>
              </div>
            ) : (
              <button
                onClick={() => {
                  setNameInput(hunterName);
                  setEditingName(true);
                }}
                className="hidden md:flex items-center gap-1.5 text-xs text-foreground/60 hover:text-violet-300 transition-colors px-2 py-1 rounded"
              >
                <span className="font-mono">{hunterName}</span>
                <Edit2 size={11} className="opacity-50" />
              </button>
            )}
            <button
              onClick={() => setShowResetConfirm(true)}
              className="p-1.5 rounded text-foreground/40 hover:text-rose-300 hover:bg-rose-500/10 transition-colors"
              title="Reset Progress"
            >
              <RotateCcw size={14} />
            </button>
          </div>
        </div>
      </header>

      {/* ─── Main Content ─── */}
      <main className="flex-1 max-w-7xl w-full mx-auto px-4 md:px-6 py-6 md:py-10">
        <AnimatePresence mode="wait">
          {/* Dashboard */}
          {currentView === 'dashboard' && currentGateId === null && (
            <motion.div
              key="dashboard"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
              transition={{ duration: 0.4 }}
              className="space-y-8"
            >
              <HunterProfile />

              <div>
                <div className="flex items-center justify-between mb-4">
                  <div>
                    <h2 className="text-xl md:text-2xl font-bold text-foreground flex items-center gap-2">
                      <Map className="text-violet-300" />
                      Gate Map
                    </h2>
                    <p className="text-sm text-foreground/60 mt-0.5">
                      46 gates across 7 arcs. Each cleared gate grants XP and unlocks new skills.
                    </p>
                  </div>
                </div>

                <GateMap onOpenGate={openGate} />
              </div>
            </motion.div>
          )}

          {/* Gate Detail */}
          {currentView === 'gate' && currentGateId !== null && (
            <motion.div
              key={`gate-${currentGateId}`}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
              transition={{ duration: 0.4 }}
            >
              <GateDetail
                gateId={currentGateId}
                onBack={closeGate}
                onNext={(nextId) => openGate(nextId)}
              />
            </motion.div>
          )}

          {/* Skill Tree */}
          {currentView === 'skill-tree' && (
            <motion.div
              key="skills"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
              transition={{ duration: 0.4 }}
            >
              <SkillTree />
            </motion.div>
          )}

          {/* Stats */}
          {currentView === 'stats' && (
            <motion.div
              key="stats"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
              transition={{ duration: 0.4 }}
            >
              <StatsView />
            </motion.div>
          )}
        </AnimatePresence>
      </main>

      {/* ─── Footer ─── */}
      <footer className="mt-auto border-t border-violet-500/20 bg-background/60 backdrop-blur-sm">
        <div className="max-w-7xl mx-auto px-4 md:px-6 py-6 flex items-center justify-between flex-wrap gap-3 text-xs text-foreground/40">
          <div>
            <span className="text-violet-300/70 font-bold">THE DEVELOPER SYSTEM</span>
            <span className="mx-2">·</span>
            <span>An interactive Solo Leveling-style developer journey</span>
          </div>
          <div className="font-mono">
            46 Gates · 7 Arcs · Earn XP · Become the Shadow Monarch
          </div>
        </div>
      </footer>

      {/* ─── Reset Confirmation ─── */}
      <AnimatePresence>
        {showResetConfirm && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 z-50 flex items-center justify-center p-4"
            style={{ background: 'rgba(0,0,0,0.8)', backdropFilter: 'blur(8px)' }}
            onClick={() => setShowResetConfirm(false)}
          >
            <motion.div
              initial={{ scale: 0.9, opacity: 0 }}
              animate={{ scale: 1, opacity: 1 }}
              exit={{ scale: 0.9, opacity: 0 }}
              className="system-window rounded-xl p-6 max-w-sm"
              onClick={(e) => e.stopPropagation()}
            >
              <div className="text-[10px] font-bold tracking-[3px] text-rose-300 mb-2">
                RESET PROGRESS
              </div>
              <h3 className="text-lg font-bold text-foreground mb-2">
                Reset your entire journey?
              </h3>
              <p className="text-sm text-foreground/70 mb-5">
                This will erase all XP, completed gates, and unlocked skills. This cannot be undone.
              </p>
              <div className="flex items-center gap-2 justify-end">
                <button
                  onClick={() => setShowResetConfirm(false)}
                  className="px-4 py-2 rounded-lg text-sm font-medium border border-violet-500/30 text-violet-200 hover:bg-violet-500/10 transition-colors"
                >
                  Cancel
                </button>
                <button
                  onClick={() => {
                    resetProgress();
                    setShowResetConfirm(false);
                  }}
                  className="px-4 py-2 rounded-lg text-sm font-bold text-white bg-rose-600 hover:bg-rose-500 transition-colors"
                >
                  Reset Everything
                </button>
              </div>
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}

// ─── Nav tab ──────────────────────────────────────────────────────────────
function NavTab({ active, onClick, icon, label }: { active: boolean; onClick: () => void; icon: React.ReactNode; label: string }) {
  return (
    <button
      onClick={onClick}
      className={`flex items-center gap-1.5 px-3 py-1.5 rounded-md text-xs font-medium transition-all ${
        active
          ? 'bg-violet-500/30 text-violet-100 shadow-sm'
          : 'text-foreground/60 hover:text-violet-200 hover:bg-violet-500/10'
      }`}
    >
      {icon}
      <span className="hidden sm:inline">{label}</span>
    </button>
  );
}

// ─── Welcome screen ──────────────────────────────────────────────────────
function WelcomeScreen({ onContinue, name, setName }: { onContinue: () => void; name: string; setName: (v: string) => void }) {
  return (
    <div className="min-h-screen flex items-center justify-center p-4 relative overflow-hidden">
      {/* Background effects */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        <div className="absolute top-1/4 left-1/4 w-96 h-96 rounded-full bg-violet-600/20 blur-3xl animate-pulse" />
        <div className="absolute bottom-1/4 right-1/4 w-96 h-96 rounded-full bg-indigo-600/20 blur-3xl animate-pulse" style={{ animationDelay: '1s' }} />
        <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] rounded-full bg-purple-600/10 blur-3xl" />
      </div>

      <motion.div
        initial={{ opacity: 0, scale: 0.95, y: 20 }}
        animate={{ opacity: 1, scale: 1, y: 0 }}
        transition={{ duration: 0.7, ease: [0.16, 1, 0.3, 1] }}
        className="relative z-10 max-w-2xl w-full"
      >
        <div className="system-window rounded-2xl p-8 md:p-12 animate-system-window">
          {/* Logo */}
          <motion.div
            initial={{ scale: 0, rotate: -180 }}
            animate={{ scale: 1, rotate: 0 }}
            transition={{ delay: 0.2, type: 'spring' }}
            className="w-20 h-20 mx-auto rounded-2xl flex items-center justify-center mb-6"
            style={{
              background: 'linear-gradient(135deg, #8b5cf6, #6366f1)',
              boxShadow: '0 0 40px rgba(139,92,246,0.5)',
            }}
          >
            <Sparkles size={36} className="text-white" fill="currentColor" />
          </motion.div>

          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.4 }}
          >
            <div className="text-center text-[11px] font-bold tracking-[5px] text-violet-300/80 mb-3">
              THE DEVELOPER SYSTEM
            </div>
            <h1 className="text-4xl md:text-5xl font-bold text-center mb-3">
              <span className="shimmer-text">Hunter's Journey</span>
            </h1>
            <p className="text-center text-foreground/70 text-base leading-relaxed mb-8 max-w-lg mx-auto">
              An interactive Solo Leveling-style journey through 46 developer gates.
              Master HTML, CSS, JavaScript, React, Node, databases, DevOps, and AI.
              Earn XP, level up, and become the <span className="text-amber-300 font-semibold">Shadow Monarch</span>.
            </p>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.6 }}
            className="space-y-5"
          >
            <SystemNotification variant="system">
              <p className="italic mb-2">
                "You woke up one day and the world looked different. Code wasn't just text anymore. It was power.
                The System has appeared. And it has plans for you."
              </p>
              <p className="text-xs text-foreground/60">— The Developer System</p>
            </SystemNotification>

            <div>
              <label className="block text-[10px] font-bold tracking-[3px] text-violet-300 mb-2">
                ENTER YOUR HUNTER NAME
              </label>
              <input
                value={name}
                onChange={(e) => setName(e.target.value)}
                onKeyDown={(e) => e.key === 'Enter' && onContinue()}
                placeholder="e.g., Sung Jin-Woo"
                autoFocus
                className="w-full px-4 py-3 rounded-lg bg-violet-950/40 border border-violet-500/40 text-foreground placeholder:text-foreground/30 focus:outline-none focus:border-violet-400 focus:shadow-[0_0_20px_rgba(139,92,246,0.3)] transition-all"
              />
            </div>

            <button
              onClick={onContinue}
              className="w-full py-3.5 rounded-lg text-base font-bold text-white transition-all hover:scale-[1.02] active:scale-[0.98]"
              style={{
                background: 'linear-gradient(90deg, #8b5cf6, #6366f1, #8b5cf6)',
                backgroundSize: '200% 100%',
                animation: 'shimmer 3s linear infinite',
                boxShadow: '0 8px 32px rgba(139,92,246,0.4)',
              }}
            >
              Begin the Journey →
            </button>

            <div className="grid grid-cols-3 gap-2 text-center text-[10px] text-foreground/40">
              <div>
                <div className="text-violet-300 font-bold text-sm">46</div>
                <div>GATES</div>
              </div>
              <div>
                <div className="text-violet-300 font-bold text-sm">7</div>
                <div>ARCS</div>
              </div>
              <div>
                <div className="text-violet-300 font-bold text-sm">SSS+</div>
                <div>MAX RANK</div>
              </div>
            </div>
          </motion.div>
        </div>
      </motion.div>
    </div>
  );
}
