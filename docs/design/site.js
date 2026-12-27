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
const search = document.querySelector('.search');
const input = search.querySelector('input');
const result = search.querySelector('[role="status"]');
const empty = document.querySelector('.empty');
const projects = Array.from(document.querySelectorAll('[data-group]'), card => ({
  card,
  text: `${card.querySelector('h3').textContent} ${card.querySelector('p').textContent}`.normalize().toLowerCase(),
}));
let selected = filters.querySelector('[aria-pressed="true"]');

function filterProjects() {
  const query = input.value.trim().normalize().toLowerCase();
  const scope = selected.dataset.filter;
  let visible = 0;
  for (const {card, text} of projects) {
    card.hidden = (scope !== 'all' && card.dataset.group !== scope) || !text.includes(query);
    if (!card.hidden) visible++;
  }
  result.textContent = `${selected.textContent} · 프로젝트 ${visible}개`;
  empty.hidden = visible !== 0;
}

function selectScope(option) {
  selected.setAttribute('aria-pressed', 'false');
  selected = option;
  selected.setAttribute('aria-pressed', 'true');
  filterProjects();
}

for (const option of options) {
  option.addEventListener('click', () => selectScope(option));
}
input.addEventListener('input', filterProjects);
empty.querySelector('button').addEventListener('click', () => {
  input.value = '';
  selectScope(filters.querySelector('[data-filter="all"]'));
  input.focus();
});
filterProjects();
filters.hidden = false;
search.hidden = false;
