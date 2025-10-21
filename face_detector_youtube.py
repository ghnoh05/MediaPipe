#!/usr/bin/env python
# -*- coding: utf-8 -*-

import cv2
import mediapipe as mp
import yt_dlp

# =========================================
# 🎬 YouTube 스트림 URL 추출 함수
# =========================================
def get_youtube_stream(url):
    """
    YouTube 링크로부터 OpenCV에서 재생 가능한 mp4 스트림 URL을 추출
    """
    ydl_opts = {
        'quiet': True,                # 불필요한 로그 제거
        'format': 'best[ext=mp4]/best' # mp4 형식 우선 선택
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        return info['url']


# =========================================
# 📺 YouTube 주소 입력
# =========================================
youtube_url = "https://www.youtube.com/shorts/PWGWHPTTJ80?feature=share"

print("⏳ YouTube 스트림 URL을 가져오는 중...")
video_stream_url = get_youtube_stream(youtube_url)
print("✅ 스트림 URL 추출 완료")

# =========================================
# 🧠 Mediapipe Face Detection 초기화
# =========================================
mp_face = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

face_detection = mp_face.FaceDetection(
    model_selection=0,            # 0: 근거리, 1: 원거리
    min_detection_confidence=0.5  # 탐지 신뢰도
)

# =========================================
# 📸 YouTube 영상 열기
# =========================================
cap = cv2.VideoCapture(video_stream_url)

if not cap.isOpened():
    print("❌ YouTube 영상을 열 수 없습니다.")
    exit()

print("📷 YouTube 얼굴 감지 시작 — ESC를 눌러 종료합니다.")

# =========================================
# 🔁 스트리밍 루프
# =========================================
while cap.isOpened():
    success, image = cap.read()
    if not success:
        print("⚠️ 영상 스트림이 끝났거나 프레임을 읽지 못했습니다.")
        break

    # 좌우 반전 (셀카 뷰)
    image = cv2.flip(image, 1)

    # BGR → RGB 변환
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # 얼굴 감지 수행
    results = face_detection.process(image_rgb)

    # 🧍 얼굴 감지 결과 표시
    if results.detections:
        for detection in results.detections:
            mp_drawing.draw_detection(image, detection)

    # 결과 표시
    cv2.imshow('🙂 MediaPipe Face Detector (YouTube)', image)

    # ESC 키로 종료
    if cv2.waitKey(5) & 0xFF == 27:
        print("👋 종료합니다.")
        break

# =========================================
# 🔚 종료 처리
# =========================================
cap.release()
cv2.destroyAllWindows()
