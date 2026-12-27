const root = document.documentElement;
const theme = document.querySelector('#theme');
const systemTheme = matchMedia('(prefers-color-scheme: dark)');

function applyTheme(dark) {
  root.toggleAttribute('data-dark', dark);
  theme.setAttribute('aria-pressed', String(dark));
  theme.querySelector('use').setAttribute('href', dark ? '#sun' : '#moon');
}

function followSystem() {
  applyTheme(systemTheme.matches);
}

followSystem();
systemTheme.addEventListener('change', followSystem);
theme.addEventListener('click', () => {
  systemTheme.removeEventListener('change', followSystem);
  applyTheme(!root.hasAttribute('data-dark'));
});
theme.hidden = false;

const menu = document.querySelector('#menu');
const links = document.querySelector('#links');
const narrow = matchMedia('(max-width: 760px)');

function toggleMenu(open) {
  menu.setAttribute('aria-expanded', String(open));
  links.hidden = narrow.matches && !open;
}

function updateLayout() {
  const onButton = document.activeElement === menu;
  const inMenu = links.contains(document.activeElement);
  menu.hidden = !narrow.matches;
  toggleMenu(false);
  if (narrow.matches && inMenu) menu.focus();
  if (!narrow.matches && onButton) links.querySelector('a').focus();
}

root.classList.add('enhanced');
updateLayout();
narrow.addEventListener('change', updateLayout);
menu.addEventListener('click', () => toggleMenu(links.hidden));
links.addEventListener('click', event => {
  if (event.target.closest('a')) toggleMenu(false);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && narrow.matches && !links.hidden) {
    toggleMenu(false);
    menu.focus();
  }
});
document.addEventListener('focusin', event => {
  if (!event.target.closest('header')) toggleMenu(false);
});

const filters = document.querySelector('.filters');
const options = filters.querySelectorAll('button');
const projects = document.querySelectorAll('[data-group]');
const result = document.querySelector('[role="status"]');
for (const option of options) {
  option.addEventListener('click', () => {
    const scope = option.dataset.filter;
    for (const other of options) other.setAttribute('aria-pressed', String(other === option));
    let visible = 0;
    for (const project of projects) {
      project.hidden = scope !== 'all' && project.dataset.group !== scope;
      if (!project.hidden) visible++;
    }
    result.textContent = `${option.textContent}: 프로젝트 ${visible}개`;
  });
}
filters.hidden = false;
