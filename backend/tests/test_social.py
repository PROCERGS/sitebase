from plone.app.testing import SITE_OWNER_NAME
from plone.app.testing import SITE_OWNER_PASSWORD
from procergs.sitebase.testing import FUNCTIONAL_TESTING

import requests
import transaction
import unittest


class TestSocial(unittest.TestCase):
    layer = FUNCTIONAL_TESTING

    def test_profiles(self):
        url = self.layer["portal"].absolute_url()
        transaction.commit()
        panel = url + "/@controlpanels/socialmedia"
        headers = {"Accept": "application/json"}
        auth = SITE_OWNER_NAME, SITE_OWNER_PASSWORD
        profile = "procergs_social_instagram"
        with requests.Session() as session:
            session.headers.update(headers)
            session.auth = auth
            response = session.get(panel, timeout=15)
            self.assertEqual(response.status_code, 200, response.text[:500])
            panel_schema = response.json()["schema"]
            self.assertIn(profile, panel_schema["properties"])
            self.assertEqual(len(panel_schema["fieldsets"]), 1)
            group = panel_schema["fieldsets"][0]
            self.assertEqual(group["id"], "default")
            fields = group["fields"]
            self.assertIn("share_social_data", fields)
            self.assertEqual(fields[-25], "procergs_social_bluesky")
            self.assertTrue(all(
                name.startswith("procergs_social_") for name in fields[-25:]
            ))
            data = response.json()["data"]
            self.assertIn("share_social_data", data)
            self.assertIn(profile, data)
            for value, status in [("javascript:test", 400), ("https://example.org/rs", 204), ("", 204)]:
                response = session.patch(panel, json={profile: value}, timeout=15)
                self.assertEqual(response.status_code, status, response.text[:500])
                site = requests.get(url + "/@site", headers=headers, timeout=15).json()
                expected = [{"id": "instagram", "title": "Instagram", "href": value}] if status == 204 and value else []
                self.assertEqual(site["social_profiles"], expected)
