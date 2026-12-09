# Little Summit Labs — combined to-do list

*This file is public on the studio site, like everything in this repo.*

Built on 2026-11-05 (last updated 2026-12-09: netmap v1.0.0 for personal use, made ready for TestFlight (nmuschin/netmap#33). 2026-12-08: Bellwether's four open items done — alternate day schedules pinned to explicit dates, background top-up, a guarded reminder ceiling, a localized "Weekdays", the 1.0 checklist and a paste-your-schedule import (nmuschin/Bellwether#6–#13); it still has never been built for a device. 2026-12-08: FairCarCompare checked against AAA's calculator for nine cars (nmuschin/carcost#25) and its launch groundwork for M5 merged: privacy and about pages, cookie-free analytics, a feedback prompt, sitemap and share image (#26). 2026-12-08: netmap's icon checked on the Mac and iPhone, and its roadmap and README brought up to date (nmuschin/netmap#32). 2026-12-07: TrialRun's icon, coral accent and podcast cover, merged (nmuschin/TrialRun#3, #43). 2026-12-06: every repo rechecked, nothing new merged since Dec 4; Poley Remote's temperature-history branch noted. 2026-12-04: every repo rechecked; Poley Remote's charging history, Live Activity, charge locations and Apple Watch app; home-assistant-config#2 open; netmap's device configs now save to iCloud (#30), iPhone alerts limited with a calm-down (#31), and the Development schema completed. 2026-12-03: open PRs merged across repos (HLB #21, JobTrack #2, Cite It Right #9, diabetes-project #3, TrialRun #1, carcost #24, waymarkstudy #4, home-assistant-config #1); home-assistant-config added. 2026-12-03: netmap's Mac app checks done and #29 merged. 2026-12-02: every repo rechecked; the four Polestar side projects added (ChargeLedger, TrialRun, MileMarker, Poley Remote); FairCarCompare's catalogue, compare page, share links and dealer sheet (M2–M4), ten guides and tools; HLB's widget fits smaller iPhones (#26); Cite It Right's UI-review PR (#9, open); icons for the three Polestar side projects, MileMarker, Poley Remote and ChargeLedger, merged. 2026-12-01: Cite It Right's App Store and Chrome Web Store listings merged (nmuschin/CiteItRight#6). 2026-11-30: CellarStories' verdict carried into shared tastings (#13); CellarStories' importer no longer invents scores for unscored notes (#12), and what to do with the handwritten journal written up in #11; netmap's iPhone app running on a device, with iCloud sync and alerts working; netmap's README build status (#27) and always-on watcher (#28) merged; the Mac kept awake while plugged in instead of an always-on box. 2026-11-28: CellarStories' “would buy again” verdict shipped, migration 0013 applied to production first (#9); HLB ready for iPhone Duo (nmuschin/HighLowBuffalo#25); CellarStories' wine-club question decided and shipped (#8, #10), and #7 merged; netmap's app icon merged (#26); netmap's port 53 found and fixed (#24), and SYN scans' closed and filtered counts shown (#25). 2026-11-27: netmap's SYN scans checked on the Mac and #22–#23 merged; every repo rechecked; plan pushed back another week; netmap's roadmap finished (#11–#21); CellarStories' tasting guide and two open PRs; FairCarCompare (carcost) added. 2026-11-26: diabetes-project's Medicare prescriber pull merged and its items brought up to date. 2026-11-25: studio design system and shared Swift file added under Studio. 2026-11-22: repo-rename references fixed in every repo. 2026-11-21: every repo rechecked, nothing new merged; hardware builds added; plan pushed back a week. 2026-11-20: netmap's merged roadmap work and #11; Android Studio installed; branch clean-up; repo renamed littlesummitlabs. 2026-11-19: Bellwether and CellarStories icons. 2026-11-18: every repo reviewed again; studio renamed Little Summit Labs; HLB's first TestFlight upload; netmap's tests pass; diabetes-project's analysis and manuscript draft) from every connected repo's TODO.md, PLAN*.md, ROADMAP.md, README "next steps", docs and code comments. Open pull requests are listed with the item they belong to. Covers 22 repos; netmap and diabetes-project were added on 2026-11-05, the two hardware builds on 2026-11-21, FairCarCompare (carcost) on 2026-11-27, the four Polestar side projects on 2026-12-02, and home-assistant-config on 2026-12-03.

**How it's ordered:** first fixes for problems people can hit today, then apps that are built and only need launch steps, then feature work. Within each tier, the item that finishes an app comes before the one that starts something new.

**Who does it:**
- 🧑 You: Apple Developer portal, App Store Connect, Xcode and Android Studio on your Mac, real devices, dashboards.
- 🤖 Me: code, docs and pages I can do from a session.
- 🤝 Both: I prepare it and you finish it.

---

## Tier 0 — Fix now (people can hit these today)

- [x] **CellarStories: the "Continue with Apple" button.** Already hidden since 2026-10-20 behind `APPLE_SIGN_IN_ENABLED = false`; its `TODO.md` was out of date (fixed in nmuschin/CellarStories#1). To bring it back: configure the Apple provider (`docs/deployment-guide.md` C3), then flip the flag. 🧑
- [x] **Waymark Study: password-reset emails.** The sending domain `updates.waymarkstudy.com` is verified in Resend, and `MAIL_FROM` and `APP_URL` were already set on the host (confirmed 2026-11-08). Worth one test: request a reset for a second address you own and check it arrives. 🧑
- [x] **QuoteBloom: `TODO.md` was copied into the app bundle.** Fixed in nmuschin/QuoteBloom#1, merged 2026-11-05. The same PR fixed the macOS build: the iOS-only widget is now embedded only in the iOS build. Confirmed in Xcode on iOS and macOS. 🤝

## Decide this week (these have lead time and block several launches)

- [ ] **Developer account: going with an organization account** (decided 2026-11-10, to keep your legal name off the App Store). An individual account shows your legal name as the seller; an organization account shows the company's legal name instead. Apple doesn't accept a DBA or trade name, so this needs a real legal entity. In order: (1) pick the studio name; (2) form an LLC under that name, and ask about a state or registered-agent setup that keeps your name out of public filings; (3) EIN; (4) D-U-N-S number (free, can take a week or two); (5) the domain, with a public website and an email at it, which Apple checks; (6) enroll the organization ($99/year); (7) move the apps over with App Transfer or recreate their records. **Until then, don't release anything publicly**, because the first public release shows the seller name. Internal TestFlight is fine. 🧑
- [x] **Studio name: Little Summit Labs** (decided 2026-11-18; formerly Switchback Labs), with the summit mark (a mountain with the trail cut into it) on the indigo tile. No matches in the USPTO wordmark search or the Oklahoma business entity search. New brand kit and site in nmuschin/switchbacklabs#13. 🤝
- [ ] **Buy the domains:** `littlesummit.app` (the main one) and `littlesummitlabs.com` (redirects to it); both were available on 2026-11-13. Turn on WHOIS privacy. Then forward `hello@` to Gmail, point GitHub Pages at `littlesummit.app`, and update the site's `og:url` and `og:image` tags 🧑
- [ ] **Form Little Summit Labs LLC** in Oklahoma, with a registered agent so your home address stays off the filing, then the EIN and D-U-N-S number (steps in the developer-account item above) 🧑
- [x] Renamed the GitHub repo `switchbacklabs` to `littlesummitlabs` (2026-11-20). The site moved to https://nmuschin.github.io/littlesummitlabs/ and its link-preview tags now point there; links to the old repo name redirect 🧑
- [x] **App Store Connect records** for High Low Buffalo, QuoteBloom, Cite It Right, CellarStories and FuelTrack (as "FuelTrack: Gas & Mileage Log"), created 2026-11-10. They're on the individual account for now; see the item above. 🧑
- [ ] **The rest of the Apple paperwork:** the Developer ID certificate and `notarytool` profile (MarkdownDoctor). Do this on the organization account if it's ready, since the certificate carries the account's name. 🧑

## Tier 1 — Ship what's built (closest to the finish line)

### 1. High Low Buffalo (HLB) for iPhone
Web is live. iOS milestones I0–I6 and Phase 2 (Friends, History, Settings, Widget) are built, and the listing text was committed on Oct 29.
- [x] App Store Connect app record (2026-11-10) 🧑
- [x] Demo account for App Review: `review@highlowbuffaloapp.com` (forwards to Gmail), with a friend and shared days (2026-11-10). Check it still exists before each submission, because reviewers may test Delete account 🧑
- [x] First TestFlight upload (2026-11-10) 🧑
- [ ] App Review notes: delete account, report and block paths (draft in `PLAN-ios.md` §8) 🤝
- [ ] Screenshots + the privacy "nutrition label" (email, name, user content, no tracking) 🧑. Include **iPhone Duo** screenshots from its simulator: they earn an "optimized for iPhone Duo" badge now and are required for submissions from April 2027 (`ios/AppStore.md`)
- [x] **Ready for iPhone Duo**: rotates, keeps a readable column on the unfolded display and in landscape, and Google Sign-In opens over the front scene. Merged in nmuschin/HighLowBuffalo#25 and checked on the Mac (Xcode 27.2, iPhone Duo simulator) on 2026-11-28 🤝
- [ ] **Push notifications: fix the key, then test.** `APNS_KEY_ID` and `APNS_PRIVATE_KEY` are in Vercel, but the server can't read the key (`ERR_OSSL_UNSUPPORTED`): the paste lost its line breaks or gained quotation marks. Re-paste the `.p8` with its six lines intact, redeploy, then react to one of your days from the demo account. Optional: have the server accept any paste of the key 🤝
- [ ] **Check the widget fix on your iPhone 13 mini** (nmuschin/HighLowBuffalo#26, merged 2026-12-02, not compiled in the session): "How was today?" fits in full, and every screen says "31-day streak". Run the tests (⌘U) first 🧑
- [x] **Open the app straight away on launch:** merged in nmuschin/HighLowBuffalo#21 (2026-12-03) 🤖
- [ ] Check the faster launch on your iPhone: after 10 idle minutes, in Airplane Mode, and from the Home Screen or TestFlight rather than Xcode. Run the tests first 🧑
- [x] Icon: the same bison on a terracotta gradient tile (option 1, kept simple while the studio name may still change). Merged in nmuschin/HighLowBuffalo#20 on 2026-11-06 🤝
- [x] Check the new icon on your Mac: the in-app logo, the Home Screen app icon and the site's favicon (checked 2026-11-19) 🧑
- [ ] After iPhone v1.0 ships: **Android.** The plan is merged (`PLAN-android.md`, nmuschin/HighLowBuffalo#23). The shared contract and the Android backend (S0, A0) are built and tested in draft nmuschin/HighLowBuffalo#22, held so nothing changes on the server during the TestFlight beta. Then phases A1 onward (Kotlin + Compose; Android Studio is installed on your Mac as of 2026-11-20) 🤝

### 2. QuoteBloom
Everything for 1.0 is done except the listing.
- [x] App Store Connect record (2026-11-10) 🧑
- [ ] Screenshots (iPhone, iPad, Mac) 🧑
- [ ] Description, using the draft in `docs/app-store-listing.md` 🤝
- [x] CloudKit schema in Production (done 2026-11-08): `UserQuote` and `Favorite`, each with a QUERYABLE `recordName` index, which the app's fetch-all sync queries need 🧑
- [ ] Privacy policy page declaring CloudKit and local notifications: `/privacy/quotebloom.html` in littlesummitlabs#3 🤝
- [x] iCloud sync is more forgiving: unsent changes are queued and retried, errors show in Settings, and a missing record type no longer fails the sync. The same PR fixed favorites not redrawing on iOS and macOS. Merged in nmuschin/QuoteBloom#3, tested on both platforms 2026-11-08 🤝
- [ ] Optional, after launch: a Mac widget. The widget code already handles macOS; the target needs macOS added, the App Sandbox entitlement and the Mac runpath. 🤖

### 3. Cite It Right (Apple app)
All six phases are merged. Per the plan in nmuschin/CiteItRight#6, the phase 6 build passes its unit and UI tests and the barcode camera works on a real iPhone.
- [x] First build of phase 6 in Xcode (recorded in nmuschin/CiteItRight#6) 🤝
- [x] Test the live camera features on a real iPhone (recorded in nmuschin/CiteItRight#6) 🧑
- [x] **Merge nmuschin/CiteItRight#6** (merged 2026-12-01): the App Store listing (English and Spanish), the Chrome Web Store listing with screenshots (English and Spanish), and the plan update. Check the listing lengths against App Store Connect's limits 🧑
- [x] Bundle ID and App Store Connect record (2026-11-10) 🧑
- [x] **UI review changes merged** in nmuschin/CiteItRight#9 (2026-12-03): a how-to-start screen for "Add a source", the citation pinned under the form, a Copy my list button, and Undo for deletes, with Spanish 🤖
- [ ] **Build #9 on your Mac before the TestFlight upload:** it was merged without being compiled. Re-run `xcodegen`, build for iPhone and Mac, run the UI tests, then try each start option on your iPhone 🧑
- [ ] TestFlight: App Privacy, uploads for iOS and Mac (`docs/testflight.md`) 🧑
- [ ] **Publish the Chrome extension:** registered as an individual, non-trader. On main, run `npm run build:extension -- --zip` and upload `dist/cite-it-right-extension.zip`, following `docs/chrome-web-store/README.md` (listing text, images and privacy answers in English and Spanish) 🧑

### 4. CellarStories
Web went live on Oct 20. The iOS app is feature-complete for 1.0.
- [ ] **Import your real journal — but only the scored part.** `.winenote` → `/import` for
      anything the app already holds: check scores and photos survive, and that re-imports
      don't duplicate. The pre-CellarStories handwritten pages have no scores, so they go
      through **Capture** (`/backlog`) instead — photograph the page, name the wine, type as
      much prose as you feel like. Capture writes no `tasting_notes` row, so nothing invents a
      score. `/import` now refuses an unscored file outright rather than defaulting it 🧑
- [ ] Re-run the acceptance test live with a friend on a real phone 🧑
- [ ] Test CloudKit sync across iPhone ⇄ iPhone and iPhone ⇄ Mac 🧑
- [x] Deploy the CloudKit schema from Development to Production (done 2026-11-08) 🧑
- [x] App Store Connect record (2026-11-10) 🧑
- [ ] Submit iOS: screenshots, privacy policy URL, 17+ age rating (alcohol) 🧑
- [x] New app icon: a bottle whose label is an open notebook (nmuschin/CellarStories#3, 2026-11-19) 🤝
- [ ] Check the icon on your Mac: Icon Composer's Default, Dark and Mono previews, then the Home Screen and Dock 🧑
- [x] A tasting guide: an ⓘ beside every characteristic and score, a "How to taste" sheet in the app and a public `/guide` page on the web; Dry/Sweet moved to Characteristics. Merged in nmuschin/CellarStories#6 (2026-11-26) 🤖
- [x] Tappable tasting words under Aromas & Taste, ranked from your own past notes (no schema change). Merged in nmuschin/CellarStories#7 (2026-11-27) 🤝
- [x] **Where wine clubs live in the app — decided and built.** The design doc is
      nmuschin/CellarStories#8; you picked option 2 plus the join-code field, and it shipped in
      nmuschin/CellarStories#10 (2026-11-28). The Wine Club tab now says clubs live on the
      website, takes a join code and opens `/join?code=…`, and the same signpost sits at the
      foot of the comparison list. The `/join` page no longer drops the code when you're signed
      out — nor does the `/onboarding` claim step, which lost it the same way. 48/48 app tests
      after a clean rebuild, macOS builds, web 31/31 with typecheck and build clean, and the
      screen exercised in the Simulator. **Not checked:** the browser round trip against a
      running stack 🤝
- [ ] **Deploy the website before shipping an app build with the join-code field.** The app
      points at production, so if an app build goes out first, codes still get dropped at
      sign-in. No action while nothing is submitted; just don't ship them out of order 🧑
- [ ] **Full Supabase sign-in in the app (phase 3)** stays parked, gated on your own journal
      actually being in the website. See `docs/app-clubs-options.md` in CellarStories for the
      three options, the costs, and why four of the six Path to 1.0 items come first 🧑
- [x] **A "would buy again" verdict** (Buy again / Drink if offered / Only if free /
      Wouldn't drink again), unset by default, across the app, the site and migration
      `0013_verdict.sql`. Merged in nmuschin/CellarStories#9 (2026-11-28) after `0013` was
      applied to `cellarstories-prod`, in that order. Verified afterwards: the domain rejects
      an unknown value, the live API serves `?select=verdict`, web 36/36, typecheck clean, and
      Vercel deployed `main` green 🤖
- [x] **The importer no longer invents scores.** A `.winenote` missing a rating used to
      import as 5 — exactly 5.0 on the ranking formula, mid-table among real judgements — and a
      JSON `null` became 1 via `Number(null)`. The app had always refused such a file, so the
      two sides disagreed; both now refuse it, naming the bottle and the field. Merged in
      nmuschin/CellarStories#12 (2026-11-30). Web 39/39 and typecheck clean, macOS tests and
      the iOS build pass. **Not checked:** `npm run lint` (eslint isn't installed in that
      checkout) and the import screen by hand in either app 🤖
- [ ] **Decide what happens to journal pages that were never scored.** The options memo is
      nmuschin/CellarStories#11: use Capture and change nothing (recommended, and what the
      item above now assumes), or make the four ratings genuinely nullable. The nullable
      version is a wide change — ~15 Swift and 7 web readers, unrated notes would sort to the
      top of club rankings without `nulls last`, and it needs a policy for a *partly* scored
      note. Nothing is blocked on it 🧑
- [ ] **Redeploy the CloudKit production schema** before any TestFlight or App Store build
      carrying the verdict. **Two** new synced fields now, not one: `WineEntry.verdict` (#9)
      and `SharedTasting.verdict` (#13) — both models sit in the same `Schema` under the
      private CloudKit container. One redeploy covers both. Production schemas are add-only,
      and the last deploy was 2026-11-08 🧑
- [x] **The verdict carries into `SharedTasting`**, so a friend's imported `.winenote` keeps
      it. `makeSharedTasting` had been dropping it, which lost it in the one place the point is
      comparing what the club thought of a bottle. Merged in nmuschin/CellarStories#13
      (2026-11-30). 55 macOS tests pass and the iOS build is clean; the lightweight store
      migration was proved on a simulator — rows written by a `main` build, relaunched on the
      branch build, then `ZVERDICT` read straight out of the store: old rows NULL, the new
      import "Buy again". **And it shows:** the icon-only badge `WineRow` already uses for
      your own notes, on your own row as well as a friend's, since a verdict visible on one
      side is not a comparison. No verdict draws nothing — someone who never said is not
      someone who said no, and every note imported before #13 is in that state. Nothing had
      displayed a shared tasting's `recommended` either, so there was no existing treatment
      to copy; you picked this one. Checked on the simulator: the badge appears on the row
      imported with "Buy again" and nowhere else. **Not checked:** the Mac tooltip and
      VoiceOver 🤖

### 5. MarkdownDoctor (Mac)
All engineering for 1.0 is done. `Scripts/release.sh` archives, signs, notarizes and builds the DMG.
- [ ] Create a "Developer ID Application" certificate 🧑 *(has lead time)*
- [ ] Create a `notarytool` keychain profile (needs an app-specific password) 🧑
- [ ] App Store Connect record + name reservation, if you want the Mac App Store too 🧑
- [ ] Metadata: screenshots, description, keywords, support URL 🤝
- [ ] Pick where the notarized DMG is downloaded from (a GitHub Release, or a download link on the studio site) and add it to the app grid 🤝

### 6. FuelTrack
The 1.0 build settings, privacy manifest and validation are done.
- [x] Deploy the CloudKit schema from Development to Production (done 2026-11-08; `CD_Car` and `CD_FuelEntry`) 🧑
- [x] App Store Connect record created 2026-11-10 as **FuelTrack: Gas & Mileage Log**, because "FuelTrack" was taken. The name under the icon stays FuelTrack 🧑
- [ ] Check the receipt-scanning extraction and the CSV import (0.5 items) 🤝
- [ ] Add more receipt-parser test fixtures beyond the 3 "oncue_regular" cases 🤖
- [ ] Fix the first-launch slowness when moving from Log to Map or Stats on iOS 🤖
- [ ] Check `FuelTrack.icon` at every size and appearance 🧑
- [ ] Screenshots + listing metadata 🧑

## Tier 2 — Feature work on apps you're using

### 7. JobTrack (Mac, version 0.6 in progress)
- [ ] **Confirm the distribution channel:** the roadmap in nmuschin/JobTrack#2 records **Developer ID (direct download, notarized)**, which keeps the MCP helper. The Mac App Store would need a redesign. Confirm it's still your choice 🧑
- [ ] 0.6 polish: searchable text, help documentation, the toolbar margin TODO in `JobDetailView.swift`, two-pane layout for the views that show "No Job Selected", accessibility, Spanish to 100% 🤖
- [ ] Fix the broken `defaultsAreOpeningAndFourBeats` test (TODO in `JobTrackTests.swift`) 🤖
- [ ] Local notifications for follow-ups and interview dates 🤖
- [ ] Deploy the CloudKit schema to Production before shipping beyond your own Mac 🧑
- [x] Per-job "why this score" view and the roadmap update, merged in nmuschin/JobTrack#2 (2026-12-03) 🤖
- [ ] Check it on your Mac: build, run the tests, and look at a scan-scored and a locally scored job 🧑
- [ ] 0.7 automation round-trip (skill, scheduled search, a discoverable sync folder) → 0.8 charts → 0.9 generalize for other users (remove the MSL-specific language) 🤝

### 8. DateGlow
- [ ] 0.6: App Group + shared store, a widget target, iOS and Mac widgets, widget deep links, tappable menu bar rows 🤖
- [ ] Fill in 0.7–1.0 (currently empty) and an App Store checklist like FuelTrack's 🤝
- [x] Deploy the CloudKit schema to Production (done 2026-11-08) 🧑

### 9. Bellwether (iPhone + Watch)
- [x] An app icon: a silent bell with haptic buzz marks, light, dark, tinted and watch (nmuschin/Bellwether#2, 2026-11-19) 🤝
- [ ] Check the icon on your Mac: Home Screen in Light, Dark and Tinted, and the watch app grid 🧑
- [x] "Paste your bell schedule" import instead of adding periods one at a time: a two-stage paste-then-check sheet that marks every guess it made and lets you drop any line, reachable from the empty state and from any day schedule (nmuschin/Bellwether#13, 2026-12-08) 🤖
- [x] Half-day and exam schedules that shift bell times: named day schedules, each with its own full period list, pinned to explicit dates with a bulk fill for patterns like "every other Monday" (nmuschin/Bellwether#8, #10, 2026-12-08). Pinning a date switches the notification strategy from repeating weekly triggers to dated ones, topped up by a daily background refresh (#11), with over-ceiling reminders now named rather than silently dropped (#12) 🤖
- [x] Localize the bare "Weekdays" string through a string catalog in each app target (nmuschin/Bellwether#6, 2026-12-08) 🤖
- [x] Write a 1.0 / TestFlight checklist: `docs/PLAN-1.0.md`, which also surfaced the missing privacy manifest (nmuschin/Bellwether#7, 2026-12-08) 🤖
- [ ] First device build, following `docs/PLAN-1.0.md`: register the App Group and turn on Time Sensitive Notifications for all three App IDs, then build to your iPhone. Simulator builds don't validate entitlements, so nothing so far proves these are right 🧑
- [ ] On a device, check that a pinned alternate day really rings its own bells and that the dated reminders survive — the 64-request ceiling the code is written around is documented, not measured 🤝
- [ ] Add `PrivacyInfo.xcprivacy` before the first upload 🤖

### 10. Waymark Study (after the Tier 0 email fix)
- [ ] FSRS parameter optimization per user, once there are enough reviews 🤖
- [ ] Tier 4 nice-to-haves: cloze cards (which also unblocks cloze import from Anki), reverse cards, reminders, text-to-speech 🤖
- [ ] An iOS client (roadmap section "Toward an iOS client") 🤝

### 11. ClassroomDesigner
Every module in `PLAN.md`'s build order is built, and there's no open backlog.
- [ ] Try it with a real class or a teacher, and collect what's missing 🧑
- [ ] Link-preview image, once you share the production URL 🤖

### 12. Netmap (Mac + iPhone network scanner)
The Mac app builds and runs on your network, now with a signed root helper that reads the ARP table (#18) and runs SYN scans of the local network (#21, fixed in #23). A Quick scan of the home network takes 8 seconds instead of 18, and port 53, which connect scans showed open on every host, turned out to be Little Snitch answering DNS connections for every address; connect scans now leave such ports out, with a note (#24). All five roadmap items are merged: built-in scanner depth instead of nmap, risky-service flags, a Bonjour browser, watched websites with certificate-expiry warnings (#11, #13, #15) and Shortcuts and Siri on iPhone (#14). The plan is `docs/ROADMAP.md`. The iPhone app runs on your iPhone, shows what the Mac watches through iCloud, and gets an alert when Home Assistant leaves or comes back, which is what the project set out to do (2026-11-30).
- [x] Confirm the assumptions on your network (Home Assistant found by its announcement, on port 80 rather than 8123; nmuschin/netmap#3) 🧑
- [x] First build of the package: `swift build` and `swift test` pass (nmuschin/netmap#2, 2026-11-16) 🤝
- [x] Build and run the Mac app, then again with #5–#10, the root helper and SYN scans (nmuschin/netmap#3, #4, #18, #23; last run 2026-11-27) 🤝
- [x] Roadmap 1–3: built-in scanner depth instead of nmap (#5, #6, #9), risky-service flags (#7) and a Bonjour browser (#10) 🤖
- [x] Roadmap 4: watch websites alongside devices (#11), warn before a certificate expires (#13), and show certificates on the iPhone (#15). Merged 2026-11-25 🤖
- [x] Roadmap 5: Siri and Shortcuts actions on iPhone (nmuschin/netmap#14, 2026-11-25) 🤖
- [x] Name scanned devices by what they announce over Bonjour (nmuschin/netmap#16) 🤖
- [x] A signed root helper on the Mac that reads the ARP table, turned on in Settings › General › Hardware addresses (nmuschin/netmap#18, 2026-11-26) 🤝
- [x] The full IEEE vendor list bundled, about 40,000 prefixes; made-up Wi-Fi addresses show as "Private address" (nmuschin/netmap#19) 🤖
- [x] Saved scans described in plain words (nmuschin/netmap#20) 🤖
- [x] SYN scans of the local network through the helper, local addresses only, with a fallback to connect scans (nmuschin/netmap#21, merged 2026-11-27) 🤖
- [x] Check the SYN scan on your Mac. The first run hung in the helper and fell back to a connect scan; with #23 it finished: 43 hosts in about 8 seconds, 60 open ports, and the app used the helper's answer, per the helper's and the app's logs (2026-11-27) 🤝
- [x] Fix the build's concurrency and unused-result warnings, no behaviour change (nmuschin/netmap#22, merged 2026-11-27) 🤖
- [x] Stop SYN scans hanging in the helper: a read timeout on the capture device, a deadline, and logging of each step in the helper and the app (nmuschin/netmap#23, merged 2026-11-27) 🤝
- [x] Find what answers port 53 on every host in a connect scan: Little Snitch's network extension handles all DNS on the Mac. Connect scans now spot ports answered for every address and leave them out, with a note; SYN scans aren't affected (nmuschin/netmap#24, merged 2026-11-28). Checked in the app on 2026-12-02: with the helper off, the note shows and 53 is left out 🤝
- [x] Build and run the iPhone app on a device: it installs, a Quick scan finds devices, and Home Assistant and the website sync from the Mac through iCloud (2026-11-30) 🧑
- [x] iCloud container `iCloud.com.netmap` works in Development: the iPhone shows the Mac's watched items (2026-11-30) 🧑
- [x] Added the `recordName` QUERYABLE index on `DeviceState`. Alerts reach the locked iPhone: "Home Assistant is now Away" when the Pi was unplugged and "Up" when it came back (2026-11-30) 🧑
- [x] Save device configs to iCloud: none had ever been saved, because CloudKit refused their empty lists, so websites' certificates and settings never reached the iPhone. Empty lists are now written as no value, failed saves keep CloudKit's reason, and the Mac logs sync errors. `WatchedDeviceConfig` now appears in the Development schema (nmuschin/netmap#30, merged 2026-12-04) 🤖
- [x] Alert the iPhone only for changes that deserve it: a flapping printer had sent 80 "No service" pushes, since iCloud pushed every state update. Now the Mac's rules apply (Up and Away only, not the first reading, at most one per 30 s) plus a calm-down: more than 3 changes in 10 minutes gets one "changing often" alert, then quiet until it settles. New `alert` (Int64, QUERYABLE) and `alertLabel` fields; the subscription fires only on `alert == 1`. Checked on the iPhone (nmuschin/netmap#31, merged 2026-12-04) 🤖
- [x] Development schema complete: every field in `docs/CLOUDKIT.md` section 3, with `macAddresses`, `alert` and `alertLabel` added by hand, and `recordName` and `alert` QUERYABLE on `DeviceState` (2026-12-04) 🧑
- [x] **v1.0.0, for personal use** (decided 2026-12-09): both apps built from Xcode on CloudKit's Development environment, which a paid account keeps running for about a year. Version 1.0.0, iPad orientations and the export-compliance key for TestFlight, and `docs/RELEASE.md` (nmuschin/netmap#33); tag `v1.0.0` once it's merged 🤖
- [ ] **TestFlight for the iPhone app**, per `docs/RELEASE.md`: deploy the schema to Production (`docs/CLOUDKIT.md` section 3), point the Mac at Production (the `icloud-container-environment` entitlement; otherwise the TestFlight phone sees nothing), create the App Store Connect record for `com.netmap.ios`, archive and upload, then check an alert arrives 🧑
- [ ] Later, no date: a public release (a notarized Mac DMG with the helper, the iPhone app on the App Store with a privacy policy, VoiceOver labels, a first-run explainer on the iPhone) 🤝
- [x] Show the closed and filtered port counts from a SYN scan: two rows in host details, and "97 of 100 ports firewalled" in the list when most ports get no answer. Also fixed a certificate check that could count an unchanged certificate as new (nmuschin/netmap#25, merged 2026-11-28). Checked in the app on 2026-12-02: the counts add up to 100 per host, and the firewalled hint shows on the MacBook (100 of 100) and the myQ 🤖
- [x] Fix a device label left over after port 53 was dropped (192.168.0.34 stayed "Router or DNS server"), and a grey band over the first scan result until a host was clicked. Both checked on the Mac (nmuschin/netmap#29, merged 2026-12-03) 🤖
- [x] Update the README's build status note, now dated Nov 28 (nmuschin/netmap#27, merged 2026-11-28) 🤖
- [x] App icon: a router ring with devices around it and one pinging as it joins, white on an amber gradient (`#FFC24B` → `#E5780F`), as an Icon Composer `.icon` for both apps (nmuschin/netmap#26, merged 2026-11-28) 🤝
- [x] Check the icon on your Mac: open `Apps/Shared/Netmap.icon` in Icon Composer (Default, Dark and Mono previews), run `xcodegen generate` and check it shows as one file in both targets, then the Dock and the iPhone Home Screen in Light, Dark and Tinted. All looked right (2026-12-08) 🧑
- [x] An always-on watcher for a Linux box: the Mac's presence and website checks in a Docker container, with alerts through ntfy (nmuschin/netmap#28, merged 2026-11-28) 🤖
- [x] Keep watching while the Mac is plugged in (set up 2026-11-30, instead of an always-on box): System Settings › Battery › Options › "Prevent automatic sleeping on power adapter when the display is off"; Netmap › Settings › General › "Keep watching in the background"; Netmap notifications allowed. Gaps when it's unplugged or the lid is closed show in the history 🧑
- [ ] On hold until there's an always-on Linux box (a Raspberry Pi 4 or 5 would do; not the Home Assistant Pi): **set up the always-on watcher** per `docs/WATCHER.md`. Before buying one, ask for a ready-made arm64 image so the Pi needn't build Swift. Not yet built on a Pi or sent to a real phone 🧑
- [ ] Later: two-way device-settings sync 🤖

### 13. FairCarCompare (carcost; web)
A web app that picks a car buyer's top 3 vehicles by true monthly cost of ownership: loan or lease, insurance, fuel or charging, taxes, fees, maintenance and depreciation. Next.js on Vercel with Neon Postgres and a pure TypeScript cost engine. Web only for now: no Swift app unless there's traction. The plan is `PLAN.md`; started 2026-11-27.
- [x] MVP plan and name: **FairCarCompare**, short form FairCar (nmuschin/carcost#1) 🤝
- [x] Icon kit: three bars with a check on the cheapest, on a green gradient tile (nmuschin/carcost#2) 🤖
- [x] M0: the skeleton on Vercel and Neon, `/api/health`, CI (nmuschin/carcost#3, #4) 🤖
- [x] M1: the cost engine reproduces all 8 totals in the founding spreadsheet (nmuschin/carcost#5), and leases with Oklahoma's lease tax (#6) 🤖
- [x] Calibrated depreciation (BLS by age, iSeeCars by type and fuel, matching AAA's five-year figure) and maintenance (Argonne's model, rising with age and price), each citing its sources (nmuschin/carcost#24, 2026-12-03) 🤖
- [x] Checked against AAA's calculator for nine cars you ran (Corolla, Corolla Hybrid, Camry Hybrid, Kona, CR-V, Kona Electric, Model Y, F-150, BMW 330i): depreciation has no overall bias; luxury now uses AAA's BMW figure; maintenance scaled to match AAA; resale range widened to ±20%, ±30% for EVs. The nine cars are a test fixture (nmuschin/carcost#25, 2026-12-06) 🤝
- [ ] M1 leftovers, waiting on your Oklahoma research: the registration discount for older cars, how a trade-in affects the excise tax under HB 1183, whether OAC 710:65-13-30(h) on leases is current, and the titling deadline for a car bought in Texas. Then other states 🤝
- [x] M2, the vehicle catalogue: EPA (model years 2018 on) and NHTSA safety ratings imported by a monthly GitHub Action into Neon, with a Drizzle schema (nmuschin/carcost#7, #8, #9, #14, #17). Import run #5 succeeded on 2026-11-30 after #17 stopped one bad model name dropping a whole make 🤖
- [ ] Check the catalogue's coverage now the import runs clean (the plan's target is the top ~300 models enriched). Reliability tiers and typical prices are deferred: there's no free government source 🤖
- [x] M3, shortlist mode: list the cars you're considering with real prices and loan or lease quotes, and `/compare` ranks them on true monthly cost (77%) and NHTSA safety (23%) with a reason for each pick. 10 buyer profiles tested (nmuschin/carcost#10, #11; 2026-11-30) 🤖
- [ ] "Suggest cars I haven't considered" waits for a price source (no paid data budget yet) 🧑
- [x] A Learn section with eleven buyer guides, every dollar figure computed by the cost engine: lease vs finance, true monthly cost, out-the-door price and dealer fees, reading a dealer quote, APR and credit, buying in another state, EV or gas, trade-ins and negative equity, used-car inspections and history reports, extended warranties and GAP, and shopping for car insurance (nmuschin/carcost#12, #13, #15, #20, #21, #22) 🤖
- [x] Tools: an "Am I upside down?" calculator and a resale value estimator (nmuschin/carcost#16) 🤖
- [x] The project and CI moved to Node 24 (nmuschin/carcost#18, #19) 🤖
- [x] M4: share links (the whole comparison lives in the link, so nothing is stored) and a printable dealer sheet with one page per car, the terms to ask for and an "ask and check" list (nmuschin/carcost#23, 2026-12-02). Lint, types, 115 tests, the build and a Playwright run on a phone all pass 🤖
- [x] Launch groundwork for M5: privacy and about pages (rankings never paid), a site footer, Vercel Web Analytics with no cookies and five anonymous events, a "Would you use this to buy a car?" email prompt after results, sitemap, robots and a share image (nmuschin/carcost#26, 2026-12-08) 🤖
- [ ] Before inviting testers: choose the contact email (the feedback prompt stays hidden until `CONTACT_EMAIL` in `apps/web/src/lib/site.ts` is set) and turn on Web Analytics in Vercel (faircarcompare → Analytics). Check the share image once on Vercel (`/opengraph-image`) 🧑
- [ ] M5: 20–30 real car shoppers try it; M6: a first revenue test (a manual deal-check report and one or two affiliate links) 🤝
- [ ] Before launch: buy `faircarcompare.com` (and maybe `faircar.app`), search USPTO for "FairCar", rename the repo from `carcost`, and check the legal list in `PLAN.md` §9 (disclaimers, affiliate disclosure, a lawyer before paid leads) 🧑

## Other repos

### diabetes-project
State variation in Medicaid GLP-1 use against diabetes burden. Not an app, so it's kept off the studio site. Steps 1–5 are merged (nmuschin/diabetes-project#2): burden data, the frozen GLP-1 product list, Medicare Part D and Medicaid drug data, the state-year panel, and the R models and figures. Medicare Part D by state and prescriber specialty is merged too (nmuschin/diabetes-project#5). Step 6, the manuscript, is a first draft; nmuschin/diabetes-project#3 (open) adds the literature review. Step 7 is a medRxiv preprint. The full list is `manuscript/TODO.md`.
- [x] Decide the question, the data sources and the output; the pre-specified plan is `docs/ANALYSIS_PLAN.md` 🤝
- [x] Medicare Part D GLP-1 use by state, Oklahoma against the US, and prescriber specialty, 2019–2024: run against CMS with every check passing and merged in nmuschin/diabetes-project#5 (2026-11-25) 🤖
- [x] The literature search, 24 references checked against PubMed and Crossref, and a rewritten Introduction and Discussion that says what this study adds over Do et al. (2026), merged in nmuschin/diabetes-project#3 (2026-12-03) 🤝
- [ ] Read the two relevant papers that couldn't be opened, Dun et al. (*Diabetes Care* 2026) and Klebanoff et al. (*J Gen Intern Med* 2026), and revise if they change the picture 🧑
- [ ] Confirm three reference details #3 couldn't: the KFF brief's author, the ADA Standards section 9 wording behind the first paragraph, and PopHIVE's preferred citation 🧑
- [ ] Arkansas: cite a source for its expansion adults being covered through private plans (an Arkansas DHS ARHOME quarterly report is the likely one), or delete the sentence. #3 rewrote the passage and left this one `[REF NEEDED]` 🧑
- [ ] Reproduce the results on your machine with `R/05_models.R` and confirm they match Tables 2 and 3 🧑
- [ ] Author block and declarations: affiliation, ORCID, contributions, funding, conflicts of interest, AI-use statement and ethics determination 🧑
- [ ] Archive a release (for example on Zenodo) and cite the DOI; then post to medRxiv 🧑
- [ ] Add generic liraglutide to the frozen product list with a dated amendment: it first appears in 2024 and is kept but flagged in the Medicare prescriber pull 🤝
- [ ] Should do: a published weight-management coverage list instead of the proxy, the quarterly sensitivity analysis, a methods read by a biostatistician, and trimming to the venue's limits (with #3 the main text is about 3,050 words and the abstract about 360; JAMA Network Open allows 3,000 and 350) 🤝

### Hardware builds (CAD Mouse MK2, Focus Dial)
Copies of Salim Benbouziyane's open hardware projects, unchanged so far (CC BY-NC-SA 4.0: fine for personal builds, but nothing made from them can be sold). Build guides are on Instructables, linked from each README.
- [ ] Decide whether and when to build them; nothing in the studio depends on them 🧑
- [ ] CAD Mouse MK2: order the PCB and parts from `bom/`, print the enclosure and spring (the README warns the PETG spring may wear out), flash the firmware with PlatformIO 🧑
- [ ] Focus Dial: build it, then point its webhook at your Home Assistant for the focus-mode scenes (the same Pi Netmap watches) 🤝

### Polestar side projects (ChargeLedger, TrialRun, MileMarker, Poley Remote)
Personal projects around the 2023 Polestar 2, started 2026-12-01 and kept off the studio site. Their icons are under Studio below. The shared plan is `docs/PLAN.md` in ChargeLedger: about 7–8 hours a week until mid-April, so **they compete with the plan below for the same evenings**. Its order: ChargeLedger first (every week without it is data you can't get back), then TrialRun (most of December and January), then MileMarker (designed in February, built March to mid-April). Poley Remote came after that plan and isn't in it.

**ChargeLedger** (Home Assistant + Python): cost per mile, efficiency against temperature, charging losses, and whether the 240V line pays for itself. The build plan is `docs/ROADMAP.md`.
- [x] Phase 1 code: the car's entity IDs, a `check_entities` tool, the Home Assistant automations, an incremental weekly export with no GPS location, and a Mac `launchd` job that commits and pushes `data/raw/` every Sunday (2026-12-02) 🤖
- [x] Phase 2 code: `daily` and `charging_sessions` tables and a data-quality report, on `main` (2026-12-02). It still needs a few weeks of real data to check the charger-type cut-offs against 🤖
- [ ] Phase 1 on your side: install the Unofficial Polestar integration, run `check_entities` until every ID says OK, paste the restart and 12V-watch automations into HA, raise the recorder history to 30 days, and install the weekly job with `scripts/install_launchd.sh`. Done when two weekly commits arrive on their own 🧑
- [ ] Replace the placeholder OG&E rate and gas price in the config with your bill and local price; fill in the Elantra's real mpg and the 240V install cost; confirm the 78 kWh usable figure 🧑
- [ ] Phase 3, a wall energy meter: have the electrician fit the clamp when the 240V line goes in (no date yet) 🧑
- [ ] Phase 4 (February): the analysis notebooks (cost per mile, efficiency against temperature, charging loss, 240V payback). Phase 5 (March, optional): a $/mile widget, only if Home Assistant's own widget won't do 🤖

**TrialRun** (Python podcast + SwiftUI voice app): drive-time practice for MSL interviews from one card deck, `deck/deck.json`.
- [x] Podcast improvements (review history, rotation by therapeutic area, episode length) and eight draft landmark-trial cards, merged in nmuschin/TrialRun#1 (2026-12-03; 13 tests pass) 🤖
- [ ] Dec 1–7: build a v0 test episode on your Mac and play it in the car 🧑
- [ ] Check each card against its primary paper before marking it `verified`; the eight drafts are unverified 🧑
- [ ] Host the feed at an unguessable URL on Cloudflare R2 (the model answers are personal), then follow it by URL in Apple Podcasts 🧑
- [ ] By Dec 21: podcast v1 with trials and interview questions, regenerated weekly 🤖
- [ ] Winter break: the voice app on iPhone, and submit the CarPlay voice-conversational entitlement request 🤝
- [ ] January: test the car's microphone over CarPlay, a Siri start, the Anki `.apkg` import. February: spaced repetition 🤝
- [x] App icon (a speech bubble holding a forest plot, navy and coral), coral accent and podcast cover art in the feed, nmuschin/TrialRun#3, merged 2026-12-07 🤝
- [ ] Build TrialRun on your Mac and check the icon in Light, Dark and Tinted and that controls tint coral; after the next upload, check the cover shows in Apple Podcasts 🧑

**MileMarker** (SwiftUI + SwiftData + App Intents): a mileage log that fills itself in from the car's odometer, with a Live Activity on the CarPlay dashboard. The plan and February checklist are `docs/PLAN.md`; design in February, build March to mid-April 2027.
- [x] The plan, Settings with the Home Assistant token in the Keychain, a Mileage rates screen, Live Activity and build fixes (nmuschin/MileMarker#1), and the app icon and green accent (#2), merged 2026-12-02 🤖
- [ ] February design questions: whether the odometer updates quickly enough after a drive (ChargeLedger's data checks will tell), reaching Home Assistant away from home (Nabu Casa or a VPN), auto-tagging business trips, and the report format the employer wants 🤝
- [ ] Build gaps for March: Trip detail, Places and Monthly report screens, a Live Activity showing miles and a tap-to-tag purpose, the GPS backup, and whether a Live Activity can start from a Shortcut 🤖
- [ ] Before building, ask in interviews whether the employer provides a fleet car or its own mileage app 🧑

**Poley Remote** (SwiftUI iPhone app + a `PolestarKit` Swift package): checks on and controls the car through Polestar's unofficial cloud API: status, vehicle health, locks and windows, climate and climate timers, charging settings, find my car, live updates, widgets and Siri Shortcuts. Built on 2026-12-02; the API is reverse-engineered and can break without notice.
- [ ] **Build it on your iPhone and Apple Watch**, sign in to Polestar ID, then work through the real-world testing checklist in `docs/ROADMAP.md` (live updates, Control Center, Siri, charging and charge locations, climate timers, history, alerts, widgets and the watch). Run `swift test` in `PolestarKit` 🧑
- [x] Control Center controls (Lock Car, Flash Lights, Car Climate), alerts with Background App Refresh, and software update (OTA) status with install, schedule and cancel, merged to `main` (2026-12-02) 🤖
- [x] Charging history and trips, a charging Live Activity, saved charge locations (map, per-location current limit and minimum level, save the car's spot) and an Apple Watch app with complications, merged to `main` (2026-12-04). The watch asks the iPhone to do the work, since watchOS can't make the API's connections 🤖
- [x] Watch feedback: haptics for every command, a quiet status refresh, and result notifications through the iPhone when the watch app has closed (2026-12-04) 🤖
- [ ] **In progress, no PR:** the `temperature-history` branch (2026-12-06) records outside temperature with each reading, adds efficiency and charging-power charts against temperature with a trend line, and a CSV export. Its second commit tries a fix for history's iCloud sync failing to schedule in the background. It **overlaps ChargeLedger's** efficiency-against-temperature question, so decide which project answers it before both build the same charts 🤝
- [ ] Watch the 12V battery while live updates are on; the upstream project says their effect on it is unknown 🧑

**home-assistant-config** (private): your Home Assistant automations as packages, with one Polestar template generating a package per car (`cars.yaml`). The device inventory, the setup checklist and an inventory export tool were merged in nmuschin/home-assistant-config#1 (2026-12-03).
- [ ] **Review and merge nmuschin/home-assistant-config#2:** phone notifications go through `notify.send_message` to `notify.nathans_iphone_13` instead of the placeholder, and the entity checker now covers notify entities. Not checked yet: a notification actually arriving (run the actions of "Polestar: plug-in reminder") 🧑
- [ ] Work through `CHECKLIST.md` in that repo: it's the to-do list for the house (notifications and the Polestar helpers, the OG&E plan, Zigbee sticks and sensors, and more). Lights, thermostat and presence packages come once their entity IDs are known 🧑

## Studio (Little Summit Labs)

- [ ] **Privacy policy and support pages.** Written in nmuschin/littlesummitlabs#3 (draft) for QuoteBloom, FuelTrack, DateGlow, Bellwether, MarkdownDoctor and CellarStories, plus `/support.html`. Waiting on a contact email to replace the `CONTACT_EMAIL` placeholder. They also need renaming from Switchback Labs to Little Summit Labs; once the domain is bought, `hello@littlesummit.app` is the natural contact address (your call). 🧑
- [ ] Add App Store and website links to the app grid as each app ships 🤖
- [ ] Add FairCarCompare (carcost) to the repo table in CodeAI's `CLAUDE.md` 🤖
- [x] Followed the repo rename everywhere else: a one-line `CLAUDE.md` fix in each of 13 repos, plus CodeAI's `CLAUDE.md` and scripts (nmuschin/CodeAI#5), merged 2026-11-22 🤖
- [ ] On your Mac, rename a local `switchbacklabs` clone folder to `littlesummitlabs`, so CodeAI's `render_app_icons.js` finds the Waymark Study icon 🧑
- [x] Branding round: icons for Bellwether (a silent bell with haptic buzz marks, nmuschin/Bellwether#2) and CellarStories (a bottle whose label is an open notebook, nmuschin/CellarStories#3), each in its own colour. Merged 2026-11-19; check them on your Mac 🤝
- [x] **Studio design system** (colours, type, spacing, logos, app icons, website components and every app's accent colour), built from this repo and the app repos on 2026-11-20 and 23: https://claude.ai/artifact/JJkKeFpRHaozNpigMcTxut. Also merged in nmuschin/littlesummitlabs#18 on 2026-11-23: the shared Swift file `brand/swift/LittleSummit.swift` (studio colours with Dark Mode values, type styles, every app's accent) and a "Design system" section on `brand.html` linking both 🤖
- [ ] **Share the design system** from its page's Share menu (anyone with the link can view). Until then the "Open the design system" button on the public brand page doesn't open for visitors 🧑
- [x] **Built `LittleSummit.swift` in Xcode** and checked its `#Preview` (2026-11-25). Delete an app's old copy-pasted `littleSummit` colour snippet when you add it, or the two clash 🧑
- [x] **Accent colours from the icons** for Bellwether (teal `#137A7E`, dark and Watch `#30B4A3`, nmuschin/Bellwether#4) and CellarStories (wine `#8C2240`, dark `#D9668A`, a new default "Wine" choice, nmuschin/CellarStories#5), plus the Swift file. Checked on your Mac and merged 2026-11-25 🤝
- [x] **QuoteBloom accent:** the icon's purple (`#6E3EA6`, dark `#A47FD6`, nmuschin/QuoteBloom#5), plus the Swift file. Checked on your Mac and merged 2026-11-25 🤝
- [x] JobTrack, FuelTrack and DateGlow stay on the system accent (decided 2026-11-25) 🧑
- [x] **Polestar trio icons** on a shared graphite tile, chosen 2026-12-02 from https://claude.ai/artifact/UcFFAT3miur1JQM9pcLzuv: MileMarker an odometer with the last wheel turning in green, plus a green accent (`#17854D`, dark `#2BB673`, nmuschin/MileMarker#2); Poley Remote a key fob with an orange lock button (nmuschin/poley-remote#1); ChargeLedger a ledger battery and a GitHub social preview (nmuschin/ChargeLedger#1). Sources in `brand/polestar-trio/`, built by `tools/build_polestar_trio.py`; the Swift file gains both apps' accents (nmuschin/littlesummitlabs#38). All four merged 2026-12-02 🤝
- [ ] Build MileMarker and Poley Remote on your Mac and check each icon on the Home Screen in Light, Dark and Tinted; check MileMarker's buttons tint green 🧑
- [ ] nmuschin/ChargeLedger#1 merged (2026-12-02), so upload `docs/brand/social-preview-1280x640.png` in ChargeLedger's Settings → General → Social preview (no API for it) 🧑
- [x] **TrialRun icon and podcast cover**, chosen 2026-12-07 from https://claude.ai/artifact/SGPU9QHLMyABnniY8fUrcM: the "Spoken result" speech bubble with a forest plot, on navy with a coral diamond; accent `#D23F33`, dark `#FF6B5A`. Sources in `brand/trialrun/`, built by `tools/build_trialrun.py`; the Swift file gains the accent (nmuschin/TrialRun#3, nmuschin/littlesummitlabs#43), both merged 2026-12-07 🤝
- [x] **Shared working preferences in every repo.** A short "Working preferences" section in each of the 14 repos' `CLAUDE.md`, pointing at the full version in nmuschin/CodeAI. Merged 2026-11-05. 🤖
- [ ] Delete the leftover branch `milestone/msl-personal` (JobTrack): everything on it is already on `main`, and with no PR it's deleted from the repo's Branches page (rechecked 2026-11-20). Branches with open PRs go once those merge. 🧑
- [x] Netmap's default branch renamed from `claude/confident-bohr-i73ycp` to `main` (2026-11-10) 🧑

---

## Plan to finish (week by week)

Rough times, assuming evenings and weekends. Each week ends with something shipped or submitted. If a week slips, push the whole plan back a week rather than starting the next app early.

**Where things stand (Dec 2):** the Polestar side projects started Dec 1 with their own plan of about 7–8 hours a week to mid-April (see their section under Other repos), so this plan's weeks now share the evenings with them. As of Dec 1: week 3 (Cite It Right and MarkdownDoctor) started Nov 30, after the plan moved back a week on Nov 27. Cite It Right's store listings are merged; its TestFlight and the Chrome extension are next. Week 1 is done apart from the domains, the LLC and the Developer ID certificate. Week 2's leftovers are still open: HLB's push key, review notes and screenshots (now including iPhone Duo, which HLB is ready for since #25), and QuoteBloom's screenshots and description. Since Nov 27 the rest of the time went to Netmap (now running on the iPhone with iCloud sync and alerts), CellarStories (the verdict, wine clubs and the importer fix) and FairCarCompare (catalogue, compare page, guides and tools). Public releases wait for the organization account, so each app's "submit" step means **ready to submit** until then: TestFlight, screenshots and listing in place.

### Week 1 · Nov 5–8 · decisions and paperwork (~3 h)
1. ~~Waymark Study: set `MAIL_FROM` and `APP_URL` on the host~~ (already set).
2. ~~Decide the studio name~~ (Little Summit Labs, 2026-11-18). Buy `littlesummit.app` and `littlesummitlabs.com`, form the LLC and start the D-U-N-S request.
3. Apple paperwork: ~~App Store Connect records for HLB, QuoteBloom, Cite It Right, CellarStories and FuelTrack~~ (done 2026-11-10). Still to do: the Developer ID certificate and `notarytool` profile.
4. ~~Deploy CloudKit schemas to Production for QuoteBloom, FuelTrack, DateGlow and CellarStories~~ (all done 2026-11-08).

### Week 2 · Nov 9–15 · High Low Buffalo and QuoteBloom (~6 h)
Get each app ready to submit, but hold the public release until the organization account exists (see "Decide this week").
1. HLB: ~~TestFlight upload, demo account~~ (done); fix the push key, review notes, screenshots, ready to submit.
2. QuoteBloom: screenshots for iPhone, iPad and Mac, description from the draft, submit.
3. Studio: once the contact email is chosen, merge the privacy and support pages so both apps have their URLs.

### Week 3 · Nov 30–Dec 6 · Cite It Right and MarkdownDoctor (~6 h)
Finish week 2's leftovers first if you can (HLB push key, QuoteBloom screenshots).
1. Cite It Right: ~~first phase-6 build in Xcode, camera test on a real iPhone~~ (done); ~~merge #6~~ (done 2026-12-01); TestFlight, and publish the Chrome extension.
2. MarkdownDoctor: run `Scripts/release.sh`, publish the DMG, add it to the site. The Developer ID certificate carries the account's name, so do this on the organization account if it's ready.

### Week 4 · Dec 7–13 · CellarStories
1. Import your real journal, run the live acceptance test with a friend, test iCloud sync across devices.
2. Screenshots, 17+ age rating, submit.

### Week 5 · Dec 14–20 · FuelTrack
1. Check receipt scanning and CSV import, fix the slow first switch to Map or Stats, more parser test fixtures.
2. Check the icon at every size, screenshots, submit.

### From Dec 21 · feature work
JobTrack's distribution decision and 0.6 polish, DateGlow widgets, Bellwether's schedule import, and FairCarCompare's M5 (20–30 real car shoppers try it).

## App Store submission checklist (use for every app)

- [ ] Bundle ID registered, and the App Store Connect record created
- [ ] Version and build number bumped; export-compliance answer set (`ITSAppUsesNonExemptEncryption`)
- [ ] Privacy manifest (`PrivacyInfo.xcprivacy`) present in the app and each extension
- [ ] iCloud apps: CloudKit schema deployed to Production
- [ ] Privacy policy URL and support URL (the studio site's `/privacy/<app>.html` and `/support.html`)
- [ ] App Privacy "nutrition label" filled in, matching the privacy policy
- [ ] Age rating questionnaire
- [ ] Screenshots: the largest iPhone (6.9", 1320 × 2868), 13" iPad (2064 × 2752) if it runs on iPad, and a Mac size (such as 2880 × 1800) for Mac apps. Check App Store Connect for the current list.
- [ ] Name, subtitle, description, keywords, promotional text
- [ ] Apps with sign-in: a demo account and review notes explaining account deletion, reporting and blocking
- [ ] Archive, upload, test it yourself in TestFlight, then submit

## Tips for finishing on time

- **One app in flight at a time.** Finish its submission before starting the next; a half-submitted app costs more to pick back up than it saves.
- **Batch the same kind of work.** All App Store Connect records in one sitting, all screenshots in another. In the Simulator, `xcrun simctl io booted screenshot shot.png` saves a full-resolution screenshot.
- **Ask Claude for the text.** Listings, review notes and release notes can be drafted from each repo's README and docs; you edit and paste.
- **Keep this file current.** Tick items off as they land and print a fresh copy each week; it's the one list.
- **Expect one App Review round-trip.** First submissions are often rejected once for something small, like a missing demo account or a privacy-label mismatch. Leave a few days of slack before any date that matters.

## Quick reference

- Studio site: https://nmuschin.github.io/littlesummitlabs/ (brand page at `/brand.html`); repo `nmuschin/littlesummitlabs` (renamed from `switchbacklabs` on 2026-11-20)
- Live web apps: High Low Buffalo at https://www.highlowbuffaloapp.com, CellarStories at https://cellarstories.app, Cite It Right at https://citeitright.org
- Email (Resend, sending only): `updates.cellarstories.app`, `updates.waymarkstudy.com`, `highlowbuffaloapp.com`. `hello@highlowbuffaloapp.com` forwards to Gmail.
- iCloud apps that need a CloudKit schema in Production: JobTrack, Netmap. Done: QuoteBloom, FuelTrack, DateGlow, CellarStories. To check one: CloudKit Console → container → switch the P/D badge at the top → Schema → Record Types; Production should list the app's types, not just the built-in `Users`.
