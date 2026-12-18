## 1.0.1 (unreleased)

## 1.0.0

### Added

- setup.py

## 1.0.0rc1 (2026-08-17)

### Fixed

- All-day appointments specify a time (#1)

## 1.0.0b4 (2026-08-17)

### Fixed

- Do not terminate with an error if "value" is an empty list

### Added

- Support for targeting publications at communities via h tag

### Internal

- Added a new base NostrEventMixin for the adapters and refactored the adapters

## 1.0.0b3 (2026-06-01)

### Fixed

- events had already been synchronised before they were all published
- IObjectRemovedEvent subscriber is not working
- relay_manager is not closing after sync

### Added

- Support for value pairs that are not specific to plone catalog, such as start=future

## 1.0.0b2 (2026-05-12)

### Fixed

- create_events and delete_events are called even if the number of objects is 0
- There is not enough time available to display the synchronization results for relay_manager.message_pool
- Metadata is sent to Nostr even if the publication date is in the future or the expiration_date is in the past

## 1.0.0b1 (2026-04-10)

### Fixed
- Could not "make create-site"
- TestSetupUninstall

## 1.0.0a3 (2026-03-31)

### Fixed
- nomalize_tags/expand_tags method cannot flatten nested values
- creator tag does not work correctly

### Added
- Attribute type (LearningResource)

### Internal

- Renamed adapter attributes
- Renamed methode nomalize_tags to expand_tags

## 1.0.0a2 (2026-03-27)

### Fixed
- Filters not working in check_obj
- Attribute Error if user not exist
- Attribute Error: RequestObject has no URL3

### Updated
- Project description
- Translation

### Internal
- Moved normalize_tags to amb_event.py

## 1.0.0a1 (2026-03-25)

### Added

- Added tags for adapter amb_event (inLanguage, creator:name, dateCreated, datePublished, dateModified, Keywords and External References).

### Fixed
- The control panel is not unregistered when the package is uninstalled.
- URL replace was hard coded.

### Updated
- German translation

## 1.0.0a0 (2026-03-10)