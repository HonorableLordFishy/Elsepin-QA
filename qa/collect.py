"""Collect only QA evidence and make a short machine record and local visual report."""
import argparse
import csv
import json
from pathlib import Path
import subprocess
import sys
import time

from cases import ROOT, groups
sys.path.insert(0, str(ROOT/'scripts'))
import review_screens

REPO = 'N3moStudio/Elsepin-QA'
CACHE = ROOT/'.build/qa'


def run_info(run):
    # Older gh versions do not expose run_attempt in gh run view.
    data = json.loads(subprocess.check_output(
        ['gh', 'api', f'repos/{REPO}/actions/runs/{int(run)}'], timeout=90))
    return dict(headSha=data['head_sha'], headBranch=data['head_branch'],
                status=data['status'], conclusion=data['conclusion'],
                displayTitle=data['display_title'], url=data['html_url'],
                attempt=data['run_attempt'], path=data['path'])


def download(run, artifact, dest):
    if (dest/'.downloaded').is_file():
        return True
    dest.mkdir(parents=True, exist_ok=True)
    result = subprocess.run(['gh','run','download',str(run),'-R',REPO,'-n',artifact,'-D',str(dest)],
                            timeout=1200)
    if result.returncode:
        print('Unavailable artifact', artifact, file=sys.stderr)
        return False
    (dest/'.downloaded').touch()
    return True


def summarize(folder, expected, previous=None):
    outcomes, frames = review_screens.evidence(folder, show_missing=True)
    if not expected:
        expected = list(outcomes)
    if not expected:
        raise ValueError('No verified selectors. Inspect the build or fixture failure.')
    unexpected = set(outcomes) - set(expected)
    if unexpected:
        raise ValueError('Unexpected results '+str(sorted(unexpected)))
    record = []
    for test in expected:
        history = outcomes.get(test, [])
        status = {'passed':'pass','skipped':'skip','failed':'fail'}.get(
            history[-1] if history else '', 'incomplete')
        if status == 'pass' and len(history) > 1:
            status = 'retry-pass'
        images = frames.get(test, [])
        count = sum(item[2].is_file() for item in images)
        record.append((test,status,' -> '.join(history),f'{count}/{len(images)}'))
    if outcomes or frames:
        report = review_screens.render(folder,previous,show_missing=True)
        (folder/'review.html').write_text('\n'.join(report),encoding='utf-8')
    return record


def fetch(run, wait, previous):
    info = run_info(run)
    if info['path'] != '.github/workflows/validate-native.yml':
        raise ValueError('Choose a native QA run')
    deadline = time.monotonic() + 14400
    while info['status'] != 'completed' and wait and time.monotonic() < deadline:
        time.sleep(90)
        info = run_info(run)
    if info['status'] != 'completed':
        raise ValueError('Run still open. Use --wait or return after completion.')
    suite = info['displayTitle'].split(' · ')[-1]
    suites = groups()
    if suite not in suites and suite not in ('single','recovery-130'):
        raise ValueError('Choose qa-18, a qa-* group or a named single/recovery-130 subset')
    targets = ['qa-core','qa-custom-widget','qa-saved-widget','qa-pan'] if suite == 'qa-18' else [suite]
    dest = CACHE/f"{run}-{info['attempt']}"
    dest.mkdir(parents=True, exist_ok=True)
    (dest/'run.json').write_text(json.dumps(info,indent=2),encoding='utf-8')
    old = None
    if previous:
        old = CACHE/previous
        if not (old/'run.json').is_file():
            raise ValueError('Previous local run not found. Use the directory name RUN-ATTEMPT.')
    print(info['url'],info['headBranch'],info['headSha'],info['conclusion'])
    rows = []
    for target in targets:
        focused = target not in suites
        name = 'focused' if focused else target
        folder = dest/name
        artifact = 'simulator-validation-evidence' if focused else 'screen-check-'+name
        if not download(run,artifact,folder) or not (folder/'outcomes.json').is_file():
            download(run,f'xctest-{name}-outcomes',folder)
        prior = None
        if old:
            prior = old/name
            if not prior.is_dir():
                selected = set(review_screens.evidence(folder,show_missing=True)[0])
                matches = [p for p in old.iterdir() if p.is_dir() and selected.intersection(
                    review_screens.evidence(p,show_missing=True)[0])]
                prior = matches[0] if len(matches)==1 else None
                if not prior:
                    print('Compare across groups manually in',old)
        data = summarize(folder,suites.get(name),prior)
        rows.extend((name,*row) for row in data)
    with (dest/'summary.csv').open('w',newline='',encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['suite','test','outcome','attempts','available_frames'])
        writer.writerows(rows)
    from collections import Counter
    print(dict(Counter(row[2] for row in rows)), 'No frames',sum(r[-1].startswith('0/') for r in rows))
    print(dest,'— read summary.csv and open each available review.html')
    if info['conclusion'] != 'success' or any(r[2] != 'pass' for r in rows):
        return 1
    return 0


if __name__ == '__main__':
    import re
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run', type=int)
    parser.add_argument('--wait',action='store_true')
    parser.add_argument('--previous',help='Downloaded baseline RUN-ATTEMPT, e.g. 12345-1')
    opts = parser.parse_args()
    if opts.previous and not re.fullmatch(r'\d+-\d+',opts.previous):
        parser.error('Expected RUN-ATTEMPT')
    sys.exit(fetch(opts.run,opts.wait,opts.previous))
