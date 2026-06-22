# 오즈의 마법사 같은 그림 찾기

Streamlit으로 만든 간단한 카드 뒤집기 게임입니다. 제한 시간 안에 같은 그림 카드 쌍을 모두 찾으면 성공합니다.

웹브라우저에서 동작하며 Network 접속 가능합니다.

## 스크린샷

![Start Screen](screenshots/screenshot1.png)

![Game Screen](screenshots/screenshot2.png)

## 실행 방법

필요한 패키지를 설치합니다.

```bash
pip install streamlit
```

앱을 실행합니다.

```bash
streamlit run app.py
```

## 게임 규칙

- 게임 시작 버튼을 누르면 카드가 무작위로 섞입니다.
- 카드 2장을 선택해 같은 이미지인지 확인합니다.
- 같은 이미지면 점수가 올라가고 카드가 열린 상태로 유지됩니다.
- 다른 이미지면 toast 메시지가 표시되고 카드가 다시 닫힙니다.
- 제한 시간 안에 모든 쌍을 맞추면 성공입니다.

## 주요 설정

`app.py` 상단에서 게임 설정을 바꿀 수 있습니다.

```python
PAIR_COUNT = 6
CARD_COUNT = PAIR_COUNT * 2
TIME_LIMIT = 30
CARD_SIZE = 180
```

- `PAIR_COUNT`: 이미지 쌍 개수
- `CARD_COUNT`: 전체 카드 개수
- `TIME_LIMIT`: 제한 시간, 초 단위
- `CARD_SIZE`: 카드 이미지와 버튼 크기

## 이미지 추가 방법

1. `images` 폴더에 새 이미지를 넣습니다.
2. `start_game()` 함수의 `cards` 목록에 같은 카드를 2개 추가합니다.
3. `PAIR_COUNT` 값을 전체 쌍 개수에 맞게 수정합니다.

예시:

```python
{"name": "도로시", "image": "images/dorothy.png"},
{"name": "도로시", "image": "images/dorothy.png"},
```

`name` 값이 같은 카드끼리 한 쌍으로 판정됩니다.

## 파일 구조

images 폴더를 만들어 이미지파일을 넣어주세요.

```text
.
├── app.py
├── README.md
└── images/
    ├── card_back.png
    ├── fail_screen.png
    ├── lion.png
    ├── scarecrow.png
    ├── start_screen.png
    ├── success_screen.png
    └── tinman.png
```
