import React from 'react';

interface Props {
    value: string;
    onChange: (val: string) => void;
    disabled?: boolean;
}

export const MessageInput: React.FC<Props> = ({ value, onChange, disabled }) => {
    return (
        <div>
            <label style={{ display: 'block', marginBottom: '0.5rem', color: 'var(--text-secondary)', fontSize: '0.9rem' }}>
                Paste message content here to analyze
            </label>
            <textarea
                className="glass-input" // Assuming I might add this class or just style inline as before
                style={{ width: '100%', boxSizing: 'border-box' }} // Ensure styling matches previous
                placeholder="Paste any message (email, SMS, WhatsApp, Telegram, etc.)"
                value={value}
                onChange={(e) => onChange(e.target.value)}
                disabled={disabled}
            />
        </div>
    );
};
