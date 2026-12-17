from plone.base.interfaces.controlpanel import ISocialMediaSchema
from plone.registry.interfaces import IRegistry
from plone.restapi.controlpanels.registry import SocialMediaControlpanel
from plone.restapi.services.site.get import Site
from plone.restapi.services.site.get import SiteGet
from urllib.parse import urlsplit
from zope import schema
from zope.component import getUtility
from zope.interface import Interface


def valid_url(value):
    if not value:
        return True
    try:
        url = urlsplit(value)
        port = url.port
        return bool(
            url.scheme in {"http", "https"}
            and url.hostname
            and url.username is None
            and port != 0
            and "\\" not in value
            and not any(char.isspace() or ord(char) < 32 for char in value)
        )
    except ValueError:
        return False


def profile(title):
    return schema.TextLine(
        title=title,
        description="URL pública completa (https://...)",
        required=False,
        default="",
        constraint=valid_url,
    )


class ISocialProfiles(Interface):
    procergs_social_bluesky = profile("Bluesky")
    procergs_social_discord = profile("Discord")
    procergs_social_docker = profile("Docker")
    procergs_social_facebook = profile("Facebook")
    procergs_social_flickr = profile("Flickr")
    procergs_social_github = profile("GitHub")
    procergs_social_gitlab = profile("GitLab")
    procergs_social_instagram = profile("Instagram")
    procergs_social_linkedin = profile("LinkedIn")
    procergs_social_mastodon = profile("Mastodon")
    procergs_social_medium = profile("Medium")
    procergs_social_rss = profile("RSS")
    procergs_social_slack = profile("Slack")
    procergs_social_soundcloud = profile("SoundCloud")
    procergs_social_spotify = profile("Spotify")
    procergs_social_stackoverflow = profile("Stack Overflow")
    procergs_social_telegram = profile("Telegram")
    procergs_social_threads = profile("Threads")
    procergs_social_tiktok = profile("TikTok")
    procergs_social_twitch = profile("Twitch")
    procergs_social_twitter = profile("X (Twitter)")
    procergs_social_website = profile("Site")
    procergs_social_whatsapp = profile("WhatsApp")
    procergs_social_xing = profile("XING")
    procergs_social_youtube = profile("YouTube")


class ISiteSocialMedia(ISocialMediaSchema, ISocialProfiles):
    """Native sharing settings and public profiles."""


class SocialPanel(SocialMediaControlpanel):
    schema = ISiteSocialMedia


def public_profiles():
    registry = getUtility(IRegistry)
    profiles = []
    for name, definition in schema.getFieldsInOrder(ISocialProfiles):
        href = registry.get(f"plone.{name}", "")
        if href and valid_url(href):
            profiles.append({
                "id": name.removeprefix("procergs_social_"),
                "title": definition.title,
                "href": href,
            })
    return profiles


class SocialSite(Site):
    def __call__(self, expand=False):
        result = super().__call__(expand)
        if expand:
            result["site"]["social_profiles"] = public_profiles()
        return result


class SocialSiteGet(SiteGet):
    def reply(self):
        return SocialSite(self.context, self.request)(expand=True)["site"]
