# Vieworks Data Server

FastMCP를 사용하여 구현한 MCP (Model Context Protocol) 서버입니다. JSONPlaceholder API를 통해 vieworks 데이터를 가져오고 분석할 수 있습니다.

## 기능

### 도구 (Tools)
- **get_vieworks_data**: 1-100 범위의 post ID로 JSONPlaceholder에서 데이터 가져오기

### 프롬프트 (Prompts)
- **vieworks_data_prompt**: 가져온 데이터를 분석용 프롬프트로 포맷팅

## 설치

### 필요한 의존성
```bash
pip install -r requirements.txt
```

또는 개별 설치:
```bash
pip install fastmcp aiohttp
```

### 프로젝트 설정
1. 프로젝트 루트에 `.mcp.json` 파일 생성:
```json
{
  "mcpServers": {
    "vieworks-data-server": {
      "command": "python",
      "args": ["/path/to/your/project/run.py"],
      "env": {
        "PYTHONPATH": "/path/to/your/project"
      }
    }
  }
}
```

2. Claude Code 설정에서 MCP 서버 자동 승인 활성화:
`~/.claude/settings.json`에 다음 추가:
```json
{
  "enableAllProjectMcpServers": true
}
```

## 사용법

### 서버 실행 (테스트용)
```bash
python run.py
```

### Claude Code에서 사용
Claude Code가 자동으로 MCP 서버를 시작하고 관리합니다.

#### MCP 도구 확인
```
/mcp
```

#### 데이터 가져오기
```
vieworks 1번 데이터 가져와줘
```

#### 데이터 분석
```
5번 게시물 분석해줘
```

## API 엔드포인트

이 MCP 서버는 다음 JSONPlaceholder API를 사용합니다:
- `https://jsonplaceholder.typicode.com/posts/{id}` (1-100)

## 파일 구조

```
.
├── run.py                 # 메인 MCP 서버 파일
├── .mcp.json             # MCP 서버 설정
├── requirements.txt      # Python 의존성 목록
├── README.md             # 이 파일
└── claude_desktop_config.json  # Claude Desktop용 설정 (참고용)
```

## 예제

### 도구 사용 예제
```python
# Claude Code에서 자동으로 호출됨
get_vieworks_data(post_id=1)
# 결과: "Title: sunt aut facere...\nBody: quia et suscipit..."
```

### 프롬프트 사용 예제
```python
# Claude Code에서 자동으로 호출됨
vieworks_data_prompt(
    title="Example Title",
    body="Example content",
    post_id=1,
    user_id=1
)
# 결과: 분석용 구조화된 프롬프트 텍스트
```

## 문제 해결

### MCP 서버가 인식되지 않는 경우
1. `.mcp.json` 파일이 프로젝트 루트에 있는지 확인
2. `enableAllProjectMcpServers: true` 설정 확인
3. Claude Code 재시작

### 서버 실행 오류
1. Python 경로가 올바른지 확인
2. 필요한 패키지가 설치되었는지 확인
3. 환경 변수 설정 확인

## 기술 스택

- **FastMCP**: MCP 서버 프레임워크
- **aiohttp**: 비동기 HTTP 클라이언트
- **Python 3.x**: 런타임 환경
- **JSONPlaceholder**: 테스트 데이터 API

## 라이선스

이 프로젝트는 교육 및 테스트 목적으로 만들어졌습니다.