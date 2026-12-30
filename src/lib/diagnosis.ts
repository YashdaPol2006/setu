/**
 * "Physics problem or English problem?" — SETU keeps two scores per glossary word
 * (subject_score from mother-tongue questions, english_score from English questions).
 * This turns them into one plain verdict for students, teachers and the demo.
 *
 * @example diagnose(0.8, 0.3) // 'english'  → knows the physics, English is the gap
 */
import type { Lang } from '../api/types'

export type Gap = 'english' | 'physics' | 'both' | 'strong' | 'learning'

export const GOOD = 0.6
export const WEAK = 0.5
export const VERY_WEAK = 0.35

export function diagnose(subject: number, english: number): Gap {
  if (subject >= GOOD && english < WEAK) return 'english'
  if (english >= GOOD && subject < WEAK) return 'physics'
  if (subject >= GOOD && english >= GOOD) return 'strong'
  if (subject < VERY_WEAK && english < VERY_WEAK) return 'both'
  return 'learning'
}

type L = Record<Lang | 'en', string>

export const GAP_INFO: Record<Gap, { label: L; chip: string }> = {
  english: {
    label: { en: 'Knows the physics · English is the gap', hi: 'Physics आती है · English में दिक्कत', mr: 'Physics येते · English मध्ये अडचण', as: 'Physics জানে · English ত অসুবিধা' },
    chip: 'border-streak bg-streak-soft text-streak',
  },
  physics: {
    label: { en: 'English is fine · physics needs revision', hi: 'English ठीक · Physics दोहराएँ', mr: 'English ठीक · Physics पुन्हा करा', as: 'English ঠিক · Physics পুনৰ পঢ়ক' },
    chip: 'border-info bg-info-soft text-info-light',
  },
  both: {
    label: { en: 'Needs help with both', hi: 'दोनों में मदद चाहिए', mr: 'दोन्हीमध्ये मदत हवी', as: 'দুয়োটাতে সহায় লাগে' },
    chip: 'border-danger bg-danger-soft text-danger-light',
  },
  strong: {
    label: { en: 'Strong in both', hi: 'दोनों में मज़बूत', mr: 'दोन्हीमध्ये पक्के', as: 'দুয়োটাতে দক্ষ' },
    chip: 'border-primary bg-primary-soft text-primary',
  },
  learning: {
    label: { en: 'Still learning', hi: 'सीख रहे हैं', mr: 'शिकत आहे', as: 'শিকি আছে' },
    chip: 'border-line bg-surface text-muted',
  },
}

/** Words grouped by gap, for summaries ("English is the gap for 3 words"). */
export function groupByGap<T extends { subject_score: number; english_score: number }>(terms: T[]) {
  const out: Record<Gap, T[]> = { english: [], physics: [], both: [], strong: [], learning: [] }
  for (const t of terms) out[diagnose(t.subject_score, t.english_score)].push(t)
  return out
}
