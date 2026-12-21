import { useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { Link } from 'react-router-dom'
import { useExperiments } from '@/hooks/useDashboard'
import { api } from '@/services/api'

interface Experiment {
  id: string
  name: string
  algorithm: string
}

export function Privacy() {
  const [selected, setSelected] = useState('')
  const experiments = useExperiments()
  const available: Experiment[] = (experiments.data ?? []).filter(
    (exp: Experiment) => exp.algorithm.startsWith('dp_')
  )
  const active = available.find(exp => exp.id === selected) ?? available[0]
  const records = useQuery({
    queryKey: ['experimentPrivacy', active?.id],
    queryFn: async () => (await api.getPrivacyRecords(active.id)).data,
    enabled: Boolean(active),
    refetchInterval: 30000,
  })

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-dark-50">Privacy records</h1>
        <p className="mt-1 text-dark-400">Clipping and noise settings from dashboard experiments</p>
      </div>
      <div className="rounded-xl border border-amber-500/40 bg-amber-500/10 p-5">
        <h2 className="font-semibold text-dark-50">Privacy budget unavailable</h2>
        <p className="mt-2 text-sm text-dark-300">
          Dashboard simulations add noise to model parameters. They do not compute a verified
          cumulative epsilon. A missing value does not mean zero privacy loss.
        </p>
      </div>
      <section className="rounded-xl border border-dark-700 bg-dark-900/50 p-6 space-y-4">
        <h2 className="text-lg font-semibold text-dark-50">Experiment history</h2>
        {experiments.isError ? <p role="alert">Could not load experiments.</p> :
          experiments.isLoading ? <p role="status">Loading experiments…</p> :
          !active ? <p className="text-dark-300">
            No DP experiments among the latest 100 experiments.{' '}
            <Link to="/experiments" className="text-primary-400 underline">View experiments</Link>
          </p> : (
            <>
              <label className="block text-sm text-dark-300" htmlFor="privacy-experiment">
                DP experiment among the latest 100 experiments
              </label>
              <select id="privacy-experiment" value={active.id}
                onChange={event => setSelected(event.target.value)}
                className="w-full max-w-lg rounded-lg border border-dark-700 bg-dark-800 p-3 text-dark-50">
                {available.map(exp => <option key={exp.id} value={exp.id}>{exp.name}</option>)}
              </select>
              {records.isError ? <p role="alert">Could not load privacy records.</p> :
                records.isLoading ? <p role="status">Loading records…</p> :
                !records.data?.length ? <p>No records saved for this experiment.</p> : (
                  <div className="overflow-x-auto">
                    <table className="w-full text-left text-sm text-dark-200">
                      <caption className="sr-only">Recorded settings for {active.name}</caption>
                      <thead className="text-dark-400">
                        <tr>{['Recorded (UTC)', 'Noise multiplier', 'Gradient limit', 'Target δ', 'Accountant', 'Reported ε'].map(col =>
                          <th scope="col" key={col} className="p-3">{col}</th>)}</tr>
                      </thead>
                      <tbody>{records.data.map(row => (
                        <tr key={row.id} className="border-t border-dark-700">
                          <td className="p-3">{row.created_at.slice(0, 19).replace('T', ' ')}</td>
                          <td className="p-3">{row.noise_multiplier ?? '—'}</td>
                          <td className="p-3">{row.max_grad_norm ?? '—'}</td>
                          <td className="p-3">{row.delta ?? '—'}</td>
                          <td className="p-3">{row.privacy_accountant ?? 'None'}</td>
                          <td className="p-3">{row.epsilon ?? 'Unavailable'}</td>
                        </tr>
                      ))}</tbody>
                    </table>
                  </div>
                )}
            </>
          )}
      </section>
    </div>
  )
}
