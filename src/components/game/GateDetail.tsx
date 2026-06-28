'use client';

import { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { useHunterStore } from '@/lib/hunter-store';
import { getGateById } from '@/lib/gates-data';
import { SystemNotification } from './SystemNotification';
import { ArrowLeft, ArrowRight, Check, X, Code2, BookOpen, Brain, Trophy, Zap } from 'lucide-react';

type Props = {
  gateId: number;
  onBack: () => void;
  onNext: (nextGateId: number) => void;
};

type Phase = 'intro' | 'concepts' | 'code' | 'quiz' | 'complete';

export function GateDetail({ gateId, onBack, onNext }: Props) {
  const gate = getGateById(gateId);
  const { completeGate, completedGates } = useHunterStore();
  const [phase, setPhase] = useState<Phase>('intro');
  const [currentConcept, setCurrentConcept] = useState(0);
  const [quizAnswers, setQuizAnswers] = useState<number[]>([]);
  const [quizSubmitted, setQuizSubmitted] = useState(false);
  const [showRankUp, setShowRankUp] = useState(false);

  if (!gate) {
    return (
      <div className="text-center py-20">
        <p className="text-foreground/60">Gate not found.</p>
        <button onClick={onBack} className="mt-4 text-violet-300 hover:underline">
          ← Back to map
        </button>
      </div>
    );
  }

  const isAlreadyCompleted = completedGates.includes(gateId);
  const correctCount = quizAnswers.filter((ans, i) => ans === gate.quiz[i].correct).length;
  const passedQuiz = correctCount >= Math.ceil(gate.quiz.length * 0.7);

  const handleAnswerSelect = (questionIdx: number, optionIdx: number) => {
    if (quizSubmitted) return;
    setQuizAnswers(prev => {
      const next = [...prev];
      next[questionIdx] = optionIdx;
      return next;
    });
  };

  const handleSubmitQuiz = () => {
    setQuizSubmitted(true);
    if (passedQuiz && !isAlreadyCompleted) {
      const result = completeGate(gateId);
      if (result.leveledUp) {
        setTimeout(() => setShowRankUp(true), 800);
      }
    }
  };

  const handleContinue = () => {
    setPhase('complete');
  };

  const handleNextGate = () => {
    if (gateId < 46) {
      onNext(gateId + 1);
    } else {
      onBack();
    }
  };

  const resetGate = () => {
    setPhase('intro');
    setCurrentConcept(0);
    setQuizAnswers([]);
    setQuizSubmitted(false);
    setShowRankUp(false);
  };

  return (
    <div className="max-w-4xl mx-auto">
      {/* Back button */}
      <button
        onClick={onBack}
        className="flex items-center gap-2 text-sm text-foreground/60 hover:text-violet-300 transition-colors mb-6 group"
      >
        <ArrowLeft size={16} className="group-hover:-translate-x-0.5 transition-transform" />
        Back to Gate Map
      </button>

      {/* Gate header */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
        className="mb-8"
      >
        <div className="flex items-center gap-3 mb-2">
          <div
            className="w-1 h-8 rounded-full"
            style={{ background: gate.arcColor, boxShadow: `0 0 12px ${gate.arcColor}` }}
          />
          <span
            className="text-[10px] font-bold tracking-[3px]"
            style={{ color: gate.arcColor }}
          >
            GATE {String(gate.id).padStart(2, '0')} OF 46 · {gate.arcName.toUpperCase()}
          </span>
        </div>
        <h1 className="text-3xl md:text-4xl font-bold text-foreground mb-2">
          {gate.title}
        </h1>
        <div className="flex items-center gap-3 text-sm text-foreground/60 flex-wrap">
          <span className="flex items-center gap-1">
            <Trophy size={14} style={{ color: gate.arcColor }} />
            Rank: <span className="font-mono text-foreground/80">{gate.rankFrom} → {gate.rankTo}</span>
          </span>
          <span className="text-foreground/30">·</span>
          <span className="flex items-center gap-1">
            <Zap size={14} style={{ color: gate.arcColor }} />
            <span className="font-mono text-foreground/80">+{gate.xp} XP</span>
          </span>
          <span className="text-foreground/30">·</span>
          <span>Skill: <span className="text-violet-300 font-medium">{gate.skill}</span></span>
        </div>
      </motion.div>

      {/* Phase content */}
      <AnimatePresence mode="wait">
        {/* ─── INTRO ─── */}
        {phase === 'intro' && (
          <motion.div
            key="intro"
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            exit={{ opacity: 0, x: -20 }}
            className="space-y-6"
          >
            <SystemNotification variant="system">
              <p className="italic mb-3">"{gate.intro}"</p>
              <p className="text-xs text-foreground/60">— The Developer System</p>
            </SystemNotification>

            <div className="system-window rounded-xl p-6">
              <div className="text-[10px] font-bold tracking-[3px] text-violet-300 mb-3">
                NEW QUEST AVAILABLE
              </div>
              <h3 className="text-lg font-bold text-foreground mb-2">
                Quest: Master {gate.title}
              </h3>
              <p className="text-sm text-foreground/80 leading-relaxed mb-4">
                {gate.questDescription}
              </p>
              <div className="flex items-center gap-4 text-xs text-foreground/60">
                <span>Reward: <span className="text-violet-300 font-mono">+{gate.xp} XP</span></span>
                <span>Skill: <span className="text-violet-300">{gate.skill}</span></span>
              </div>
            </div>

            <PhaseNav
              onNext={() => setPhase('concepts')}
              nextLabel="Begin Training"
              icon={<BookOpen size={14} />}
            />
          </motion.div>
        )}

        {/* ─── CONCEPTS ─── */}
        {phase === 'concepts' && (
          <motion.div
            key="concepts"
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            exit={{ opacity: 0, x: -20 }}
            className="space-y-6"
          >
            <div className="flex items-center justify-between">
              <h2 className="text-xl font-bold text-foreground flex items-center gap-2">
                <BookOpen size={20} className="text-violet-300" />
                Core Concepts
              </h2>
              <span className="text-xs text-foreground/50 font-mono">
                {currentConcept + 1} / {gate.concepts.length}
              </span>
            </div>

            {/* Concept progress dots */}
            <div className="flex gap-1.5">
              {gate.concepts.map((_, i) => (
                <div
                  key={i}
                  className="h-1 flex-1 rounded-full transition-all"
                  style={{
                    background: i <= currentConcept ? gate.arcColor : 'rgba(100,100,130,0.2)',
                    boxShadow: i === currentConcept ? `0 0 8px ${gate.arcColor}` : 'none',
                  }}
                />
              ))}
            </div>

            {/* Current concept card */}
            <AnimatePresence mode="wait">
              <motion.div
                key={currentConcept}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -20 }}
                transition={{ duration: 0.3 }}
                className="system-window rounded-xl p-6"
              >
                <h3 className="text-lg font-bold mb-3" style={{ color: gate.arcColor }}>
                  {gate.concepts[currentConcept].heading}
                </h3>
                <p className="text-foreground/80 leading-relaxed text-[15px]">
                  {gate.concepts[currentConcept].body}
                </p>
              </motion.div>
            </AnimatePresence>

            {/* Navigation */}
            <div className="flex items-center justify-between">
              <button
                onClick={() => currentConcept > 0 ? setCurrentConcept(c => c - 1) : setPhase('intro')}
                className="flex items-center gap-2 text-sm text-foreground/60 hover:text-violet-300 transition-colors"
              >
                <ArrowLeft size={14} />
                {currentConcept > 0 ? 'Previous' : 'Back'}
              </button>

              {currentConcept < gate.concepts.length - 1 ? (
                <button
                  onClick={() => setCurrentConcept(c => c + 1)}
                  className="flex items-center gap-2 px-5 py-2 rounded-lg text-sm font-medium text-white transition-all hover:scale-105"
                  style={{ background: gate.arcColor, boxShadow: `0 4px 16px ${gate.arcColor}50` }}
                >
                  Next Concept
                  <ArrowRight size={14} />
                </button>
              ) : (
                <button
                  onClick={() => setPhase('code')}
                  className="flex items-center gap-2 px-5 py-2 rounded-lg text-sm font-medium text-white transition-all hover:scale-105"
                  style={{ background: gate.arcColor, boxShadow: `0 4px 16px ${gate.arcColor}50` }}
                >
                  View Code
                  <Code2 size={14} />
                </button>
              )}
            </div>
          </motion.div>
        )}

        {/* ─── CODE ─── */}
        {phase === 'code' && (
          <motion.div
            key="code"
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            exit={{ opacity: 0, x: -20 }}
            className="space-y-6"
          >
            <h2 className="text-xl font-bold text-foreground flex items-center gap-2">
              <Code2 size={20} className="text-violet-300" />
              Code Example
            </h2>

            <div className="rounded-xl overflow-hidden border border-violet-500/20"
              style={{ background: '#0d0a1f', boxShadow: '0 8px 32px rgba(0,0,0,0.4)' }}
            >
              {/* Title bar */}
              <div className="flex items-center justify-between px-4 py-2 border-b border-violet-500/20 bg-violet-950/30">
                <div className="flex items-center gap-2">
                  <div className="flex gap-1.5">
                    <div className="w-2.5 h-2.5 rounded-full bg-rose-400/60" />
                    <div className="w-2.5 h-2.5 rounded-full bg-amber-400/60" />
                    <div className="w-2.5 h-2.5 rounded-full bg-emerald-400/60" />
                  </div>
                  <span className="text-xs font-mono text-foreground/50 ml-2">
                    {gate.title.toLowerCase().replace(/[^a-z0-9]+/g, '-')}.{gate.codeSample.language === 'typescript' || gate.codeSample.language === 'tsx' ? 'ts' : gate.codeSample.language === 'javascript' ? 'js' : gate.codeSample.language === 'python' ? 'py' : gate.codeSample.language}
                  </span>
                </div>
                <span className="text-[10px] font-mono font-bold tracking-wider uppercase" style={{ color: gate.arcColor }}>
                  {gate.codeSample.language}
                </span>
              </div>

              {/* Code */}
              <pre className="p-4 overflow-x-auto text-xs md:text-sm leading-relaxed font-mono">
                <code className="text-violet-100/90">
                  {highlightCode(gate.codeSample.code, gate.codeSample.language)}
                </code>
              </pre>
            </div>

            <PhaseNav
              onBack={() => setPhase('concepts')}
              onNext={() => setPhase('quiz')}
              nextLabel="Take the Trial"
              icon={<Brain size={14} />}
            />
          </motion.div>
        )}

        {/* ─── QUIZ ─── */}
        {phase === 'quiz' && (
          <motion.div
            key="quiz"
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            exit={{ opacity: 0, x: -20 }}
            className="space-y-6"
          >
            <div>
              <h2 className="text-xl font-bold text-foreground flex items-center gap-2 mb-1">
                <Brain size={20} className="text-violet-300" />
                The Trial
              </h2>
              <p className="text-sm text-foreground/60">
                Answer {gate.quiz.length} questions to clear this gate. Pass with 70%+ to earn XP.
              </p>
            </div>

            {gate.quiz.map((q, qi) => (
              <motion.div
                key={qi}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: qi * 0.1 }}
                className="system-window rounded-xl p-5"
              >
                <div className="flex items-start gap-3 mb-4">
                  <span
                    className="flex items-center justify-center w-6 h-6 rounded-full text-xs font-bold shrink-0"
                    style={{ background: `${gate.arcColor}30`, color: gate.arcColor }}
                  >
                    {qi + 1}
                  </span>
                  <h3 className="text-sm font-semibold text-foreground pt-0.5">
                    {q.question}
                  </h3>
                </div>

                <div className="space-y-2 ml-9">
                  {q.options.map((opt, oi) => {
                    const isSelected = quizAnswers[qi] === oi;
                    const isCorrect = q.correct === oi;
                    const showResult = quizSubmitted;

                    let bg = 'rgba(20, 16, 38, 0.5)';
                    let border = 'rgba(139, 92, 246, 0.2)';
                    let textClass = 'text-foreground/80';

                    if (showResult) {
                      if (isCorrect) {
                        bg = 'rgba(34, 197, 94, 0.15)';
                        border = 'rgba(34, 197, 94, 0.5)';
                        textClass = 'text-emerald-200';
                      } else if (isSelected && !isCorrect) {
                        bg = 'rgba(239, 68, 68, 0.15)';
                        border = 'rgba(239, 68, 68, 0.5)';
                        textClass = 'text-rose-200';
                      }
                    } else if (isSelected) {
                      bg = `${gate.arcColor}25`;
                      border = gate.arcColor;
                      textClass = 'text-foreground';
                    }

                    return (
                      <button
                        key={oi}
                        onClick={() => handleAnswerSelect(qi, oi)}
                        disabled={quizSubmitted}
                        className="w-full text-left px-4 py-2.5 rounded-lg text-sm transition-all flex items-center justify-between gap-2"
                        style={{ background: bg, border: `1px solid ${border}` }}
                      >
                        <span className={textClass}>{opt}</span>
                        {showResult && isCorrect && (
                          <Check size={14} className="text-emerald-300 shrink-0" />
                        )}
                        {showResult && isSelected && !isCorrect && (
                          <X size={14} className="text-rose-300 shrink-0" />
                        )}
                      </button>
                    );
                  })}
                </div>

                {/* Explanation */}
                {quizSubmitted && (
                  <motion.div
                    initial={{ opacity: 0, height: 0 }}
                    animate={{ opacity: 1, height: 'auto' }}
                    className="mt-3 ml-9 p-3 rounded-lg bg-violet-950/30 border border-violet-500/20"
                  >
                    <div className="text-[10px] font-bold tracking-wider text-violet-300 mb-1">
                      EXPLANATION
                    </div>
                    <p className="text-xs text-foreground/70 leading-relaxed">
                      {q.explanation}
                    </p>
                  </motion.div>
                )}
              </motion.div>
            ))}

            {/* Submit / Result */}
            {!quizSubmitted ? (
              <div className="flex items-center justify-between">
                <button
                  onClick={() => setPhase('code')}
                  className="flex items-center gap-2 text-sm text-foreground/60 hover:text-violet-300 transition-colors"
                >
                  <ArrowLeft size={14} />
                  Back to Code
                </button>
                <button
                  onClick={handleSubmitQuiz}
                  disabled={quizAnswers.filter(a => a !== undefined).length < gate.quiz.length}
                  className="flex items-center gap-2 px-6 py-2.5 rounded-lg text-sm font-bold text-white transition-all hover:scale-105 disabled:opacity-40 disabled:hover:scale-100"
                  style={{ background: gate.arcColor, boxShadow: `0 4px 16px ${gate.arcColor}50` }}
                >
                  Submit Trial
                  <Check size={14} />
                </button>
              </div>
            ) : (
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                className="space-y-4"
              >
                <SystemNotification variant={passedQuiz ? 'quest' : 'boss'}>
                  {passedQuiz ? (
                    <>
                      <div className="font-bold mb-1">QUEST COMPLETE: {gate.title}</div>
                      <div className="text-sm">
                        +{gate.xp} Developer XP · Skill Unlocked: <span className="font-semibold">{gate.skill}</span>
                      </div>
                      <div className="text-sm mt-1">
                        Score: <span className="font-mono font-bold">{correctCount} / {gate.quiz.length}</span>
                      </div>
                      {!isAlreadyCompleted && (
                        <div className="text-xs text-foreground/60 mt-2">
                          New Title: <span className="text-amber-300 font-semibold">"{gate.titleUnlocked}"</span>
                        </div>
                      )}
                    </>
                  ) : (
                    <>
                      <div className="font-bold mb-1">TRIAL FAILED</div>
                      <div className="text-sm">
                        Score: <span className="font-mono font-bold">{correctCount} / {gate.quiz.length}</span>
                        — needed {Math.ceil(gate.quiz.length * 0.7)} to pass.
                      </div>
                      <div className="text-xs text-foreground/60 mt-1">
                        Review the explanations above, then retry.
                      </div>
                    </>
                  )}
                </SystemNotification>

                <div className="flex items-center justify-between">
                  {!passedQuiz ? (
                    <button
                      onClick={resetGate}
                      className="px-5 py-2 rounded-lg text-sm font-medium border border-violet-500/30 text-violet-200 hover:bg-violet-500/10 transition-colors"
                    >
                      Retry Gate
                    </button>
                  ) : (
                    <button
                      onClick={resetGate}
                      className="text-sm text-foreground/60 hover:text-violet-300 transition-colors"
                    >
                      Replay Gate
                    </button>
                  )}

                  {passedQuiz && (
                    <button
                      onClick={handleContinue}
                      className="flex items-center gap-2 px-6 py-2.5 rounded-lg text-sm font-bold text-white transition-all hover:scale-105"
                      style={{ background: gate.arcColor, boxShadow: `0 4px 16px ${gate.arcColor}50` }}
                    >
                      Continue
                      <ArrowRight size={14} />
                    </button>
                  )}
                </div>
              </motion.div>
            )}
          </motion.div>
        )}

        {/* ─── COMPLETE ─── */}
        {phase === 'complete' && (
          <motion.div
            key="complete"
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            exit={{ opacity: 0, scale: 0.95 }}
            className="space-y-6 text-center"
          >
            <motion.div
              initial={{ scale: 0, rotate: -180 }}
              animate={{ scale: 1, rotate: 0 }}
              transition={{ duration: 0.6, type: 'spring' }}
              className="inline-block"
            >
              <div
                className="w-24 h-24 rounded-full flex items-center justify-center mx-auto"
                style={{
                  background: `linear-gradient(135deg, ${gate.arcColor}30, ${gate.arcColor}10)`,
                  border: `2px solid ${gate.arcColor}`,
                  boxShadow: `0 0 40px ${gate.arcColor}80`,
                }}
              >
                <Check size={48} style={{ color: gate.arcColor }} strokeWidth={3} />
              </div>
            </motion.div>

            <div>
              <h2 className="text-2xl font-bold text-foreground mb-2">
                Gate {String(gate.id).padStart(2, '0')} Cleared
              </h2>
              <p className="text-foreground/60">
                You have mastered <span className="text-violet-300 font-semibold">{gate.title}</span>.
              </p>
              <p className="text-xs text-foreground/40 mt-2">
                Skill unlocked: <span className="text-amber-300">{gate.skill}</span>
              </p>
            </div>

            <div className="flex items-center justify-center gap-3 flex-wrap">
              <button
                onClick={onBack}
                className="px-5 py-2.5 rounded-lg text-sm font-medium border border-violet-500/30 text-violet-200 hover:bg-violet-500/10 transition-colors"
              >
                Back to Map
              </button>
              {gateId < 46 && (
                <button
                  onClick={handleNextGate}
                  className="flex items-center gap-2 px-6 py-2.5 rounded-lg text-sm font-bold text-white transition-all hover:scale-105"
                  style={{ background: gate.arcColor, boxShadow: `0 4px 16px ${gate.arcColor}50` }}
                >
                  Next Gate: {getGateById(gateId + 1)?.title}
                  <ArrowRight size={14} />
                </button>
              )}
            </div>
          </motion.div>
        )}
      </AnimatePresence>

      {/* Rank-up overlay */}
      <AnimatePresence>
        {showRankUp && (
          <RankUpOverlay
            newRank={useHunterStore.getState().getRank().rank}
            newTitle={useHunterStore.getState().getRank().title}
            onClose={() => setShowRankUp(false)}
          />
        )}
      </AnimatePresence>
    </div>
  );
}

function PhaseNav({ onBack, onNext, nextLabel, icon, backLabel = 'Back' }: {
  onBack?: () => void;
  onNext: () => void;
  nextLabel: string;
  icon?: React.ReactNode;
  backLabel?: string;
}) {
  return (
    <div className="flex items-center justify-between">
      {onBack ? (
        <button
          onClick={onBack}
          className="flex items-center gap-2 text-sm text-foreground/60 hover:text-violet-300 transition-colors"
        >
          <ArrowLeft size={14} />
          {backLabel}
        </button>
      ) : <div />}

      <button
        onClick={onNext}
        className="flex items-center gap-2 px-6 py-2.5 rounded-lg text-sm font-bold text-white transition-all hover:scale-105 bg-gradient-to-r from-violet-600 to-indigo-600"
        style={{ boxShadow: '0 4px 16px rgba(139, 92, 246, 0.4)' }}
      >
        {nextLabel}
        {icon}
      </button>
    </div>
  );
}

function RankUpOverlay({ newRank, newTitle, onClose }: { newRank: string; newTitle: string; onClose: () => void }) {
  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
      className="fixed inset-0 z-50 flex items-center justify-center p-4"
      style={{ background: 'rgba(0, 0, 0, 0.85)', backdropFilter: 'blur(8px)' }}
      onClick={onClose}
    >
      <motion.div
        initial={{ scale: 0.5, opacity: 0, rotateX: 90 }}
        animate={{ scale: 1, opacity: 1, rotateX: 0 }}
        exit={{ scale: 0.5, opacity: 0 }}
        transition={{ duration: 0.7, type: 'spring', bounce: 0.4 }}
        className="system-window rounded-2xl p-8 md:p-12 max-w-md text-center relative overflow-hidden"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="absolute -top-20 -left-20 w-64 h-64 rounded-full bg-amber-500/30 blur-3xl" />
        <div className="absolute -bottom-20 -right-20 w-64 h-64 rounded-full bg-violet-500/30 blur-3xl" />

        <div className="relative z-10">
          <motion.div
            initial={{ scale: 0 }}
            animate={{ scale: 1 }}
            transition={{ delay: 0.3, type: 'spring' }}
            className="text-[10px] font-bold tracking-[4px] text-amber-300 mb-4"
          >
            RANK UP!
          </motion.div>

          <motion.div
            initial={{ scale: 0, rotate: -180 }}
            animate={{ scale: 1, rotate: 0 }}
            transition={{ delay: 0.4, type: 'spring' }}
            className="w-28 h-28 mx-auto rounded-full flex items-center justify-center mb-4"
            style={{
              background: 'linear-gradient(135deg, rgba(251,191,36,0.3), rgba(139,92,246,0.2))',
              border: '3px solid rgba(251,191,36,0.7)',
              boxShadow: '0 0 60px rgba(251,191,36,0.5)',
            }}
          >
            <span className="text-4xl font-bold text-amber-200">{newRank}</span>
          </motion.div>

          <h2 className="text-2xl font-bold text-foreground mb-2">
            You are now <span className="shimmer-text">{newTitle}</span>
          </h2>
          <p className="text-sm text-foreground/60 mb-6">
            The System acknowledges your growth. Continue your journey, Hunter.
          </p>

          <button
            onClick={onClose}
            className="px-8 py-2.5 rounded-lg text-sm font-bold text-amber-950 transition-all hover:scale-105"
            style={{ background: 'linear-gradient(90deg, #fbbf24, #f59e0b)', boxShadow: '0 4px 20px rgba(251,191,36,0.4)' }}
          >
            Continue
          </button>
        </div>
      </motion.div>
    </motion.div>
  );
}

// ─── Code syntax highlighter (lightweight) ────────────────────────────────
function highlightCode(code: string, language: string): React.ReactNode {
  // Escape HTML first
  let escaped = code
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;');

  // Comment lines (// or #)
  const lines = escaped.split('\n');
  return lines.map((line, i) => {
    const trimmed = line.trimStart();
    const isComment = trimmed.startsWith('//') || trimmed.startsWith('#') || trimmed.startsWith('/*') || trimmed.startsWith('*');
    const isString = false; // simplified

    if (isComment) {
      return (
        <span key={i}>
          <span style={{ color: '#64748b', fontStyle: 'italic' }}>{line}</span>
          {'\n'}
        </span>
      );
    }

    // Highlight strings (basic)
    const stringHighlighted = line.replace(
      /(["'`])(.*?)\1/g,
      (_, q, content) => `<span style="color:#86efac">${q}${content}${q}</span>`
    );

    // Highlight keywords
    const keywords: Record<string, string[]> = {
      javascript: ['const', 'let', 'var', 'function', 'async', 'await', 'return', 'if', 'else', 'for', 'while', 'class', 'extends', 'import', 'export', 'from', 'default', 'new', 'try', 'catch', 'throw', 'typeof', 'instanceof'],
      typescript: ['const', 'let', 'var', 'function', 'async', 'await', 'return', 'if', 'else', 'for', 'while', 'class', 'extends', 'implements', 'interface', 'type', 'enum', 'import', 'export', 'from', 'default', 'new', 'try', 'catch', 'throw', 'typeof', 'public', 'private', 'protected', 'readonly', 'abstract'],
      tsx: ['const', 'let', 'function', 'async', 'await', 'return', 'if', 'else', 'for', 'class', 'extends', 'import', 'export', 'from', 'default', 'new'],
      python: ['def', 'class', 'import', 'from', 'return', 'if', 'elif', 'else', 'for', 'while', 'try', 'except', 'finally', 'with', 'as', 'async', 'await', 'yield', 'lambda', 'pass', 'raise', 'in', 'not', 'and', 'or', 'is', 'None', 'True', 'False'],
      bash: ['echo', 'cd', 'ls', 'mkdir', 'rm', 'cp', 'mv', 'cat', 'grep', 'find', 'export', 'source', 'sudo', 'apt', 'npm', 'git', 'docker', 'kubectl', 'curl'],
      yaml: ['-'],
      toml: [],
      hcl: ['resource', 'variable', 'output', 'provider', 'terraform', 'module', 'data', 'locals'],
      dockerfile: ['FROM', 'RUN', 'COPY', 'ADD', 'CMD', 'ENTRYPOINT', 'WORKDIR', 'EXPOSE', 'ENV', 'ARG', 'USER', 'VOLUME', 'LABEL', 'HEALTHCHECK'],
      sql: ['SELECT', 'FROM', 'WHERE', 'INSERT', 'UPDATE', 'DELETE', 'CREATE', 'TABLE', 'INDEX', 'JOIN', 'LEFT', 'RIGHT', 'INNER', 'OUTER', 'GROUP', 'BY', 'ORDER', 'HAVING', 'LIMIT', 'OFFSET', 'AND', 'OR', 'NOT', 'NULL'],
      protobuf: ['syntax', 'package', 'message', 'service', 'rpc', 'returns', 'repeated', 'optional', 'import'],
      markdown: [],
    };

    const langs = keywords[language] || [];
    let highlighted = stringHighlighted;
    for (const kw of langs) {
      const re = new RegExp(`\\b${kw}\\b`, 'g');
      highlighted = highlighted.replace(re, `<span style="color:#a5b4fc;font-weight:600">${kw}</span>`);
    }

    return (
      <span key={i}>
        <span dangerouslySetInnerHTML={{ __html: highlighted }} />
        {'\n'}
      </span>
    );
  });
}
