"""Print each skipped test with its reason and the surefire totals (last output of the test run)."""
import glob
import xml.etree.ElementTree as ET

tests = failures = errors = skipped = 0
lines = []
for f in sorted(glob.glob('target/surefire-reports/TEST-*.xml')):
    root = ET.parse(f).getroot()
    tests += int(root.get('tests', 0))
    failures += int(root.get('failures', 0))
    errors += int(root.get('errors', 0))
    skipped += int(root.get('skipped', 0))
    for tc in root.iter('testcase'):
        s = tc.find('skipped')
        if s is not None:
            lines.append('SKIPPED %s.%s - %s' % (tc.get('classname'), tc.get('name'), s.get('message') or 'annotated @Disabled upstream'))
print('=== Skipped tests (from surefire reports) ===')
for line in lines:
    print(line)
print('=== Surefire totals: tests=%d passed=%d failures=%d errors=%d skipped=%d ===' % (tests, tests - failures - errors - skipped, failures, errors, skipped))
