function LanguageSelector({ languages, selectedLanguage, onSelect }) {
  return (
    <section className="language-panel">
      <div className="panel-heading compact-heading">
        <div>
          <p className="panel-kicker">Language</p>
          <h2>Reply Voice</h2>
        </div>
      </div>

      <div className="language-grid">
        {languages.map((language) => (
          <button
            key={language.id}
            type="button"
            className={`language-chip ${selectedLanguage.id === language.id ? "language-chip-active" : ""}`}
            onClick={() => onSelect(language)}
          >
            {language.label}
          </button>
        ))}
      </div>
    </section>
  );
}

export default LanguageSelector;
