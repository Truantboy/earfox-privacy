#!/usr/bin/env python3
"""从 earfox 仓库的 policy 草稿生成公开的 README.md（GitHub Pages 渲染）。

规则（ADR-031 后续）：
- 只发布两个政策段落（English + 中文）；「Play Data Safety 对应申报」等内部笔记不公开。
- 占位符全部替换后，仍扫描到任何 <...> 尖括号占位（含中文）→ 直接报错拒绝生成。
- 版本号从 app/build.gradle.kts 的 versionName 解析（单一事实源），不手填。
"""
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

DRAFT = Path("/home/xiaoman/workspace/googleplay/docs/earfox-launch/privacy-policy-draft.md")
GRADLE = Path("/home/xiaoman/workspace/googleplay/earfox/app-android/app/build.gradle.kts")
OUT = Path(__file__).resolve().parent / "README.md"

INTERNAL_MARK = "## Play Data Safety"  # 内部笔记起点，之后全部不公开

src = DRAFT.read_text()

# 1) 掐头：去掉 H1 后的内部引言块（> 开头的行）
src = re.sub(r"^(# Earfox[^\n]*\n)(?:\n?>[^\n]*\n)+", r"\1", src)
# 2) 去尾：内部笔记整体不公开
src = src.split(INTERNAL_MARK)[0].rstrip() + "\n"

# 3) 版本号（单一事实源：build.gradle.kts）
m = re.search(r'versionName\s*=\s*"([^"]+)"', GRADLE.read_text())
if not m:
    sys.exit("versionName 解析失败")
version = m.group(1)
today = date.today().strftime("%Y-%m-%d")
t = date.today()
en_date = f"{t.strftime('%B')} {t.day}, {t.year}"
zh_date = f"{t.year}年{t.month}月{t.day}日"
src = src.replace("<DATE>", en_date).replace("<日期>", zh_date)
src = re.sub(r"App version: [\d.]+", f"App version: {version}", src)
src = re.sub(r"应用版本：[\d.]+", f"应用版本：{version}", src)

# 4) 联系方式（Play 商店条目本来就要求公开联系邮箱，同一邮箱保持一致）
src = src.replace("<support@earfox.example — replace with the real alias before publishing>", "ryz5323801@gmail.com")
src = src.replace("<上架前替换为真实邮箱别名>", "ryz5323801@gmail.com")
src = src.replace("<developer name as it appears on Google Play>", "Truantboy")

# 5) 占位审计：任何残留 <...>（含中文内容）都算失败——上次部署的教训
leftovers = re.findall(r"<[^>\n]{1,60}>", src)
if leftovers:
    sys.exit(f"仍有占位符未替换，拒绝生成：{leftovers}")
# 内部笔记特征词审计
for needle in ("J1", "J2", INTERNAL_MARK, "replace with", "上架前替换", "已部署", "github.io"):
    if needle in src:
        sys.exit(f"内部内容泄漏到公开页：{needle!r}")

OUT.write_text(src)
print(f"README.md 生成：{len(src)} 字符，版本 {version}，日期 {today}")
print("占位审计：通过（含中文全量扫描）；内部笔记：未包含")
