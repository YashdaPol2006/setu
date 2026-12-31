/** Scanned page in the reader view: each sentence at the student's level, tap = easier, hold = listen. */
import { useMemo, useState } from 'react'
import { Navigate, useNavigate } from 'react-router'
import type { Level } from '../../api/types'
import { useExplain, useLevels } from '../../api/queries'
import { BottomSheet, Button, LevelDot, Mascot, Screen } from '../../components'
import { stopSpeaking } from '../../lib/audio'
import { t } from '../../lib/i18n'
import { LEVEL_INFO, clampLevel } from '../../lib/levels'
import { ROUTES } from '../../routes'
import { useAppStore } from '../../store/useAppStore'
import { useScanStore } from '../../store/useScanStore'
import { SentenceRow } from '../learn/SentenceRow'

export function ScanResultScreen() {
  const navigate = useNavigate()
  const lang = useAppStore((s) => s.language)
  const studentId = useAppStore((s) => s.student?.id)
  const sentences = useScanStore((s) => s.sentences)
  const imageUrl = useScanStore((s) => s.imageUrl)
  const { data: levelsRes } = useLevels()
  const explain = useExplain()
  const [overrides, setOverrides] = useState<Record<string, Level>>({})
  const [pageLevel, setPageLevel] = useState<Level | null>(null)
  const [explainFor, setExplainFor] = useState<string | null>(null)

  /** New text starts at the student's typical lesson level, but never below mixed (L3): the aim is to bring English in. */
  const startLevel = useMemo<Level>(() => {
    const ls = Object.values(levelsRes?.levels ?? {})
    if (ls.length === 0) return 3
    const avg = ls.reduce((a, b) => a + b, 0) / ls.length
    return clampLevel(Math.max(3, Math.round(avg)))
  }, [levelsRes])
  const base = pageLevel ?? startLevel
  /** − / + moves the whole page one level and resets any sentence the student made easier. */
  const setBase = (l: Level) => {
    setPageLevel(l)
    setOverrides({})
  }

  if (sentences.length === 0) return <Navigate to={ROUTES.scan} replace />

  const levelOf = (id: string) => overrides[id] ?? base
  const done = () => {
    stopSpeaking()
    navigate(ROUTES.home)
  }

  return (
    <Screen title={t('scanTitle', lang)} onClose={done} action={<Button fullWidth size="lg" onClick={done}>{t('done', lang)}</Button>}>
      {imageUrl && <img src={imageUrl} alt="Scanned part" className="mb-4 max-h-32 w-full rounded-xl object-cover object-top opacity-80" />}
      <div className="mb-3 flex items-center gap-2" role="group" aria-label="Level of the whole page">
        <Button variant="secondary" disabled={base <= 1} onClick={() => setBase(clampLevel(base - 1))} aria-label={t('easier', lang)}>
          − {t('easier', lang)}
        </Button>
        <div className="flex flex-1 flex-col items-center text-center" aria-live="polite">
          <LevelDot level={base} showLabel />
          <span className="text-xs text-muted">{LEVEL_INFO[base].name}</span>
        </div>
        <Button variant="secondary" disabled={base >= 6} onClick={() => setBase(clampLevel(base + 1))} aria-label={t('moreEnglish', lang)}>
          + {t('moreEnglish', lang)}
        </Button>
      </div>
      <p className="mb-3 text-sm text-muted">{t('scanHint', lang)}</p>
      <div className="flex flex-col gap-2">
        {sentences.map((s) => (
          <SentenceRow
            key={s.id}
            sentence={s}
            level={levelOf(s.id)}
            lang={lang}
            explainGlow={false}
            onEasier={() => setOverrides((o) => ({ ...o, [s.id]: clampLevel(levelOf(s.id) - 1) }))}
            onExplain={() => {
              setExplainFor(s.id)
              if (studentId) explain.mutate({ student_id: studentId, sentence_id: s.id, lang })
            }}
          />
        ))}
      </div>
      <BottomSheet
        open={explainFor !== null}
        tone="neutral"
        title={t('explain', lang)}
        onClose={() => setExplainFor(null)}
        actionLabel={t('gotIt', lang)}
        onAction={() => setExplainFor(null)}
      >
        {explain.isPending ? (
          <div className="flex justify-center py-4"><Mascot pose="thinking" size={96} /></div>
        ) : (
          <p className="whitespace-pre-line text-lg">{explain.data?.explanation ?? 'Explanation needs internet.'}</p>
        )}
      </BottomSheet>
    </Screen>
  )
}
