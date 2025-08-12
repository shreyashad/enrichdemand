'use client';

import { useState, useEffect } from 'react';

export default function ConsentBanner() {
  const [visible, setVisible] = useState(false);

  useEffect(() => {
    const consent = localStorage.getItem('analytics_consent');
    if (consent !== 'true') setVisible(true);
  }, []);

  const accept = () => {
    localStorage.setItem('analytics_consent', 'true');
    setVisible(false);
    window.location.reload(); // Re-initialize tracking
  };

  if (!visible) return null;

  return (
    <div style={{
      position: 'fixed', bottom: 0, left: 0, right: 0,
      padding: '1rem', background: '#222', color: 'white', zIndex: 9999,
    }}>
      We use cookies for analytics. By continuing, you accept this.
      <button onClick={accept} style={{ marginLeft: 10 }}>Accept</button>
    </div>
  );
}
