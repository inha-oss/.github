![인하대학교 OSS · 코드를 나누고, 가능성을 더하다](https://raw.githubusercontent.com/inha-oss/.github/main/profile/assets/banner.svg)

인하대학교 학생들이 수업과 동아리, 개인 프로젝트에서 만난 문제를 함께 풀어가는 곳입니다.  
전공이나 개발 경험에 관계없이 기획, 디자인, 문서, 테스트로도 참여할 수 있습니다.

<p>
  <a href="https://github.com/inha-oss/.github/issues/new?template=join.yml"><img src="https://raw.githubusercontent.com/inha-oss/.github/main/profile/assets/join.svg" width="160" alt="조직 참여하기" /></a>
  <a href="https://github.com/inha-oss/.github/issues/new?template=collaboration.yml"><img src="https://raw.githubusercontent.com/inha-oss/.github/main/profile/assets/collaborate.svg" width="160" alt="협업 제안하기" /></a>
  <a href="https://github.com/orgs/inha-oss/repositories"><img src="https://raw.githubusercontent.com/inha-oss/.github/main/profile/assets/repositories.svg" width="160" alt="저장소 둘러보기" /></a>
  <a href="https://oss.inha.ac.kr/"><img src="https://raw.githubusercontent.com/inha-oss/.github/main/profile/assets/homepage.svg" width="160" alt="학교 OSS 홈페이지" /></a>
</p>

## 어디서 시작할까요?

- **처음 오셨다면** [참여 요청](https://github.com/inha-oss/.github/issues/new?template=join.yml)에 간단한 소개만 남겨주세요. 관리자가 확인한 후 이슈를 작성한 계정으로 초대를 안내합니다. 프로젝트를 미리 정할 필요는 없습니다.
- **동료를 찾고 있다면** [협업 제안](https://github.com/inha-oss/.github/issues/new?template=collaboration.yml)에 만들고 싶은 것과 필요한 도움을 적어주세요.
- **진행 중인 일에 합류하려면** [열린 협업 제안](https://github.com/inha-oss/.github/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22help%20wanted%22)에서 관심 있는 글에 댓글을 남겨주세요. [참여 댓글 예시](https://github.com/inha-oss/.github/blob/main/docs/community-replies.md#학우의-참여-댓글)

> 이슈와 댓글은 공개됩니다. 학번, 연락처, 비밀번호, 증빙 자료는 올리지 마세요.

## 프로젝트 둘러보기

- **[계정 확인 모듈](https://github.com/inha-oss/inha-login-fetcher) · 개발** — 학교 계정 확인용 Python 라이브러리와 CLI입니다. 실제 계정 연동은 검증 전이며 재학 증명용이 아닙니다.
- **[조직 안내](https://github.com/inha-oss/.github) · 운영** — 참여 신청과 협업 모집을 받고 공통 기여 안내를 관리합니다.
- **[Android 앱 공개본](https://github.com/inha-oss/inha-univ-official-applicaiton) · 참고용 포크** — 학교 앱의 공개된 소스 일부로 현재 배포본과 다를 수 있습니다.

- **[수강 시간표 생성기](https://inha-oss.github.io/inha-sugang-timetable-generator/) · 운영** — 학점과 시간에 맞는 조합을 비교하세요. [소스와 사용 방법](https://github.com/inha-oss/inha-sugang-timetable-generator) · 수강신청 전 학교의 해당 학기 시간표를 확인하세요.

### 정비 중인 프로젝트와 행사 기록
- [인하마루 알리미](https://github.com/inha-oss/inha-fcc-notifier) — 미래융합대학 카페 소식을 보여주는 Chrome 확장 프로그램
- [교수님께 감사 한마디](https://github.com/inha-oss/inha-professor-appreciation) — 스승의 날 메시지 카드 서비스
- [2023 스승의 날](https://github.com/inha-oss/2023_teacher-s_day) — 종료된 미래융합대학 행사 기록 보존

코드 정비가 서비스 재개나 행사 접수를 뜻하지는 않습니다. [운영 기준과 사용 조건](https://github.com/inha-oss/.github/blob/main/docs/project-lifecycle.md)을 확인한 뒤 [개선 의견](https://github.com/inha-oss/.github/issues/new?template=feature_request.yml)을 남겨주세요.

## 품질 현황

배지를 누르면 각 저장소의 `main` 푸시 검사와 보고서를 볼 수 있습니다. 배지는 최근 실행 기준이며 배포나 실서비스 가용성을 뜻하지 않습니다.

| 프로젝트 | 자동 검사 | 검증 범위 |
| :--- | :--- | :--- |
| [시간표 생성기](https://github.com/inha-oss/inha-sugang-timetable-generator) | [![시간표 생성기 main 검사](https://github.com/inha-oss/inha-sugang-timetable-generator/actions/workflows/deploy.yml/badge.svg?branch=main&event=push)](https://github.com/inha-oss/inha-sugang-timetable-generator/actions/workflows/deploy.yml?query=branch%3Amain+event%3Apush) | 검색·조합·모바일 브라우저 · [서비스](https://inha-oss.github.io/inha-sugang-timetable-generator/) |
| [인하마루 알리미](https://github.com/inha-oss/inha-fcc-notifier) | [![인하마루 알리미 main 검사](https://github.com/inha-oss/inha-fcc-notifier/actions/workflows/check.yml/badge.svg?branch=main&event=push)](https://github.com/inha-oss/inha-fcc-notifier/actions/workflows/check.yml?query=branch%3Amain+event%3Apush) | 팝업·설치 ZIP · 실제 카페 제외 |
| [감사 메시지](https://github.com/inha-oss/inha-professor-appreciation) | [![감사 메시지 main 검사](https://github.com/inha-oss/inha-professor-appreciation/actions/workflows/check.yml/badge.svg?branch=main&event=push)](https://github.com/inha-oss/inha-professor-appreciation/actions/workflows/check.yml?query=branch%3Amain+event%3Apush) | 서버·임시 DB·키보드 탐색 |
| [2023 스승의 날](https://github.com/inha-oss/2023_teacher-s_day) | [![2023 스승의 날 main 검사](https://github.com/inha-oss/2023_teacher-s_day/actions/workflows/jekyll.yml/badge.svg?branch=main&event=push)](https://github.com/inha-oss/2023_teacher-s_day/actions/workflows/jekyll.yml?query=branch%3Amain+event%3Apush) | 공개 편지·검색·스크립트 없는 열람 |
| [계정 확인 모듈](https://github.com/inha-oss/inha-login-fetcher) | [![계정 확인 모듈 main 검사](https://github.com/inha-oss/inha-login-fetcher/actions/workflows/ci.yml/badge.svg?branch=main&event=push)](https://github.com/inha-oss/inha-login-fetcher/actions/workflows/ci.yml?query=branch%3Amain+event%3Apush) | 합성 인증·로컬 HTTPS·배포 파일 · 실제 로그인 제외 |
| [Android 공개본](https://github.com/inha-oss/inha-univ-official-applicaiton) | [![Android 공개본 main 검사](https://github.com/inha-oss/inha-univ-official-applicaiton/actions/workflows/public.yml/badge.svg?branch=main&event=push)](https://github.com/inha-oss/inha-univ-official-applicaiton/actions/workflows/public.yml?query=branch%3Amain+event%3Apush) | 변환기·JAR·오류 안내 · 전체 APK 제외 |
| [조직 안내](https://github.com/inha-oss/.github) | [![조직 안내 main 검사](https://github.com/inha-oss/.github/actions/workflows/validate.yml/badge.svg?branch=main&event=push)](https://github.com/inha-oss/.github/actions/workflows/validate.yml?query=branch%3Amain+event%3Apush) | 문서·이슈 양식·README 템플릿 |

[릴리스 노트 초안](https://github.com/inha-oss/.github/actions/workflows/release-notes.yml) · [검사 기준](https://github.com/inha-oss/.github/blob/main/docs/development-guide.md) · [배포와 복구](https://github.com/inha-oss/.github/blob/main/docs/release-policy.md)

## 참여와 지원

[첫 기여 안내](https://github.com/inha-oss/.github/blob/main/CONTRIBUTING.md) · [질문과 오류 접수](https://github.com/inha-oss/.github/blob/main/SUPPORT.md) · [행동 강령](https://github.com/inha-oss/.github/blob/main/CODE_OF_CONDUCT.md) · [보안 제보 안내](https://github.com/inha-oss/.github/blob/main/SECURITY.md)

### 작업하다 막힐 때 꺼내 보는 자료

| 자료 | 필요할 때 |
| :--- | :--- |
| [Pro Git · 한국어](https://git-scm.com/book/ko/v2) | Git 기본 개념부터 브랜치와 협업 흐름까지 차근차근 확인하기 |
| [GitHub 시작 안내](https://docs.github.com/ko/get-started/start-your-journey/git-and-github-learning-resources) | GitHub 사용법과 학습 자료 찾아보기 |
| [Pull Request 만들기](https://docs.github.com/ko/pull-requests/how-tos/create-pull-requests/creating-a-pull-request) | 내 변경 내용을 동료에게 검토 요청하기 |
| [Learn Git Branching · 한국어](https://learngitbranching.js.org/?locale=ko) | 브랜치와 커밋의 움직임을 화면으로 보며 연습하기 |

<details>
<summary><strong>자주 쓰는 Git 명령어 · 처음 설정부터 첫 Pull Request까지</strong></summary>

<br />

**처음 한 번 설정하기**

[Git을 설치](https://git-scm.com/downloads)한 뒤 커밋에 공개할 이름과 이메일을 설정하세요. [GitHub 이메일 설정](https://github.com/settings/emails)에서 제공하는 비공개용 주소를 사용할 수 있습니다.

```sh
# 커밋에 기록할 작성자 정보
git config --global user.name "Hong Gildong"
git config --global user.email "your-address@example.com"
```

**저장소 가져오고 작업 브랜치 만들기**

아래 주소와 폴더 이름은 실제 작업할 저장소로 바꿔주세요. 푸시 권한이 없으면 GitHub에서 저장소를 포크하고 자신의 포크 주소를 사용합니다.

```sh
git clone https://github.com/OWNER/REPOSITORY.git
cd REPOSITORY
git switch -c feature/my-work
```

**변경 확인하고 커밋하기**

```sh
# 작업 상태와 수정 내용 확인
git status
git diff

# 커밋할 파일을 지정하고 저장
git add README.md
git diff --staged
git commit -m "작업 내용 요약"

# 내 브랜치를 GitHub에 올리기
git push -u origin feature/my-work
```

`README.md`는 실제 수정한 파일 이름으로 바꾸고, 커밋 메시지는 해당 저장소의 규칙을 따라주세요. 푸시 후 GitHub에서 Pull Request를 열어 변경 내용과 확인한 결과를 공유합니다.

**동료의 변경 가져오기**

작업 내용을 먼저 커밋하고 실행하세요. 기본 브랜치 이름이 `main`이 아닌 저장소에서는 해당 이름으로 바꿔주세요.

```sh
git switch main
git pull --ff-only
git switch feature/my-work
git merge main
```

충돌이 나면 `git status`로 파일을 확인하고, 동료와 변경 내용을 맞춘 뒤 해결합니다.

**상태와 기록 빠르게 확인하기**

| 명령어 | 용도 |
| :--- | :--- |
| `git status` | 현재 브랜치와 수정 파일 확인 |
| `git diff` | 아직 스테이징하지 않은 변경 확인 |
| `git diff --staged` | 커밋에 포함할 변경 확인 |
| `git log --oneline -10` | 최근 커밋 10개 확인 |
| `git branch` | 로컬 브랜치 목록 확인 |
| `git remote -v` | 연결된 원격 저장소 주소 확인 |
| `git help 명령어` | 해당 명령어의 도움말 확인 |

</details>

