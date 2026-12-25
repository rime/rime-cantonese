#!/usr/bin/env python3
"""Validate Rime Cantonese *.dict.yaml files in CI without external dependencies.

Uses the same Jyutping phonotactic validator (TestSet.LOOSE + upstream allowlist)
as CanCLID/rime-cantonese-upstream, plus tone-marked loanword syllable checks
for jyut6ping3.lettered.dict.yaml.
"""

from pathlib import Path
import re
import sys


class ValidationStatus:
    VALID = 0
    UNCOMMON = 1
    INVALID = 2


class Validator:
    def __init__(self, groups):
        self.groups = groups

    def test(self, test_set):
        return max(self.test_rule(rule_set) for rule_set in test_set.values())

    def test_rule(self, rule_set):
        for level, matchers in rule_set:
            if all(self.match(matcher, group) for matcher, group in zip(matchers, self.groups)):
                return level
        return ValidationStatus.VALID

    @staticmethod
    def match(matcher, group):
        return matcher is None or group in ['' if part == '-' else part for part in matcher.split(' ')]


class TestSet:
    valid, alert, error = ValidationStatus.VALID, ValidationStatus.UNCOMMON, ValidationStatus.INVALID
    LOOSE = {
        'Onset - Nucleus - Coda': [
            (valid, ('- h', '-', 'm ng')),
            (error, (None, '-', None)),
            (valid, ('z c s j', 'yu', '-')),
            (error, (None, 'yu', '-')),
            (alert, ('w', 'i', '-')),
            (error, ('w', 'i', 'n t')),
            (error, ('w', 'u', 'ng k')),
        ],
        'Nucleus - Coda': [
            (error, (None, 'o', 'm p')),
            (alert, (None, 'e', 't')),
            (error, (None, 'e', 'n')),
            (valid, (None, 'oe', '- ng k')),
            (valid, ('- z c', 'oe', 't')),
            (error, (None, 'oe', None)),
            (valid, (None, 'eo', 'i n t')),
            (error, (None, 'eo', None)),
            (error, (None, 'i', 'i')),
            (error, (None, 'u', 'u m p')),
            (valid, (None, 'yu', '- n t')),
            (error, (None, 'yu', None)),
        ],
        'Onset - Coda': [
            (error, ('gw kw w', None, 'u')),
            (alert, ('b p m f gw kw w', None, 'm p')),
        ],
        'Onset - Nucleus': [
            (error, ('- b p m f ng gw kw w', 'oe eo yu', None)),
            (valid, ('-', 'e', '-')),
            (alert, ('-', 'e', 'i')),
            (error, ('-', 'e', None)),
            (valid, ('-', 'u', 'ng k')),
            (alert, ('-', 'i', 'k')),
            (error, ('-', 'i u', None)),
            (valid, ('ng', 'i', 't')),
            (alert, ('- ng gw kw w', 'e', None)),
            (valid, ('gw kw', 'i', 'ng k')),
            (error, ('ng gw kw', 'i u', None)),
            (valid, ('d t n l h z c s j', 'u', 'ng k')),
            (error, ('d t n l h z c s j', 'u', None)),
        ],
    }


JYUTPING_RE = re.compile(
    r'^([gk]w?|ng|[bpmfdtnlhwzcsj]?)(?![1-6]$)(aa?|oe?|eo?|y?u|i?)(ng|[iumnptk]?)([1-6])$'
)

# Cantonese-adapted English/loanword syllables permitted in jyut6ping3.lettered.dict.yaml
LETTERED_LOAN_RE = re.compile(
    r'^(?:gw|kw|ng|[bcdfghjklmnpstvwz]|[bfgkps]l|[bdfgkpt]r|s[ptk])?'
    r'(?:aa?|ee?|ii?|oo?|uu?|oe|eo|yu|m|ng)'
    r'(?:ng|ks|[iumnptks])?[1-6]$'
)

# Syllables explicitly whitelisted in CanCLID/rime-cantonese-upstream/scripts/ignore.csv
UPSTREAM_IGNORED_SYLLABLES = {
    'bam1', 'bam2', 'bam4', 'bek1', 'bek3', 'bek4', 'dep6', 'deu6',
    'et3', 'fing6', 'gep1', 'gep2', 'gep6', 'gwek4', 'gwi1', 'gwit1',
    'it3', 'jen1', 'jo1', 'jo3', 'kaat1', 'kem2', 'kem4', 'ki1',
    'lem2', 'lu1', 'lu3', 'lu4', 'mam1', 'met6', 'meu1', 'mon1', 'mu1',
    'ngaak2', 'ngaam1', 'ngaang2', 'ngaau1', 'ngai1', 'ngan1', 'ngan2',
    'ngau1', 'ngo2', 'noi2', 'nong2', 'oet1', 'ti4', 'wau1', 'wi1',
    'zep2', 'zep4',
}

WEIGHT_RE = re.compile(r'^\d+(?:\.\d+)?%?$')


def validate_jyutping(syllable: str) -> bool:
    if syllable in UPSTREAM_IGNORED_SYLLABLES:
        return True
    match = JYUTPING_RE.match(syllable)
    if match is None:
        return False
    return Validator(match.groups()).test(TestSet.LOOSE) != ValidationStatus.INVALID


def check_dict_file(path: Path, mode: str) -> int:
    errors = 0
    lines = path.read_text(encoding='utf-8').splitlines()
    for idx, raw_line in enumerate(lines, 1):
        if raw_line.startswith(('<<<<<<<', '=======', '>>>>>>>')):
            print(f'ERROR: [{path.name}:{idx}] Merge conflict marker detected: {raw_line!r}', file=sys.stderr)
            errors += 1
    if '...' not in lines:
        print(f'ERROR: [{path.name}] Missing YAML end-of-header marker "..."', file=sys.stderr)
        return errors + 1

    body_start = lines.index('...') + 1
    seen = set()

    for line_no, line in enumerate(lines[body_start:], body_start + 1):
        if not line or line.startswith('#'):
            continue

        if mode == 'header_only':
            print(f'ERROR: [{path.name}:{line_no}] Unexpected entry in meta dictionary: {line!r}', file=sys.stderr)
            errors += 1
            continue

        parts = line.split('\t')

        if mode == 'word_only':
            if len(parts) != 1 or not parts[0] or parts[0].strip() != parts[0]:
                print(f'ERROR: [{path.name}:{line_no}] Malformed word-only entry: {line!r}', file=sys.stderr)
                errors += 1
            continue

        max_cols = 3 if mode == 'chars' else 2
        if not (2 <= len(parts) <= max_cols) or not parts[0] or not parts[1]:
            print(f'ERROR: [{path.name}:{line_no}] Invalid column format: {line!r}', file=sys.stderr)
            errors += 1
            continue

        if len(parts) == 3 and not WEIGHT_RE.match(parts[2]):
            print(f'ERROR: [{path.name}:{line_no}] Invalid weight {parts[2]!r}: {line!r}', file=sys.stderr)
            errors += 1

        if line in seen:
            print(f'ERROR: [{path.name}:{line_no}] Duplicate entry: {line!r}', file=sys.stderr)
            errors += 1
        seen.add(line)

        syllables = parts[1].split(' ')
        if '' in syllables:
            print(
                f'ERROR: [{path.name}:{line_no}] Leading, trailing, or consecutive spaces in code: {line!r}',
                file=sys.stderr,
            )
            errors += 1
            continue

        for syl in syllables:
            if validate_jyutping(syl):
                continue
            if mode == 'lettered' and LETTERED_LOAN_RE.match(syl):
                continue
            print(
                f'ERROR: [{path.name}:{line_no}] Invalid Jyutping syllable {syl!r} in {parts[0]!r}: {parts[1]!r}',
                file=sys.stderr,
            )
            errors += 1

    print(f'Checked {path.name}: {len(lines) - body_start} lines after header, {errors} error(s).')
    return errors


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    targets = [
        ('jyut6ping3.dict.yaml', 'header_only'),
        ('jyut6ping3.chars.dict.yaml', 'chars'),
        ('jyut6ping3.words.dict.yaml', 'words'),
        ('jyut6ping3.lettered.dict.yaml', 'lettered'),
        ('jyut6ping3.phrase.dict.yaml', 'word_only'),
        ('jyut6ping3.maps.dict.yaml', 'word_only'),
    ]

    total_errors = 0
    for filename, mode in targets:
        path = repo_root / filename
        if not path.is_file():
            print(f'ERROR: Missing dictionary file {filename}', file=sys.stderr)
            total_errors += 1
            continue
        total_errors += check_dict_file(path, mode)

    return 1 if total_errors else 0


if __name__ == '__main__':
    sys.exit(main())
