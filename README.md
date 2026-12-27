![INHA OSS · Community](docs/images/cover.svg)

# 인하대학교 OSS · 커뮤니티 운영

**운영** · GitHub Community · Python 3.11+ · [README 템플릿](docs/readme-template.md)

[조직 화면](#조직-화면) · [빠른 시작](#빠른-시작) · [검증](#검증) · [문의](https://github.com/inha-oss/.github/issues)

[전체 프로젝트 품질 현황](profile/README.md#품질-현황) · [주간 릴리스 노트 초안](https://github.com/inha-oss/.github/actions/workflows/release-notes.yml)

[조직 첫 화면](https://github.com/inha-oss)에 표시되는 소개와 인하대학교 OSS 프로젝트의 기본 협업 규칙을 관리합니다. 학생들의 프로젝트는 [저장소별 상태 안내](profile/README.md#프로젝트-둘러보기)에서 확인하세요.

**[조직 참여 요청](https://github.com/inha-oss/.github/issues/new?template=join.yml) · [협업 제안](https://github.com/inha-oss/.github/issues/new?template=collaboration.yml) · [질문과 오류 접수](SUPPORT.md) · [학교 OSS 홈페이지](https://oss.inha.ac.kr/)**

## 조직 화면

[![인하대학교 OSS 조직 프로필 배너](profile/assets/banner.svg)](https://github.com/inha-oss)

## 빠른 시작

| 하려는 일 | 읽을 자료 |
| :--- | :--- |
| 처음 참여하거나 동료에게 답하기 | [기여 방법](CONTRIBUTING.md) · [댓글과 관리자 답변 예시](docs/community-replies.md) |
| 프로젝트를 시작하고 리뷰하기 | [README 작성과 개발 규칙](docs/development-guide.md) · [PR 양식](.github/PULL_REQUEST_TEMPLATE.md) |
| 담당자 인계, 보관, 운영 재개 | [프로젝트 상태와 라이선스](docs/project-lifecycle.md) · [릴리스 절차](docs/release-policy.md) |
| 불편한 일을 겪었거나 민감한 문제를 발견한 경우 | [행동 강령](CODE_OF_CONDUCT.md) · [보안 제보](SECURITY.md) |
| 새 서비스의 정보 처리 기준 검토하기 (미시행 초안) | [개인정보 보호](docs/privacy-policy.md) · [보안 및 사고 대응](docs/security-policy.md) |

## 조직 안내 수정하기

- **프로필**: [profile/README.md](profile/README.md)와 [SVG 이미지](profile/assets)를 함께 관리합니다. 조직 화면에서는 이 저장소의 `main`을 가리키는 절대 주소를 사용합니다. 새 이미지는 병합 전에는 해당 주소에서 보이지 않으므로 로컬 파일로도 확인하세요.
- **변경 영향**: 이 저장소는 [GitHub 기본 커뮤니티 파일](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file)을 제공합니다. 자체 파일이 없는 프로젝트에 기여 안내, 행동 강령, 지원·보안 정책, PR 양식이 표시될 수 있습니다. 각 프로젝트에 명시된 규칙을 우선합니다.
- **이슈**: 프로젝트에 자체 `ISSUE_TEMPLATE` 파일이나 설정이 없으면 [공통 양식과 선택 화면](.github/ISSUE_TEMPLATE)이 통째로 적용될 수 있습니다. 프로젝트에서 조직 가입 양식을 제외하려면 해당 프로젝트에 필요한 양식과 설정을 구성하세요. `help wanted`, `bug`, `enhancement` 라벨은 사용하는 저장소에 있어야 합니다.

## 검증

[uv](https://docs.astral.sh/uv/getting-started/installation/)를 설치한 뒤 저장소 루트에서 실행합니다. 첫 실행에는 패키지와 양식 스키마를 내려받을 인터넷 연결이 필요합니다.

```sh
uv run scripts/validate.py
```

PR과 `main`·`renewal/` 브랜치 변경 시 [GitHub Actions](.github/workflows/validate.yml)에서도 같은 검사를 실행합니다. Markdown의 저장소 내부 링크·제목, 복사용 README 템플릿의 바로가기와 참조 경로, 프로필 이미지, 이슈 양식과 선택 화면을 검사합니다. 외부 웹사이트의 응답, GitHub 설정, 실제 렌더링은 검사하지 않습니다.

이 저장소의 워크플로는 읽기 전용 권한을 명시합니다. 외부 액션과 외부 재사용 워크플로는 전체 커밋 SHA로 고정해야 검사를 통과합니다. 로컬 참조(`./`)는 제외합니다.
마지막으로 좁은 화면과 넓은 화면에서 배너 문구와 버튼을 확인하고, GitHub의 양식 미리보기에서 필수 표시와 링크 목적지를 살펴보세요. 점검용 공개 이슈나 실제 개인정보는 필요하지 않습니다.
