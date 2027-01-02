# Little Summit Labs — to-do list

*This file is public on the studio site, like everything in this repo.*

Last updated 2027-01-01. Finished items are removed rather than ticked. Keep this line to the date: what changed goes in the commit message, and `git log -p TODO.md` has the history.

**The rule:** an app is **done** when it's live on the App Store (or published on the web), not when it's built. Each week below ends with one thing reaching TestFlight, submission or publication. If a week slips, push every later week back by one; don't start the next app early. Anything under "Parked" doesn't get evenings until the launch batch is out.

**Who does it:** 🧑 you (Apple portal, App Store Connect, Xcode, devices, dashboards) · 🤖 me, in a session · 🤝 I prepare it, you finish it.

**Time:** about 6 h a week for studio launches, alongside the Polestar projects' 7–8 h (their own plan is `docs/PLAN.md` in ChargeLedger).

---

## Timeline

Public App Store releases wait for the organization account, because the first public release shows the seller's name. Until it's approved, each app goes as far as **ready to submit**: TestFlight build tested, screenshots, listing, privacy label. Then they're submitted together.

### Dec 28–Jan 3 · Paperwork · Cite It Right · High Low Buffalo
- [ ] **File Little Summit Labs LLC** in Oklahoma, with a registered agent so your home address stays off the filing; steps in [`docs/llc-filing-checklist.md`](docs/llc-filing-checklist.md) 🧑 **Sat Jan 2**
- [ ] **Cite It Right: build #9** on your Mac (re-run `xcodegen`, build iPhone and Mac, UI tests, try each start option on your iPhone), check it on iPhone Duo (needs Xcode 27.1; the new first step in `docs/testflight.md`, CiteItRight#12), then TestFlight for iOS and Mac with App Privacy. Screenshot sizes are in `docs/app-store-listing.md` 🧑 **Sun Jan 3**
- [ ] **Cite It Right: publish the Chrome extension** (individual non-trader, so it isn't blocked by the LLC). `npm run build:extension -- --zip`, upload `dist/cite-it-right-extension.zip`, per `docs/chrome-web-store/README.md` 🧑 **Sun Jan 3**
- [ ] **EIN** (online, same day once the LLC is approved), then **request the D-U-N-S number** (free; allow up to a few weeks) 🧑
- [ ] **FairCarCompare testers: find them.** Post the recruiting ask (people shopping for a car now or within about three months) to friends, family and coworkers, a Facebook or Instagram story, and one local group (Nextdoor or a city group; ask the admin first); ask each yes to pass it on. Keep a list of who says yes 🧑 **Wed Dec 30**
- [ ] **FairCarCompare testers: invite them** as they say yes: the Gmail draft "Could you try my car cost tool on your shortlist?" (one each, fill in [name]), then the five follow-up questions in `docs/m5-tester-kit.md` 2–3 days later. Aim for at least 10 by Jan 15; 20–30 by the M5 decision 🧑 **rolling, Dec 30–Jan 15**
- [ ] **FairCarCompare deal check:** keep or change the $15 / $10 / $5 price question; if you can, confirm Illinois's figures that came from non-government sites (title $165 or $150, registration $151, EV fee $100, the 2026 doc-fee cap of $377.63); likewise Michigan's, which came from search results because michigan.gov blocks automated reads (EV fee $267, trade-in cap $12,000, doc-fee cap $280) 🧑 **Wed Dec 30**
- [ ] **Reply from the right address:** add each `hello@` domain to Resend (DNS records at Namecheap), then in the studio Gmail add each address under **Settings → Accounts → Send mail as** using Resend's SMTP (`smtp.resend.com`, port 465, user `resend`, an API key as the password) and pick "Reply from the same address the message was sent to". Send a test reply from each. Done before App Review and testers write in 🧑
- [ ] **HLB on your iPhone 13 mini:** run tests (⌘U), check the widget fix (#26: "How was today?" fits, "31-day streak") and the faster launch (after 10 idle min, in Airplane Mode, from the Home Screen) 🧑
- [ ] **HLB: screenshots,** including iPhone Duo from its simulator, and the privacy label (email, name, user content, no tracking) 🧑

**Done when:** the LLC is filed, the Chrome extension is submitted, Cite It Right is in TestFlight, the tester ask is posted, HLB is ready to submit and D-U-N-S is requested.

### Jan 4–10 · QuoteBloom
- [ ] **HLB demo content:** the one-week posting plan in `ios/AppReview.md` (nmuschin/HighLowBuffalo#31). Day 0 setup takes about 15 minutes (two friend accounts, invite link, close friends, widget), day 1 fills in four days at once, then about 5 minutes a day. Take screenshots from day 4, when the streak reaches 7, including iPhone Duo 🧑
- [ ] **Screenshots** for iPhone, iPad and Mac 🧑
- [ ] **Description:** paste it from `docs/app-store-listing.md` into App Store Connect (ready since QuoteBloom#8: checked against the app, plain text, `© 2027 Little Summit Labs LLC`) 🧑
- [ ] **Privacy policy URL** `https://littlesummit.app/privacy/quotebloom.html` (live) 🧑
- [ ] **Netmap iPhone app to TestFlight** (personal use, v1.0.0, nmuschin/netmap#33), per `docs/RELEASE.md`: deploy the schema to Production (`docs/CLOUDKIT.md` §3), point the Mac at Production (the `icloud-container-environment` entitlement, or the TestFlight phone sees nothing), App Store Connect record for `com.netmap.ios`, archive and upload, check an alert arrives. Tag `v1.0.0` 🧑

**Done when:** QuoteBloom is ready to submit, Netmap is in TestFlight, and HLB's demo account has a week of days and its screenshots.

### Jan 11–17 · CellarStories
- [ ] **Import your journal:** `.winenote` → `/import` for scored notes (check scores and photos survive, re-imports don't duplicate; the review step now lets you fix the date and who you shared it with, CellarStories#19); unscored handwritten pages go through **Capture** (`/backlog`) 🧑
- [ ] **Live acceptance test** with a friend on a real phone; CloudKit sync iPhone ⇄ iPhone and iPhone ⇄ Mac 🧑
- [ ] **Redeploy the CloudKit Production schema** (two new fields: `WineEntry.verdict`, `SharedTasting.verdict`) **before** building for TestFlight 🧑
- [ ] **Deploy the website** **before** any app build with the join-code field goes out 🧑
- [ ] **Check the icon** in Icon Composer (Default, Dark, Mono), then Home Screen and Dock 🧑
- [ ] **TestFlight and screenshots**; the listing copy is written — name, subtitle, keywords, description, review notes and a six-shot plan in CellarStories' `docs/app-store-listing.md` (nmuschin/CellarStories#14) 🧑
- [ ] **Age rating:** **not 17+**, that tier is gone. Apple's are 4+/9+/13+/16+/18+ with a rewritten questionnaire — answer the alcohol questions honestly and take the tier it computes (16+ or 18+) 🧑

*Its store URLs are already live: cellarstories.app/privacy (written to cover the app and the website in one document) and /contact, both since nmuschin/CellarStories#15. This is the one app that doesn't wait on littlesummit.app.*

**Done when:** CellarStories is ready to submit.

### Jan 18–24 · FuelTrack
- [ ] **Check receipt scanning and CSV import** 🤝
- [ ] **Build and run the tests** (⌘U; all 11 receipt cases should pass), then on an iPhone check that the first switch to Map or Stats shows a spinner instead of freezing (fixes merged in nmuschin/FuelTrack#3) 🧑
- [ ] **FuelTrack: deploy the CloudKit schema** from Development to Production (CloudKit Console → Schema → Deploy Schema Changes) **before** the TestFlight build; run a development build that saves a fill-up first, so every record type exists 🧑
- [ ] **Check the icon** (`FuelTrack.icon`) at every size and appearance; screenshots and listing; TestFlight 🧑

**Done when:** FuelTrack is ready to submit.

### Jan 25–31 · Organization enrollment
- [ ] **Enroll the organization in the Apple Developer Program** ($99/yr) as soon as the D-U-N-S number arrives; the domain's public site and `hello@` address must be live 🧑
- [ ] **FairCarCompare M5:** collect the testers' answers and decide what changes before a wider launch 🤝
- [ ] **FairCarCompare price update:** check the monthly Fuel prices run on Jan 26 passed (it either opens a prices PR to merge or reports "Prices unchanged"). It's the first scheduled run since Dec 26's failed with an EIA 403, fixed in carcost #60 🤖

**Done when:** org enrollment submitted, tester answers reviewed.

### Feb 1–7 · Move to the organization account · first submissions
*Target date for org approval: Feb 1. If it isn't approved, push this week and later ones back.*
- [ ] **Move five apps to the org account:** HLB, QuoteBloom, Cite It Right, CellarStories and FuelTrack (App Transfer, or recreate the records) 🧑
- [ ] **Developer ID Application certificate** and `notarytool` keychain profile, on the org account 🧑
- [ ] **Submit HLB and QuoteBloom.** Check the HLB demo account `review@highlowbuffaloapp.com` still exists first 🧑

### Feb 8–14 · Submit the rest
- [ ] **Submit Cite It Right, CellarStories and FuelTrack** 🧑
- [ ] **Fix whatever comes back from App Review** on HLB and QuoteBloom (expect one round-trip) 🤝
- [ ] **Add App Store links** to the studio site's app grid as each goes live 🤖

### Feb 15–21 · Clear rejections · MarkdownDoctor
- [ ] **Resubmit anything App Review rejected** 🤝
- [ ] **MarkdownDoctor release:** run `Scripts/release.sh`, publish the notarized DMG (GitHub Release or the studio site; your pick), add it to the app grid. Metadata and screenshots 🤝

**Done when:** all five iPhone/Mac apps are live, MarkdownDoctor's DMG is downloadable.

### Feb 22–Mar 7 · Bellwether to TestFlight
- [ ] **On a device:** a pinned alternate day rings its own bells, a day off mutes them, and dated reminders survive the 64-request ceiling 🤝
- [ ] **Check the icon** in Light, Dark, Tinted and on the watch 🧑

### diabetes-project · medRxiv preprint by Feb 28
Runs alongside the app weeks, an hour or two at a time.
- [ ] **diabetes-project: check sources:** confirm the ADA Standards §9 wording and PopHIVE's citation; cite or delete the Arkansas ARHOME `[REF NEEDED]` 🧑 **by Jan 17**
- [ ] **diabetes-project: reproduce the models** (`R/05_models.R`) on your machine against Tables 2 and 3; after a full rebuild, `scripts/04b_compare_panel.py` shows what changed against the committed panel. Add generic liraglutide to the product list with a dated amendment 🤝 **by Jan 31**
- [ ] **diabetes-project: author block and declarations:** affiliation, ORCID, contributions, funding, conflicts of interest, AI-use statement, ethics 🧑 **by Feb 14**
- [ ] **diabetes-project: archive a release on Zenodo**, cite the DOI, post to medRxiv 🧑 **by Feb 28**

---

## Polestar side projects (own plan, own evenings)

Order from ChargeLedger's `docs/PLAN.md`: ChargeLedger first, TrialRun through January, MileMarker designed in February and built March to mid-April.

- [ ] **ChargeLedger, now:** install the Unofficial Polestar integration, run `check_entities` until all OK, paste the restart and 12V-watch automations, recorder history to 30 days, `scripts/install_launchd.sh`. Done when two weekly commits arrive on their own 🧑 **by Jan 3**
- [ ] **ChargeLedger inputs:** OG&E SmartHours prices from the bill (the plan and the 19:00–14:00 off-peak window are set, home-assistant-config#12), gas price, Elantra mpg, 240V install cost, confirm 78 kWh usable 🧑 **by Jan 3**
- [ ] **TrialRun feed and v1:** the feed is on Cloudflare R2 and podcast v1 (trials and interview questions, weekly) is built. Install the Sunday job (`bash scripts/install_launchd.sh`); done when a scheduled episode has played in the car 🧑 **by Jan 4**
- [ ] **TrialRun cards:** verify the eight draft cards against their papers 🧑; build and check icon and coral tint 🧑
- [ ] **TrialRun voice app** on iPhone and the CarPlay entitlement request 🤝 **winter break**; car mic, Siri start, Anki import 🤝 **January**
- [ ] **Decide which project owns the car analysis.** Poley Remote merged charging costs, parked drain, efficiency against temperature, a cold-weather range estimate, battery health and a monthly summary (Dec 6–9), which is most of what ChargeLedger's February notebooks planned. Pick one before February so they don't both build it 🧑 **by Jan 31**
- [ ] **Poley Remote: build** on iPhone and Watch (`PolestarKit` is now its own repo, 0.3.0), sign in, work through the real-world testing checklist in `docs/ROADMAP.md`; watch the 12V battery with live updates on; delete and reinstall, then open it cold in Light and Dark and check the launch screen hands over with no flash (nmuschin/poley-remote#2) 🧑
- [ ] **Poley Remote field report:** edit the one in `docs/upstream-notes.md` and post it to the upstream Python library (the vehicle list comes back empty for a US owner) 🧑
- [ ] **ChargeLedger phase 4 notebooks** 🤖 **February**; wall meter when the 240V line goes in 🧑
- [ ] **MileMarker February design questions** 🤝; ask in interviews about fleet cars or mileage apps 🧑; March build gaps 🤖; check its icon and green tint 🧑

## Small chores (any spare 15 minutes)
- [ ] **Home Assistant plug-in reminder:** run "Polestar: plug-in reminder" and check the notification arrives (nmuschin/home-assistant-config#2 is merged) 🧑
- [ ] Upload ChargeLedger's `docs/brand/social-preview-1280x640.png` in its Settings → Social preview 🧑
- [ ] Decide on CellarStories#11 (unscored pages: Capture, recommended, or nullable ratings). Nothing is blocked on it 🧑

## Parked (no evenings until the launch batch is out)
- **HLB Android** (`PLAN-android.md`; backend held in draft HighLowBuffalo#22)
- **JobTrack:** launch the new build once and check that the job whose packet PDFs were listed twice now shows each document once (JobTrack#9's cleanup); confirm Developer ID distribution, 0.6 polish, the broken `defaultsAreOpeningAndFourBeats` test (likely fix: `allSatisfy { $0.isEnabled }` instead of the key path inside `#expect`), notifications, Production schema, 0.7–0.9
- **DateGlow** 0.6 widgets and a 0.7–1.0 plan
- **Waymark Study:** FSRS optimization, cloze and reverse cards, reminders, TTS, iOS client
- **ClassroomDesigner:** try with a real teacher; link-preview image
- **Netmap:** a public release (notarized Mac DMG with the helper, App Store iPhone app, privacy policy, VoiceOver labels, first-run explainer), the Pi watcher (`docs/WATCHER.md`), two-way settings sync
- **QuoteBloom** Mac widget
- **FairCarCompare:** the last seven registration states (Colorado, Louisiana, Mississippi, Montana, New Hampshire, Rhode Island and Tennessee; their official sites block automated reads, so their fee pages need saving from a browser; 43 states and DC are done), confirming the estimates flagged in carcost #57–#59 (Hawaii county weight taxes, Wyoming county rates, a few title fees), Indiana's county wheel and excise taxes, Michigan's regional transit tax, North Carolina city taxes, Virginia's PPTRA relief and Washington's local transportation fees, Oklahoma tax research (M1 leftovers), M6 next steps (a paid human quote review once the price question has answers, affiliate links), USPTO + repo rename before public launch
- **CellarStories** full Supabase sign-in in the app (phase 3)
- **Poley Remote** new features: it got eight in a week. Test what's there before adding more
- **Hardware builds** (CAD Mouse MK2, Focus Dial): CC BY-NC-SA, personal only, nothing depends on them

---

## App Store submission checklist (every app)
- [ ] Bundle ID and App Store Connect record
- [ ] Version and build bumped; `ITSAppUsesNonExemptEncryption` set
- [ ] `PrivacyInfo.xcprivacy` in the app and each extension
- [ ] iCloud apps: CloudKit schema deployed to Production
- [ ] Privacy and support URLs (`/privacy/<app>.html`, `/support.html`)
- [ ] App Privacy label matching the policy; age rating
- [ ] Screenshots: 6.9" iPhone (1320 × 2868), 13" iPad (2064 × 2752) if on iPad, a Mac size (2880 × 1800) for Mac apps; iPhone Duo from April 2027
- [ ] Name, subtitle, description, keywords, promotional text
- [ ] Sign-in apps: demo account and review notes for deletion, reporting, blocking
- [ ] Archive, upload, test in TestFlight, submit

`xcrun simctl io booted screenshot shot.png` saves a full-resolution Simulator screenshot. Do all of one kind of task (screenshots, listings) in one sitting.

## Quick reference
- Studio site: https://littlesummit.app (brand page `/brand.html`); littlesummitlabs.com redirects to it
- Live web apps: https://www.highlowbuffaloapp.com, https://cellarstories.app, https://citeitright.org
- Email (Resend, sending only): `updates.cellarstories.app`, `updates.waymarkstudy.com`, `highlowbuffaloapp.com`; every app's `hello@` address forwards to the studio Gmail
- CloudKit Production schema still needed: JobTrack, Netmap (Jan 4–10), and CellarStories' redeploy above. Check: CloudKit Console → container → P/D badge → Schema → Record Types
