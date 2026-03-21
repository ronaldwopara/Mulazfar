# .htaccess Debugging Guide

## Quick Tests:

1. **Test if .htaccess is being read:**
   - Upload this .htaccess file
   - Check browser dev tools → Network tab → Headers
   - Look for "X-Rewrite-Test" header

2. **Test direct file access:**
   - Visit: `yoursite.com/about.html`
   - Should load the page (proves file exists)

3. **Test clean URL:**
   - Visit: `yoursite.com/about`
   - Should load about.html (proves rewrite works)

## Common Hostinger Issues:

1. **File location:**
   - .htaccess MUST be in `public_html/` root
   - Same directory as index.html

2. **File permissions:**
   - .htaccess should be 644
   - HTML files should be 644

3. **Hostinger specific:**
   - Some Hostinger plans need mod_rewrite enabled in control panel
   - Check: Hosting → Advanced → Apache Modules → mod_rewrite

4. **Alternative if .htaccess doesn't work:**
   - Hostinger might use nginx (check server type)
   - May need different configuration

## If still not working:

Try this minimal test .htaccess:
```
RewriteEngine On
RewriteRule ^about$ about.html [L]
```

If even this doesn't work, mod_rewrite is likely disabled.
