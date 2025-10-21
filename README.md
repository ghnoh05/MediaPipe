# 🧠 MediaPipe 실습 프로젝트

이 저장소는 **MediaPipe를 활용한 실시간 영상 처리 실습 예제**입니다.  
손 인식(Hand Detection)과 셀피 배경 분리(Selfie Segmentation) 기능을 중심으로 구성되어 있습니다.

---

## 📂 파일 구성

| 파일명 | 설명 |
|--------|------|
| `hand.mp4` | 테스트용 예제 영상 파일입니다. |
| `face.mp4` | 테스트용 예제 영상 파일입니다. |
| `hand_detector.py` | 로컬 카메라 또는 동영상 파일(`hand.mp4`)을 사용하여 **손 랜드마크(landmarks)** 를 탐지하고 시각화하는 예제입니다. |
| `face_detector.py` | 로컬 카메라 또는 동영상 파일(`face.mp4`)을 사용하여 **얼굴 랜드마크(landmarks)** 를 탐지하고 시각화하는 예제입니다. |
| `hand_detector_youtube.py` | **YouTube 영상 스트림**을 가져와 실시간으로 손을 감지하는 예제입니다. `yt_dlp` 라이브러리를 활용해 OpenCV가 직접 재생 가능한 mp4 스트림을 추출합니다. |
| `face_detector_youtube.py` | **YouTube 영상 스트림**을 가져와 실시간으로 얼굴을 감지하는 예제입니다. `yt_dlp` 라이브러리를 활용해 OpenCV가 직접 재생 가능한 mp4 스트림을 추출합니다. |
| `selfie_segmentation.py` | **Mediapipe SelfieSegmentation**을 사용하여 사람의 전경과 배경을 분리하고, 배경을 블러 처리하는 예제입니다. |

---

## ⚙️ 주요 기술 스택

- **Python 3.8+**
- **OpenCV** — 실시간 영상 입력 및 시각화
- **MediaPipe** — 손/얼굴 인식, 배경 분리 등 ML 기반 시각 처리
- **NumPy** — 배열 및 마스크 연산
- **yt_dlp** — YouTube 영상 스트림 추출

---
