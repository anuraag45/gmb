# Admissions interface demo

Unofficial React and TypeScript demonstration. No institutional relationship or current admissions policy is established. With Node 24 run `npm ci`, `npm run dev`, `npm run lint` and `npm run build`. No provider key is needed.

EligibilityWizard applies client-side rules to example inputs. Scholarship text and program details are illustrative. Verify current criteria directly with the institution. AdmissionModal validates locally and has no delivery backend. Test with fictional details only. An invalid mobile number or optional SSC percentage outside 35–100 should fail. Valid input should show a preview with no submission.

The department action opens the preview for that course. Closing the dialog clears the form. Nothing is sent to an institution. This checkout includes no admissions backend.

After building, run `python -m unittest test_admissions` with Python Playwright and Chromium installed. Set `BROWSER_CHANNEL=msedge` to use Edge. The browser test uses fictional inputs, serves the build on loopback and blocks outbound requests.
