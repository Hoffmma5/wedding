/**
 * RSVP: Marek & Paulo
 * Receives the RSVP form from marekandpaulo.com/rsvp.html and writes one row
 * per answer into the first sheet of the Google Sheet this script belongs to.
 *
 * Setup: paste this into Extensions -> Apps Script of a new Google Sheet,
 * then Deploy -> New deployment -> Web app (Execute as: Me, Who has access:
 * Anyone) and put the web app URL into js/rsvp-config.js.
 * After every change to this code publish a new version
 * (Deploy -> Manage deployments -> Edit -> Version: New version).
 */

var HEADERS = ['Sent', 'Name', 'Group', 'Coming', 'Note'];

function doPost(e) {
  var lock = LockService.getScriptLock();
  lock.waitLock(10000); // two people sending at once must not overwrite a row
  try {
    var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
    if (sheet.getLastRow() === 0) {
      sheet.appendRow(HEADERS);
      sheet.setFrozenRows(1);
    }

    var p = e.parameter;
    sheet.appendRow([
      new Date(),
      clean(p.name),
      clean(p.group),
      p.coming === 'yes' ? 'Yes' : p.coming === 'no' ? 'No' : clean(p.coming),
      clean(p.note)
    ]);

    return ContentService.createTextOutput('ok');
  } finally {
    lock.releaseLock();
  }
}

// Keeps cells short and stops text starting with = + - @ from being read as a
// formula (someone could otherwise type a formula into the form).
function clean(value) {
  var s = String(value || '').slice(0, 500);
  return /^[=+\-@]/.test(s) ? "'" + s : s;
}
