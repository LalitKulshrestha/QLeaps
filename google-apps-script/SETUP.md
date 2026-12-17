# Update the existing Quantum Leaps Google script

The website and Google backend are separate deployments. The website detects version 2 automatically. The updated website requires the handler to advertise `candidate_details: true` before accepting CVs. Update this backend before releasing the website so the additional candidate fields are not lost.

1. Open your existing project: https://script.google.com/u/0/home/projects/17mGXCdz-Qq20nlnz_mTr_sR64giHLP-sAmeBFdk_LCmXPHoweoa9vwAf/edit
2. Save a copy of the current Code.gs for rollback. Replace its complete contents with the supplied `Code.gs`. Do not add it alongside the old `doGet` and `doPost` functions.
3. Save. Choose `setupQuantumLeaps` from the function selector and click Run. Complete Google's permission prompt yourself if requested. This creates the `Jobs` and `Applications` tabs, appends J:L headers to `Submissions`, and creates a new private resume folder. Existing submission rows remain intact. A conflicting Jobs/Applications schema causes an error instead of overwriting columns.
4. Choose Deploy → Manage deployments. Edit the EXISTING web-app deployment that matches the URL currently in `src/scripts/forms.js` (deployment ID starts `AKfycby0XQE0A8B`). Select New version and deploy. Keep its existing execution identity and public access setting. Updating the existing deployment preserves its `/exec` URL; creating a different deployment requires changing the website URL.
5. Open that `/exec` URL. It must show `"version":2`. Refresh qleaps.in. The hiring requirement button should become enabled and the job-seeker view should show the approved feed or an empty state.

## Job approval
Employer submissions arrive in `Jobs` with Status `Pending`. Review the company, role and description. Change column C to `Approved` to publish. Use `Closed` or `Rejected` to keep a role off the public feed. Closing dates are inclusive in India time. Approved jobs may take up to a minute to refresh in a visitor's existing session.

## Applications
Applications have their own reference and Job ID. The server obtains company/title from the approved job, rather than trusting the browser. One candidate can apply to multiple jobs without those applications overwriting each other. Reapplying to the same job updates that candidate's application, preserving its reference and workflow status. A general CV has a blank Job ID. Old historical candidate rows remain in Submissions; new applications are in Applications.

New resumes live in the new private Drive folder. Open them while signed into the owning Google account, or grant named members of your recruitment team access directly. The code never makes new CV files public. Old files uploaded by the previous script remain shareable; it does not retroactively change those files or their permissions.

The public endpoint returns only approved job fields. It never publishes candidate records, employer contact information, or resume links. Submission receipts contain only status and a reference and require a random 128-bit token. Google ContentService redirects JSONP responses to googleusercontent.com; the website's CSP permits those two Google script hosts.

## Verification after deployment
Use your own authorised test data:
- Submit one job; verify its reference exists in Jobs and it stays hidden while Pending.
- Approve it; refresh the job-seeker view and verify the correct role appears.
- Apply with a real PDF/Word test CV; verify the Application row, Job ID and private Drive file.
- Apply to a second role using the same email/phone; verify there are two application rows.
- Close the first role; verify it disappears and the server rejects further applications to it.
- Confirm enquiries still append to Submissions and that no candidate data appears in the public job response.

No new paid services or Netlify functions are required. Existing Netlify, Google Apps Script and Drive quotas apply. File validation checks extension, size and basic file signatures; it is not a malware scanner. Public form submissions should be monitored for abuse.

## Optional sheet cleanup and formatting
Add `Polish.gs` as a new file in the same Apps Script project and run `polishQuantumLeaps`. It orders and styles Jobs, Applications and Submissions, adds filters and status colours, freezes headers, and hides request-token columns. The obsolete Open Roles tab is archived and hidden if it contains data; only empty default/template tabs are deleted. Existing submissions are retained. This editor-only helper needs no web-app redeploy and is not callable through the public webhook.

## Private workbook with public submissions
In the existing web-app deployment, confirm **Execute as: Me** (the owner/deployer with access to this workbook), while allowing public access to the web app. The workbook's **General access** can then be **Restricted**; grant named recruitment colleagues access individually. The public visitor accesses the webhook, not the workbook. After restricting, verify the public jobs feed and an authorised test submission. Do not expose an admin or formatting action through `doGet`/`doPost`.

## JD attachments update
Replace Code.gs with the current version, run setupQuantumLeaps again, and update the existing web-app deployment. Setup appends Jobs columns P:Q (JD URL / JD filename) and creates a private JD folder. Existing job and submission rows are retained. The website enables the optional attachment only after the handler advertises JD support. The summary remains required for a readable public listing; JD URLs are private and are never returned in the public job feed.

## Candidate details update — 25 October 2026

Replace Code.gs, run setupQuantumLeaps and update the existing deployment. Applications columns A:P retain their original order. Setup appends Q:U: LinkedIn, Current title / organisation, Notice period, Relocation and Target CTC. Experience remains in K. Existing records are not rewritten. An older cached client cannot erase these optional values simply by omitting them on reapplication.

The jobs response advertises `candidate_details: true`. CVs are blocked by the new frontend until this flag is present, preventing silent data loss with an older deployment. Both CV and JD uploads use the same 5 MB maximum. Editorial feedback is kept in Submissions with its topic and role context in Message.

The optional Polish.gs helper now formats all 21 Applications columns. Rerun it after setup if desired; it does not alter the webhook deployment. See the root RELEASE-CHECKLIST.md for the release order and verification steps.

## Abuse limits and append-only applications — 7 December 2026

Replace Code.gs (and optionally Polish.gs), then update the existing web-app deployment. No setup rerun or schema change is needed.

- **Rate limits** (`QL_CONFIG` in Code.gs): at most 5 submissions per email per hour, 600 submissions and 150 file uploads across the whole site per 6-hour window. Idempotent retries of the same request are not counted. Over-limit visitors are asked to email contact@qleaps.in. Raise the limits if legitimate traffic grows; note that an attacker can exhaust the global caps, which deliberately trades availability for protection of Drive storage and the sheet.
- **Append-only applications**: a candidate reapplying to the same job (same email and phone) now gets a new row with the same Application ID and status `Resubmitted`. Earlier rows and CVs are never overwritten, so someone who knows a candidate's email and phone can no longer replace their CV. Review the latest row per Application ID; delete superseded CVs according to your retention policy.
- **Receipts** are looked up with TextFinder on the request-token columns instead of reading whole sheets.
- The webhook still has no CAPTCHA. Adding Cloudflare Turnstile needs a site key and secret from your Cloudflare account; store the secret as a script property, never in Code.gs.
