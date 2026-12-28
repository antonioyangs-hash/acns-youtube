# youtube.acns.co.kr 영상 안내

(주)에이씨엔에스 유튜브 채널(@acns123)의 영상을 업무 질문별로 찾는 한 쪽짜리 안내 사이트

- `index.html`: 영상 안내 첫 화면(생성 결과, 직접 수정하지 않음)
- `go/`: 유튜브 채널로 바로 이동하는 짧은 주소 https://youtube.acns.co.kr/go/
- `404.html`: 없는 주소는 첫 화면으로 이동
- `_source/data.py`: 영상 묶음과 제목. 수정 후 `python3 _source/build.py`
- `_source/latest.json`: 새 영상 목록. 매일 13:40 KST에 `refresh.yml`이 유튜브 공개 목록으로 갱신
- 영상별 글 페이지는 https://solutions.acns.co.kr/videos/ (저장소 acns-solutions)
- `google4de6fe15c2c0f028.html`(구글 소유 확인), `99955c….txt`(IndexNow 키): 삭제 금지
- 방문 통계: GA4 `G-CKT65QMS1H`, `assets/stats.js`
- GitHub Pages(main 브랜치 루트) + CNAME, DNS(예스닉): 호스트 `youtube`, CNAME, 값 `antonioyangs-hash.github.io`
