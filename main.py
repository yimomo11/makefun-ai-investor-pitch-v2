from pathlib import Path

TEXT = 'Solo Ops Studio. A monthly AI operations service for one-person marketplace shops: listing copy, short product videos, and original ad songs, run by one human directing an AI agent.\nWho pays: One-person smart-home and marketplace sellers who have stock but no time to rewrite listings or make daily videos.\nPrice: 99 dollars a month, first three shops pay only after their first sale through a rewritten listing\nThe Investor, 42 out of 100 so far: Which listing do you rewrite first for shop one, and what sales number tells you it worked?\nI answered: Shop one is my own marketplace shop. First rewrite: the smart-switch listing with the most stock, one of 3 smart-switch products I listed after price research, among 25 listings already rewritten. It worked if it gets 1 paid order within 14 days; if zero, the fee stays 0 and I rewrite the next listing free.\nThe Investor, 58 out of 100: A shop of my own is a fair first customer, but it pays you nothing until someone else does.'

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(TEXT, encoding="utf-8")
print(TEXT)
