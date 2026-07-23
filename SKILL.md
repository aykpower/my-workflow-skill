---
name: my-workflow-skill
description: Create a visually clear education results report and email draft from an Excel workbook containing course details, attendance, satisfaction results, and the previous year's average satisfaction score. Use when preparing, analyzing, reviewing, or emailing education outcome reports.
---

# 교육 결과보고 자동화

**한 줄 설명:** 익명화된 교육 운영·만족도 엑셀에서 결과보고서와 검토용 이메일 초안을 만든다.

## 사용 시점

교육 종료 후 결과를 정리하거나 전년도 만족도 평균과 비교해 보고할 때 사용한다.

## 입력

1. `.xlsx` 파일 1개를 받는다. 시트·열·값 규칙은 [references/input-schema.md](references/input-schema.md)를 읽는다.
2. 필수 입력은 교육명, 일정, 교육강사, 장소, 참석인원, 교육커리큘럼, 전년도만족도평균, 만족도점수다.
3. 선택 입력은 보고 대상, 발송 방식, 담당자의 수정 의견이다. 없으면 수신자는 `수신자 확인 필요`로 남긴다.
4. 실제 이름, 이메일, 연락처, 사번, 부서별 개인 응답, 고객명, 계약·재무·사업 정보는 받지 않는다. 교육명도 민감하면 일반화한 명칭으로 바꾼다.

## 실행

1. 필수 시트와 열, 1~5점 척도, 전년도 비교 가능 여부를 점검한다. 누락·상이한 척도·집계 기준 차이가 있으면 보고서 작성 전에 질문한다.
2. 아래 명령으로 요약값을 생성한다. `mock-data/sample-input.xlsx`는 재실행 가능한 익명 예시다.

   ```powershell
   python scripts/analyze_training.py <입력파일.xlsx> --output satisfaction_summary.json
   ```

3. [assets/report-template.md](assets/report-template.md)를 사용해 교육 개요, 커리큘럼, 만족도 평균, 전년 대비, 운영 평가 초안을 작성한다.
4. 현재·전년도 평균은 같은 5점 척도에서만 비교한다. 증감은 `현재 평균 - 전년도 평균`으로 표시한다.
5. 좋았던 점·보완할 점·추후 운영방안은 근거를 붙인 **자동 초안**으로 표시한다. 근거가 부족하면 `담당자 확인 필요`로 쓴다.
6. 결과보고서와 이메일 초안을 별도 파일로 저장한다. 이메일은 초안만 만들고 발송하지 않는다.

## 결과물

- `교육_결과보고서.md` — 제목, 운영 개요, 커리큘럼, 만족도 비교, 자동 초안, 검토 안내
- `발송용_이메일_초안.md` — 제목, 핵심 수치, 검토 요청, 첨부 안내
- `satisfaction_summary.json` — 응답수, 현재·전년도 평균, 전년 대비 증감

사용자가 Word 또는 PDF 형식을 요청하면 위 내용을 그 형식으로 변환하되, 같은 검토·보안 규칙을 유지한다.

## 사람 검토

- 만족도 응답의 집계 범위와 전년도 비교 기준
- 자동 생성된 해석·운영방안의 사실성 및 적절성
- 보고서 문구, 수신자, 첨부 파일, 최종 발송 승인

## 금지

- 실제 개인정보·고객정보·회사 기밀을 Skill 폴더, mock-data, 출력 예시, 로그에 저장하지 않는다.
- 개인별 응답·식별자·자유서술 원문을 보고서나 이메일에 노출하지 않는다.
- 근거 없는 성과·원인·운영 결론을 사실처럼 쓰지 않는다.
- 사람 승인 없이 이메일을 발송하지 않는다.
