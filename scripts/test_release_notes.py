import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

from release_notes import job_summary, notes


class ReleaseNotesTests(unittest.TestCase):
    def test_summary_byte_limit_counts_korean_and_trailing_newline(self):
        table = '# 초안\n\n| 프로젝트 | 변경 |\n| 게시판 | 1 |'
        prefix = table + '\n\n## 게시판\n'
        room = 1024 * 1024 - 1 - len(prefix.encode())
        exact = prefix + '글' * (room // 3) + 'x' * (room % 3)
        self.assertEqual(job_summary(exact), exact)
        compact = job_summary(exact + 'x')
        self.assertTrue(compact.startswith(table))
        self.assertNotIn('## 게시판', compact)
        self.assertIn('notes.md', compact)
        self.assertLess(len(compact.encode()), 1024 * 1024)

    def test_direct_commits_pagination_duplicate_merge_and_exclusive_end(self):
        start = datetime(2026, 1, 5, tzinfo=timezone.utc)
        end = start + timedelta(days=7)

        def change(key, at=start, parents=1):
            return dict(sha=key * 40, parents=[{}] * parents,
                        commit=dict(committer=dict(date=at.isoformat()), message='fix: `<img>`\nbody'))

        pages = [[change('a'), change('b', parents=2)], [change('a'), change('c'), change('d', end)]]
        with patch('subprocess.check_output', return_value=json.dumps(pages)):
            report = notes(['.github'], start, end)
        self.assertEqual(report.count('/commit/'), 2)
        self.assertIn('/commit/' + 'a' * 40, report)
        self.assertIn('/commit/' + 'c' * 40, report)
        self.assertIn('`fix: ′<img>′`', report)
        self.assertNotIn('body', report)

    def test_breaking_first_and_each_commit_once_even_without_a_prefix(self):
        subjects = ['docs: 도움말', 'feat(app): 조회', 'fix(api)!: 응답 변경', 'fix: 재시도',
                    'CI: 설치', '공지\r### 위조', 'docs: 추가', '']
        with patch('release_notes.commits', return_value=[(f'{i:040x}', s) for i, s in enumerate(subjects)]):
            report = notes(['.github'], datetime(2026, 1, 1), datetime(2026, 1, 8))
        self.assertEqual([line for line in report.splitlines() if line.startswith('### ')], [
            '### 호환성 변경 (1)', '### 새 기능 (1)', '### 수정·성능 (1)', '### 문서 (2)',
            '### 검증·유지보수 (1)', '### 기타 (2)'])
        self.assertLess(report.index('docs: 도움말'), report.index('docs: 추가'))
        self.assertIn('`제목 없음`', report)
        for i in range(len(subjects)):
            self.assertEqual(report.count(f'/commit/{i:040x}'), 1)

    def test_board_excludes_only_shared_archive_commits_not_matching_subjects(self):
        start = datetime(2026, 1, 1, tzinfo=timezone.utc)
        def change(key):
            return dict(sha=key * 40, parents=[{}],
                        commit=dict(committer=dict(date=start.isoformat()), message='feat: 검색'))

        def history(command):
            if 'sha=archive%2F2023-teachers-day' in command[-1]:
                return json.dumps([[change('a'), change('c')]])
            return json.dumps([[change('a'), change('b')]])

        with patch('subprocess.check_output', side_effect=history):
            report = notes(['inha-professor-appreciation'], start, start + timedelta(days=7))
        self.assertIn('| 1 | 0 | [확인]', report)
        self.assertEqual(report.count('/commit/'), 1)
        self.assertIn('/commit/' + 'b' * 40, report)

    def test_empty_week_is_explicit(self):
        with patch('subprocess.check_output', return_value='[[]]'):
            report = notes(['.github'], datetime(2026, 1, 1), datetime(2026, 1, 8))
        self.assertIn('이 기간의 변경이 없습니다.', report)
        self.assertIn('| 0 | 0 | [확인]', report)

    def test_json_and_markdown_share_history_without_publishing_titles_in_json(self):
        start = datetime(2026, 1, 5, tzinfo=timezone.utc)
        end = start + timedelta(days=7)
        archived = ('a' * 40, 'feat: archived')
        live = ('b' * 40, 'feat(api)!: @team <img>')
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / 'notes.json'
            with patch('release_notes.commits', side_effect=[[archived], [archived, live], []]):
                report = notes(['inha-professor-appreciation', '.github'], start, end, json_out=target)
            raw = target.read_text(encoding='utf-8')
        data = json.loads(raw)
        self.assertEqual((data['start'], data['end']), (start.isoformat(), end.isoformat()))
        self.assertTrue(data['end_exclusive'])
        board, empty = data['projects']
        self.assertEqual(board['commits'], [dict(sha=live[0], category='호환성 변경')])
        self.assertEqual(board['counts']['호환성 변경'], 1)
        self.assertEqual((board['total'], board['breaking']), (1, 1))
        self.assertEqual((empty['total'], empty['commits']), (0, []))
        self.assertIn('| 1 | 1 | [확인]', report)
        self.assertIn('@team', report)
        self.assertNotIn('@team', raw)
        self.assertNotIn(archived[0], raw)

    def test_summary_counts_only_each_projects_changes(self):
        records = [[('a' * 40, 'feat(cli)!: output'), ('b' * 40, 'test: CLI')], []]
        with patch('release_notes.commits', side_effect=records):
            report = notes(['inha-login-fetcher', '.github'], datetime(2026, 1, 1), datetime(2026, 1, 8))
        self.assertIn('inha-login-fetcher) | 2 | 1 | [확인](https://github.com/inha-oss/inha-login-fetcher/actions/workflows/ci.yml?', report)
        self.assertIn('.github) | 0 | 0 | [확인](https://github.com/inha-oss/.github/actions/workflows/validate.yml?', report)
