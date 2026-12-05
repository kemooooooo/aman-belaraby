#!/usr/bin/env python3
"""أداة صغيرة بتقيس قوة الباسورد — للتعلم فقط.

الاستخدام:
    python3 password_checker.py

مش بيتبعت أي حاجة على الإنترنت، كل الحساب على جهازك.
"""

import math
import re

# أشهر الباسوردات الضعيفة (قائمة قصيرة للتعليم)
COMMON = {
    "123456", "password", "123456789", "12345678", "12345", "qwerty",
    "1234567", "111111", "1234567890", "123123", "abc123", "password1",
    "iloveyou", "admin", "welcome", "monkey", "letmein", "dragon",
    "000000", "1234", "1q2w3e4r", "qwerty123", "egypt123", "ahmed123",
}


def score_password(pw: str) -> tuple[int, list[str]]:
    """يرجع (النقاط من 5، ملاحظات)."""
    notes = []
    points = 0

    if pw.lower() in COMMON:
        return 0, ["الباسورد ده من أشهر الباسوردات المسروقة — غيّره فورًا."]

    if len(pw) >= 8:
        points += 1
    else:
        notes.append("أقل من 8 حروف — خليه 12 حرف على الأقل.")
    if len(pw) >= 12:
        points += 1

    if re.search(r"[a-z]", pw):
        points += 1
    else:
        notes.append("مفيش حروف صغيرة.")

    if re.search(r"[A-Z]", pw):
        points += 1
    else:
        notes.append("مفيش حروف كبيرة.")

    if re.search(r"\d", pw):
        points += 1
    else:
        notes.append("مفيش أرقام.")

    if re.search(r"[^A-Za-z0-9]", pw):
        points += 1
    else:
        notes.append("مفيش رموز (!@#$%).")

    # نمط متكرر زي 111111 أو abcabc
    if re.search(r"(.)\1{2,}", pw):
        points -= 1
        notes.append("فيه حرف/رقم متكرر كتير ورا بعض.")

    if re.search(r"(012|123|234|345|456|567|678|789|abc|qwe|asd)", pw.lower()):
        points -= 1
        notes.append("فيه تسلسل معروف سهل التخمين.")

    return max(0, min(points, 5)), notes


def entropy_bits(pw: str) -> float:
    """تقدير تقريبي لعدد بتات العشوائية."""
    pool = 0
    if re.search(r"[a-z]", pw):
        pool += 26
    if re.search(r"[A-Z]", pw):
        pool += 26
    if re.search(r"\d", pw):
        pool += 10
    if re.search(r"[^A-Za-z0-9]", pw):
        pool += 32
    if pool == 0:
        return 0.0
    return len(pw) * math.log2(pool)


def verdict(points: int) -> str:
    if points <= 1:
        return "ضعيف جدًا ❌"
    if points == 2:
        return "ضعيف ⚠️"
    if points == 3:
        return "متوسط 🟡"
    if points == 4:
        return "قوي ✅"
    return "قوي جدًا 💪"


def main() -> None:
    print("=" * 46)
    print(" فاحص قوة الباسورد — أمان بالعربي")
    print("=" * 46)
    print("اكتب باسورد عشان تجرب (مش بيتحفظ ولا بيتبعت):")
    pw = input("> ")

    if not pw:
        print("مكتبتش حاجة.")
        return

    points, notes = score_password(pw)
    bits = entropy_bits(pw)

    print()
    print(f"الطول: {len(pw)} حرف")
    print(f"التقييم: {verdict(points)}  ({points}/5)")
    print(f"العشوائية التقريبية: {bits:.1f} بت")
    print()

    if notes:
        print("ملاحظات:")
        for n in notes:
            print(f" - {n}")
    else:
        print("مفيش ملاحظات — تمام كده.")

    print()
    print("نصيحة: استخدم كلمة مرور طويلة ومختلفة لكل حساب،")
    print("والأفضل تستخدم مدير باسوردات بدل ما تحفظهم في دماغك.")


if __name__ == "__main__":
    main()
