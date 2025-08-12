// app/tracker/analytics.js
import axios from 'axios';
import { getSessionId } from './session';

const BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'https://your-api.com/api/analytics';

async function sendToBackend(endpoint, data) {
  try {
    await axios.post(`${BASE_URL}/${endpoint}`, {
      session_id: getSessionId(),
      ...data,
    }, {
      withCredentials: false,
      headers: {
        'Content-Type': 'application/json',
      },
    });
  } catch (error) {
    console.error('Analytics error:', error);
  }
}

export function trackSession(payload) {
  return sendToBackend('track/session/', payload);
}

export function trackPageview(payload) {
  return sendToBackend('track/pageview/', payload);
}

export function trackEvent(payload) {
  return sendToBackend('track/event/', payload);
}
