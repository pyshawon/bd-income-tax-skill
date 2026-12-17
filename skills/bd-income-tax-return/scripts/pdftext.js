// macOS-only PDF text extractor (JavaScript for Automation + PDFKit).
// Usage: osascript -l JavaScript pdftext.js /absolute/path/file.pdf
// Returns an empty string for scanned (image-only) PDFs.
ObjC.import('PDFKit');
function run(argv) {
  if (!argv.length) { return 'usage: osascript -l JavaScript pdftext.js <file.pdf>'; }
  const doc = $.PDFDocument.alloc.initWithURL($.NSURL.fileURLWithPath(argv[0]));
  if (!doc || doc.isNil()) { return ''; }
  return ObjC.unwrap(doc.string) || '';
}
