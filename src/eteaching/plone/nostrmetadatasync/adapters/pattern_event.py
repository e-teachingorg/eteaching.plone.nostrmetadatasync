import inspect

from DateTime import DateTime
from plone import api
from zope.component import adapter
from zope.interface import Interface, implementer

from eteaching.plone.nostrmetadatasync.adapters import base
from eteaching.plone.nostrmetadatasync.interfaces import INostrPatternEvent


@implementer(INostrPatternEvent)
@adapter(Interface)
class NostrPatternEvent(base.NostrEventMixin):
    """Interface for Nostr pattern Event that reads
    its data from a Plone pattern supported type.

    Kind Number: 30144
    Event Range: Addressable
    Defined in: NIP-DIDACTIC (companion to NIP-AMB)
    https://nostrhub.io/naddr1qvzqqqrcvypzp0wzr7fmrcktw4sgemxh5zsq5auh08vnvlwf0x9anusn7pkft0zgqqgx2er4vejk2epdv35kgctrw35kx3w4057

    // Usage with pynostr

    from pynostr.event import Event
    from eteaching.plone.nostrmetadatasync.interfaces import
                                INostrPattern

    pattern_event = INostrPatternEvent(MyPatternSupportedType)
    tags = pattern_event.tags()
    content = pattern_event.content()
    kind = pattern_event.kind

    nostr_event = Event(kind=kind, content=content, tags=tags)
    """

    def __init__(self, context):
        self.context = context

    def kind(self):
        return 30144

    def tags(self):
        tags = (
            ("d", self.uid()),
            ("type", self._type()),
            ("name", self._title()),
            ("description", self._description()),
            ("t", self._keywords()),
            ("inLanguage", self._in_language()),
            ("creator", self._creator()),
            ("dateCreated", self._date_created()),
            ("datePublished", self._date_published()),
            ("dateModified", self._date_modified()),
            ("r", self._url()),
            ("h", self._community_pubkeys()),
        )

        # Filter elements that are None
        filtered = tuple(item for item in tags if item[1] is not None)
        # Expand tuple values
        normalized = self._expand_tags(*filtered)

        return normalized

    def _type(self):
        """ Das ist eigentlich kein Pattern! """
        return "TeachingMeasure"

    def _keywords(self):
        return getattr(self.context, "subject", None)

    def _in_language(self):
        return getattr(self.context, "language", None)

    def _creator(self):
        creator_ids = getattr(self.context, "creators", None)
        creator_objs = []
        for creator_id in creator_ids:
            user = api.user.get(username=creator_id)
            if user:
                creator_name = user.getProperty("fullname")
            if creator_name:
                creator_objs.append({"name": creator_name})
            else:
                creator_objs.append({"name": creator_id})
        if creator_objs:
            return tuple(creator_objs)
        return None

    def _date_created(self):
        c = getattr(self.context, "created", None)
        if inspect.ismethod(c):
            if isinstance(c(), DateTime):
                return c().ISO8601()
        return None

    def _date_published(self):
        c = getattr(self.context, "effective", None)
        if inspect.ismethod(c):
            if isinstance(c(), DateTime):
                if c().year() > 2000:  # If there are invalid date entries
                    return c().ISO8601()
                else:
                    return self.amb_date_created()
        return None

    def _date_modified(self):
        c = getattr(self.context, "modified", None)
        if inspect.ismethod(c):
            if isinstance(c(), DateTime):
                return c().ISO8601()
        return None

    def _community_pubkeys(self):
        ca = api.portal.get_registry_record(
            "nostrmetadatasync-settings.communities_amb", default=None
        )
        return ca
