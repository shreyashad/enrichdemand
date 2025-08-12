'use client';

import { useState, useEffect } from 'react';

export default function ConsentBanner() {
  const [show, setShow] = useState(false);

  useEffect(() => {
    const consent = localStorage.getItem('analytics_consent');
    if (consent !== 'true') {
      setShow(true);
    }
  }, []);

  const acceptConsent = () => {
    localStorage.setItem('analytics_consent', 'true');
    setShow(false);
  };

  if (!show) return null;

  return (
    <div style={{
      position: 'fixed',
      bottom: 0,
      left: 0,
      right: 0,
      backgroundColor: '#333',
      color: '#fff',
      padding: '15px 20px',
      display: 'flex',
      justifyContent: 'space-between',
      alignItems: 'center',
      zIndex: 1000,
      fontSize: '14px',
    }}>
      <div>
        We use cookies to analyze site usage. By continuing, you agree to our use of cookies.
      </div>
      <button
        onClick={acceptConsent}
        style={{
          backgroundColor: '#4CAF50',
          border: 'none',
          color: 'white',
          padding: '10px 20px',
          cursor: 'pointer',
          borderRadius: '4px',
          fontWeight: 'bold',
        }}
      >
        Accept
      </button>
    </div>
  );
}
