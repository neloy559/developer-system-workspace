/**
 * Hunter State Store — persistent game state via Zustand + localStorage.
 * Tracks XP, completed gates, unlocked skills, current view.
 */

import { create } from 'zustand';
import { persist } from 'zustand/middleware';
import { GATES, getRankFromXp, type Gate } from './gates-data';

export type View = 'dashboard' | 'gate' | 'skill-tree' | 'stats';

type HunterState = {
  // Identity
  hunterName: string;
  setHunterName: (name: string) => void;

  // Progress
  xp: number;
  completedGates: number[];   // gate IDs
  unlockedSkills: string[];   // skill names

  // UI state
  currentView: View;
  currentGateId: number | null;
  setView: (view: View) => void;
  openGate: (gateId: number) => void;
  closeGate: () => void;

  // Actions
  completeGate: (gateId: number) => { leveledUp: boolean; newRank: string };
  resetProgress: () => void;

  // Derived (computed in selector)
  getRank: () => { rank: string; title: string };
  getProgressPercent: () => number;
  getNextGate: () => Gate | null;
};

export const useHunterStore = create<HunterState>()(
  persist(
    (set, get) => ({
      hunterName: 'Hunter',
      setHunterName: (name) => set({ hunterName: name }),

      xp: 0,
      completedGates: [],
      unlockedSkills: [],

      currentView: 'dashboard',
      currentGateId: null,
      setView: (view) => set({ currentView: view, currentGateId: null }),
      openGate: (gateId) => set({ currentView: 'gate', currentGateId: gateId }),
      closeGate: () => set({ currentView: 'dashboard', currentGateId: null }),

      completeGate: (gateId) => {
        const state = get();
        if (state.completedGates.includes(gateId)) {
          return { leveledUp: false, newRank: state.getRank().rank };
        }

        const gate = GATES.find(g => g.id === gateId);
        if (!gate) {
          return { leveledUp: false, newRank: state.getRank().rank };
        }

        const oldRank = state.getRank().rank;
        const newXp = state.xp + gate.xp;
        const newCompleted = [...state.completedGates, gateId];
        const newSkills = state.unlockedSkills.includes(gate.skill)
          ? state.unlockedSkills
          : [...state.unlockedSkills, gate.skill];

        set({
          xp: newXp,
          completedGates: newCompleted,
          unlockedSkills: newSkills,
        });

        const newRank = getRankFromXp(newXp).rank;
        return { leveledUp: newRank !== oldRank, newRank };
      },

      resetProgress: () => set({
        xp: 0,
        completedGates: [],
        unlockedSkills: [],
        currentView: 'dashboard',
        currentGateId: null,
      }),

      getRank: () => getRankFromXp(get().xp),

      getProgressPercent: () => {
        const total = GATES.length;
        const done = get().completedGates.length;
        return Math.round((done / total) * 100);
      },

      getNextGate: () => {
        const completed = get().completedGates;
        const next = GATES.find(g => !completed.includes(g.id));
        return next || null;
      },
    }),
    {
      name: 'developer-system-hunter',  // localStorage key
      version: 1,
    }
  )
);
