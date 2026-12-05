import unittest, math
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

def canonical_fixture_url(url):
    """Test-only conservative URL oracle; not a runtime web canonicalizer."""
    parts=urlsplit(url)
    query=[(k,v) for k,v in parse_qsl(parts.query,keep_blank_values=True) if k.lower() not in {'utm_source','utm_medium','utm_campaign'}]
    return urlunsplit((parts.scheme,parts.netloc,parts.path,urlencode(query),parts.fragment))

def comparison_fixture(prior_access,current_status,seen,previous_pay,current_pay):
    """Test-only already-classified comparison model, not a vacancy classifier."""
    if not prior_access:return {'discovery':'unknown','lifecycle':'not_rechecked','changes':[],'quality':'unavailable'}
    life={'confirmed_open':'still_active','archived_closed':'closed','inaccessible':'removed_or_inaccessible','not_rechecked':'not_rechecked'}.get(current_status,'unclear')
    changes=[]
    if seen and previous_pay is not None and current_pay is not None and previous_pay!=current_pay:changes=['advertised_salary_changed']
    if seen and previous_pay is not None and current_pay is None:changes=['salary_disclosure_removed']
    return {'discovery':'previously_seen' if seen else 'newly_discovered','lifecycle':life,'changes':changes,'quality':'comparable'}

class ComparisonOracleChecks(unittest.TestCase):
    def test_job_id_query_not_stripped(self):
        self.assertEqual(canonical_fixture_url('https://example.invalid/jobs?id=123&utm_source=test'),'https://example.invalid/jobs?id=123')
    def test_distinct_job_ids_not_merged(self):
        self.assertNotEqual(canonical_fixture_url('https://example.invalid/jobs?id=1'),canonical_fixture_url('https://example.invalid/jobs?id=2'))
    def test_no_history_not_all_new(self):
        result=comparison_fixture(False,'confirmed_open',False,None,500)
        self.assertEqual(result['discovery'],'unknown');self.assertEqual(result['quality'],'unavailable')
    def test_active_and_changed_can_overlap(self):
        result=comparison_fixture(True,'confirmed_open',True,500,600)
        self.assertEqual(result['discovery'],'previously_seen');self.assertEqual(result['lifecycle'],'still_active');self.assertEqual(result['changes'],['advertised_salary_changed'])
    def test_inaccessible_not_closed(self):
        self.assertEqual(comparison_fixture(True,'inaccessible',True,500,500)['lifecycle'],'removed_or_inaccessible')
    def test_closed_needs_closure_input(self):
        self.assertEqual(comparison_fixture(True,'archived_closed',True,500,500)['lifecycle'],'closed')
    def test_fx_only_change_not_salary_change(self):
        # Original pay unchanged; display FX value is intentionally not part of salary comparison.
        self.assertEqual(comparison_fixture(True,'confirmed_open',True,500,500)['changes'],[])
    def test_missing_pay_not_decrease(self):
        self.assertEqual(comparison_fixture(True,'confirmed_open',True,500,None)['changes'],['salary_disclosure_removed'])
