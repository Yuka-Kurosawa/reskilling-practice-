from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import sys


def load_schedules(file_path: Path) -> list[dict]:
  """schedule.json を読み込む。"""
  with file_path.open("r", encoding="utf-8") as f:
    return json.load(f)


def filter_schedules_by_date(
    schedules: list[dict], target_date: str
) -> list[dict]:
  """指定した日付の予定に絞り、開始時刻順に並べる。"""
  matched = [
      item for item in schedules if item["start"].startswith(target_date)
  ]
  return sorted(matched, key=lambda item: item["start"])


def format_schedule(item: dict) -> str:
  """予定1件を表示用の文字列にする。"""
  start_time = item["start"][11:16]
  end_time = item["end"][11:16]
  title = item["title"]
  location = item.get("location") or "（場所なし）"
  return f"{start_time}-{end_time} {title} @{location}"


def main() -> None:
  # 引数があればその日付を、無ければ日本時間の今日の日付を使う
  if len(sys.argv) > 1:
    target_date = sys.argv[1]
  else:
    jst = timezone(timedelta(hours=9))
    target_date = datetime.now(jst).strftime("%Y-%m-%d")

  # スクリプトと同じフォルダにある schedule.json を参照する
  json_path = Path(__file__).parent / "schedule.json"

  try:
    schedules = load_schedules(json_path)
  except FileNotFoundError:
    print("エラー: schedule.json が見つかりません。")
    return

  daily_schedules = filter_schedules_by_date(schedules, target_date)

  print(f"{target_date} の予定 {len(daily_schedules)} 件")
  for item in daily_schedules:
    print(format_schedule(item))


if __name__ == "__main__":
  main()