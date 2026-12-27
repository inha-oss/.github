![INHA OSS · Community](docs/images/cover.svg)

# 인하대학교 OSS · 커뮤니티 운영

**운영** · GitHub Community · Python 3.11+ · [README 템플릿](docs/readme-template.md)

[조직 화면](#조직-화면) · [빠른 시작](#빠른-시작) · [42개 계획](#계획안-찾기) · [검증](#검증) · [문의](https://github.com/inha-oss/.github/issues)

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

## 계획안 찾기

**검토용 · 미시행** — 지금 참여하거나 제보하려면 [현행 안내](#빠른-시작)를 따르세요. 아래 번호는 문서 식별자입니다. 앞 번호를 모두 마쳐야 다음 작업을 시작하는 것은 아닙니다.

[지금 할 수 있는 일](docs/organization-review.md#지금-할-수-있는-일) · [선행 조건](docs/organization-review.md#실행-순서와-선행-조건) · [필요 인원](docs/governance.md#처음-운영을-시작하는-경우) · [개발 공수](docs/delivery-roadmap.md#첫-공개에-필요한-시간) · [첫 학기 모의 운영](docs/semester-continuity.md#첫-학기-모의-운영)

| 검토할 일 | 바로가기 |
| :--- | :--- |
| 조직의 기준을 정하고 결정 기록 남기기 | [A·B 운영 01~14](#운영-정책-초안) · [창립 의결서·회의록·승인서](docs/governance.md#결정-기록-양식) |
| 권한과 기존 프로젝트를 안전하게 관리하기 | [설정 변경과 복구](docs/github-access.md#설정-변경과-복구) · [C 전환 15~20](#저장소-전환-계획) · [원본별 판정표](docs/migration-approval.md#원본별-판정표) |
| 홈페이지를 설계하고 검증하기 | [D 설계 21~28](#브랜드와-홈페이지-설계) · [E 기술 29~36](#홈페이지-기술-설계) · [개발 작업표](docs/feature-priorities.md#첫-공개-개발-작업표) |
| 출시·통합·다음 학기 운영을 판단하기 | [F 실행 37~42](#구현출시와-다음-학기-운영-계획) · [출시 판정](docs/launch-operations.md) · [인수 실습](docs/semester-continuity.md#다음-세대로-넘기는-실습) |

## 운영 정책 초안

[문서별 효력과 개정 기준](docs/governance.md#문서의-구성과-효력)을 먼저 확인하세요. 문서 병합은 정관 채택, 학교 승인, 자산 처분이나 GitHub 설정 변경을 뜻하지 않습니다.

| Part A · 조직과 원칙 | 검토할 질문 |
| :--- | :--- |
| 01 [조직 현황 진단과 계획 읽는 법](docs/organization-review.md) | 어디에서 시작하고 같은 규칙은 어느 문서에서 고치나요? |
| 02 [미션·비전·핵심 가치](docs/mission.md) | 첫 학기 성과와 가치 충돌을 어떻게 판단할까요? |
| 03 [참여 대상과 운영진 역할](docs/membership.md) | 회원, 기여자, 운영진은 무엇이 다른가요? |
| 04 [프로젝트 등록·승인·공개·보관](docs/project-policy.md) | 등록과 실제 배포에 각각 어떤 허가가 필요한가요? |
| 05 [정관 및 운영 규정](docs/governance.md) | 누가 투표하고 정족수와 이해충돌을 어떻게 처리하나요? |
| 06 [행동강령 및 분쟁 해결](docs/dispute-resolution.md) | 보호 조치, 소명, 독립 재심은 어떻게 진행하나요? |
| 07 [저작권·지식재산권·AI 활용](docs/ip-and-ai.md) | 무엇을 재사용하고 AI에 제공할 수 있나요? |
| 08 [개인정보 보호](docs/privacy-policy.md) · [보안 및 사고 대응](docs/security-policy.md) | 어떤 정보가 필요하며 유출이나 탈퇴에 어떻게 대응하나요? |

| Part B · 운영 절차 | 검토할 질문 |
| :--- | :--- |
| 09 [GitHub 조직·팀·접근 권한](docs/github-access.md) | 업무별로 무엇을 부여하고 어떻게 회수하나요? |
| 10 [회원 인증·가입·온보딩](docs/onboarding.md) | 공개 기여에서 회원 등록과 첫 작업까지 어떻게 안내하나요? |
| 11 [기여 검토와 활동 인정](docs/contributions.md) | 비공개·비개발 기여와 명부 누락은 어떻게 확인하나요? |
| 12 [졸업·탈퇴·세대교체와 인수인계](docs/succession.md) | 후임이 없거나 인계에 실패하면 누가 무엇을 하나요? |
| 13 [재정·후원·외부 협력](docs/finance.md) | 비용은 누가 승인하고 어떤 후원 조건은 거절하나요? |
| 14 [교육·스터디·멘토링](docs/education.md) | 모집·교육·안전·자료 공개를 어떻게 운영하나요? |

## 저장소 전환 계획

**Part C · 실행 전 검토안** — 현재 서비스의 종료 공지나 저장소 이전·삭제 승인이 아닙니다.

| Part C · 자산 조사와 전환 | 검토할 질문 |
| :--- | :--- |
| 15 [기술·권리·보안 자산 조사](docs/asset-inventory.md) | 기본 브랜치 외에 어떤 자료와 이용 경로를 확인해야 하나요? |
| 16 [홈페이지 기능 수용 범위](docs/homepage-features.md) | 무엇을 새로 설계하고 어떤 기능·데이터는 옮기지 않나요? |
| 17~19 프로젝트별 통합 설계 (내부 검토) | 원본별 권한과 권리 차이는 어떻게 분리하나요? 상세 대장과 설계는 공개하지 않습니다. |
| 20 [백업·이전·검증·삭제 승인](docs/migration-approval.md) | 무엇을 복원해야 하며 언제 전환이나 삭제를 중단하나요? |

## 브랜드와 홈페이지 설계

학생 주도 커뮤니티를 어떻게 소개하고, 가입 없이 첫 기여와 도구 이용을 시작하도록 도울지 검토하는 시안입니다. 현재 조직 프로필이나 운영 중인 서비스를 변경하지 않습니다.

| Part D · 브랜드와 사용자 경험 | 검토할 질문 |
| :--- | :--- |
| 21 [브랜드 정체성과 포지셔닝](docs/brand-strategy.md) | 학교 공식 기관과 어떻게 구별하나요? |
| 22 [심벌과 시각 아이덴티티](docs/visual-identity.md) | ‘이음’ 심벌은 어디에 어떻게 쓰나요? |
| 23 [디자인 시스템](docs/design-system.md) | 두 테마의 색상·글꼴·컴포넌트를 어떻게 통일하나요? |
| 24 [사용자 유형과 핵심 경험](docs/user-journeys.md) | 누가 어떤 일을 마치면 성공인가요? |
| 25 [정보 구조와 사이트맵](docs/site-map.md) | 어떤 주소를 제공하고 기존 주소는 어떻게 유지하나요? |
| 26 [페이지별 기능과 사용자 흐름](docs/page-flows.md) | 정상 동작과 실패 시 대안은 무엇인가요? |
| 27 [반응형 UI·접근성·다크 모드](docs/responsive-accessibility.md) | 모바일과 키보드로 같은 작업이 가능한가요? |
| 28 [콘텐츠 전략과 디자인 프로토타입](docs/content-prototype.md) | 직접 실행하고 콘텐츠 공개 조건을 검토하려면 어떻게 하나요? |

[![INHA OSS 홈페이지 시안의 첫 기여 안내와 공개 프로젝트](docs/images/home-desktop.png)](docs/content-prototype.md)

## 홈페이지 기술 설계

공개 자료는 정적 HTML로 제공하고 시간표 입력은 사용자 기기 안에서만 처리하는 제안입니다. 아래 설계는 홈페이지 개설·서비스 이전·계정 수집을 승인하거나 실제 운영 환경을 구성한 것이 아닙니다.

| Part E · 기술과 인프라 | 검토할 질문 |
| :--- | :--- |
| 29 [기술 스택과 아키텍처](docs/platform-architecture.md) | 왜 정적 사이트부터 시작하고 어떤 경우에 구조를 바꾸나요? |
| 30 [프론트엔드와 컴포넌트](docs/frontend-architecture.md) | 화면과 계산을 어떻게 나누고 취소·부분 결과를 처리하나요? |
| 31 [백엔드와 API](docs/service-contracts.md) | 서버 없이 어디까지 가능하며 별도 API가 필요한 때는 언제인가요? |
| 32 [데이터베이스와 데이터 모델](docs/data-model.md) | 어떤 원고를 공개하고 어떤 정보는 저장하지 않나요? |
| 33 [인증·인가와 계정 관리](docs/identity-access.md) | 기여·회원 자격·저장소 접근·배포 권한은 어떻게 다른가요? |
| 34 [GitHub 연동과 자동화](docs/github-automation.md) | 외부 기여자의 검사와 운영 배포를 어떻게 분리하나요? |
| 35 [인프라·배포와 비용](docs/hosting-costs.md) | 기존 시간표 주소를 유지하면서 운영비와 사용량을 어떻게 관리하나요? |
| 36 [보안·성능·확장성과 장애 대응](docs/platform-reliability.md) | 무엇을 측정하고 장애가 나면 누가 어떻게 복구하나요? |

## 구현·출시와 다음 학기 운영 계획

홈페이지를 열기 전 무엇을 검증하고, 다음 운영진이 어떻게 이어받을지 정리한 제안입니다. **홈페이지 첫 공개, 기존 서비스 대체, 원본 보관·삭제는 별도 결정입니다.** 아래 일정은 착수 승인 후의 예시이며 종료 공지가 아닙니다.

| Part F · 구현과 운영 | 검토할 질문 |
| :--- | :--- |
| 37 [개발 로드맵과 마일스톤](docs/delivery-roadmap.md) | 누가 어떤 증거를 확인해야 다음 단계로 넘어가나요? |
| 38 [기능 우선순위와 첫 기여 과제](docs/feature-priorities.md) | 첫 공개에 꼭 필요한 것과 나중에 할 일은 무엇인가요? |
| 39 [테스트 전략과 품질 보증](docs/quality-assurance.md) | 공개 경로와 시간표 계산을 어떻게 따로 검증하나요? |
| 40 [저장소 이전·통합·폐기 실행 계획](docs/repository-transition.md) | 어떤 의존성을 먼저 풀고 언제 원본을 유지해야 하나요? |
| 41 [정식 출시와 서비스 운영](docs/launch-operations.md) | 첫 게시가 실패하거나 기존 주소가 깨지면 어떻게 대응하나요? |
| 42 [성과 측정과 세대 인수인계](docs/semester-continuity.md) | 참여 기회와 응답률을 어떻게 세고 인수 완료를 어떻게 판단하나요? |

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
