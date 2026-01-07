import React from 'react';
import type { PredictionResult } from '../api';

interface Props {
    result: PredictionResult;
    onFeedback: (isSpam: boolean) => void;
    feedbackSent: boolean;
}

export const ResultCard: React.FC<Props> = ({ result, onFeedback, feedbackSent }) => {
    const isSpam = result.is_spam;
    const color = isSpam ? 'var(--spam-color)' : 'var(--ham-color)';
    const label = isSpam ? 'SPAM DETECTED' : 'LEGITIMATE MESSAGE';
    const percentage = Math.round(result.confidence * 100);

    return (
        <div className="result-card" style={{ borderColor: color }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <h2 style={{ margin: 0, color: color }}>{label}</h2>
                <span style={{ fontSize: '1.2rem', fontWeight: 'bold' }}>{percentage}% Confidence</span>
            </div>

            <div className="confidence-bar">
                <div
                    className="confidence-fill"
                    style={{
                        width: `${percentage}%`,
                        backgroundColor: color
                    }}
                />
            </div>

            {!feedbackSent ? (
                <div className="feedback-section">
                    <span style={{ alignSelf: 'center', color: 'var(--text-secondary)', fontSize: '0.9rem' }}>Was this correct?</span>
                    <button className="btn-outline" onClick={() => onFeedback(true)}>
                        Report as Spam
                    </button>
                    <button className="btn-outline" onClick={() => onFeedback(false)}>
                        Report as Safe
                    </button>
                </div>
            ) : (
                <p style={{ textAlign: 'center', color: 'var(--text-secondary)', marginTop: '1rem' }}>
                    Thanks for your feedback!
                </p>
            )}
        </div>
    );
};
