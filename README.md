# DEB to DYLIB Extractor v1.0.0

Windows용 DEB 파일 추출 도구입니다. 패키지를 설치하거나 실행하지 않고 DYLIB, PLIST 및 선택한 Bundle 리소스를 추출합니다. Rootful, Rootless, RootHide 경로를 보존합니다.

## 사용 방법

Releases에서 Windows x64 GUI 또는 CLI를 다운로드하세요. GUI에서 DEB 파일을 선택하거나 끌어 놓고 저장 폴더와 옵션을 선택한 후 추출 시작을 누르세요.

## 소스 실행

Python 3.12 권장.

```sh
python -m pip install -r requirements.txt
python app.py
python extractor.py package.deb -o output
python -m unittest discover -s tests -v
```

GitHub Actions에서 Windows EXE를 빌드하고 테스트하며 SHA256 체크섬을 생성합니다. v* 태그를 푸시하면 릴리스를 게시합니다.

이 도구는 패키지를 추출만 하며 실행하거나 복호화하지 않습니다. 신뢰할 수 없는 바이너리는 실행하지 마세요.
