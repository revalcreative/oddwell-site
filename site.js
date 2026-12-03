/* =========================================================
   Oddwell site settings: fill these in, then push.
   ========================================================= */
var ODDWELL = {
  // Kit form IDs (Kit > Grow > Landing Pages & Forms > your form > the number in its URL).
  // In Kit, set each form to add its tag automatically.
  kitWaitlistFormId: "",   // form that adds the tag "launch-kit-waitlist"
  kitInquiryFormId: "",    // form that adds the tag "client-inquiry"

  // Web3Forms access key (free at web3forms.com). Emails each project inquiry to your inbox.
  web3formsKey: "",

  // Used when the tools above aren't connected yet: the form opens an email draft instead.
  inquiryEmail: "hello@madebyoddwell.com"
};

/* ---------- analytics events (Plausible or GoatCounter, whichever is installed) ---------- */
function track(name) {
  try {
    if (window.plausible) window.plausible(name);
    if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: name, title: name, event: true });
  } catch (e) {}
}

function kitSubscribe(formId, data) {
  var body = new URLSearchParams();
  Object.keys(data).forEach(function (k) { if (data[k]) body.append(k, data[k]); });
  // Kit doesn't send CORS headers for this endpoint, so the response can't be read.
  return fetch("https://app.kit.com/forms/" + formId + "/subscriptions", { method: "POST", mode: "no-cors", body: body });
}

function showDone(form, message) {
  var box = form.parentNode.querySelector("[data-form-done]") || document.createElement("p");
  box.setAttribute("data-form-done", "");
  box.className = "form-done";
  box.setAttribute("role", "status");
  box.textContent = message;
  form.hidden = true;
  if (!box.parentNode) form.parentNode.insertBefore(box, form.nextSibling);
  box.tabIndex = -1; box.focus();
}

function showError(form, message) {
  var err = form.querySelector(".form-error");
  if (!err) { err = document.createElement("p"); err.className = "form-error"; err.setAttribute("role", "alert"); form.appendChild(err); }
  err.textContent = message;
}

/* ---------- Launch Kit waitlist forms ---------- */
document.querySelectorAll("form[data-form='waitlist']").forEach(function (form) {
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var email = form.querySelector("input[type=email]").value.trim();
    var btn = form.querySelector("button");
    if (!ODDWELL.kitWaitlistFormId) {
      showError(form, "The waitlist isn't connected yet. Email " + ODDWELL.inquiryEmail + " and I'll add you.");
      return;
    }
    btn.disabled = true; btn.textContent = "Joining…";
    kitSubscribe(ODDWELL.kitWaitlistFormId, { email_address: email })
      .then(function () {
        track("waitlist_joined");
        showDone(form, "You're on the list. I'll email you when the kit opens.");
      })
      .catch(function () {
        btn.disabled = false; btn.textContent = "Join the waitlist";
        showError(form, "That didn't go through. Check your connection and try again.");
      });
  });
});

/* ---------- Start a project form ---------- */
document.querySelectorAll("form[data-form='inquiry']").forEach(function (form) {
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var f = Object.fromEntries(new FormData(form).entries());
    var btn = form.querySelector("button[type=submit]");
    var summary =
      "Name: " + f.name + "\nEmail: " + f.email +
      "\n\nWhat the app does:\n" + f.app +
      "\n\nWho it's for: " + f.audience +
      "\nOffer: " + f.offer + "\nTimeline: " + f.timeline + "\nBudget: " + f.budget +
      "\n\nAnything else:\n" + (f.notes || "-");

    var jobs = [];
    if (ODDWELL.web3formsKey) {
      jobs.push(fetch("https://api.web3forms.com/submit", {
        method: "POST",
        headers: { "Content-Type": "application/json", Accept: "application/json" },
        body: JSON.stringify({
          access_key: ODDWELL.web3formsKey,
          subject: "New project inquiry: " + f.name,
          from_name: "Oddwell website",
          replyto: f.email,
          name: f.name, email: f.email, message: summary
        })
      }).then(function (r) { if (!r.ok) throw new Error("send failed"); }));
    }
    if (ODDWELL.kitInquiryFormId) {
      jobs.push(kitSubscribe(ODDWELL.kitInquiryFormId, {
        email_address: f.email,
        "fields[first_name]": f.name,
        "fields[app_idea]": f.app,
        "fields[audience]": f.audience,
        "fields[offer]": f.offer,
        "fields[timeline]": f.timeline,
        "fields[budget]": f.budget
      }));
    }

    if (!jobs.length) {
      // Nothing connected yet: hand the details to the visitor's email app.
      window.location.href = "mailto:" + ODDWELL.inquiryEmail +
        "?subject=" + encodeURIComponent("Project inquiry: " + f.name) +
        "&body=" + encodeURIComponent(summary);
      track("inquiry_submitted");
      showDone(form, "Your email app should open with your project details. Press send and I'll reply within 2 business days.");
      return;
    }

    btn.disabled = true; btn.textContent = "Sending…";
    Promise.all(jobs)
      .then(function () {
        track("inquiry_submitted");
        showDone(form, "Thanks! I'll reply within 2 business days.");
      })
      .catch(function () {
        btn.disabled = false; btn.textContent = "Send project details";
        showError(form, "That didn't send. Try again, or email " + ODDWELL.inquiryEmail + ".");
      });
  });
});
