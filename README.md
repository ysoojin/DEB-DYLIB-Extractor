# DEB to DYLIB Extractor

## 📥 ① [DEB 파일 업로드하기](https://github.com/ysoojin/DEB-DYLIB-Extractor/upload/main/packages)

## ⚙️ ② [Workflow 실행하기](https://github.com/ysoojin/DEB-DYLIB-Extractor/actions/workflows/extract-deb.yml)

## 📦 ③ [추출 결과 다운로드 (Releases)](https://github.com/ysoojin/DEB-DYLIB-Extractor/releases)

### 사용 방법

1. 위 업로드 링크에서 `.deb` 파일을 선택하고 **Commit changes**를 누릅니다.
2. Workflow 링크에서 **Run workflow**를 누릅니다.
3. `deb_path`에 `packages/파일명.deb`를 입력합니다. 예: `packages/example.deb`.
4. PLIST 포함 여부를 선택하고 **Run workflow**를 누릅니다.
5. 성공하면 Releases에 DYLIB, ZIP 및 SHA256SUMS.txt가 게시됩니다.

> 공개 저장소입니다. 재배포 권한이 있는 파일만 업로드하세요.

### 현재 지원 기능

DEB 패키지를 설치하거나 실행하지 않고 DYLIB 및 선택적으로 PLIST를 추출합니다. ZIP 안에 원본 경로를 유지합니다. GitHub Actions에서 실행하므로 Windows 프로그램 설치가 필요하지 않습니다.

Windows GUI/CLI EXE는 현재 이 저장소에서 배포되지 않습니다.
