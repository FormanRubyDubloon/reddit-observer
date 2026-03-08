# output_writer.py

import csv
import os
from pathlib import Path


class OutputWriter:
    def __init__(self, csv_path: str):
        self.csv_path = csv_path
        Path(csv_path).parent.mkdir(parents=True, exist_ok=True)

    def append(self, observations: list, start_number: int = 1):
        """Append observations to the CSV file."""
        file_exists = os.path.exists(self.csv_path)

        if file_exists:
            with open(self.csv_path, 'r') as f:
                start_number = sum(1 for _ in csv.reader(f))

        with open(self.csv_path, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)

            if not file_exists:
                writer.writerow([
                    "entry_number", "date", "platform", "community", "url",
                    "key_insight", "audience_segment", "theme_tag", "sentiment",
                    "insight_type", "relevance_score", "tools_mentioned", "notes"
                ])

            for i, obs in enumerate(observations):
                writer.writerow([
                    start_number + i,
                    obs.date,
                    obs.platform,
                    obs.community,
                    obs.url,
                    obs.key_insight,
                    obs.audience_segment,
                    obs.theme_tag,
                    obs.sentiment,
                    obs.insight_type,
                    obs.relevance_score,
                    "; ".join(obs.tools_mentioned),
                    obs.notes
                ])