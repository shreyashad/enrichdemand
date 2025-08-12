'use client';

import { useEffect } from 'react';
import { usePathname } from 'next/navigation';
import axios from 'axios';

// Helper: Generate or get session ID from localStorage
export function getSessionId() {
  let sessionId = localStorage.getItem('session_id');
  if (!sessionId) {
    sessionId = crypto.randomUUID();
    localStorage.setItem('session_id', sessionId);
  }
  return sessionId;
}

// API Base URL
const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL || '';

async function trackSession(data) {
  try {
    await axios.post(`${API_BASE}/api/analytics/track/session/`, data);
  } catch (error) {
    // Handle silently or log
    console.warn('Failed to track session', error);
  }
}

async function trackPageview(data) {
  try {
    await axios.post(`${API_BASE}/api/analytics/track/pageview/`, data);
  } catch (error) {
    console.warn('Failed to track pageview', error);
  }
}

async function trackEvent(data) {
  try {
    await axios.post(`${API_BASE}/api/analytics/track/event/`, data);
  } catch (error) {
    console.warn('Failed to track event', error);
  }
}

const SESSION_TIMEOUT_MINUTES = 30;

export default function AnalyticsTracker() {
  const path = usePathname();

  useEffect(() => {
    // Only track if consent given
    if (localStorage.getItem('analytics_consent') !== 'true') return;

    // Session timeout handling
    let timeout;
    const resetTimer = () => {
      clearTimeout(timeout);
      timeout = setTimeout(() => {
        localStorage.removeItem('session_id');
        window.location.reload();
      }, SESSION_TIMEOUT_MINUTES * 60 * 1000);
    };

    ['mousemove', 'keydown', 'scroll', 'touchstart'].forEach(evt =>
      window.addEventListener(evt, resetTimer)
    );
    resetTimer();

    return () => {
      clearTimeout(timeout);
      ['mousemove', 'keydown', 'scroll', 'touchstart'].forEach(evt =>
        window.removeEventListener(evt, resetTimer)
      );
    };
  }, []);

  useEffect(() => {
    if (localStorage.getItem('analytics_consent') !== 'true') return;

    // Track session on mount
    trackSession({
      session_id: getSessionId(),
      referrer: document.referrer,
      landing_page: window.location.pathname,
      user_agent: navigator.userAgent,
      language: navigator.language,
      screen_resolution: `${window.screen.width}x${window.screen.height}`,
    });
  }, []);

  useEffect(() => {
    if (localStorage.getItem('analytics_consent') !== 'true') return;

    const enterTime = new Date().toISOString();

    return () => {
      const exitTime = new Date().toISOString();
      trackPageview({
        session_id: getSessionId(),
        path,
        enter_time: enterTime,
        exit_time: exitTime,
      });
    };
  }, [path]);

  useEffect(() => {
    if (localStorage.getItem('analytics_consent') !== 'true') return;

    const handleBeforeUnload = () => {
      if (navigator.sendBeacon) {
        const payload = JSON.stringify({
          session_id: getSessionId(),
          event_type: 'exit_intent',
          timestamp: new Date().toISOString(),
        });

        navigator.sendBeacon(
          `${API_BASE}/api/analytics/track/event/`,
          new Blob([payload], { type: 'application/json' })
        );
      }
    };

    window.addEventListener('beforeunload', handleBeforeUnload);

    return () => {
      window.removeEventListener('beforeunload', handleBeforeUnload);
    };
  }, []);

  return null;
}
