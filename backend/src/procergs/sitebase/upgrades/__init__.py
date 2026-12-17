from plone.registry.interfaces import IRegistry
from procergs.sitebase.controlpanel.social import ISocialProfiles
from zope.component import getUtility


def register_social_profiles(context):
    getUtility(IRegistry).registerInterface(ISocialProfiles, prefix="plone")
