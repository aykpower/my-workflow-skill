#!/usr/bin/env python3
"""교육 결과보고용 만족도 요약을 생성한다. 익명·집계 데이터만 사용한다."""
import argparse
import json
from pathlib import Path

from openpyxl import load_workbook

REQUIRED_INFO = ["교육명", "일정", "교육강사", "장소", "참석인원", "교육커리큘럼", "전년도만족도평균"]

def rows_by_header(sheet):
    headers = [cell.value for cell in next(sheet.iter_rows(min_row=1, max_row=1))]
    if any(header is None for header in headers):
        raise ValueError(f"'{sheet.title}' 시트의 첫 행에는 빈 열 이름이 있으면 안 됩니다.")
    return [dict(zip(headers, row)) for row in sheet.iter_rows(min_row=2, values_only=True)]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input_xlsx", type=Path)
    parser.add_argument("--output", type=Path, default=Path("satisfaction_summary.json"))
    args = parser.parse_args()
    workbook = load_workbook(args.input_xlsx, data_only=True)
    if "교육정보" not in workbook.sheetnames or "만족도" not in workbook.sheetnames:
        raise ValueError("'교육정보'와 '만족도' 시트가 필요합니다.")
    info_rows = rows_by_header(workbook["교육정보"])
    if not info_rows:
        raise ValueError("교육정보 시트에 데이터 행이 필요합니다.")
    info = info_rows[0]
    missing = [key for key in REQUIRED_INFO if info.get(key) in (None, "")]
    if missing:
        raise ValueError("필수 교육정보 누락: " + ", ".join(missing))
    satisfaction_sheet = workbook["만족도"]
    satisfaction_headers = [cell.value for cell in satisfaction_sheet[1]]
    if "만족도점수" not in satisfaction_headers:
        raise ValueError("만족도 시트에 '만족도점수' 열이 필요합니다.")
    response_rows = rows_by_header(satisfaction_sheet)
    scores = [row.get("만족도점수") for row in response_rows if isinstance(row.get("만족도점수"), (int, float)) and not isinstance(row.get("만족도점수"), bool)]
    if not scores:
        raise ValueError("유효한 만족도점수가 없습니다.")
    if any(score < 1 or score > 5 for score in scores):
        raise ValueError("만족도점수는 1~5 사이여야 합니다.")
    try:
        prior = float(info["전년도만족도평균"])
    except (TypeError, ValueError) as exc:
        raise ValueError("전년도만족도평균은 숫자여야 합니다.") from exc
    if prior < 1 or prior > 5:
        raise ValueError("전년도만족도평균은 1~5 사이여야 합니다.")
    current = sum(scores) / len(scores)
    result = {"교육명": info["교육명"], "응답수": len(scores), "현재만족도평균": round(current, 2), "전년도만족도평균": round(prior, 2), "전년대비증감": round(current-prior, 2)}
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"요약 파일 생성 완료: {args.output}")

if __name__ == "__main__":
    main()
