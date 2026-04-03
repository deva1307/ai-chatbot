function Navbar() {
  return (
    <header className="hud-navbar">
      <div className="hud-brand">
        <p className="hud-overline">Stark Systems</p>
        <h1>Iron Man AI Console</h1>
      </div>
      <div className="hud-status">
        <span className="status-dot" />
        <span>Assistant Online</span>
      </div>
    </header>
  );
}

export default Navbar;
