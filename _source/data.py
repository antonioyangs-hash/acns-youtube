# -*- coding: utf-8 -*-
"""youtube.acns.co.kr 영상 목록 원고. page = solutions.acns.co.kr/videos/ 의 글 페이지 이름"""
GROUPS = [
 ("grade", "문서 등급과 공개 여부, 누가 정할까", "N2SF 등급 분류 · 정보공개 · 공공 AI", [
  ("3Op7HCvPX78", "N2SF C·S·O 문서등급을 AI가 추천한다면?", 71, "n2sf-grade-recommendation"),
  ("Gz_vCYUQnaI", "정보공개 문서에서 가릴 것만 찾는 방법", 70, "information-disclosure-masking"),
  ("FQAXP0lYx1s", "공공 AI가 자동으로 결정하면 안 되는 이유", 68, None),
  ("OixH977TAzI", "공공 AI의 최종 책임은 누구에게 있을까?", 70, None)]),
 ("find", "문서 속 개인정보, 어떻게 찾을까", "정규식 한계 · 스캔문서 · 문장 속 민감정보", [
  ("-TbqDFUgGLY", "주민번호만 찾는 개인정보 탐지의 한계", 70, "context-privacy-detection"),
  ("od90iB2PIdw", "스캔문서와 신분증 속 개인정보도 찾을 수 있을까?", 68, "scanned-id-privacy"),
  ("SjX0FIv8N3I", "번호가 없어도 개인정보일 수 있습니다", 70, None),
  ("49ZfZba9mVw", "개인정보 사고가 나기 전에 막을 수 있을까?", 74, None)]),
 ("mask", "보여 줄 것만 보여 주려면", "화면 · 인쇄 · 파일 출력 마스킹", [
  ("e7UtyQR0fZ8", "개인정보는 저장보다 출력 순간이 위험합니다", 69, "print-screen-privacy"),
  ("W1iJQQuqQak", "개인정보를 가리려고 사본을 더 만들고 있습니까?", 74, "masking-without-copies"),
  ("WPJBCzE3XBw", "문서를 볼 권한과 개인정보를 볼 권한은 다릅니다", 70, None),
  ("SsezYUPAPiE", "개인정보 보호를 나중에 붙이지 마세요", 71, None)]),
 ("ai", "AI를 업무에 쓰기 전에", "생성형 AI · RAG · 클라우드", [
  ("QqfV1uxdmq0", "AI에 문서를 넣기 전에 먼저 보호하는 방법", 71, "rag-privacy-check"),
  ("VXEKRrg2UDs", "AI 학습데이터에 개인정보가 들어가도 될까?", 71, None),
  ("vB4Uo-5Hbzs", "클라우드로 문서를 보내기 전 확인해야 할 것", 71, None),
  ("j3rT_Ry6ddw", "AI에서 정확도만큼 중요한 것, 판단 기록", 72, None)]),
 ("log", "나중에 설명할 수 있으려면", "열람 이력 · 워터마크 · 점검 증적", [
  ("ATvzbO8qyR0", "문서가 나간 뒤 누가 봤는지 알 수 있습니까?", 72, "document-usage-tracking"),
  ("ZuWCKnHWdnY", "개인정보를 보호했다는 사실을 증명할 수 있습니까?", 72, None),
  ("r2XHxbtCTjE", "ISMS-P 심사 때 증적을 다시 만들고 있습니까?", 73, None),
  ("S-0CyItkgKA", "개인정보 보호는 담당자만의 책임이 아닙니다", 70, None)]),
]
PRODUCTS = [
 ("ual9mIrQ25c", "Docu Check-i", "파일을 열지 않고 오류·손상 검사", 110, "docu-check-i"),
 ("u0m5uPUuM5I", "Docu Conversion", "한글·오피스 문서를 PDF로 대량 변환", 112, "docu-conversion"),
 ("vu0vbZMwDRI", "Docu Viewer", "설치 없이 웹에서 PDF 열람", 110, "docu-viewer"),
 ("UiLHA1WI9TE", "Docu Braille", "웹·첨부문서를 전자점자로 자동 변환", 112, "docu-braille"),
 ("xHRpCW2hw0Q", "Docu AD", "원본은 그대로, 개인정보만 가리기", 113, "docu-ad"),
 ("SVgqxWaESzw", "Docu Filter", "AI가 읽기 좋게 문서 구조 추출", 112, "docu-filter"),
 ("ZZnAr67Zk0c", "Docu AI", "업무정보 보안등급 자동 추천", 103, "docu-ai"),
 ("O3eC6MexWQQ", "Docu R2", "고지서·증명서 대량 발급과 보안", 46, "docu-r2"),
]
