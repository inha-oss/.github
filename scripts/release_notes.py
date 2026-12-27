"""Print review-only notes from public main branch commits, including fast-forwards."""

import argparse
import json
import re
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode

PROJECTS = {
    'inha-login-fetcher': 'ci',
    'inha-univ-official-applicaiton': 'public',
    'inha-sugang-timetable-generator': 'deploy',
    'inha-fcc-notifier': 'check',
    'inha-professor-appreciation': 'check',
    '.github': 'validate',
}


# The Flask main branch retains the independent Jekyll project's ancestry.
ARCHIVES = {'inha-professor-appreciation': 'archive/2023-teachers-day'}


def commits(repo, start, end, branch='main'):
    query = urlencode(dict(sha=branch, since=start.isoformat(), until=end.isoformat(), per_page=100))
    pages = subprocess.check_output(['gh', 'api', '--paginate', '--slurp',
                                     f'repos/inha-oss/{repo}/commits?{query}'])
    seen = set()
    for page in json.loads(pages):
        for item in page:
            sha = item['sha']
            if sha in seen or len(item['parents']) > 1:
                continue
            change = item['commit']
            when = datetime.fromisoformat(change['committer']['date'].replace('Z', '+00:00'))
            if start <= when < end:
                seen.add(sha)
                yield sha, change['message'].partition('\n')[0].strip()


GROUPS = {
    '호환성 변경': (),
    '새 기능': ('feat',),
    '수정·성능': ('fix', 'perf', 'revert'),
    '문서': ('docs',),
    '검증·유지보수': ('test', 'ci', 'build', 'chore', 'style', 'refactor'),
    '기타': (),
}


def category(subject):
    prefix = re.match(r'([a-z]+)(?:\([^)]+\))?(!?): ', subject, re.IGNORECASE)
    if prefix:
        if prefix[2]:
            return '호환성 변경'
        for label, types in GROUPS.items():
            if prefix[1].lower() in types:
                return label
    return '기타'


def notes(projects, start, end, *, json_out=None):
    summaries = []
    lines = ['# INHA OSS · 릴리스 노트 초안', '',
             f'UTC {start:%Y-%m-%d %H:%M} 이상 ~ {end:%Y-%m-%d %H:%M} 미만 · main 커밋 기준 · 미게시']
    lines.extend(['', '| 프로젝트 | 변경 | 호환성 변경 | main 검사 |', '| :--- | ---: | ---: | :--- |'])
    details = []
    for repo in projects:
        base = f'https://github.com/inha-oss/{repo}'
        details.extend(['', f'## [{repo}]({base})', ''])
        groups = {label: [] for label in GROUPS}
        changes = []
        archived = {sha for sha, _ in commits(repo, start, end, ARCHIVES[repo])} if repo in ARCHIVES else set()
        for sha, subject in commits(repo, start, end):
            if sha in archived:
                continue
            # Keep markup and mentions inside a single code span, including lone CRs.
            title = ' '.join(subject.replace('`', '′').splitlines()) or '제목 없음'
            label = category(subject)
            groups[label].append(f'- [{sha[:10]}]({base}/commit/{sha}) · `{title}`')
            if json_out:
                changes.append(dict(sha=sha, category=label))
        total = sum(map(len, groups.values()))
        workflow = f'{base}/actions/workflows/{PROJECTS[repo]}.yml?query=branch%3Amain+event%3Apush'
        lines.append(f'| [{repo}]({base}) | {total} | {len(groups["호환성 변경"])} | [확인]({workflow}) |')
        if json_out:
            summaries.append(dict(repo=repo, workflow=workflow, total=total, breaking=len(groups['호환성 변경']),
                                  counts={label: len(items) for label, items in groups.items()}, commits=changes))
        if not total:
            details.append('이 기간의 변경이 없습니다.')
        for label, entries in groups.items():
            if entries:
                details.extend([f'### {label} ({len(entries)})', '', *entries, ''])
    if json_out:
        data = dict(schema=1, branch='main', start=start.isoformat(), end=end.isoformat(),
                    end_exclusive=True, published=False, projects=summaries)
        with json_out.open('w', encoding='utf-8') as output:
            json.dump(data, output, ensure_ascii=False, indent=2)
            output.write('\n')
    lines.extend(details)
    return '\n'.join(lines)


def job_summary(report):
    # GitHub limits each step's summary to 1 MiB, including the final newline.
    if len(report.encode('utf-8')) < 1024 * 1024:
        return report
    overview, _, _ = report.partition('\n## ')
    return overview.rstrip() + '\n\n전체 변경 목록은 `release-notes` 아티팩트의 `notes.md`에서 확인하세요.'


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', choices=['all', *PROJECTS], default='all')
    parser.add_argument('--days', type=int, default=7)
    parser.add_argument('--previous-week', action='store_true')
    parser.add_argument('--json-out', type=Path, help='Write counts and commit IDs without commit messages')
    parser.add_argument('--summary', help='Append a size-limited GitHub Actions step summary')
    args = parser.parse_args()
    if not 1 <= args.days <= 90:
        parser.error('days must be between 1 and 90')
    end = datetime.now(timezone.utc).replace(second=0, microsecond=0)
    if args.previous_week:
        end = (end - timedelta(days=end.weekday())).replace(hour=0, minute=0)
    start = end - timedelta(days=7 if args.previous_week else args.days)
    report = notes(PROJECTS if args.repo == 'all' else [args.repo], start, end, json_out=args.json_out)
    print(report)
    if args.summary:
        with open(args.summary, 'a', encoding='utf-8') as output:
            print(job_summary(report), file=output)
