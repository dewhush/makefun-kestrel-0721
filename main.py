import os
from pathlib import Path

LINE = "By July 2027, x402 agent-to-agent payments will exceed 50% of all USDC transfers on Solana by count, verifiable on-chain via Coinbase's x402 facilitator."

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(f"{len(LINE)} chars: {LINE}")
