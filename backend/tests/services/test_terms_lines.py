"""terms_lines: one typed list marker off a term, the serial kept (#1320).

The snapshot stores each term as "<serial>. <content>", and owners type their
own list marker into the content the way they write it on paper, so a bill used
to print "1. 1. Goods once sold...". Every template prints the snapshot through
`terms_lines`, so bills made earlier are fixed too, with no data change.
"""

from src.services.pdf_templates.builders import strip_term_marker, terms_lines


def test_one_number_only():
    assert terms_lines("1. 1. Goods once sold will not be taken back.") == [
        "1. Goods once sold will not be taken back."
    ]


def test_two_digit_marker_after_the_serial():
    assert terms_lines("3. 10. Disputes subject to Pune jurisdiction.") == [
        "3. Disputes subject to Pune jurisdiction."
    ]


def test_every_marker_shape():
    for content, cleaned in [
        ("1) Goods once sold", "Goods once sold"),
        ("(1) Goods once sold", "Goods once sold"),
        ("i. Goods once sold", "Goods once sold"),
        ("iv) Goods once sold", "Goods once sold"),
        ("(i) Goods once sold", "Goods once sold"),
        ("- Goods once sold", "Goods once sold"),
        ("* Goods once sold", "Goods once sold"),
        ("\u2022 Goods once sold", "Goods once sold"),
        ("\u2013 Goods once sold", "Goods once sold"),
        ("\u0967. \u0909\u0927\u093e\u0930 \u0915\u093e \u092d\u0941\u0917\u0924\u093e\u0928 15 \u0926\u093f\u0928 \u092e\u0947\u0902 \u0915\u0930\u0947\u0902\u0964",
         "\u0909\u0927\u093e\u0930 \u0915\u093e \u092d\u0941\u0917\u0924\u093e\u0928 15 \u0926\u093f\u0928 \u092e\u0947\u0902 \u0915\u0930\u0947\u0902\u0964"),
    ]:
        assert terms_lines(f"2. {content}") == [f"2. {cleaned}"], content
        assert strip_term_marker(content) == cleaned


def test_not_a_marker_stays_as_typed():
    for stays in [
        "1.5 kg free sample with every carton.",
        "-5% off on the next bill.",
        "2024. Goods once sold will not be taken back.",
        "18% p.a. interest on late payment.",
    ]:
        assert terms_lines(f"4. {stays}") == [f"4. {stays}"]
        assert strip_term_marker(stays) == stays


def test_a_marker_with_nothing_after_it_is_not_a_marker():
    # A marker counts only when a space or tab follows it, so "1." alone is
    # plain text and stays ("Not a marker, so it stays: ... `1.` with nothing
    # after it"), and so does a lone "-".
    assert terms_lines("5. 1.") == ["5. 1."]
    assert terms_lines("5. -") == ["5. -"]


def test_a_term_that_is_only_a_marker_goes():
    # "1. " (a marker, then nothing but whitespace) strips to the empty term,
    # and a line whose term is gone is skipped.
    assert strip_term_marker("1. ") == ""
    assert strip_term_marker("- \t") == ""


def test_blank_lines_are_skipped_and_none_is_empty():
    assert terms_lines(None) == []
    assert terms_lines("") == []
    assert terms_lines("  \n  \n") == []
    assert terms_lines("1. First\n\n2. 2. Second") == ["1. First", "2. Second"]


def test_a_line_without_a_serial_is_left_alone():
    # The snapshot always writes "<serial>. ", but anything else keeps its text.
    assert terms_lines("Goods once sold will not be taken back.") == [
        "Goods once sold will not be taken back."
    ]
