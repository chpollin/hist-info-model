"""Recompute the arithmetic behind knowledge/03-examples/Stagville-Case.md.

Amounts are copied from the FromThePage transcription in the DEPCHA file
stagville.1.xml (MEDEAEditions/DEPCHA at 214a623). The check establishes that
the recorded figures agree with two ratios. It does not verify the
transcription against the page images.
"""

from fractions import Fraction as F

PENNY = F(1, 12)


def shillings(pounds=0, s=0, d=0):
    return F(pounds) * 20 + F(s) + F(d) / 12


# (page id, dollars, amount in the account columns): 10 shillings per dollar
ACCOUNT = [
    (7897, F(5), shillings(2, 10)),
    (7897, F(26), shillings(13)),
    (7897, F(15), shillings(7, 10)),
    (7897, F(20), shillings(10)),
    (7897, F(1), shillings(0, 10)),
    (7897, F(7, 2), shillings(1, 15)),
    (7897, F(180), shillings(90)),
    (7908, F(6), shillings(3)),
    (7923, F(280), shillings(140)),
    (7924, F(60), shillings(30)),
    (7924, F(93), shillings(46, 10)),
    (7938, F(350, 10), shillings(17, 10)),
    (7940, F("161.70"), shillings(80, 17)),
    (7943, F("95.30"), shillings(47, 13)),
    (7956, F("225.81"), shillings(112, 18, 1)),
    (7958, F("156.42"), shillings(78, 4, 3)),
]

# (page id, dollars, amount in the description column): 6 shillings per dollar
DESCRIPTION = [
    (7940, F("21.625"), shillings(6, 9, 9)),
    (7940, F(21), shillings(6, 6)),
    (7956, F("225.81"), shillings(67, 14, F("10.5"))),
]

# (page id, pounds in the description column, pounds in the account columns)
CONVERTED = [
    (7938, shillings(1008, 6, 8), shillings(1680, 11)),
    (7938, shillings(1018, 16, 8), shillings(1698, 1)),
    (7940, shillings(67, 17), shillings(113, 1, 9)),
    (7940, shillings(4, 18, 3), shillings(8, 3, 9)),
    (7940, shillings(7, 17, 6), shillings(13, 2, 6)),
    (7940, shillings(5, 8, 5), shillings(9, 0, 9)),
]


def main():
    for page, dollars, amount in ACCOUNT:
        assert abs(dollars * 10 - amount) <= PENNY, (page, dollars, amount)
    for page, dollars, amount in DESCRIPTION:
        assert abs(dollars * 6 - amount) <= PENNY, (page, dollars, amount)
    for page, inner, outer in CONVERTED:
        assert abs(inner * F(10, 6) - outer) <= 2 * PENNY, (page, inner, outer)

    # Page 7909: "$2" stands beside 1.10.0, and the recorded total needs 1.10.0.
    items = [6, 15, 5, 5, F("17.25"), F("4.5"), 4, 30, 68, 19, F("4.5"), 3, F("24.5")]
    assert sum(items) == shillings(10, 5, 9)

    # Page 7925: the recorded total needs 41.13.4 where the transcription has 14.13.4.
    assert shillings(41, 13, 4) + shillings(1, 13, 5) == shillings(43, 6, 9)
    assert F(100) * F(10, 12) * 10 == shillings(41, 13, 4)

    print("Stagville case: all recorded figures agree with the two ratios.")


if __name__ == "__main__":
    main()
