mport ConsentBanner from './components/ConsentBanner';

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>
        {children}
        <AnalyticsTracker />
        <ConsentBanner />
      </body>
    </html>
  );
}