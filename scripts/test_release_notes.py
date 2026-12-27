import json
import unittest
from datetime import datetime, timedelta, timezone
from unittest.mock import patch

from release_notes import notes


class ReleaseNotesTests(unittest.TestCase):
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

    def test_empty_week_is_explicit(self):
        with patch('subprocess.check_output', return_value='[[]]'):
            report = notes(['.github'], datetime(2026, 1, 1), datetime(2026, 1, 8))
        self.assertIn('이 기간의 변경이 없습니다.', report)
