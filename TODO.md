# Little Summit Labs — to-do list

*This file is public on the studio site, like everything in this repo.*

Last updated 2026-12-21 (FairCarCompare warns that hydrogen and natural gas cars are costed as gas, nmuschin/carcost#50, and the hydrogen CR-V e:FCEV was relabelled by hand in the database; the Dec 17 catalogue import retry failed again on a fueleconomy.gov 503; earlier: studio Gmail to create and app addresses to forward to it; `hello@cellarstories.app` now forwards to Gmail; CellarStories has privacy and contact pages, nmuschin/CellarStories#15; HLB: push reads the key however it was pasted, #29; Web Analytics and an `/admin/stats` page, #30; a one-week demo posting plan added to the holiday week, #31; earlier: merged and stale branches deleted in carcost and this repo, leaving only `claude/privacy-support`; GitHub Actions may now open PRs in carcost, and the weekly fuel price refresh ran with no change; earlier: FairCarCompare now covers seventeen states: Massachusetts and Indiana, with dealer rules, Massachusetts' yearly town excise and Indiana's BMV excise table and EV fees, nmuschin/carcost#49 (Tennessee deferred because tn.gov blocks automated reads); earlier: Virginia, Washington and Arizona, with dealer rules, Virginia's highway use fee and local car tax, Washington's Sound Transit car tax and $200 doc-fee cap, and Arizona's city taxes and vehicle license tax, nmuschin/carcost#48; "suggest cars" offers cheaper-to-fuel or safer alternatives on the compare page, nmuschin/carcost#46, with a note on why true monthly cost can be below the loan payment, nmuschin/carcost#47; a weekly GitHub Action refreshes gas and electricity prices from EIA, nmuschin/carcost#45; fuel price fields show only for the shortlist's fuel types, nmuschin/carcost#44; earlier: North Carolina, Michigan and New Jersey, with dealer rules, a North Carolina county property tax and a Michigan doc-fee cap, nmuschin/carcost#43; earlier: Florida and Pennsylvania, nmuschin/carcost#33, and Illinois, Ohio and Georgia, nmuschin/carcost#39, each with dealer rules for buying out of state, nmuschin/carcost#38; registration fees follow the car's age, nmuschin/carcost#37; doc-fee limits in the deal check, nmuschin/carcost#36; local gas and electricity prices, nmuschin/carcost#35; loan rate benchmarks, nmuschin/carcost#34; a monthly GitHub reminder lists stale prices and rates, nmuschin/carcost#40, and Ohio's rates were refreshed to October 2026, nmuschin/carcost#42; earlier: FairCarCompare works out taxes and fees for California and New York, with a city or county picker, nmuschin/carcost#32, and for Texas, nmuschin/carcost#31; its VIN lookup and engine size in car names, nmuschin/carcost#28, merged; Web Analytics turned on in Vercel; earlier: FairCarCompare's M5 tester kit with a "comparison started" measurement, nmuschin/carcost#29, and a free deal check that flags junk fees, add-ons, doc fees, rate markups and packed payments, with a "what would you pay for a person to check it?" money test, nmuschin/carcost#30, merged; its setup moved to Dec 12; FuelTrack's slow first switch to Map and Stats and its receipt-parser fixtures, nmuschin/FuelTrack#3, merged ahead of its Jan 4–10 week; FairCarCompare's catalogue coverage checked and fixed: NHTSA ratings now reach the F-150, Silverado, Ram 1500 and Civic, and search finds "F-150" and shows each engine, nmuschin/carcost#27; MileMarker built on the Mac and its launch screen checked; includes netmap v1.0.0, nmuschin/netmap#33, Bellwether's privacy manifests, days off and string catalogs, Poley Remote's Dec 6–9 merges, and the plain launch screens for MileMarker and Poley Remote, nmuschin/MileMarker#3 and nmuschin/poley-remote#2). Finished items are removed rather than ticked; `git log -p TODO.md` has the history.

**The rule:** an app is **done** when it's live on the App Store (or published on the web), not when it's built. Each week below ends with one thing reaching TestFlight, submission or publication. If a week slips, push every later week back by one; don't start the next app early. Anything under "Parked" doesn't get evenings until the launch batch is out.

**Who does it:** 🧑 you (Apple portal, App Store Connect, Xcode, devices, dashboards) · 🤖 me, in a session · 🤝 I prepare it, you finish it.

**Time:** about 6 h a week for studio launches, alongside the Polestar projects' 7–8 h (their own plan is `docs/PLAN.md` in ChargeLedger).

---

## Timeline

Public App Store releases wait for the organization account, because the first public release shows the seller's name. Until it's approved, each app goes as far as **ready to submit**: TestFlight build tested, screenshots, listing, privacy label. Then they're submitted together.

### Dec 9–13 · Paperwork starts · Cite It Right
- [ ] Buy `littlesummit.app` and `littlesummitlabs.com` (redirect), WHOIS privacy on; forward `hello@littlesummit.app` to Gmail 🧑 **by Dec 10**
- [ ] File Little Summit Labs LLC in Oklahoma, with a registered agent so your home address stays off the filing 🧑 **by Dec 11**
- [ ] Cite It Right: build #9 on your Mac (re-run `xcodegen`, build iPhone and Mac, UI tests, try each start option on your iPhone), then TestFlight for iOS and Mac with App Privacy (`docs/testflight.md`) 🧑
- [ ] Cite It Right: **publish the Chrome extension** (individual non-trader, so it isn't blocked by the LLC). `npm run build:extension -- --zip`, upload `dist/cite-it-right-extension.zip`, per `docs/chrome-web-store/README.md` 🧑

- [ ] FairCarCompare setup: choose the contact email so `CONTACT_EMAIL` in `apps/web/src/lib/site.ts` can be set (until then the "Would you use this?" buttons stay hidden); check `/opengraph-image` on the live site; if Web Analytics shows no visits by Dec 17, redeploy production once 🧑
- [ ] FairCarCompare: the catalogue import has failed every run since Dec 13 (the Dec 17 retry included) because fueleconomy.gov answers with 503; a browser User-Agent didn't help, and the site was down for Nathan too. Nothing is lost: Neon keeps the Dec 11 import (12,490 cars), and the hydrogen CR-V e:FCEV was set to "other" by hand. The monthly run on Jan 3 tries again; check that it passed 🤖
- [ ] FairCarCompare deal check: keep or change the $15 / $10 / $5 price question; check occc.texas.gov for whether the May 2026 draft changed Texas's $225 doc-fee benchmark; if you can, confirm Illinois's figures that came from non-government sites (title $165 or $150, registration $151, EV fee $100, the 2026 doc-fee cap of $377.63); likewise Michigan's, which came from search results because michigan.gov blocks automated reads (EV fee $267, trade-in cap $12,000, doc-fee cap $280) 🧑

**Done when:** the extension is submitted to the Chrome Web Store, the iOS build is in TestFlight, the LLC is filed.

### Dec 14–20 · EIN and D-U-N-S · High Low Buffalo
- [ ] EIN (online, same day once the LLC is approved), then request the D-U-N-S number (free; allow up to a few weeks) 🧑
- [ ] Create `littlesummitlabs@gmail.com` if it's free (otherwise the closest variant), then forward every app address to it instead of your personal Gmail: `hello@cellarstories.app`, `hello@highlowbuffaloapp.com`, `hello@littlesummit.app` once it exists, and any later ones 🧑
- [ ] Studio pages: replace `CONTACT_EMAIL` with `hello@littlesummit.app`, rename Switchback → Little Summit, merge littlesummitlabs#3 (privacy and support pages) 🤖
- [ ] Point GitHub Pages at `littlesummit.app` and update the site's `og:url` and `og:image` 🤝
- [ ] HLB push: test it. Since nmuschin/HighLowBuffalo#29 the server reads the key however it was pasted and falls back to the Sign in with Apple key, so no re-paste is needed. React to one of your days from the demo account and check the notification arrives on a TestFlight build 🧑
- [ ] HLB: turn on **Web Analytics** for the highlowbuffalo project in Vercel (Analytics tab → Enable); usage totals are at `/admin/stats` (nmuschin/HighLowBuffalo#30) 🧑
- [ ] HLB on your iPhone 13 mini: run tests (⌘U), check the widget fix (#26: "How was today?" fits, "31-day streak") and the faster launch (after 10 idle min, in Airplane Mode, from the Home Screen) 🧑
- [ ] HLB: App Review notes for delete account, report and block (draft in `PLAN-ios.md` §8) 🤝
- [ ] HLB: screenshots, including iPhone Duo from its simulator, and the privacy label (email, name, user content, no tracking) 🧑

**Done when:** HLB is ready to submit, D-U-N-S requested.

### Dec 21–27 · QuoteBloom (holiday week, light)
- [ ] HLB demo content: the one-week posting plan in `ios/AppReview.md` (nmuschin/HighLowBuffalo#31). Day 0 setup takes about 15 minutes (two friend accounts, invite link, close friends, widget), day 1 fills in four days at once, then about 5 minutes a day. Take screenshots from day 4, when the streak reaches 7, including iPhone Duo 🧑
- [ ] Screenshots for iPhone, iPad and Mac 🧑
- [ ] Description from `docs/app-store-listing.md` 🤝
- [ ] Privacy policy URL `/privacy/quotebloom.html` (live after littlesummitlabs#3) 🧑
- [ ] **Netmap iPhone app to TestFlight** (personal use, v1.0.0, nmuschin/netmap#33), per `docs/RELEASE.md`: deploy the schema to Production (`docs/CLOUDKIT.md` §3), point the Mac at Production (the `icloud-container-environment` entitlement, or the TestFlight phone sees nothing), App Store Connect record for `com.netmap.ios`, archive and upload, check an alert arrives. Tag `v1.0.0` 🧑

**Done when:** QuoteBloom is ready to submit, Netmap is in TestFlight, and HLB's demo account has a week of days and its screenshots.

### Dec 28–Jan 3 · CellarStories
- [ ] Import your journal: `.winenote` → `/import` for scored notes (check scores and photos survive, re-imports don't duplicate); unscored handwritten pages go through **Capture** (`/backlog`) 🧑
- [ ] Live acceptance test with a friend on a real phone; CloudKit sync iPhone ⇄ iPhone and iPhone ⇄ Mac 🧑
- [ ] Redeploy the CloudKit Production schema (two new fields: `WineEntry.verdict`, `SharedTasting.verdict`) **before** building for TestFlight 🧑
- [ ] Deploy the website **before** any app build with the join-code field goes out 🧑
- [ ] Check the icon in Icon Composer (Default, Dark, Mono), then Home Screen and Dock 🧑
- [ ] TestFlight, screenshots, privacy policy URL, 17+ age rating (alcohol) 🧑

**Done when:** CellarStories is ready to submit.

### Jan 4–10 · FuelTrack
- [ ] Check receipt scanning and CSV import 🤝
- [ ] Build and run the tests (⌘U; all 11 receipt cases should pass), then on an iPhone check that the first switch to Map or Stats shows a spinner instead of freezing (fixes merged in nmuschin/FuelTrack#3) 🧑
- [ ] Check `FuelTrack.icon` at every size and appearance; screenshots and listing; TestFlight 🧑

**Done when:** FuelTrack is ready to submit.

### Jan 11–17 · FairCarCompare testers · organization enrollment
- [ ] Enroll the organization in the Apple Developer Program ($99/yr) as soon as the D-U-N-S number arrives; the domain's public site and `hello@` address must be live 🧑
- [ ] FairCarCompare M5: invite the first 20–30 car shoppers with the invite and guide in `docs/m5-tester-kit.md`, and ask its five follow-up questions 2–3 days later 🤝

**Done when:** org enrollment submitted, testers invited.

### Jan 18–24 · Move to the organization account · first submissions
*Target date for org approval: Jan 18. If it isn't approved, push this week and later ones back.*
- [ ] Move HLB, QuoteBloom, Cite It Right, CellarStories and FuelTrack to the org account (App Transfer, or recreate the records) 🧑
- [ ] Developer ID Application certificate and `notarytool` keychain profile, on the org account 🧑
- [ ] **Submit HLB and QuoteBloom.** Check the HLB demo account `review@highlowbuffaloapp.com` still exists first 🧑

### Jan 25–31 · Submit the rest
- [ ] **Submit Cite It Right, CellarStories and FuelTrack** 🧑
- [ ] Fix whatever comes back from App Review on HLB and QuoteBloom (expect one round-trip) 🤝
- [ ] Add App Store links to the studio site's app grid as each goes live 🤖

### Feb 1–7 · Clear rejections · MarkdownDoctor
- [ ] Resubmit anything App Review rejected 🤝
- [ ] MarkdownDoctor: run `Scripts/release.sh`, publish the notarized DMG (GitHub Release or the studio site; your pick), add it to the app grid. Metadata and screenshots 🤝

**Done when:** all five iPhone/Mac apps are live, MarkdownDoctor's DMG is downloadable.

### Feb 8–21 · Bellwether to TestFlight
- [ ] On a device: a pinned alternate day rings its own bells, a day off mutes them, and dated reminders survive the 64-request ceiling 🤝
- [ ] Check the icon in Light, Dark, Tinted and on the watch 🧑

### diabetes-project · medRxiv preprint by Feb 28
Runs alongside the app weeks, an hour or two at a time.
- [ ] Read Dun et al. (*Diabetes Care* 2026) and Klebanoff et al. (*J Gen Intern Med* 2026); revise if needed 🧑 **by Jan 10**
- [ ] Confirm the KFF brief's author, the ADA Standards §9 wording and PopHIVE's citation; cite or delete the Arkansas ARHOME `[REF NEEDED]` 🧑 **by Jan 17**
- [ ] Reproduce `R/05_models.R` on your machine against Tables 2 and 3; add generic liraglutide to the product list with a dated amendment 🤝 **by Jan 31**
- [ ] Trim to the venue's limits (main text ~3,050 → 3,000 words, abstract ~360 → 350); author block and declarations 🤝 **by Feb 14**
- [ ] Archive a release on Zenodo, cite the DOI, post to medRxiv 🧑 **by Feb 28**

---

## Polestar side projects (own plan, own evenings)

Order from ChargeLedger's `docs/PLAN.md`: ChargeLedger first, TrialRun through January, MileMarker designed in February and built March to mid-April.

- [ ] **ChargeLedger, now:** install the Unofficial Polestar integration, run `check_entities` until all OK, paste the restart and 12V-watch automations, recorder history to 30 days, `scripts/install_launchd.sh`. Done when two weekly commits arrive on their own 🧑 **by Dec 20**
- [ ] ChargeLedger: real OG&E rate, gas price, Elantra mpg, 240V install cost, confirm 78 kWh usable 🧑 **by Dec 20**
- [ ] TrialRun: v0 episode played in the car (overdue from Dec 7) 🧑 **by Dec 13**; feed on Cloudflare R2 at an unguessable URL 🧑; podcast v1 with trials and questions 🤖 **by Dec 21**
- [ ] TrialRun: verify the eight draft cards against their papers 🧑; build and check icon and coral tint 🧑
- [ ] TrialRun voice app on iPhone and the CarPlay entitlement request 🤝 **winter break**; car mic, Siri start, Anki import 🤝 **January**
- [ ] **Decide which project owns the car analysis.** Poley Remote merged charging costs, parked drain, efficiency against temperature, a cold-weather range estimate, battery health and a monthly summary (Dec 6–9), which is most of what ChargeLedger's February notebooks planned. Pick one before February so they don't both build it 🧑 **by Jan 31**
- [ ] Poley Remote: build on iPhone and Watch (`PolestarKit` is now its own repo, 0.3.0), sign in, work through the real-world testing checklist in `docs/ROADMAP.md`; watch the 12V battery with live updates on; delete and reinstall, then open it cold in Light and Dark and check the launch screen hands over with no flash (nmuschin/poley-remote#2) 🧑
- [ ] Poley Remote: edit and post the field report in `docs/upstream-notes.md` to the upstream Python library (the vehicle list comes back empty for a US owner) 🧑
- [ ] ChargeLedger phase 4 notebooks 🤖 **February**; wall meter when the 240V line goes in 🧑
- [ ] MileMarker February design questions 🤝; ask in interviews about fleet cars or mileage apps 🧑; March build gaps 🤖; check its icon and green tint 🧑

## Small chores (any spare 15 minutes)
- [ ] Review and merge nmuschin/home-assistant-config#2, then run "Polestar: plug-in reminder" to see a notification arrive 🧑
- [ ] Share the design system artifact (Share → anyone with the link), so the brand page's button works 🧑
- [ ] Upload ChargeLedger's `docs/brand/social-preview-1280x640.png` in its Settings → Social preview 🧑
- [ ] Rename your local `switchbacklabs` clone folder to `littlesummitlabs` 🧑
- [ ] Delete JobTrack's leftover branch `milestone/msl-personal` 🧑
- [ ] Delete Poley Remote's seven merged branches (`temperature-history`, `costs-and-drain`, `faceid-instant-start`, `monthly-summary`, `morning-widgets-siri`, `plugin-reminder-ci`, `siri-locked`) 🧑
- [ ] Add FairCarCompare to the repo table in CodeAI's `CLAUDE.md` 🤖
- [ ] Decide on CellarStories#11 (unscored pages: Capture, recommended, or nullable ratings). Nothing is blocked on it 🧑

## Parked (no evenings until the launch batch is out)
- **HLB Android** (`PLAN-android.md`; backend held in draft HighLowBuffalo#22)
- **JobTrack:** confirm Developer ID distribution, 0.6 polish, the broken `defaultsAreOpeningAndFourBeats` test, notifications, Production schema, 0.7–0.9
- **DateGlow** 0.6 widgets and a 0.7–1.0 plan
- **Waymark Study:** FSRS optimization, cloze and reverse cards, reminders, TTS, iOS client
- **ClassroomDesigner:** try with a real teacher; link-preview image
- **Netmap:** a public release (notarized Mac DMG with the helper, App Store iPhone app, privacy policy, VoiceOver labels, first-run explainer), the Pi watcher (`docs/WATCHER.md`), two-way settings sync
- **QuoteBloom** Mac widget
- **FairCarCompare:** more registration states (Tennessee next, which needs its fee pages saved from a browser because tn.gov blocks automated reads; then Missouri and Maryland), Indiana's county wheel and excise taxes, Michigan's regional transit tax, North Carolina city taxes, Virginia's PPTRA relief and Washington's local transportation fees, Oklahoma tax research (M1 leftovers), M6 next steps (a paid human quote review once the price question has answers, affiliate links), `faircarcompare.com` + USPTO + repo rename before public launch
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
- Studio site: https://nmuschin.github.io/littlesummitlabs/ (brand page `/brand.html`)
- Live web apps: https://www.highlowbuffaloapp.com, https://cellarstories.app, https://citeitright.org
- Email (Resend, sending only): `updates.cellarstories.app`, `updates.waymarkstudy.com`, `highlowbuffaloapp.com`; `hello@highlowbuffaloapp.com` and `hello@cellarstories.app` forward to Gmail
- CloudKit Production schema still needed: JobTrack, Netmap (Dec 21–27), and CellarStories' redeploy above. Check: CloudKit Console → container → P/D badge → Schema → Record Types
