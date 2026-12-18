document.documentElement.classList.add('js');
const systemTheme = window.matchMedia('(prefers-color-scheme: dark)');
function activeTheme() {
  try {
    const saved = localStorage.getItem('theme');
    if (saved === 'dark' || saved === 'light') return saved;
  } catch {}
  return systemTheme.matches ? 'dark' : 'light';
}
document.documentElement.dataset.theme = activeTheme();
