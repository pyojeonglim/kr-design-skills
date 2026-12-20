#!/usr/bin/env python3
"""kr_lint — Korean UI static checks for HTML (kr-design-skills v1.9).

Zero dependencies (Python 3 standard library only). Catches the mistakes AI
coding agents routinely make when they build Korean UI:
  KR101  word-break: keep-all         Hangul words must not break mid-syllable
  KR102  tabular-nums                 won / percent / count numbers must align
  KR103  AI slop                      purple gradients & colored glow shadows
  KR104  Korean brand spec            Kakao · Naver login · Naver Pay colors
  KR105  Korean web font & lang       lang="ko" + Pretendard (or Korean font)

Usage:
  python3 scripts/kr_lint.py                      # lints examples/*.html
  python3 scripts/kr_lint.py path/to/page.html
  python3 scripts/kr_lint.py "src/**/*.html" --json
  python3 scripts/kr_lint.py file.html --quiet    # failures & summary only

Exit codes: 0 = no errors (warnings allowed), 1 = errors found, 2 = usage/IO.
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

VERSION = "1.9.0"

# ── Terminal colors ────────────────────────────────────────────────────────

_COLOR = sys.stdout.isatty() and "NO_COLOR" not in os.environ


def _c(code: str, text: str) -> str:
    if not _COLOR:
        return text
    return f"\033[{code}m{text}\033[0m"


def green(t: str) -> str:
    return _c("32", t)


def yellow(t: str) -> str:
    return _c("33", t)


def red(t: str) -> str:
    return _c("31", t)


def dim(t: str) -> str:
    return _c("2", t)


def bold(t: str) -> str:
    return _c("1", t)


def cyan(t: str) -> str:
    return _c("36", t)


# ── Constants ──────────────────────────────────────────────────────────────

KOREAN_RE = re.compile(r"[\uac00-\ud7a3]")

# Western "AI slop" purple palette + the blue it is usually paired with.
PURPLE_HEXES = ("#7c3aed", "#8b5cf6", "#a855f7", "#9333ea", "#6d28d9", "#c084fc")
BLUE_HEXES = ("#3b82f6", "#60a5fa", "#2563eb", "#1d4ed8", "#818cf8")

# Official Korean brand values (skills/kr-social-auth, skills/kr-checkout-ui)
KAKAO_BG = "#FEE500"
KAKAO_LABEL = "#191919"
NAVER_LOGIN = "#03A94D"
NAVER_BRAND = "#03C75A"
NAVER_PAY_CTA = "#00DE5A"

KOREAN_FONTS = ("pretendard", "noto sans kr", "spoqa", "gmarket", "nanum", "ibm plex sans kr")

VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input", "link",
    "meta", "param", "source", "track", "wbr",
}
NAMED_COLORS = {
    "white": "#FFFFFF",
    "black": "#000000",
}


# ── HTML parser ────────────────────────────────────────────────────────────


class DocParser(HTMLParser):
    """Collects html[lang], <style> blocks, visible text and interactive elements."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.lang: str | None = None
        self.styles: list[str] = []
        self.inline_styles: list[str] = []
        self.text_parts: list[str] = []
        self.elements: list[dict] = []
        self.title_parts: list[str] = []
        self._open: list[tuple[str, dict | None]] = []
        self._in_style = False
        self._style_buf: list[str] = []
        self._in_script = False
        self._in_title = False
        self._skip_depth = 0

    def handle_starttag(self, tag: str, attrs) -> None:
        attrs_d = {k.lower(): (v or "") for k, v in attrs}
        tag = tag.lower()
        if tag == "html":
            self.lang = attrs_d.get("lang") or self.lang
        if tag == "style":
            self._in_style = True
            self._style_buf = []
            return
        if tag == "script":
            self._in_script = True
            return
        if tag == "title":
            self._in_title = True
        if tag in ("template", "noscript"):
            self._skip_depth += 1
            return
        if attrs_d.get("style"):
            self.inline_styles.append(attrs_d["style"])
        if tag in VOID_TAGS:
            return
        el = None
        is_interactive = tag in ("button", "a") or attrs_d.get("role") == "button"
        if is_interactive:
            el = {
                "tag": tag,
                "classes": attrs_d.get("class", "").split(),
                "id": attrs_d.get("id", ""),
                "style": attrs_d.get("style", ""),
                "role": attrs_d.get("role", ""),
                "text": [],
            }
            self.elements.append(el)
        self._open.append((tag, el))

    def handle_startendtag(self, tag: str, attrs) -> None:
        attrs_d = {k.lower(): (v or "") for k, v in attrs}
        if attrs_d.get("style"):
            self.inline_styles.append(attrs_d["style"])
        if tag.lower() == "html" and attrs_d.get("lang"):
            self.lang = attrs_d["lang"]

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag == "style" and self._in_style:
            self._in_style = False
            self.styles.append("".join(self._style_buf))
            self._style_buf = []
            return
        if tag == "script" and self._in_script:
            self._in_script = False
            return
        if tag == "title":
            self._in_title = False
            return
        if tag in ("template", "noscript"):
            self._skip_depth = max(0, self._skip_depth - 1)
            return
        if tag in VOID_TAGS:
            return
        for i in range(len(self._open) - 1, -1, -1):
            if self._open[i][0] == tag:
                self._open = self._open[:i]
                break

    def handle_data(self, data: str) -> None:
        if self._in_style:
            self._style_buf.append(data)
            return
        if self._in_script:
            return
        if self._in_title:
            self.title_parts.append(data)
            return
        if self._skip_depth:
            return
        self.text_parts.append(data)
        for _tag, el in reversed(self._open):
            if el is not None:
                el["text"].append(data)
                break


# ── CSS helpers ────────────────────────────────────────────────────────────


def parse_css(css: str) -> tuple[dict[str, str], list[tuple[str, dict[str, str]]]]:
    """Return (css variables, [(selector, declarations), ...])."""
    css = re.sub(r"/\*.*?\*/", " ", css, flags=re.S)

    var_map: dict[str, str] = {}
    for m in re.finditer(r"(--[A-Za-z0-9_-]+)\s*:\s*([^;{}]+)", css):
        var_map[m.group(1)] = m.group(2).strip()

    rules: list[tuple[str, dict[str, str]]] = []
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
        sel_raw = m.group(1).strip()
        body = m.group(2)
        if not sel_raw or sel_raw.startswith("@"):
            continue
        decls: dict[str, str] = {}
        for d in body.split(";"):
            if ":" in d:
                k, v = d.split(":", 1)
                decls[k.strip().lower()] = v.strip()
        for s in sel_raw.split(","):
            s = s.strip()
            if s and not s.startswith("@"):
                rules.append((s, decls))
    return var_map, rules


def resolve_value(value: str, var_map: dict[str, str], depth: int = 0) -> str:
    if depth > 10:
        return value
    prev = None
    while prev != value and "var(" in value:
        prev = value

        def _repl(m: re.Match) -> str:
            name = m.group(1).strip()
            fallback = m.group(2)
            if name in var_map:
                return resolve_value(var_map[name], var_map, depth + 1)
            if fallback:
                return fallback.strip()
            return ""

        value = re.sub(
            r"var\(\s*(--[A-Za-z0-9_-]+)\s*(?:,\s*([^()]+))?\)", _repl, value
        )
    return value.strip()


def selector_matches(selector: str, el: dict) -> bool:
    """Only simple selectors: .class, .a.b, tag, #id, [role="button"]."""
    sel = selector.strip()
    if any(ch in sel for ch in " >+~:["):
        if sel == '[role="button"]' and el.get("role") == "button":
            return True
        return False
    if sel.startswith("#"):
        return sel[1:] == el.get("id")
    if sel.startswith("."):
        parts = sel.split(".")
        if "" in parts[1:]:
            return False
        return all(p in el.get("classes", []) for p in parts[1:])
    return sel.lower() == el.get("tag")


def element_style(el: dict, rules, var_map) -> dict[str, str]:
    decls: dict[str, str] = {}
    for sel, d in rules:
        if selector_matches(sel, el):
            decls.update(d)
    for d in el.get("style", "").split(";"):
        if ":" in d:
            k, v = d.split(":", 1)
            decls[k.strip().lower()] = v.strip()
    return {k: resolve_value(v, var_map) for k, v in decls.items()}


def norm_color(value: str | None) -> str | None:
    if not value:
        return None
    m = re.search(r"#([0-9a-fA-F]{3,8})\b", value)
    if m:
        h = m.group(1).upper()
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        if len(h) == 8:
            h = h[:6]
        if len(h) == 6:
            return "#" + h
    m = re.search(r"rgba?\(\s*([\d.]+)[\s,]+([\d.]+)[\s,]+([\d.]+)", value)
    if m:
        r, g, b = (int(float(x)) for x in m.groups())
        return "#%02X%02X%02X" % (min(r, 255), min(g, 255), min(b, 255))
    low = value.lower()
    for name, hexv in NAMED_COLORS.items():
        if re.search(rf"\b{name}\b", low):
            return hexv
    return None


def bg_color(style: dict[str, str]) -> str | None:
    for key in ("background-color", "background"):
        if key in style:
            col = norm_color(style[key])
            if col:
                return col
    return None


def fg_color(style: dict[str, str]) -> str | None:
    col = style.get("color")
    if col:
        return norm_color(col)
    return None


def hex_to_hsl(hex_color: str) -> tuple[float, float, float]:
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    mx, mn = max(r, g, b), min(r, g, b)
    l = (mx + mn) / 2
    if mx == mn:
        return 0.0, 0.0, l
    d = mx - mn
    s = d / (2 - mx - mn) if l > 0.5 else d / (mx + mn)
    if mx == r:
        hue = ((g - b) / d + (6 if g < b else 0)) * 60
    elif mx == g:
        hue = ((b - r) / d + 2) * 60
    else:
        hue = ((r - g) / d + 4) * 60
    return hue, s, l


def is_dark(hex_color: str) -> bool:
    return hex_to_hsl(hex_color)[2] < 0.28


def is_light(hex_color: str) -> bool:
    return hex_to_hsl(hex_color)[2] > 0.75


def split_layers(value: str) -> list[str]:
    layers, buf, depth = [], [], 0
    for ch in value:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        if ch == "," and depth == 0:
            layers.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    if buf:
        layers.append("".join(buf).strip())
    return [l for l in layers if l]


def parse_shadow_layer(layer: str):
    """Return (color_hex, alpha, blur_px) for one box-shadow layer, or None."""
    alpha = 1.0
    color_hex = None
    m_rgba = re.search(
        r"rgba?\(\s*([\d.]+)[\s,]+([\d.]+)[\s,]+([\d.]+)(?:[\s,/]+([\d.]+))?\s*\)", layer
    )
    if m_rgba:
        r, g, b = (int(float(x)) for x in m_rgba.group(1, 2, 3))
        color_hex = "#%02X%02X%02X" % (min(r, 255), min(g, 255), min(b, 255))
        if m_rgba.group(4) is not None:
            alpha = float(m_rgba.group(4))
        rest = layer[: m_rgba.start()] + " " + layer[m_rgba.end():]
    else:
        m_hex = re.search(r"#([0-9a-fA-F]{3,8})\b", layer)
        if m_hex:
            color_hex = norm_color(m_hex.group(0))
            rest = layer[: m_hex.start()] + " " + layer[m_hex.end():]
        else:
            rest = layer
    # lengths: offset-x offset-y blur spread (unit px / rem / em / 0)
    lengths = re.findall(r"(?<![A-Za-z0-9-])(-?[\d.]+)(px|rem|em)?", rest)
    vals: list[float] = []
    for num, unit in lengths:
        try:
            v = float(num)
        except ValueError:
            continue
        if unit == "rem" or unit == "em":
            v *= 16
        vals.append(v)
    blur = vals[2] if len(vals) >= 3 else 0.0
    return color_hex, alpha, blur


# ── Rules ──────────────────────────────────────────────────────────────────

PASS, WARN, ERROR, SKIP = "PASS", "WARN", "ERROR", "SKIP"


def result(code: str, label: str, status: str, detail: str, hints=None) -> dict:
    return {
        "code": code,
        "label": label,
        "status": status,
        "detail": detail,
        "hints": hints or [],
    }


def check_keep_all(ctx: dict) -> dict:
    css = ctx["css"]
    norm = re.sub(r"\s+", " ", css.lower())
    korean = bool(KOREAN_RE.search(ctx["text"]))
    has_keep_all = bool(re.search(r"word-break\s*:\s*keep-all", norm))
    has_break_all = bool(re.search(r"word-break\s*:\s*break-all", norm))
    if not korean:
        return result("KR101", "keep-all", SKIP, "한국어 텍스트 없음")
    if has_break_all:
        return result(
            "KR101", "keep-all", ERROR,
            "word-break: break-all 선언 — 한글 어절이 글자 단위로 끊어집니다",
            ["word-break: keep-all + overflow-wrap: anywhere로 교체하세요"],
        )
    if not has_keep_all:
        return result(
            "KR101", "keep-all", ERROR,
            "word-break: keep-all 미선언 — 한글이 어절 중간에서 끊길 수 있음",
            ["body { word-break: keep-all; overflow-wrap: anywhere; } 를 추가하세요"],
        )
    return result("KR101", "keep-all", PASS, "word-break: keep-all 적용")


def check_tabular(ctx: dict) -> dict:
    css = ctx["css"].lower()
    has_tabular = bool(
        re.search(r"font-variant-numeric\s*:[^;}]*tabular-nums", css)
        or re.search(r"font-feature-settings\s*:[^;}]*['\"]?tnum", css)
    )
    text = ctx["text"]
    won = re.findall(r"\d[\d,.]*\s*원", text)
    pct = re.findall(r"\d+(?:\.\d+)?\s*%", text)
    geo = re.findall(r"\d[\d,]*\s*건", text)
    total = len(won) + len(pct) + len(geo)
    counts = f"원화 {len(won)} · % {len(pct)} · 건 {len(geo)}"
    if total == 0:
        status = PASS if has_tabular else SKIP
        detail = "tabular-nums 적용" if has_tabular else "수치 UI 없음"
        return result("KR102", "tabular-nums", status, detail)
    if not has_tabular:
        return result(
            "KR102", "tabular-nums", ERROR,
            f"수치 텍스트 {total}건({counts})인데 tabular-nums 미선언",
            ["font-variant-numeric: tabular-nums; 를 숫자에 적용하세요"],
        )
    return result("KR102", "tabular-nums", PASS, f"tabular-nums 적용 · {counts}")


def check_ai_slop(ctx: dict) -> dict:
    css_low = ctx["css"].lower()
    # Style-bearing text only: CSS, inline styles and SVG fill/stroke attributes.
    # Prose that merely documents the forbidden hex codes must not trip the check.
    combined = ctx["color_src"].lower()

    purple_hits = [c for c in PURPLE_HEXES if c in combined]
    blue_hits = [c for c in BLUE_HEXES if c in combined]

    errors: list[str] = []
    warnings: list[str] = []

    # 1) purple gradients
    gradient_re = re.compile(
        r"(?:repeating-)?(?:linear|radial|conic)-gradient\((?:[^()]|\([^()]*\))*\)"
    )
    purple_grads = []
    for g in gradient_re.findall(css_low):
        if any(p in g for p in PURPLE_HEXES):
            purple_grads.append(g[:80])
    if purple_grads:
        errors.append(f"보라색 그라데이션 {len(purple_grads)}건")
    if purple_hits and blue_hits:
        errors.append("보라(#7c3aed/#8b5cf6 계열) + 파랑(#3b82f6 계열) 조합")
    if purple_hits and not purple_grads and not blue_hits:
        warnings.append(f"보라색 {', '.join(purple_hits[:3])} 사용 — 서구권 AI 템플릿 시그니처")

    # 2) glow / stacked box-shadows
    glow_hits: list[str] = []
    stacked_hits: list[str] = []
    for shadow_val in ctx["box_shadows"]:
        if shadow_val.strip().lower() in ("none", "inherit", "initial", "unset"):
            continue
        layers = split_layers(shadow_val)
        if len(layers) >= 4:
            stacked_hits.append(f"{len(layers)}겹")
        for layer in layers:
            parsed = parse_shadow_layer(layer)
            if not parsed:
                continue
            c_hex, alpha, blur = parsed
            if not c_hex or blur < 24 or alpha < 0.2:
                continue
            _h, sat, light = hex_to_hsl(c_hex)
            if sat > 0.35 and 0.15 < light < 0.85:
                glow_hits.append(f"blur {blur:.0f}px {c_hex}")
    if glow_hits:
        warnings.append(f"컬러 글로우 box-shadow {len(glow_hits)}건 ({glow_hits[0]})")
    if stacked_hits:
        warnings.append(f"다중 레이어 box-shadow {stacked_hits[0]} ({len(stacked_hits)}건)")

    if errors:
        return result(
            "KR103", "AI slop", ERROR, " · ".join(errors + warnings),
            ["한국형 1-액센트 팔레트로 교체하세요 (보라 그라데이션·글로우 금지)"],
        )
    if warnings:
        return result("KR103", "AI slop", WARN, " · ".join(warnings))
    return result("KR103", "AI slop", PASS, "보라 그라데이션 0 · 컬러 글로우 0")


def check_brand_spec(ctx: dict) -> dict:
    elements = ctx["elements"]
    rules = ctx["css_rules"]
    var_map = ctx["var_map"]
    color_src = ctx["color_src"]

    findings: list[tuple[str, str, list[str]]] = []  # (status, message, hints)
    checked = 0
    seen: set[tuple] = set()

    for el in elements:
        text = re.sub(r"\s+", " ", "".join(el["text"])).strip()
        if not text:
            continue
        style = element_style(el, rules, var_map)
        bg = bg_color(style)
        fg = fg_color(style)
        key = (tuple(el["classes"]), bg, fg, text[:24])
        if key in seen:
            continue
        seen.add(key)

        # Kakao login
        if "카카오" in text and ("로그인" in text or "시작" in text):
            checked += 1
            if bg is None:
                findings.append((WARN, f"카카오 버튼 '{text[:16]}' 배경색 확인 불가", []))
            elif bg != KAKAO_BG:
                findings.append((
                    ERROR,
                    f"카카오 버튼 배경 {bg} — 공식 컨테이너 색 {KAKAO_BG}가 아닙니다",
                    [f"background: {KAKAO_BG}; color: {KAKAO_LABEL}; border-radius: 12px;"],
                ))
            elif fg is not None and fg != KAKAO_LABEL:
                findings.append((
                    ERROR,
                    f"카카오 버튼 라벨 {fg} — 공식 라벨 색 {KAKAO_LABEL}가 아닙니다",
                    [f"color: {KAKAO_LABEL}; (Kakao 공식 디자인 가이드)"],
                ))
            elif fg is None:
                findings.append((WARN, "카카오 버튼 라벨 색 확인 불가", [f"color: {KAKAO_LABEL}."]))
            else:
                pass  # verified below via checked count

        # Naver login
        if "네이버" in text and "로그인" in text:
            checked += 1
            if bg is None:
                findings.append((WARN, f"네이버 로그인 버튼 '{text[:16]}' 배경색 확인 불가", []))
            elif bg in (NAVER_BRAND, NAVER_PAY_CTA):
                findings.append((
                    ERROR,
                    f"네이버 로그인 버튼 배경 {bg} — 브랜드 그린/페이 그린 오용, 공식 지정색 {NAVER_LOGIN}을 쓰세요",
                    [f"background: {NAVER_LOGIN}; color: #FFFFFF; border-radius: 8px; (N 로고 ≥16px, 간격 8px)"],
                ))
            elif bg != NAVER_LOGIN:
                findings.append((
                    ERROR,
                    f"네이버 로그인 버튼 배경 {bg} — 공식 지정색 {NAVER_LOGIN}가 아닙니다",
                    [f"background: {NAVER_LOGIN}; color: #FFFFFF;"],
                ))
            elif fg is not None and not is_light(fg):
                findings.append((
                    ERROR,
                    f"네이버 로그인 버튼 라벨 {fg} — 공식 흰색(#FFFFFF) 라벨이 아닙니다",
                    ["color: #FFFFFF;"],
                ))
            elif fg is None:
                findings.append((WARN, "네이버 로그인 버튼 라벨 색 확인 불가", ["color: #FFFFFF."]))

        # Naver Pay style bright-green CTA (#00DE5A) — label must be black
        if el["tag"] in ("button", "a") and bg == NAVER_PAY_CTA and any(
            k in text for k in ("결제", "구매", "주문")
        ):
            checked += 1
            if fg is not None and is_light(fg):
                findings.append((
                    ERROR,
                    f"#00DE5A 결제 버튼 라벨 {fg} — 네이버페이 실제 화면은 검정 라벨(#111111)입니다",
                    ["color: #111111; (또는 #191919·#1E1E23)"],
                ))

    # file-level sanity when no matching button exists (styles only, not prose)
    color_up = color_src.upper()
    if checked == 0:
        if KAKAO_BG in color_up and KAKAO_LABEL not in color_up:
            findings.append((WARN, f"카카오 배경 {KAKAO_BG}만 있고 라벨 {KAKAO_LABEL} 누락", []))
        if NAVER_LOGIN in color_up and "네이버 로그인" in ctx["text"]:
            findings.append((WARN, "네이버 로그인 색은 있으나 버튼 요소에서 확인 불가", []))
        if not findings:
            return result("KR104", "brand spec", SKIP, "카카오·네이버·결제 버튼 없음")
    errors = [m for s, m, _ in findings if s == ERROR]
    warns = [m for s, m, _ in findings if s == WARN]
    hints: list[str] = []
    for _s, _m, h in findings:
        hints.extend(h)
    if errors:
        detail = " · ".join(errors + warns)
        return result("KR104", "brand spec", ERROR, detail, hints[:3])
    if warns:
        return result("KR104", "brand spec", WARN, " · ".join(warns), hints[:3])

    # build a compact "verified" detail
    verified = []
    for el in elements:
        text = re.sub(r"\s+", " ", "".join(el["text"])).strip()
        if not text:
            continue
        style = element_style(el, rules, var_map)
        bg = bg_color(style)
        fg = fg_color(style)
        if "카카오" in text and "로그인" in text and bg == KAKAO_BG and fg == KAKAO_LABEL:
            verified.append(f"카카오 {KAKAO_BG}/{KAKAO_LABEL}")
        if "네이버" in text and "로그인" in text and bg == NAVER_LOGIN and fg and is_light(fg):
            verified.append(f"네이버 로그인 {NAVER_LOGIN}/흰 라벨")
        if el["tag"] in ("button", "a") and bg == NAVER_PAY_CTA and any(
            k in text for k in ("결제", "구매", "주문")
        ) and fg and is_dark(fg):
            verified.append(f"#00DE5A CTA/검정 라벨")
    uniq = list(dict.fromkeys(verified))
    detail = " · ".join(uniq) + " ✓" if uniq else f"공식 색 스펙 위반 없음 ({checked}개 버튼 확인)"
    return result("KR104", "brand spec", PASS, detail)


def check_font_lang(ctx: dict) -> dict:
    lang = (ctx["lang"] or "").strip().lower()
    raw_low = ctx["raw"].lower()
    css_low = ctx["css"].lower()
    korean = bool(KOREAN_RE.search(ctx["text"]))
    if not korean:
        return result("KR105", "Korean font", SKIP, "한국어 텍스트 없음")

    errors: list[str] = []
    warnings: list[str] = []
    if not lang:
        errors.append('html lang 속성 없음 — lang="ko" 필요')
    elif not (lang == "ko" or lang.startswith("ko-")):
        errors.append(f'html lang="{ctx["lang"]}" — 한국어 페이지는 lang="ko"여야 합니다')

    font_hits = [f for f in KOREAN_FONTS if f in raw_low or f in css_low]
    if "pretendard" not in font_hits:
        if font_hits:
            warnings.append(f"Pretendard 미사용 (현재: {font_hits[0]})")
        else:
            warnings.append("한국어 웹폰트 선언 없음 (Pretendard 권장)")

    if errors:
        return result(
            "KR105", "Korean font", ERROR, " · ".join(errors + warnings),
            ['<html lang="ko"> + Pretendard CDN/로컬 @font-face 선언'],
        )
    if warnings:
        return result("KR105", "Korean font", WARN, " · ".join(warnings))
    font_name = "Pretendard" if "pretendard" in font_hits else font_hits[0]
    return result("KR105", "Korean font", PASS, f'lang="{ctx["lang"]}" · {font_name}')


RULES = [check_keep_all, check_tabular, check_ai_slop, check_brand_spec, check_font_lang]


# ── Linting one document ───────────────────────────────────────────────────


def lint_file(path: Path) -> dict:
    raw = path.read_text(encoding="utf-8", errors="replace")
    parser = DocParser()
    try:
        parser.feed(raw)
        parser.close()
    except Exception as exc:  # malformed HTML should not crash the linter
        return {
            "path": str(path),
            "results": [result("KR000", "parse", ERROR, f"HTML 파싱 실패: {exc}")],
        }

    css = "\n".join(parser.styles) + "\n" + ";\n".join(parser.inline_styles)
    var_map, css_rules = parse_css(css)

    box_shadows: list[str] = []
    for _sel, decls in css_rules:
        if "box-shadow" in decls:
            box_shadows.append(resolve_value(decls["box-shadow"], var_map))

    visible_text = re.sub(r"\s+", " ", "".join(parser.text_parts)).strip()

    # hex values that actually paint something: CSS, inline styles, SVG/presentation attrs
    paint_attrs = " ".join(
        re.findall(r'(?:fill|stroke|color|bgcolor)\s*=\s*["\'][^"\']*["\']', raw, flags=re.I)
    )
    color_src = css + "\n" + paint_attrs

    ctx = {
        "raw": raw,
        "css": css,
        "color_src": color_src,
        "var_map": var_map,
        "css_rules": css_rules,
        "box_shadows": box_shadows,
        "text": visible_text,
        "lang": parser.lang,
        "elements": parser.elements,
    }
    return {"path": str(path), "results": [rule(ctx) for rule in RULES]}


# ── Report rendering ───────────────────────────────────────────────────────

ICON = {PASS: "✓", WARN: "▲", ERROR: "✗", SKIP: "–"}


def paint(status: str, text: str) -> str:
    if status == PASS:
        return green(text)
    if status == WARN:
        return yellow(text)
    if status == ERROR:
        return red(text)
    return dim(text)


def render_report(reports: list[dict], quiet: bool = False) -> tuple[str, int, int, int]:
    errors = sum(1 for r in reports for x in r["results"] if x["status"] == ERROR)
    warns = sum(1 for r in reports for x in r["results"] if x["status"] == WARN)
    passes = sum(1 for r in reports for x in r["results"] if x["status"] == PASS)
    skips = sum(1 for r in reports for x in r["results"] if x["status"] == SKIP)
    lines: list[str] = []
    if not quiet:
        lines.append(bold(f"kr_lint {VERSION}") + dim(" · Korean UI static checks (5 rules)"))
        lines.append(dim("─" * 68))

    for rep in reports:
        file_errors = sum(1 for x in rep["results"] if x["status"] == ERROR)
        file_warns = sum(1 for x in rep["results"] if x["status"] == WARN)
        if quiet and file_errors == 0 and file_warns == 0:
            continue
        status_badge = green("PASS") if not file_errors and not file_warns else (
            red("FAIL") if file_errors else yellow("WARN")
        )
        lines.append(f"{bold(rep['path'])}  {status_badge}")
        for r in rep["results"]:
            st = r["status"]
            icon = paint(st, ICON[st])
            label = f"{r['code']} {r['label']}"
            lines.append(f"  {icon} {label:<20} {r['detail']}")
            for h in r["hints"]:
                lines.append(dim(f"      ↳ {h}"))
        if not quiet:
            passed = sum(1 for x in rep["results"] if x["status"] in (PASS, WARN))
            total = sum(1 for x in rep["results"] if x["status"] != SKIP)
            lines.append(dim(f"  → {passed}/{total} checks ok" + (f" · skip {sum(1 for x in rep['results'] if x['status'] == SKIP)}" if any(x['status'] == SKIP for x in rep['results']) else "")))
        lines.append("")

    lines.append(dim("─" * 68))
    summary_bits = [
        bold(f"{len(reports)} file{'s' if len(reports) != 1 else ''}"),
        red(f"{errors} error{'s' if errors != 1 else ''}") if errors else green("0 errors"),
        yellow(f"{warns} warning{'s' if warns != 1 else ''}") if warns else green("0 warnings"),
        f"{passes} passed",
    ]
    if skips:
        summary_bits.append(dim(f"{skips} skipped"))
    lines.append("Summary · " + " · ".join(summary_bits))
    return "\n".join(lines), errors, warns, passes


# ── CLI ────────────────────────────────────────────────────────────────────


def collect_files(patterns: list[str]) -> list[Path]:
    files: list[Path] = []
    for pat in patterns:
        if any(ch in pat for ch in "*?["):
            matches = sorted(glob.glob(pat, recursive=True))
            files.extend(Path(m) for m in matches if Path(m).is_file())
        else:
            p = Path(pat)
            if p.is_dir():
                files.extend(sorted(p.glob("*.html")))
            elif p.is_file():
                files.append(p)
            else:
                print(f"kr_lint: no such file or directory: {pat}", file=sys.stderr)
    # dedupe, keep order
    seen, out = set(), []
    for f in files:
        key = str(f.resolve())
        if key not in seen and f.suffix.lower() in (".html", ".htm"):
            seen.add(key)
            out.append(f)
    return out


def _display_path(p: Path) -> str:
    try:
        return str(p.resolve().relative_to(Path.cwd().resolve()))
    except ValueError:
        return str(p)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="kr_lint.py",
        description="Korean UI static checks for HTML — kr-design-skills v1.9",
    )
    ap.add_argument("paths", nargs="*", help="HTML files, directories, or globs (default: examples/*.html)")
    ap.add_argument("--json", action="store_true", help="machine-readable JSON output")
    ap.add_argument("--quiet", "-q", action="store_true", help="show failing files and the summary only")
    ap.add_argument("--no-color", action="store_true", help="disable ANSI colors")
    ap.add_argument("--version", action="version", version=f"kr_lint {VERSION}")
    args = ap.parse_args(argv)

    global _COLOR
    if args.no_color:
        _COLOR = False

    patterns = args.paths
    if not patterns:
        root = Path(__file__).resolve().parent.parent
        default_dir = root / "examples"
        patterns = [str(default_dir)]
        cwd = Path.cwd()
        # when run from the repo root, prefer the relative path for clean output
        if default_dir.is_dir():
            try:
                patterns = [str(default_dir.relative_to(cwd))]
            except ValueError:
                patterns = [str(default_dir)]

    files = collect_files(patterns)
    if not files:
        print("kr_lint: no HTML files matched.", file=sys.stderr)
        return 2

    reports = []
    for f in files:
        rep = lint_file(f)
        rep["path"] = _display_path(f)
        reports.append(rep)

    if args.json:
        payload = {
            "tool": "kr_lint",
            "version": VERSION,
            "files": [
                {
                    "path": r["path"],
                    "results": r["results"],
                }
                for r in reports
            ],
        }
        errors = sum(1 for r in reports for x in r["results"] if x["status"] == ERROR)
        warns = sum(1 for r in reports for x in r["results"] if x["status"] == WARN)
        payload["summary"] = {"files": len(reports), "errors": errors, "warnings": warns}
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 1 if errors else 0

    text, errors, _warns, _passes = render_report(reports, quiet=args.quiet)
    print(text)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
