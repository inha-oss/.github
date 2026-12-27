# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "jsonschema==4.26.0",
#     "markdown-it-py==4.4.0",
#     "mdit-py-plugins==0.8.0",
#     "ruamel.yaml==0.19.1",
# ]
# ///
"""Check community files against the working tree, not the published main branch."""

import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit
from urllib.request import urlopen
from xml.etree import ElementTree

from jsonschema import Draft7Validator
from markdown_it import MarkdownIt
from mdit_py_plugins.anchors import anchors_plugin
from ruamel.yaml import YAML

ROOT = Path(__file__).resolve().parents[1]
FORMS = ROOT / '.github/ISSUE_TEMPLATE'
REPO = 'https://github.com/inha-oss/.github'
RAW = 'https://raw.githubusercontent.com/inha-oss/.github/main/'
SCHEMAS = ('https://raw.githubusercontent.com/SchemaStore/schemastore/'
           '8fcc218aed2d6dce873937c7b43de300403fdaa2/src/schemas/json/')
MARKDOWN = MarkdownIt('commonmark').enable('table').use(anchors_plugin, max_level=6)


class Document(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.links = []
        self.anchors = set()
        self.feed(MARKDOWN.render(text))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.anchors.add(attrs['id'])
        if tag == 'img' and not (attrs.get('alt') or '').strip():
            raise ValueError(f'Image without alternative text: {attrs.get("src")}')
        if tag in ('a', 'img'):
            attr = 'href' if tag == 'a' else 'src'
            if (attrs.get(attr) or '').strip():
                self.links.append(attrs[attr])
            elif tag == 'img':
                raise ValueError('Image without a source')


def destination(source, url):
    parts = urlsplit(url)
    if not parts.scheme and not parts.netloc:
        return source.parent / unquote(parts.path) if parts.path else source
    for prefix in (REPO + '/blob/main/', REPO + '/tree/main/', RAW):
        if url.startswith(prefix):
            return ROOT / unquote(urlsplit(url[len(prefix):]).path)
    if url.partition('?')[0] == REPO + '/issues/new':
        template = parse_qs(parts.query, keep_blank_values=True).get('template')
        if template:
            name = template[0]
            if (len(template) != 1 or Path(name).name != name or not name.endswith(('.yml', '.yaml'))
                    or name in ('config.yml', 'config.yaml')):
                raise ValueError(f'Invalid issue form link: {url}')
            return FORMS / name
    return None


def check_forms(documents):
    yaml = YAML(typ='safe')
    for kind in ('config', 'forms'):
        with urlopen(SCHEMAS + f'github-issue-{kind}.json', timeout=15) as response:
            validator = Draft7Validator(json.load(response))
        paths = [FORMS / 'config.yml'] if kind == 'config' else sorted(
            path for path in FORMS.iterdir() if path.suffix in ('.yml', '.yaml'))
        for path in paths:
            if kind == 'forms' and path.name == 'config.yml':
                continue
            form = yaml.load(path)
            for error in validator.iter_errors(form):
                raise ValueError(f'{path.name} {error.json_path}: {error.message}')
            if kind == 'config':
                doc = Document('')
                doc.links.extend(link['url'] for link in form.get('contact_links', []))
            else:
                fields = form['body']
                ids = [field['id'] for field in fields if 'id' in field]
                if len(ids) != len(set(ids)):
                    raise ValueError(f'{path.name}: duplicate field id')
                doc = Document('\n\n'.join(field['attributes']['value'] for field in fields
                                           if field['type'] == 'markdown'))
            documents[path] = doc


def check_readme_template(text):
    # The outer document renderer ignores links inside the copyable Markdown block.
    samples = [token.content for token in MARKDOWN.parse(text)
               if token.type == 'fence' and token.info == 'markdown']
    if len(samples) != 1:
        raise ValueError('Expected one copyable Markdown template')
    sample = Document(samples[0])
    sections = {'#실행-화면', '#빠른-시작', '#검증'}
    local = {unquote(url) for url in sample.links if url.startswith('#')}
    if not sections.issubset(local) or any(url[1:] not in sample.anchors for url in local):
        raise ValueError('Broken navigation in the README template')
    for url in sample.links:
        target = destination(ROOT / 'README.md', url)
        if target is None or url == 'docs/images/preview.webp':
            continue
        target = target.resolve()
        if not target.is_relative_to(ROOT) or not target.is_file():
            raise ValueError(f'Invalid template reference: {url}')


def check_workflow(path, workflow):
    def check_use(step):
        uses = step.get('uses')
        if uses and not uses.startswith('./') and not re.fullmatch(r'[^@\s]+@[0-9a-fA-F]{40}', uses):
            raise ValueError(f'{path}: pin external actions and workflows to a full commit SHA: {uses}')

    def read_only(permissions):
        if not isinstance(permissions, dict) or set(permissions.values()) - {'read', 'none'}:
            raise ValueError(f'{path}: specify read-only workflow permissions')

    read_only(workflow.get('permissions'))
    for job in workflow['jobs'].values():
        if 'permissions' in job:
            read_only(job['permissions'])
        check_use(job)
        for step in job.get('steps', ()):
            check_use(step)


def main():
    documents = {path: Document(path.read_text(encoding='utf-8'))
                 for path in ROOT.rglob('*.md') if '.git' not in path.parts}
    from release_notes import PROJECTS

    profile = documents[ROOT / 'profile/README.md']
    workflows = ROOT / '.github/workflows'
    configs = {path.name: YAML(typ='safe').load(path) for path in workflows.iterdir()
               if path.suffix in ('.yml', '.yaml')}
    for name, config in configs.items():
        check_workflow(name, config)
    dispatch = configs['release-notes.yml']['on']['workflow_dispatch']
    choices = dispatch['inputs']['project']['options']
    if len(choices) != len(PROJECTS) + 1 or set(choices) != {'all', *PROJECTS}:
        raise ValueError('Release notes choices must match the active projects exactly')
    badges = [url for url in profile.links if url.startswith('https://github.com/inha-oss/')
              and '/actions/workflows/' in url and '/badge.svg?' in url]
    if len(badges) != len(PROJECTS):
        raise ValueError('Unexpected number of project workflow badges')
    for project, workflow in PROJECTS.items():
        base = f'https://github.com/inha-oss/{project}/actions/workflows/{workflow}.yml'
        for link in (base + '/badge.svg?branch=main&event=push', base + '?query=branch%3Amain+event%3Apush'):
            if profile.links.count(link) != 1:
                raise ValueError(f'Missing or duplicate dashboard link: {link}')
    count = len(documents)
    check_readme_template((ROOT / 'docs/readme-template.md').read_text(encoding='utf-8'))
    check_forms(documents)
    for svg in (*ROOT.glob('profile/assets/*.svg'), *ROOT.glob('docs/images/*.svg')):
        if ElementTree.parse(svg).getroot().tag != '{http://www.w3.org/2000/svg}svg':
            raise ValueError(f'{svg.name}: expected an SVG image')
    errors = []
    checked = 0
    for source, doc in documents.items():
        for url in doc.links:
            target = destination(source, url)
            if target is None:
                continue
            checked += 1
            target = target.resolve()
            anchor = unquote(urlsplit(url).fragment)
            if (not target.is_relative_to(ROOT) or not target.exists() or
                    (anchor and target in documents and anchor not in documents[target].anchors)):
                errors.append(f'{source.relative_to(ROOT)}: {unquote(url)}')
    if errors:
        raise SystemExit('Broken references:\n' + '\n'.join(errors))
    print(f'OK: {count} Markdown files, {len(documents) - count} issue YAML files, '
          f'{checked} internal references and profile artwork')


if __name__ == '__main__':
    main()
