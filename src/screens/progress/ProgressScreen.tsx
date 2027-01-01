/**
 * Progress — Route: ROUTES.progress ("/progress").
 * - English independence % as a big animated ring (useCountUp drives the ring too)
 * - XP + streak StatPills (from the store, the same numbers the Home screen shows)
 * - Subject vs English bars per glossary term (Recharts)
 * - Streak calendar for the last 4 weeks (derived from streak + lastActiveDay in the store)
 * Data: useProgress() for independence % and term scores, useChapter() for term names.
 */
import { motion, useReducedMotion } from 'framer-motion'
import { useMemo } from 'react'
import { Bar, BarChart, CartesianGrid, ResponsiveContainer, XAxis, YAxis } from 'recharts'
import { useChapter, useLevels, useProgress } from '../../api/queries'
import { GAP_INFO, diagnose, groupByGap } from '../../lib/diagnosis'
import { Button, Card, FlameIcon, Mascot, Screen, StarIcon, StatPill } from '../../components'
import { useCountUp } from '../../hooks/useCountUp'
import { cn } from '../../lib/cn'
import { t } from '../../lib/i18n'
import { useAppStore } from '../../store/useAppStore'

/* ---------- Ring ---------- */

const RADIUS = 78
const CIRCUMFERENCE = 2 * Math.PI * RADIUS

/** Average sentence level across the chapter — moves with every level change, unlike independence %. */
function ReadingLevel({ levels, pct }: { levels?: Record<string, number>; pct: number }) {
  const vals = Object.values(levels ?? {})
  const avg = vals.length ? vals.reduce((a, b) => a + b, 0) / vals.length : 0
  return (
    <div className="mt-4 w-full rounded-2xl border-2 border-line bg-surface p-4 text-left shadow-pop">
      <div className="mb-2 flex items-baseline justify-between">
        <span className="font-display text-lg font-bold">Your reading level</span>
        <span data-testid="avg-level" className="font-display text-2xl font-bold text-primary">
          {avg ? `L${avg.toFixed(1)}` : '—'}
          <span className="text-base text-muted"> / L6</span>
        </span>
      </div>
      <div className="h-3 overflow-hidden rounded-full bg-canvas-deep">
        <div className="h-full rounded-full bg-gradient-to-r from-level-1 via-level-3 to-level-6 transition-all" style={{ width: `${avg ? ((avg - 1) / 5) * 100 : 0}%` }} />
      </div>
      {pct === 0 && (
        <p className="mt-2 text-sm text-muted">
          Independence starts growing when you read sentences in English (L5–L6). Keep answering — your level rises one step at a time.
        </p>
      )}
    </div>
  )
}

/** One-line verdict: how many words are an English problem vs a physics problem. */
function GapSummary({ terms }: { terms: { subject_score: number; english_score: number }[] }) {
  const g = groupByGap(terms)
  const e = g.english.length
  const p = g.physics.length
  return (
    <p className="text-base text-muted">
      {e === 0 && p === 0
        ? 'SETU keeps two scores for every word: the physics idea and the English words. Keep answering to see where the gap is.'
        : `You know the physics but English is the gap for ${e} word${e === 1 ? '' : 's'}${p ? `; the physics needs revision for ${p}` : ''}. Sentences with English-gap words start easier and get harder as you improve.`}
    </p>
  )
}

function IndependenceRing({ value }: { value: number }) {
  const shown = useCountUp(value, { duration: 1300 })
  const offset = CIRCUMFERENCE * (1 - Math.min(100, Math.max(0, shown)) / 100)
  return (
    <div data-testid="independence-ring" className="relative grid size-52 place-items-center">
      <svg viewBox="0 0 200 200" className="absolute inset-0 -rotate-90" aria-hidden>
        <circle cx="100" cy="100" r={RADIUS} fill="none" strokeWidth="18" className="stroke-line" />
        <circle
          cx="100"
          cy="100"
          r={RADIUS}
          fill="none"
          strokeWidth="18"
          strokeLinecap="round"
          strokeDasharray={CIRCUMFERENCE}
          strokeDashoffset={offset}
          className="stroke-primary"
        />
      </svg>
      <div className="text-center">
        <p data-testid="independence-pct" className="font-display text-6xl font-extrabold leading-none text-primary">
          {shown}%
        </p>
        <p className="mt-1 text-base font-bold text-muted">in English</p>
      </div>
    </div>
  )
}

/* ---------- Streak calendar ---------- */

const WEEKDAYS = ['M', 'T', 'W', 'T', 'F', 'S', 'S']
const dayKey = (d: Date) => `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`

interface Cell {
  key: string
  day: number
  active: boolean
  today: boolean
  future: boolean
}

/** 28 days, Monday first, ending with the current week. Active = the `streak` days up to lastActiveDay. */
function buildCalendar(streak: number, lastActiveDay: string | null): Cell[] {
  const now = new Date()
  const today = new Date(now.getFullYear(), now.getMonth(), now.getDate())
  const active = new Set<string>()
  if (lastActiveDay && streak > 0) {
    const [y, m, d] = lastActiveDay.split('-').map(Number)
    for (let i = 0; i < streak; i++) active.add(dayKey(new Date(y, m - 1, d - i)))
  }
  const mondayOffset = (today.getDay() + 6) % 7
  const start = new Date(today.getFullYear(), today.getMonth(), today.getDate() - mondayOffset - 21)
  return Array.from({ length: 28 }, (_, i) => {
    const d = new Date(start.getFullYear(), start.getMonth(), start.getDate() + i)
    return {
      key: dayKey(d),
      day: d.getDate(),
      active: active.has(dayKey(d)),
      today: dayKey(d) === dayKey(today),
      future: d > today,
    }
  })
}

function StreakCalendar({ streak, lastActiveDay }: { streak: number; lastActiveDay: string | null }) {
  const cells = useMemo(() => buildCalendar(streak, lastActiveDay), [streak, lastActiveDay])
  return (
    <div data-testid="streak-calendar">
      <div className="mb-1 grid grid-cols-7 gap-1 text-center text-base font-bold text-muted">
        {WEEKDAYS.map((w, i) => (
          <span key={i}>{w}</span>
        ))}
      </div>
      <div className="grid grid-cols-7 gap-1">
        {cells.map((c) => (
          <div
            key={c.key}
            data-active={c.active}
            aria-label={`${c.day}${c.active ? ' – practised' : ''}`}
            className={cn(
              'grid aspect-square place-items-center rounded-xl text-base font-bold',
              c.active ? 'bg-streak text-white' : 'bg-line/60 text-muted',
              c.future && 'opacity-40',
              c.today && 'ring-4 ring-info',
            )}
          >
            {c.active ? (
              <span className="flex flex-col items-center leading-none">
                <FlameIcon className="size-4" />
                <span className="text-sm">{c.day}</span>
              </span>
            ) : (
              c.day
            )}
          </div>
        ))}
      </div>
    </div>
  )
}

/* ---------- Screen ---------- */

export function ProgressScreen() {
  const { data: levelsRes } = useLevels()
  const lang = useAppStore((s) => s.language)
  const xp = useAppStore((s) => s.xp)
  const streak = useAppStore((s) => s.streak)
  const lastActiveDay = useAppStore((s) => s.lastActiveDay)
  const reduceMotion = useReducedMotion()

  const { data, isLoading, isError, refetch } = useProgress()
  const { data: chapter } = useChapter()

  const rows = useMemo(
    () =>
      (data?.terms ?? []).map((tp) => {
        const g = chapter?.glossary.find((x) => x.id === tp.term_id)
        return {
          name: (g && (g[lang] || g.en)) || tp.term_id,
          Subject: Math.round(tp.subject_score * 100),
          English: Math.round(tp.english_score * 100),
        }
      }),
    [data, chapter, lang],
  )

  if (isLoading) {
    return (
      <Screen title="Progress" nav>
        <div className="grid min-h-[60dvh] place-items-center">
          <Mascot pose="loading" />
        </div>
      </Screen>
    )
  }

  if (isError || !data) {
    return (
      <Screen
        title="Progress"
        nav
        action={<Button fullWidth size="lg" onClick={() => void refetch()}>{t('retry', lang)}</Button>}
      >
        <div className="flex min-h-[50dvh] flex-col items-center justify-center gap-3 text-center">
          <Mascot pose="sad" />
          <p className="text-lg text-muted">{t('offline', lang)}</p>
        </div>
      </Screen>
    )
  }

  const fade = (delay: number) =>
    reduceMotion
      ? {}
      : { initial: { opacity: 0, y: 20 }, animate: { opacity: 1, y: 0 }, transition: { delay, duration: 0.45 } }

  return (
    <Screen
      title="Progress"
      nav
      headerRight={
        <div className="flex items-center gap-3">
          <StatPill tone="streak" icon={<FlameIcon className="size-7" />} value={streak} label="Day streak" />
          <StatPill tone="xp" icon={<StarIcon className="size-7 text-xp" />} value={xp} label="XP" />
        </div>
      }
    >
      <div className="flex flex-col items-center gap-1 text-center">
        <h1 className="text-2xl font-extrabold">English independence</h1>
        <p className="mb-3 text-base text-muted">How much you can read without help</p>
        <IndependenceRing value={data.independence_pct} />
        <ReadingLevel levels={levelsRes?.levels} pct={data.independence_pct} />
      </div>

      <motion.section {...fade(0.2)} className="mt-8">
        <h2 className="mb-1 text-xl font-extrabold">Subject vs English</h2>
        <div className="mb-2 flex gap-4 text-base font-bold">
          <span className="flex items-center gap-2 text-info-light">
            <span className="size-4 rounded bg-info" /> Subject
          </span>
          <span className="flex items-center gap-2 text-primary">
            <span className="size-4 rounded bg-primary" /> English
          </span>
        </div>
        <Card>
          <div
            data-testid="term-chart"
            role="img"
            aria-label={rows.map((r) => `${r.name}: subject ${r.Subject}%, English ${r.English}%`).join('. ')}
            style={{ height: rows.length * 52 + 24 }}
          >
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={rows} layout="vertical" margin={{ top: 0, right: 8, bottom: 0, left: 0 }} barGap={3}>
                <CartesianGrid horizontal={false} stroke="var(--color-line)" />
                <XAxis type="number" domain={[0, 100]} hide />
                <YAxis
                  type="category"
                  dataKey="name"
                  width={92}
                  tickLine={false}
                  axisLine={false}
                  tick={{ fontSize: 16, fill: 'var(--color-ink)' }}
                />
                <Bar dataKey="Subject" fill="var(--color-info)" radius={6} barSize={14} />
                <Bar dataKey="English" fill="var(--color-primary)" radius={6} barSize={14} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </Card>
      </motion.section>

      <motion.section {...fade(0.28)} className="mt-8" data-testid="gap-section">
        <h2 className="mb-1 text-xl font-extrabold">Physics or English?</h2>
        <GapSummary terms={data.terms} />
        <ul className="mt-3 flex flex-col gap-2">
          {data.terms.map((tp) => {
            const g = chapter?.glossary.find((x) => x.id === tp.term_id)
            const gap = diagnose(tp.subject_score, tp.english_score)
            return (
              <li key={tp.term_id} className="flex items-center justify-between gap-2 rounded-xl border-2 border-line bg-surface px-3 py-2">
                <span className="min-w-0">
                  <span className="block truncate text-base font-bold">{(g && (g[lang] || g.en)) || tp.term_id}</span>
                  <span className="block text-sm text-muted">{g?.en}</span>
                </span>
                <span className={`shrink-0 rounded-full border-2 px-2 py-0.5 text-right text-sm font-bold ${GAP_INFO[gap].chip}`}>
                  {GAP_INFO[gap].label[lang]}
                </span>
              </li>
            )
          })}
        </ul>
      </motion.section>

      <motion.section {...fade(0.35)} className="mt-8 pb-4">
        <h2 className="mb-2 text-xl font-extrabold">Last 4 weeks</h2>
        <Card>
          <StreakCalendar streak={streak} lastActiveDay={lastActiveDay} />
        </Card>
      </motion.section>
    </Screen>
  )
}
