// Calvara website enquiries: saves every enquiry in this sheet and emails you each contact form.
// 1. Paste this over everything in Extensions > Apps Script, and Save.
// 2. Choose "testEmail" at the top, press Run, and allow the permissions. A test email should arrive.
// 3. Only then: Deploy > Manage deployments > pencil > Version: New version > Deploy. (The web address stays the same.)

var SEND_TO = 'akshaykhadav123@gmail.com';

function doPost(e) {
  var p = (e && e.parameter) || {};
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  var clean = function (v) { v = String(v || '').slice(0, 2000); return /^[=+\-@]/.test(v) ? "'" + v : v; };
  sheet.appendRow([
    new Date(), clean(p.source), clean(p.name), clean(p.company), clean(p.phone), clean(p.email),
    clean(p.product), clean(p.grade), clean(p.request), clean(p.quantity), clean(p.application),
    clean(p.delivery), clean(p.packing), clean(p.message), clean(p.page), clean(p.lang)
  ]);
  if (p.source === 'Contact form') {
    try { sendEnquiryEmail(p); } catch (err) { console.error(err); }  // the row is already saved
  }
  return ContentService.createTextOutput('ok');
}

function sendEnquiryEmail(p) {
  var fields = [['name', 'Name'], ['company', 'Company'], ['phone', 'Phone'], ['email', 'Email'], ['product', 'Product'], ['grade', 'Grade'],
    ['request', 'Request'], ['quantity', 'Quantity'], ['application', 'Use'], ['delivery', 'Delivery place'], ['packing', 'Packing'],
    ['message', 'Message'], ['page', 'Sent from page'], ['lang', 'Language']];
  var esc = function (v) { return String(v).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/\n/g, '<br>'); };
  var filled = fields.map(function (f) { return [f[1], String(p[f[0]] || '').slice(0, 2000)]; }).filter(function (r) { return r[1]; });
  var when = Utilities.formatDate(new Date(), 'Asia/Kolkata', 'd MMM yyyy, h:mm a');
  var link = SpreadsheetApp.getActiveSpreadsheet().getUrl();
  var mail = {
    to: SEND_TO,
    name: 'Calvara website',
    subject: ('Website enquiry: ' + [p.name || 'no name', p.company, p.product].filter(String).join(', ')).replace(/[\r\n]+/g, ' ').slice(0, 180),
    body: 'New enquiry, ' + when + '\n\n' + filled.map(function (r) { return r[0] + ': ' + r[1]; }).join('\n') + '\n\nAll enquiries: ' + link,
    htmlBody: '<div style="font-family:Arial,sans-serif;font-size:15px;color:#2B1E18"><p>New enquiry, ' + when + '</p><table cellpadding="8" style="border-collapse:collapse">' +
      filled.map(function (r) { return '<tr><td style="border:1px solid #ddd;vertical-align:top"><b>' + r[0] + '</b></td><td style="border:1px solid #ddd">' + esc(r[1]) + '</td></tr>'; }).join('') +
      '</table><p><a href="' + link + '">Open all enquiries</a></p></div>'
  };
  if (/^[^\s@,;]+@[^\s@,;]+\.[^\s@,;]+$/.test(p.email || '')) mail.replyTo = p.email;  // pressing Reply writes to the customer
  MailApp.sendEmail(mail);
}

// Run this once by hand: it asks for the email permission and sends you a test. It adds nothing to the sheet.
function testEmail() {
  sendEnquiryEmail({ name: 'Test, please ignore', company: 'Test company', phone: '+91 00000 00000', product: 'Hydrated lime', grade: '90 %',
    quantity: '25 tonnes', delivery: 'Jodhpur', message: 'If you can read this, enquiry emails work.', page: '/contact/', lang: 'en' });
}
