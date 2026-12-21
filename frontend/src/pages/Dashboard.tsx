'use client'

import { useNavigate } from 'react-router-dom'
import {
  Users,
  Brain,
  Shield,
  AlertTriangle,
  Activity,
  Loader2,
  ChevronRight,
} from 'lucide-react'
import { clsx } from 'clsx'
import { useDashboardStats, useServiceHealth, useInferenceJobs } from '@/hooks/useDashboard'

const statConfig = [
  { name: 'Organisations', key: 'total_organisations', icon: Users, color: 'text-blue-400', bg: 'bg-blue-500/10', href: '/organisations' },
  { name: 'Active Experiments', key: 'active_experiments', icon: Brain, color: 'text-purple-400', bg: 'bg-purple-500/10', href: '/experiments' },
  { name: 'Inference Jobs', key: 'total_inference_jobs', icon: Shield, color: 'text-orange-400', bg: 'bg-orange-500/10', href: '/inference' },
  { name: 'Total Detections', key: 'total_detections', icon: AlertTriangle, color: 'text-red-400', bg: 'bg-red-500/10', href: '/detections' },
  { name: 'Flagged Records', key: 'malicious_detections', icon: Activity, color: 'text-pink-400', bg: 'bg-pink-500/10', href: '/detections' },
]

const actionButtons = [
  { name: 'Add Organisation', description: 'Register a new organisation', href: '/organisations', icon: Users },
  { name: 'Create Experiment', description: 'Start federated training', href: '/experiments', icon: Brain },
  { name: 'Run Inference', description: 'Test model on dataset', href: '/inference', icon: Shield },
  { name: 'View Detections', description: 'Analyze threat alerts', href: '/detections', icon: AlertTriangle },
]

export function Dashboard() {
  const navigate = useNavigate()
  const health = useServiceHealth()
  const jobs = useInferenceJobs()
  const recent: {id: string, name: string, status: string}[] = jobs.data?.slice(0, 3) ?? []

  const { data: stats, isLoading: statsLoading, error: statsError, refetch } = useDashboardStats()

  const handleNavigate = (href: string) => {
    navigate(href)
  }

  if (statsLoading) {
    return (
      <div className="space-y-6 animate-in">
        <div>
          <h1 className="text-2xl font-bold text-dark-50">Dashboard</h1>
          <p className="text-dark-400 mt-1">Federated Learning IDS Platform Overview</p>
        </div>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-5 gap-4">
          {statConfig.map((stat, i) => {
            const Icon = stat.icon
            return (
              <div
                key={stat.name}
                className={clsx(
                  'p-5 rounded-xl border border-dark-700 bg-dark-900/50 transition-all hover:border-dark-600 animate-pulse',
                  'animate-in'
                )}
                style={{ animationDelay: `${i * 50}ms` }}
              >
                <div className="flex items-center justify-between">
                  <div className={clsx('p-2 rounded-lg', stat.bg)}>
                    <Icon className={clsx('w-5 h-5', stat.color)} />
                  </div>
                  <div className="h-8 w-16 bg-dark-700 rounded animate-pulse" />
                </div>
                <div className="mt-3">
                  <p className="text-sm text-dark-400">{stat.name}</p>
                </div>
              </div>
            )
          })}
        </div>
      </div>
    )
  }

  if (statsError) {
    return (
      <div className="space-y-6 animate-in">
        <div>
          <h1 className="text-2xl font-bold text-dark-50">Dashboard</h1>
          <p className="text-dark-400 mt-1">Federated Learning IDS Platform Overview</p>
        </div>
        <div className="p-6 rounded-xl border border-red-500/50 bg-red-500/10">
          <p className="text-red-400">Failed to load dashboard stats. Please check the backend connection.</p>
          <button
            onClick={() => { void refetch(); void health.refetch(); void jobs.refetch() }}
            className="mt-4 px-4 py-2 bg-primary-500 text-dark-950 rounded-lg font-medium hover:bg-primary-400"
          >
            Retry
          </button>
        </div>
      </div>
    )
  }

  return (
    <div className="space-y-6 animate-in">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-dark-50">Dashboard</h1>
          <p className="text-dark-400 mt-1">Federated Learning IDS Platform Overview</p>
        </div>
        <button
          onClick={() => { void refetch(); void health.refetch(); void jobs.refetch() }}
          className="px-4 py-2 bg-dark-800 border border-dark-700 rounded-lg flex items-center gap-2 text-dark-300 hover:bg-dark-700 transition-colors"
        >
          <Loader2 className="w-4 h-4" />
          Refresh
        </button>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-5 gap-4">
        {statConfig.map((stat, i) => {
          const Icon = stat.icon
          const value = stats?.[stat.key] ?? 0
          return (
            <div
              key={stat.name}
              className={clsx(
                'p-5 rounded-xl border border-dark-700 bg-dark-900/50 transition-all hover:border-dark-600 cursor-pointer',
                'animate-in'
              )}
              style={{ animationDelay: `${i * 50}ms` }}
              onClick={() => handleNavigate(stat.href)}
            >
              <div className="flex items-center justify-between">
                <div className={clsx('p-2 rounded-lg', stat.bg)}>
                  <Icon className={clsx('w-5 h-5', stat.color)} />
                </div>
                <span className="text-2xl font-bold text-dark-50">{value.toLocaleString()}</span>
              </div>
              <div className="mt-3">
                <p className="text-sm text-dark-400">{stat.name}</p>
              </div>
            </div>
          )
        })}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="p-6 rounded-xl border border-dark-700 bg-dark-900/50">
          <h3 className="text-lg font-semibold text-dark-50 mb-4">Quick Actions</h3>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
            {actionButtons.map(action => {
              const Icon = action.icon
              return (
                <button key={action.name} onClick={() => handleNavigate(action.href)}
                  className="p-4 rounded-lg border border-dark-700 bg-dark-800/50 hover:border-primary-500/50 text-left flex items-center gap-3">
                  <Icon className="w-5 h-5 shrink-0 text-primary-400" />
                  <span>
                    <span className="block font-medium text-dark-50">{action.name}</span>
                    <span className="block text-sm text-dark-400 mt-1">{action.description}</span>
                  </span>
                  <ChevronRight className="w-4 h-4 text-dark-500 ml-auto" />
                </button>
              )
            })}
          </div>
        </div>
        <div className="p-6 rounded-xl border border-dark-700 bg-dark-900/50">
          <h3 className="text-lg font-semibold text-dark-50 mb-4">Recent Inference Jobs</h3>
          {jobs.isError ? <p>Could not load jobs.</p> : jobs.isLoading ? <p>Loading jobs…</p> :
            recent.length ? recent.map(job => (
              <div key={job.id} className="flex justify-between gap-3 p-3 border-b border-dark-700">
                <span className="truncate">{job.name}</span>
                <span className="text-primary-400 capitalize">{job.status}</span>
              </div>
            )) : <p className="text-dark-400">Run inference to see jobs here.</p>}
        </div>
      </div>
      <div className="p-6 rounded-xl border border-dark-700 bg-dark-900/50">
        <h3 className="text-lg font-semibold text-dark-50 mb-4">System Status</h3>
        <div className="grid sm:grid-cols-2 gap-3">
          {[
            { label: 'Backend API', ok: health.data?.healthy },
            { label: 'Database', ok: health.data?.connected },
          ].map(({ label, ok }) => (
            <div key={label} className="flex justify-between p-3 bg-dark-800/50 rounded-lg">
              <span>{label}</span>
              <span className={health.isError || !ok ? 'text-orange-400' : 'text-green-400'}>
                {health.isLoading ? 'Checking…' : health.isError ? 'Unknown' : ok ? 'Connected' : 'Degraded'}
              </span>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}
