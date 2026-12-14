"""残量3パーセントから見た持ち主への本音を綴るプログラム。

スマホのバッテリーは、持ち主の癖を誰よりもよく知っている存在だ。
朝の目覚ましから夜のスクロールまで、すべての操作を黙って支え、
明るさを最大にされても、ライトを点けっぱなしにされても文句を言わない。
だからこそ最期の3パーセントで漏らす一言には、一日分の観察が詰まる。

このエントリーでは、バッテリーを怒鳴る役にはしなかった。
淡々と事実を並べる証人の方が、かえって持ち主の自覚を刺すからだ。
あと少しのスクロール、消し忘れたライト、遠い階下の充電器。
どれも些細な選択だが、積み重なれば電池の寿命を決める決定的な要因になる。

オチの工夫は、責任を一人に押し付けない点にある。
「みんなで決めたことだ」と言い切ることで、バッテリー自身も
その場にいた共犯者として描かれ、単なる説教ではない余韻が生まれる。
23単語という短さの中で、観察と皮肉と共犯感を同居させることが狙いだ。
"""

from pathlib import Path

ENTRY = "3% left, and you chose one more scroll, flashlight on, brightness maxed, charger downstairs: I watched all day; this was a group decision."


def battery_line_stays_in_voice(text: str) -> bool:
    """Check the entry stays a battery's one line.

    The bounty wants twenty-five words or fewer in the
    voice of a battery at its last three percent, so the
    text must open on that charge, stay on one line, fit
    the two-hundred-character gate, and keep the scroll,
    flashlight and charger beats that carry the joke.
    """
    return (
        "\n" not in text
        and len(text) <= 200
        and len(text.split()) <= 25
        and text.startswith("3%")
        and "scroll" in text
        and "flashlight" in text
        and "charger downstairs" in text
    )


def entry_word_count() -> int:
    """Word count of the bare entry, kept for the cap check."""
    return len(ENTRY.split())


def battery_thoughts_signature() -> str:
    """Build a short signature from the entry's length and word count.

    The signature encodes how much the battery managed to say
    in its final moments: total characters paired with the
    number of words, wrapped in a label that reflects its
    watchful, deadpan tone throughout the day.
    """
    char_len = len(ENTRY)
    word_len = len(ENTRY.split())
    return f"battery-watched-{char_len}chars-{word_len}words-3pct"


def main() -> None:
    # The battery speaks only once, at 3 percent, so keep its line intact.
    assert battery_line_stays_in_voice(ENTRY), "entry must be the battery's line within 25 words"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
