# Contact form email setup

The contact page sends messages via **Web3Forms** (free). Submissions are delivered to the **inbox you verify in the Web3Forms dashboard** when you create the access key—not from an address hard-coded in `contact.html`. If messages still go to an old address, log in at [web3forms.com](https://web3forms.com) / [app.webforms.com](https://app.webforms.com) and update the notification email for that form, or create a new key tied to **muzaffar.sultan@eauclairepartners.com**.

The **mailto** links and visible text on `contact.html` should show **muzaffar.sultan@eauclairepartners.com**; if you see a different address, hard-refresh or clear CDN cache after deploy.

## Steps (about 2 minutes)

1. Open **[https://web3forms.com](https://web3forms.com)** and click **Create your Access Key**.
2. Enter **muzaffar.sultan@eauclairepartners.com** and confirm the email they send you.
3. Copy your **Access Key**.
4. In **`contact.html`**, find:
   ```html
   <input type="hidden" name="access_key" value="YOUR_WEB3FORMS_ACCESS_KEY">
   ```
5. Replace `YOUR_WEB3FORMS_ACCESS_KEY` with your real key (keep the quotes). *(Already configured in `contact.html`.)*

6. (Optional) In the same file, set the `redirect` hidden field to your live contact URL if your domain is not `muzaffarsultan.ca`.

7. **hCaptcha (spam protection)** — The contact form includes Web3Forms’ built-in hCaptcha. Log in to **[app.webforms.com](https://app.webforms.com)** → select your form → enable **hCaptcha** as the spam/block option so submissions require a completed challenge. Without this, the widget may still appear but server-side enforcement should match your dashboard.

## Privacy & “leaking” the key

The access key **is visible** in the HTML (View Source / DevTools). That’s expected: Web3Forms uses a **public** client-side key, not your email password. Anyone could use it to *try* to POST to Web3Forms—**lock your domain** in the Web3Forms dashboard so only `muzaffarsultan.ca` (and `www` if you use it) can submit. Enable spam options (honeypot, CAPTCHA if available). Rotate the key if you ever see abuse.

If you needed a **secret** key never exposed to browsers, you’d need a small backend (serverless function, PHP, etc.); static HTML can’t hide that.
