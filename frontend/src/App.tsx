import { useState, useEffect } from 'react';
import { classifyMessage, submitFeedback, getStats } from './api';
import type { PredictionResult } from './api';
import { MessageInput } from './components/MessageInput';
import { ResultCard } from './components/ResultCard';

const SOURCES = [
  { value: 'email', label: 'Email' },
  { value: 'sms', label: 'SMS' },
  { value: 'whatsapp', label: 'WhatsApp' },
  { value: 'telegram', label: 'Telegram' },
  { value: 'unknown', label: 'Unknown / Other' },
];

function App() {
  const [text, setText] = useState('');
  const [source, setSource] = useState('email');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<PredictionResult | null>(null);
  const [feedbackSent, setFeedbackSent] = useState(false);
  const [stats, setStats] = useState<{ spam: number, total: number } | null>(null);

  const handlePredict = async () => {
    if (!text.trim()) return;
    setLoading(true);
    setFeedbackSent(false);
    try {
      const data = await classifyMessage(text, source);
      setResult(data);
    } catch (err) {
      console.error(err);
      alert('Failed to classify message. Check backend connection.');
    } finally {
      setLoading(false);
    }
  };

  const handleFeedback = async (userSaysIsSpam: boolean) => {
    if (!result) return;
    try {
      await submitFeedback(
        text,
        result.label,
        userSaysIsSpam ? 'spam' : 'ham',
        source
      );
      setFeedbackSent(true);
      fetchStats();
    } catch (err) {
      console.error(err);
    }
  };

  const fetchStats = async () => {
    try {
      const s = await getStats();
      setStats({
        spam: s.reported_spam,
        total: s.total_feedback_received
      });
    } catch (e) { console.error(e) }
  }

  useEffect(() => {
    fetchStats();
  }, []);

  return (
    <div className="glass-panel">
      <header style={{ marginBottom: '2rem' }}>
        <h1 className="title">🛡️ ShieldMail AI</h1>
        <p style={{ textAlign: 'center', color: 'var(--text-secondary)' }}>
          Enterprise-Grade Message Security System
        </p>

        {stats && (
          <div style={{ textAlign: 'center', fontSize: '0.8rem', color: 'var(--text-secondary)', marginTop: '0.5rem' }}>
            System Stats: {stats.spam} spam reported / {stats.total} total messages processed
          </div>
        )}
      </header>

      <main>
        <div style={{ marginBottom: '1rem' }}>
          <label style={{ display: 'block', marginBottom: '0.5rem', color: 'var(--text-secondary)', fontSize: '0.9rem' }}>
            Message Source
          </label>
          <select
            value={source}
            onChange={(e) => setSource(e.target.value)}
            style={{
              width: '100%',
              padding: '0.5rem',
              borderRadius: '8px',
              background: 'rgba(15, 23, 42, 0.6)',
              color: 'var(--text-primary)',
              border: '1px solid var(--glass-border)'
            }}
          >
            {SOURCES.map(s => (
              <option key={s.value} value={s.value}>{s.label}</option>
            ))}
          </select>
        </div>

        <MessageInput
          value={text}
          onChange={setText}
          disabled={loading}
        />

        <button
          className="btn-primary"
          onClick={handlePredict}
          disabled={loading || !text.trim()}
        >
          {loading ? 'Analyzing...' : 'Analyze Message Security'}
        </button>

        {result && (
          <ResultCard
            result={result}
            onFeedback={handleFeedback}
            feedbackSent={feedbackSent}
          />
        )}
      </main>
    </div>
  );
}

export default App;
