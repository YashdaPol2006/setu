/**
 * Teacher dashboard (/teacher) — whole class at a glance, auto-refreshes every 15 s.
 * Students sorted by who needs help first; tap a student to see every term's subject vs English score.
 * Works on a laptop (wide) and a phone (stacked).
 */
import { AnimatePresence, motion } from 'framer-motion'
import { useEffect, useMemo, useState } from 'react'
import type { DashboardStudent, GlossaryTerm } from '../../api/types'
import { api } from '../../api/client'
import { useChapter, useDashboard } from '../../api/queries'
import { ApiError } from '../../api/real'
import { Button, Card, LoadingDots, Mascot, ProgressBar } from '../../components'
import { useCountUp } from '../../hooks/useCountUp'
import { cn } from '../../lib/cn'
import { LANGUAGES } from '../../lib/i18n'
import { groupByGap } from '../../lib/diagnosis'

const NEEDS_HELP = 40

function termName(id: string, glossary: GlossaryTerm[] | undefined) {
  const g = glossary?.find((x) => x.id === id)
  return g ? `${g.en} · ${g.hi}` : id
}

function Stat({ label, value, suffix = '', tone }: { label: string; value: number; suffix?: string; tone: string }) {
  const shown = useCountUp(value)
  return (
    <Card className="text-center">
      <p className={cn('font-display text-4xl font-extrabold', tone)}>
        {shown}
        {suffix}
      </p>
      <p className="text-sm font-bold text-muted">{label}</p>
    </Card>
  )
}

function StudentRow({ s, glossary, open, onToggle }: { s: DashboardStudent; glossary?: GlossaryTerm[]; open: boolean; onToggle: () => void }) {
  const weakest = [...s.terms].sort((a, b) => a.english_score - b.english_score).slice(0, 3)
  const gaps = groupByGap(s.terms)
  const name = (id: string) => glossary?.find((g) => g.id === id)?.en ?? id
  const help = s.independence_pct < NEEDS_HELP
  return (
    <div className={cn('rounded-chunky border-2 bg-surface', help ? 'border-danger' : 'border-line')}>
      <button type="button" onClick={onToggle} aria-expanded={open} className="flex w-full flex-col gap-2 p-4 text-left">
        <div className="flex items-center gap-3">
          <span className="grid size-11 shrink-0 place-items-center rounded-full bg-info-soft font-display text-lg font-extrabold text-info-light">
            {s.name[0]}
          </span>
          <div className="min-w-0 flex-1">
            <p className="truncate text-lg font-bold">{s.name}</p>
            <p className="text-sm text-muted">{LANGUAGES[s.language]?.english ?? s.language}</p>
          </div>
          {help && <span className="rounded-full bg-danger-soft px-2 py-0.5 text-sm font-bold text-danger-light">Needs help</span>}
          <span className="w-14 text-right font-display text-2xl font-extrabold">{s.independence_pct}%</span>
        </div>
        <ProgressBar value={s.independence_pct / 100} size="sm" color={help ? 'streak' : 'primary'} label={`${s.name} independence`} />
        {(gaps.english.length > 0 || gaps.physics.length > 0) && (
          <div className="flex flex-col gap-1 text-sm" data-testid="student-gaps">
            {gaps.english.length > 0 && (
              <p>
                <span className="mr-1 rounded-full bg-streak-soft px-2 py-0.5 font-bold text-streak">English problem</span>
                {gaps.english.map((t) => name(t.term_id)).join(', ')}
              </p>
            )}
            {gaps.physics.length > 0 && (
              <p>
                <span className="mr-1 rounded-full bg-info-soft px-2 py-0.5 font-bold text-info-light">Physics problem</span>
                {gaps.physics.map((t) => name(t.term_id)).join(', ')}
              </p>
            )}
          </div>
        )}
        <div className="flex flex-wrap gap-1.5">
          {weakest.map((t) => (
            <span key={t.term_id} className="rounded-full bg-xp-soft px-2 py-0.5 text-sm font-bold text-xp">
              {glossary?.find((g) => g.id === t.term_id)?.en ?? t.term_id} {Math.round(t.english_score * 100)}%
            </span>
          ))}
        </div>
      </button>
      <AnimatePresence initial={false}>
        {open && (
          <motion.div initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }} className="overflow-hidden">
            <div className="border-t-2 border-line p-4">
              <div className="mb-2 flex gap-4 text-sm font-bold">
                <span className="text-info-light">■ Subject</span>
                <span className="text-primary">■ English</span>
              </div>
              <ul className="flex flex-col gap-3">
                {s.terms.map((t) => (
                  <li key={t.term_id}>
                    <p className="mb-1 text-base">{termName(t.term_id, glossary)}</p>
                    <div className="flex flex-col gap-1">
                      <ProgressBar value={t.subject_score} size="sm" color="info" label="Subject" />
                      <ProgressBar value={t.english_score} size="sm" color="primary" label="English" />
                    </div>
                  </li>
                ))}
              </ul>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  )
}

const KEY_STORE = 'setu-teacher-key'

const readKey = () => {
  try {
    return sessionStorage.getItem(KEY_STORE)
  } catch {
    return null
  }
}
const saveKey = (k: string | null) => {
  try {
    if (k) sessionStorage.setItem(KEY_STORE, k)
    else sessionStorage.removeItem(KEY_STORE)
  } catch {
    /* private mode */
  }
}

/** The PIN is checked by the server: class data is only sent with the right teacher key. */
function TeacherPin({ onOk }: { onOk: (key: string) => void }) {
  const [pin, setPin] = useState('')
  const [problem, setProblem] = useState<string | null>(null)
  const [checking, setChecking] = useState(false)
  const submit = async () => {
    if (pin.length < 4 || checking) return
    setChecking(true)
    try {
      await api.getDashboard(pin)
      saveKey(pin)
      onOk(pin)
    } catch (e) {
      const status = e instanceof ApiError ? e.status : 0
      setProblem(
        status === 401 ? 'Wrong PIN, try again' : status === 429 ? 'Too many tries. Wait a minute.' : 'Could not reach the server. Try again.',
      )
      setPin('')
    } finally {
      setChecking(false)
    }
  }
  return (
    <div className="mx-auto flex min-h-dvh max-w-sm flex-col items-center justify-center gap-4 px-6 text-center">
      <Mascot pose={problem ? 'sad' : 'thinking'} size={110} />
      <h1 className="text-3xl font-bold">Teacher dashboard</h1>
      <p className="text-muted">Enter the teacher PIN</p>
      <input
        value={pin}
        onChange={(e) => {
          setPin(e.target.value.replace(/\D/g, '').slice(0, 6))
          setProblem(null)
        }}
        onKeyDown={(e) => e.key === 'Enter' && submit()}
        inputMode="numeric"
        type="password"
        autoFocus
        aria-label="Teacher PIN"
        className="min-h-14 w-full rounded-chunky border-2 border-line px-4 text-center text-3xl tracking-[0.5em] outline-none focus:border-info"
      />
      {problem && <p role="alert" className="font-bold text-danger-light">{problem}</p>}
      <Button fullWidth size="lg" disabled={pin.length < 4 || checking} onClick={submit}>
        {checking ? 'Checking…' : 'Open dashboard'}
      </Button>
    </div>
  )
}

export function TeacherDashboard() {
  const [key, setKey] = useState(readKey)
  const lock = () => {
    saveKey(null)
    setKey(null)
  }
  return key ? <Dashboard teacherKey={key} onLocked={lock} /> : <TeacherPin onOk={setKey} />
}

function Dashboard({ teacherKey, onLocked }: { teacherKey: string; onLocked: () => void }) {
  const { data, isLoading, isError, error, refetch, dataUpdatedAt, isFetching } = useDashboard(teacherKey)
  // PIN changed on the server (or an old session): back to the PIN screen
  useEffect(() => {
    if (error instanceof ApiError && error.status === 401) onLocked()
  }, [error, onLocked])
  const { data: chapter } = useChapter()
  const [open, setOpen] = useState<string | null>(null)

  const students = useMemo(() => [...(data?.students ?? [])].sort((a, b) => a.independence_pct - b.independence_pct), [data])
  const avg = students.length ? Math.round(students.reduce((a, s) => a + s.independence_pct, 0) / students.length) : 0
  const needHelp = students.filter((s) => s.independence_pct < NEEDS_HELP).length
  const englishGap = students.filter((s) => groupByGap(s.terms).english.length > 0).length
  const physicsGap = students.filter((s) => groupByGap(s.terms).physics.length > 0).length

  /** Class-wide weakest terms (average English score). */
  const weakTerms = useMemo(() => {
    const sum = new Map<string, { total: number; n: number }>()
    for (const s of students)
      for (const t of s.terms) {
        const e = sum.get(t.term_id) ?? { total: 0, n: 0 }
        sum.set(t.term_id, { total: e.total + t.english_score, n: e.n + 1 })
      }
    return [...sum.entries()].map(([id, v]) => ({ id, avg: v.total / v.n })).sort((a, b) => a.avg - b.avg).slice(0, 4)
  }, [students])

  return (
    <div className="mx-auto min-h-dvh w-full max-w-5xl px-4 py-6">
      <header className="mb-6 flex flex-wrap items-center gap-3">
        <Mascot pose="idle" size={64} />
        <div className="flex-1">
          <h1 className="text-3xl font-extrabold">Teacher dashboard</h1>
          <p className="text-base text-muted">
            Physics · Laws of motion · {dataUpdatedAt ? `updated ${new Date(dataUpdatedAt).toLocaleTimeString()}` : '—'}
            {isFetching && ' · refreshing…'}
          </p>
        </div>
        <Button variant="secondary" onClick={() => refetch()}>Refresh</Button>
      </header>

      {isLoading && <LoadingDots label="Loading class…" />}
      {isError && (
        <div className="flex flex-col items-center gap-3 py-10">
          <Mascot pose="sad" />
          <p className="text-muted">Could not load the class. Check the internet.</p>
        </div>
      )}

      {data && (
        <>
          <section className="mb-6 grid grid-cols-3 gap-3">
            <Stat label="Students" value={students.length} tone="text-info-light" />
            <Stat label="Avg English" value={avg} suffix="%" tone="text-primary" />
            <Stat label="Need help" value={needHelp} tone="text-danger" />
          </section>

          <section className="mb-6" data-testid="class-gaps">
            <h2 className="mb-2 text-xl font-extrabold">Physics problem or English problem?</h2>
            <div className="grid grid-cols-2 gap-3">
              <Card className="border-streak bg-streak-soft text-center">
                <p className="font-display text-3xl font-bold text-streak">{englishGap}</p>
                <p className="text-sm font-bold">know the physics, stuck on the English</p>
              </Card>
              <Card className="border-info bg-info-soft text-center">
                <p className="font-display text-3xl font-bold text-info-light">{physicsGap}</p>
                <p className="text-sm font-bold">read the English, need physics revision</p>
              </Card>
            </div>
          </section>

          <section className="mb-6">
            <h2 className="mb-2 text-xl font-extrabold">Class finds these terms hardest in English</h2>
            <div className="flex flex-wrap gap-2">
              {weakTerms.map((t) => (
                <span key={t.id} className="rounded-xl border-2 border-xp bg-xp-soft px-3 py-1.5 text-base font-bold text-xp">
                  {termName(t.id, chapter?.glossary)} · {Math.round(t.avg * 100)}%
                </span>
              ))}
            </div>
          </section>

          <section>
            <h2 className="mb-2 text-xl font-extrabold">Students (who needs help first)</h2>
            <div className="grid items-start gap-3 md:grid-cols-2">
              {students.map((s) => (
                <StudentRow key={s.id} s={s} glossary={chapter?.glossary} open={open === s.id} onToggle={() => setOpen(open === s.id ? null : s.id)} />
              ))}
            </div>
          </section>
        </>
      )}
    </div>
  )
}
