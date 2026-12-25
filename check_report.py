"""Offline aggregate arithmetic and document checks, separate from the ODE.

Inputs are published counts [1,23] and explicit planning assumptions (§5.3).
Checking the transcription is not an independent audit of the source data.
"""
from math import ceil, hypot, sqrt
from pathlib import Path
import re
from statistics import NormalDist

ROOT = Path(__file__).resolve().parent
NORMAL = NormalDist()
Z = NORMAL.inv_cdf(.975)


def wilson(events, n):
    p = events/n
    den = 1 + Z**2/n
    center = (p + Z**2/(2*n))/den
    radius = Z*sqrt(p*(1-p)/n + Z**2/(4*n**2))/den
    return p, center-radius, center+radius


def table(text, name):
    """Read one simple Markdown table by its first header cell, retaining order."""
    matches = [block for block in text.split('\n\n') if block.startswith(f'| {name} |')]
    assert len(matches) == 1, f'Missing or duplicate table: {name}'
    header, separator, *rows = matches[0].strip().splitlines()
    assert separator.startswith('|---'), name
    return [tuple(cell.strip().replace('**', '') for cell in line.strip('|').split('|'))
            for line in [header, *rows]]


def clinical_tables(report, p1, p0):
    # A transposition can leave both percentages present but reverse their meaning.
    header, *rows = table(report, 'Outcome at earlier analysis')
    assert header == ('Outcome at earlier analysis', 'Dual (n=352)', 'Mono (n=351)', 'Source')
    expected = [
        ('Any-grade TRAE', '285/352 (81%)', '249/351 (71%)', '[1,23]'),
        ('Grade 3–4 TRAE', f'78/352 ({p1:.2%})', f'50/351 ({p0:.2%})', '[1,23]'),
        ('Any-grade TRAE leading to discontinuation', '48/352 (14%)', '21/351 (6%)', '[23]'),
        ('Grade 3–4 TRAE leading to discontinuation', '33/352 (9%)', '14/351 (4%)', '[23]'),
        ('Treatment-related deaths', '2/352 (myocarditis; pneumonitis)', '1/351 (pneumonitis)', '[1,23]'),
    ]
    for row, (label, dual, mono, source) in zip(rows, expected, strict=True):
        assert row[:3] == (label, dual, mono) and row[3].startswith(source), label

    header, *rows = table(report, 'BICR PFS')
    assert header[1:4] == ('Population: dual / comparator', 'Dual', 'Comparator')
    for row, (month, dual, mono) in zip(rows[:3], [(12, 76, 63), (24, 71, 56), (36, 68, 51)], strict=True):
        assert row[:4] == (f'{month} months', 'All lines, 296 / 286', f'{dual}%', f'Mono {mono}%'), row
        assert '[23]' in row[4], row
    assert len(rows) == 4 and rows[3][:4] == (
        '24 months', 'First line, 171 / 84', '72% (64–79%)', 'Chemotherapy 14% (6–25%)')
    assert '[22]' in rows[3][4] and '[24]' in rows[3][4]

    header, *rows = table(report, 'OS comparison')
    assert header == ('OS comparison', 'Centrally confirmed cohorts',
                      'Five-year OS: dual vs comparator', 'Final HR (95% CI) and nominal P')
    expected = [
        ('All lines vs mono', '296 / 286 [1,26]', '74% vs 62%', '[26]', '0.61 (0.46–0.82), P=0.0009'),
        ('First line vs mono', '171 / 170 at baseline [28]', '77% vs 66%', '[27]', '0.66 (0.44–0.99), P=0.0432'),
        ('First line vs chemotherapy', '171 / 84 at baseline [24]', '[UNVERIFIED]',
         'not used as a result', '0.37 (0.24–0.57), P<0.0001'),
    ]
    for row, (comparison, cohort, rates, qualifier, hr) in zip(rows, expected, strict=True):
        assert row[:2] == (comparison, cohort), row
        assert row[2].startswith(rates) and qualifier in row[2] and row[3] == hr, row
    assert 'P=0.0432 did not cross the prespecified P=0.006 boundary' in report


def arithmetic(report):
    # All treated across lines, not the centrally confirmed efficacy population.
    p1, l1, u1 = wilson(78, 352)
    p0, l0, u0 = wilson(50, 351)
    d = p1-p0
    lower = d-hypot(p1-l1, u0-p0)
    upper = d+hypot(u1-p1, p0-l0)
    clinical_tables(report, p1, p0)
    interval = f'{100*lower:+.2f} to {100*upper:+.2f} pp'
    calculation = (f'78/352 − 50/351 = **{100*d:+.2f} pp** '
                   f'(unadjusted Newcombe 95% CI **{interval}**)')
    assert calculation in report, calculation
    assert upper >= .10, 'Revisit the proposed safety veto'
    print('PASS: ordered PFS, OS and safety table transcriptions (offline only)')
    print(f'PASS: treated grade 3–4 TRAE difference {100*d:+.2f} pp; '
          f'Newcombe 95% CI {100*lower:+.2f} to {100*upper:+.2f} pp; screen not cleared')

    # Four independent, equally sized cells; p=.5; no censoring or missing tissue.
    variance_factor = 4 * .5 * (1-.5) / .25
    half_width = Z*sqrt(variance_factor/582)
    n = ceil(variance_factor*((Z + NORMAL.inv_cdf(.8))/.10)**2)
    assert f'{100*half_width:.2f} percentage points' in report
    assert f'{n:,}` evaluable participants' in report
    print(f'PASS: hypothetical N=582 half-width {100*half_width:.2f} pp; '
          f'approximate N={n:,} for 80% power against zero, not the advancement gate')


def documents(report):
    sources = report.split('## 8. Source register\n', 1)[1].split('## 9.', 1)[0]
    ids = [int(x) for x in re.findall(r'^(\d+)\. \[', sources, re.M)]
    assert ids == list(range(1, 32)), 'Check numbered references'
    pmids = re.findall(r'pubmed\.ncbi\.nlm\.nih\.gov/(\d+)/', sources)
    assert len(pmids) == len(set(pmids)) == 23
    appendix = (ROOT/'APPENDIX.md').read_text(encoding='utf-8')
    matrix = (ROOT/'FEASIBILITY.md').read_text(encoding='utf-8')
    ranks = re.findall(r'^\| (X\d+) \| [^|]+ \| (\d/\d/\d/\d) \| (\d+) \|', appendix, re.M)
    expected = [f'X{i}' for i in range(1, 11)]
    assert [key for key, _, _ in ranks] == expected
    assert re.findall(r'^\| \*\*(X\d+)\*\*', matrix, re.M) == expected
    for key, scores, score in ranks:
        t, c, s, impact = map(int, scores.split('/'))
        assert t+c+s+2*impact == int(score), key
    for name, text in [('REPORT.md', report), ('APPENDIX.md', appendix),
                       ('FEASIBILITY.md', matrix), ('sim/results.md', (ROOT/'sim/results.md').read_text(encoding='utf-8'))]:
        assert 'Not medical advice. No cure is claimed. Human review required.' in text, name
        assert text.count('```') % 2 == 0, name
        for link in re.findall(r'\]\(([^)]+)\)', text):
            if not link.startswith(('https://', '#')):
                assert ((ROOT/name).parent/link.split('#')[0]).is_file(), (name, link)
        columns = None
        for lineno, line in enumerate(text.splitlines(), 1):
            if not line.startswith('|'):
                columns = None
                continue
            columns = columns or line.count('|')
            assert line.endswith('|') and line.count('|') == columns, (name, lineno)
    print('PASS: 31 reference labels, 23 unique PMIDs, X1–X10 scores and access rows, '
          'local file links, table widths and disclaimers (offline only)')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to retain all checks.')
    text = (ROOT/'REPORT.md').read_text(encoding='utf-8')
    arithmetic(text)
    documents(text)
