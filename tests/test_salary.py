import unittest, math
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

def salary_summary(values):
    """Arithmetic oracle for documented scalar observations, not a pay parser."""
    x=sorted(values)
    def q(p):
        h=(len(x)-1)*p
        i=math.floor(h)
        return x[i]+(h-i)*(x[min(i+1,len(x)-1)]-x[i])
    return {'n':len(x),'min':min(x) if x else None,'max':max(x) if x else None,'median':q(.5) if x else None,'p25':q(.25) if len(x)>=10 else None,'p75':q(.75) if len(x)>=10 else None}

def cohort_values(rows):
    """Test-only normalization oracle for structured, already-parsed pay fixtures."""
    groups={}; seen=set()
    for row in rows:
        if row['id'] in seen:continue
        seen.add(row['id'])
        if row['bucket']=='excluded' or row['compensation']!='base':continue
        lo,hi=row['min'],row['max']
        if lo is None or hi is None or lo>hi:continue
        key=tuple(row[k] for k in ['country','role','tax','period','employment','currency'])
        groups.setdefault(key,[]).append((lo+hi)/2)
    return groups

def disclosure_rate(disclosed,total):
    if total<0 or disclosed<0 or disclosed>total:raise ValueError('invalid counts')
    return 100*disclosed/total if total else None

def convert_usd_uzs(amount,quote,units=1,verified=False):
    if not verified or quote is None:return None
    if quote<=0 or units<=0:raise ValueError('invalid FX quote')
    return amount*quote/units

class SalaryArithmeticOracle(unittest.TestCase):
    def test_type7(self):
        self.assertEqual(salary_summary(range(100,1001,100)),{'n':10,'min':100,'max':1000,'median':550,'p25':325,'p75':775})
    def test_small_sample(self):
        self.assertEqual(salary_summary([100,200,300,400]),{'n':4,'min':100,'max':400,'median':250,'p25':None,'p75':None})
    def test_empty_and_single(self):
        self.assertIsNone(salary_summary([])['median']);self.assertEqual(salary_summary([123])['median'],123)
    def test_disclosure_denominator(self):
        # Three numeric disclosures among five returned records, not 3/3 usable salaries.
        self.assertEqual(disclosure_rate(3,5),60)
        self.assertIsNone(disclosure_rate(0,0))
        with self.assertRaises(ValueError):disclosure_rate(6,5)
    def test_fx_direction_and_quote_units(self):
        # Synthetic quote: 100 USD = 1,250,000 UZS; no live exchange-rate claim.
        self.assertEqual(convert_usd_uzs(800,1250000,100,True),10000000)
    def test_unverified_and_invalid_fx(self):
        self.assertIsNone(convert_usd_uzs(800,1250000,100,False))
        self.assertIsNone(convert_usd_uzs(800,None,1,True))
        with self.assertRaises(ValueError):convert_usd_uzs(800,-1,1,True)
        with self.assertRaises(ValueError):convert_usd_uzs(800,1250000,0,True)
    def test_cohorts_dedupe_and_bounds(self):
        base={'id':'one','bucket':'confirmed','compensation':'base','min':100,'max':200,'country':'UZ','role':'support','tax':'gross','period':'monthly','employment':'employee','currency':'USD'}
        rows=[base,dict(base),dict(base,id='net',tax='net'),dict(base,id='unknown',tax='unknown'),dict(base,id='hourly',period='hourly'),dict(base,id='contract',employment='contractor'),dict(base,id='other-country',country='DE'),dict(base,id='other-currency',currency='UZS')]
        rows.extend([dict(base,id='open-min',max=None),dict(base,id='open-max',min=None),dict(base,id='bonus',compensation='variable'),dict(base,id='excluded',bucket='excluded'),dict(base,id='bad-range',min=300,max=200)])
        groups=cohort_values(rows)
        self.assertEqual(len(groups),7)
        self.assertEqual(sum(len(v) for v in groups.values()),7)
        self.assertTrue(all(v==[150] for v in groups.values()))
