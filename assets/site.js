const themeButton = document.querySelector('.theme');
function showTheme(theme) {
  document.documentElement.dataset.theme = theme;
  const dark = theme === 'dark';
  themeButton.firstElementChild.className = dark ? 'fas fa-sun' : 'fas fa-moon';
  themeButton.setAttribute('aria-label', dark ? 'Use light theme' : 'Use dark theme');
}
themeButton.hidden = false;
showTheme(activeTheme());
systemTheme.addEventListener('change', () => showTheme(activeTheme()));
themeButton.addEventListener('click', () => {
  const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  showTheme(next);
  try { localStorage.setItem('theme', next); } catch {}
});
const menu = document.querySelector('.menu');
const navigation = document.querySelector('nav');
const narrow = matchMedia('(max-width:1050px)');
function setMenu(open) {
  menu.hidden = !narrow.matches;
  menu.setAttribute('aria-expanded', String(open));
  navigation.hidden = narrow.matches && !open;
}
setMenu(false);
narrow.addEventListener('change', () => setMenu(false));
menu.addEventListener('click', () => setMenu(navigation.hidden));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && narrow.matches && !navigation.hidden) {
    setMenu(false);
    menu.focus();
  }
});
const filters = document.querySelector('.filters');
if (filters) {
  filters.hidden = false;
  const entries = [...document.querySelectorAll('.project')];
  for (const button of filters.querySelectorAll('button')) {
    button.addEventListener('click', () => {
      const category = button.dataset.filter;
      entries.forEach(entry => { entry.hidden = category !== 'All' && entry.dataset.category !== category; });
      filters.querySelector('[aria-pressed=true]').setAttribute('aria-pressed', 'false');
      button.setAttribute('aria-pressed', 'true');
      document.querySelector('.counts').textContent = entries.filter(entry => !entry.hidden).length + ' projects shown';
    });
  }
}
