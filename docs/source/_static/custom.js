// Tutorial notebooks (nbsphinx): log output (stderr) longer than a few lines is collapsed into a
// "Log (n lines)" box. Logs with warnings or errors are marked and stay open.
document.addEventListener("DOMContentLoaded", function () {
  var MAX_OPEN_LINES = 3;
  document.querySelectorAll("div.nboutput div.output_area.stderr").forEach(function (area) {
    var text = area.textContent.trim();
    var lines = text ? text.split("\n").length : 0;
    var errors = /\] (ERROR|CRITICAL) in /.test(text);
    var warnings = errors || /\] WARNING in /.test(text);
    if (warnings) area.classList.add("nb-log-problems");
    if (lines <= MAX_OPEN_LINES) return;

    var details = document.createElement("details");
    details.className = "nb-log";
    details.open = warnings;
    var summary = document.createElement("summary");
    summary.textContent = "Log (" + lines + " lines" +
      (errors ? ", with errors" : warnings ? ", with warnings" : "") + ")";
    details.appendChild(summary);
    while (area.firstChild) details.appendChild(area.firstChild);
    area.appendChild(details);
  });
});

// Docstring panel: on notebook pages, a panel on the right is always open (on screens wide enough, see
// custom.css); a click on a function name in a code cell (linked by sphinx-codeautolink) shows its
// rendered docstring from the API page there, instead of leaving the tutorial. On narrower screens and with
// Ctrl/Shift/middle click the link opens the API page. Needs the docs served over http(s) (fetch).
document.addEventListener("DOMContentLoaded", function () {
  if (!document.querySelector("div.nbinput")) return;
  var pages = {};  // API page URL -> Promise<Document>
  var activeLink = null;
  var wide = window.matchMedia("(min-width: 1280px)");

  var panel = document.createElement("aside");
  panel.className = "nb-docpanel rst-content";
  panel.innerHTML = '<div class="nb-docpanel-head"><span class="nb-docpanel-title">Documentation</span>' +
    '<a class="nb-docpanel-open" href="#" hidden>Open in API documentation</a></div>' +
    '<div class="nb-docpanel-body"><p class="nb-docpanel-hint">Click a function or class name in the code ' +
    '(dotted underline) to see its documentation here.</p></div>';
  document.body.appendChild(panel);
  document.documentElement.classList.add("nb-docpanel-page");

  function loadPage(url) {
    if (!pages[url]) {
      pages[url] = fetch(url).then(function (r) {
        if (!r.ok) throw new Error(r.status);
        return r.text();
      }).then(function (text) {
        return new DOMParser().parseFromString(text, "text/html");
      });
    }
    return pages[url];
  }

  function show(link, url) {
    var pageUrl = url.split("#")[0], id = decodeURIComponent(url.split("#")[1]);
    var body = panel.querySelector(".nb-docpanel-body");
    var open = panel.querySelector(".nb-docpanel-open");
    open.href = url;
    open.hidden = false;
    body.innerHTML = "<p>Loading ...</p>";
    if (activeLink) activeLink.classList.remove("nb-docpanel-active");
    activeLink = link;
    link.classList.add("nb-docpanel-active");

    loadPage(pageUrl).then(function (doc) {
      var dt = doc.getElementById(id);
      if (!dt || dt.tagName !== "DT") throw new Error("not found");
      var entry = dt.parentElement.cloneNode(true);
      // A class: show its own docstring, not all of its methods.
      entry.querySelectorAll(":scope > dd dl.py").forEach(function (dl) { dl.remove(); });
      entry.querySelectorAll("a.headerlink").forEach(function (a) { a.remove(); });
      // Links in the entry are relative to the API page.
      entry.querySelectorAll("a[href]").forEach(function (a) {
        a.href = new URL(a.getAttribute("href"), pageUrl).href;
      });
      body.innerHTML = "";
      body.appendChild(entry);
      body.scrollTop = 0;
    }).catch(function () {
      body.innerHTML = '<p>The documentation could not be loaded here. <a href="' + url +
        '">Open it in the API documentation.</a></p>';
    });
  }

  document.querySelectorAll("div.nbinput a.sphinx-codeautolink-a").forEach(function (link) {
    var url = link.href;
    if (url.indexOf("#") < 0 || url.split("#")[1].indexOf("module-") === 0) return;  // modules: plain link
    link.addEventListener("click", function (e) {
      if (!wide.matches || e.ctrlKey || e.metaKey || e.shiftKey || e.button !== 0) return;
      e.preventDefault();
      if (activeLink !== link) show(link, url);
    });
  });
});

// Syntax highlighting of Python code: Pygments marks function calls and keyword arguments as plain
// names (and sphinx-codeautolink relies on that), so they are marked here: a name followed by "(" is a
// call (class nb-call, nb-class if it is CapWords), a name followed by "=" inside parentheses a keyword
// argument (nb-kwarg). Colors in custom.css.
document.addEventListener("DOMContentLoaded", function () {
  var blocks = document.querySelectorAll(
    "div.nbinput .highlight pre, div[class*='highlight-python'] pre, div[class*='highlight-ipython'] pre, div.highlight-default pre");

  function nextToken(el) {
    var node = el;
    // The last name of a linked chain (s3s.OpenModel) sits inside the link.
    while (!node.nextSibling && node.parentElement && node.parentElement.tagName === "A") node = node.parentElement;
    node = node.nextSibling;
    while (node && (node.nodeType === 3 && !node.textContent.trim() || node.classList && node.classList.contains("w"))) {
      node = node.nextSibling;
    }
    return node && node.nodeType === 1 ? node : null;
  }

  blocks.forEach(function (pre) {
    var depth = 0;
    pre.querySelectorAll("span").forEach(function (span) {
      var cls = span.className, text = span.textContent;
      if (cls === "p") {
        for (var i = 0; i < text.length; i++) {
          if ("([{".indexOf(text[i]) >= 0) depth++;
          else if (")]}".indexOf(text[i]) >= 0) depth = Math.max(0, depth - 1);
        }
        return;
      }
      if (cls !== "n") return;
      var next = nextToken(span);
      if (!next) return;
      if (next.className === "p" && next.textContent.charAt(0) === "(") {
        // obj.Method(): a method (the toolkit's methods are CapWords too); Name(): a class if CapWords.
        var prev = span.previousElementSibling;
        var isMethod = prev && prev.className === "o" && prev.textContent === ".";
        span.classList.add(!isMethod && /^_*[A-Z]/.test(text) && /[a-z]/.test(text) ? "nb-class" : "nb-call");
      } else if (depth > 0 && next.className === "o" && next.textContent === "=") {
        span.classList.add("nb-kwarg");
      }
    });
  });
});
