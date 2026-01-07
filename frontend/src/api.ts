
const API_URL = import.meta.env.VITE_API_URL || "/api";
const API_KEY = import.meta.env.VITE_API_KEY || "secret-key-123";

export interface PredictionResult {
    is_spam: boolean;
    confidence: number;
    label: string;
}

export interface Stats {
    total_feedback_received: number;
    reported_spam: number;
    reported_ham: number;
}

const headers = {
    "Content-Type": "application/json",
    "x-api-key": API_KEY,
};

export const classifyMessage = async (text: string, source: string): Promise<PredictionResult> => {
    const response = await fetch(`${API_URL}/predict`, {
        method: "POST",
        headers,
        body: JSON.stringify({ message_text: text, source }),
    });
    if (!response.ok) throw new Error("Prediction failed");
    return response.json();
};

export const submitFeedback = async (
    text: string,
    prediction: string,
    user_feedback: "spam" | "ham",
    source: string = "unknown"
) => {
    const response = await fetch(`${API_URL}/feedback`, {
        method: "POST",
        headers,
        body: JSON.stringify({ message_text: text, prediction, user_feedback, source }),
    });
    if (!response.ok) throw new Error("Feedback failed");
    return response.json();
};

export const getStats = async (): Promise<Stats> => {
    const response = await fetch(`${API_URL}/stats`, {
        method: "GET",
        headers
    });
    if (!response.ok) throw new Error("Failed to fetch stats");
    return response.json();
};
