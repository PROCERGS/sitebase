from procergs.sitebase import PACKAGE_NAME
from Products.GenericSetup.upgrade import listUpgradeSteps


class TestSetupInstall:
    def test_addon_installed(self, installer):
        """Test if procergs.sitebase is installed."""
        assert installer.is_product_installed(PACKAGE_NAME) is True

    def test_browserlayer(self, browser_layers):
        """Test that IBrowserLayer is registered."""
        from procergs.sitebase.interfaces import IBrowserLayer

        assert IBrowserLayer in browser_layers

    def test_latest_version(self, profile_last_version):
        """Test latest version of default profile."""
        assert profile_last_version(f"{PACKAGE_NAME}:default") == "1002"

    def test_social_upgrade_preserves_profiles(self, portal):
        from plone.registry.interfaces import IRegistry
        from zope.component import getUtility

        registry = getUtility(IRegistry)
        registry["plone.procergs_social_instagram"] = "https://example.org/rs"
        del registry.records["plone.procergs_social_youtube"]
        steps = listUpgradeSteps(
            portal.portal_setup, f"{PACKAGE_NAME}:default", ("1001",)
        )
        step = next(item for item in steps if item["dest"] == ("1002",))
        step["step"].doStep(portal.portal_setup)
        assert registry["plone.procergs_social_instagram"] == "https://example.org/rs"
        assert not registry["plone.procergs_social_youtube"]
