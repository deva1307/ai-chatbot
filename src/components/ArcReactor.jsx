function ArcReactor({ selectedLanguage, loading }) {
  return (
    <section className="hero-panel hero-panel-plain">
      <div className="hero-panel-inner">
        <div className="hero-circle" aria-hidden="true">
          <div className="hero-circle-ring hero-circle-ring-outer" />
          <div className="hero-circle-ring hero-circle-ring-inner" />
          <svg className="hero-face-only" viewBox="0 0 120 120" role="img" aria-label="Iron Man face">
            <defs>
              <linearGradient id="helmetRedCircle" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stopColor="#f14b42" />
                <stop offset="100%" stopColor="#7b1415" />
              </linearGradient>
              <linearGradient id="helmetGoldCircle" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stopColor="#ffe38f" />
                <stop offset="100%" stopColor="#cc8e19" />
              </linearGradient>
            </defs>
            <path d="M33 33L46 18H74L87 33L82 82L68 98H52L38 82L33 33Z" fill="url(#helmetRedCircle)" />
            <path d="M43 31L50 23H70L77 31L73 75L65 87H55L47 75L43 31Z" fill="url(#helmetGoldCircle)" />
            <path d="M47 47H59L54 56H42L47 47Z" fill="#b9fbff" />
            <path d="M73 47H61L66 56H78L73 47Z" fill="#b9fbff" />
            <path d="M50 68H70L65 79H55L50 68Z" fill="#8e5d10" opacity="0.8" />
            <path d="M52 23H68L64 38H56L52 23Z" fill="#fff0b8" opacity="0.32" />
          </svg>
        </div>

        <div className="hero-copy">
          <h1>Iron Man AI</h1>
          <p>
            Type in English and get text plus audio replies in <strong>{selectedLanguage.label}</strong>.
          </p>
          {loading && <span className="hero-status">Generating reply...</span>}
        </div>
      </div>
    </section>
  );
}

export default ArcReactor;
