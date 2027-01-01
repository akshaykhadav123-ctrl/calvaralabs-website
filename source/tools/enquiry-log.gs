// Calvara website enquiry log. Saves every enquiry to the sheet and emails contact form enquiries.
// Paste into the Google Sheet "Calvara website enquiries": Extensions > Apps Script, replace everything, Save,
// then Deploy > New deployment > type "Web app" > Execute as: Me > Who has access: Anyone > Deploy.
// Copy the Web app URL and give it to Claude (it goes into LOG_URL in source/build.py).

function doPost(e) {
  var p = (e && e.parameter) || {};
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  var clean = function (v) { v = String(v || ''); return /^[=+\-@]/.test(v) ? "'" + v : v.slice(0, 2000); };
  sheet.appendRow([
    new Date(), clean(p.source), clean(p.name), clean(p.company), clean(p.phone), clean(p.email),
    clean(p.product), clean(p.grade), clean(p.request), clean(p.quantity), clean(p.application),
    clean(p.delivery), clean(p.packing), clean(p.message), clean(p.page), clean(p.lang)
  ]);
  // Email alert for real enquiries (contact form only, not button clicks)
  if (p.source === 'Contact form') {
    try {
      var keys = ['name', 'company', 'phone', 'email', 'product', 'grade', 'request', 'quantity', 'application', 'delivery', 'message'];
      var mail = { to: 'akshaykhadav123@gmail.com', subject: 'Website enquiry: ' + String(p.name || 'no name').slice(0, 80),
        body: keys.filter(function (k) { return p[k]; }).map(function (k) { return k + ': ' + String(p[k]).slice(0, 2000); }).join('\n') };
      if (/^[^\s@,;]+@[^\s@,;]+\.[^\s@,;]+$/.test(p.email || '')) mail.replyTo = p.email;
      MailApp.sendEmail(mail);
    } catch (err) { /* the row is already saved */ }
  }
  return ContentService.createTextOutput('ok');
}
