POSTS = [
{
"slug": "lovable-app-to-app-store",
"date": "2026-12-04",
"title": "How to Get a Lovable App on the App Store (an Honest Guide)",
"h1": "How to get a Lovable app on the App Store",
"meta": "Built your app in Lovable and want it on the iPhone App Store? Why Apple often rejects web apps, your three real options, and what each one takes.",
"category": "AI app builders",
"minutes": 7,
"lede": "Lovable is a fast way to build something that works. Getting it onto the iPhone App Store is a different job, and it helps to know why before you start.",
"body": """
<p>If you've built an app in Lovable, you've probably hit this moment: it works in the browser, people like it, and now you want it on the App Store. Then you find out there's no “publish to iPhone” button. This guide explains why, what your real options are, and how to pick one.</p>

<h2>Why a Lovable app isn't an iPhone app yet</h2>
<p>Lovable builds <strong>web apps</strong>. Your app runs in a browser, the same way a website does. An App Store app is a different kind of software: it's installed on the phone, it's built with Apple's tools, and it goes through Apple's review before anyone can download it.</p>
<p>That doesn't mean your work is wasted. Your screens, your logic and your backend (often Supabase in a Lovable project) are the hard part, and most of it can be reused. It just needs a path from “web app” to “iPhone app.”</p>

<h2>The catch: Apple doesn't want websites in a box</h2>
<p>The quickest-sounding fix is to put your web app inside a thin iPhone “shell” and submit it. Apple's App Review Guidelines specifically push back on this. Guideline 4.2, Minimum Functionality, says an app should offer more than a repackaged website. Apps that are basically a browser window around a site are a common rejection.</p>
<p>So the question isn't just “how do I package it?” It's “how do I make it feel like a real iPhone app?”</p>

<h2>Your three real options</h2>

<h3>1. Wrap it, and add real iPhone features</h3>
<p>Tools like Capacitor let your existing web code run inside a native iPhone app. On its own, that's the website-in-a-box approach Apple dislikes. It can work when you add features that only make sense on a phone, such as push notifications, offline access, the camera, sharing to other apps or home-screen widgets, and make the screens feel native.</p>
<ul>
  <li><strong>Best for:</strong> apps that already work well on a phone screen</li>
  <li><strong>Watch out for:</strong> slow loading, web-style menus and anything that feels like a browser</li>
</ul>

<h3>2. Rebuild the app for iPhone, keep the backend</h3>
<p>Rebuild the screens as a true iPhone app, and keep your existing database, accounts and logic. Your Lovable version becomes the blueprint: the features are proven, so the rebuild goes much faster than starting from scratch.</p>
<ul>
  <li><strong>Best for:</strong> apps people will open every day, or anything that needs to feel polished</li>
  <li><strong>Watch out for:</strong> it's more work up front, but it's the most reliable way through App Review</li>
</ul>

<h3>3. Stay on the web for now</h3>
<p>You can also skip the App Store. A web app can be saved to the iPhone home screen, and you can keep charging through your website. If you're still testing whether people want the idea, this is often the smartest move. You can go native once you know it's working.</p>

<h2>What you need no matter which path you choose</h2>
<ul>
  <li><strong>An Apple Developer Program membership.</strong> It costs $99 per year, and the app should be in your own account so you own it.</li>
  <li><strong>A Mac with Xcode</strong>, or someone who has one, to build and submit the app.</li>
  <li><strong>A privacy policy</strong> at a public web address.</li>
  <li><strong>A way to delete accounts</strong> inside the app, if people can sign up.</li>
  <li><strong>Apple's in-app purchase</strong> for digital subscriptions or upgrades sold inside the app, instead of your own checkout.</li>
  <li><strong>A demo login</strong> for Apple's reviewer, if your app needs an account.</li>
  <li><strong>App Store screenshots, a description and keywords</strong>, so people can actually find it.</li>
</ul>

<h2>How to choose</h2>
<ul>
  <li><strong>Still testing the idea?</strong> Stay on the web and keep learning.</li>
  <li><strong>People already use it on their phones?</strong> Wrapping with real iPhone features may be enough.</li>
  <li><strong>It's a core product people will use every day?</strong> Rebuild for iPhone and keep your backend.</li>
</ul>
<p>Before deciding, open your app on your phone and use it for a day. Anything that feels slow, cramped or “webby” is what Apple's reviewer will notice too.</p>

<h2>Want help getting it there?</h2>
<p>This is exactly what <a href="/services/#app-rescue">App Rescue</a> is for. I look at what you've built in Lovable, tell you which path makes sense, and give you a written plan and price before any work starts. If you'd rather do it yourself, the <a href="/launch-kit/">App Launch Kit</a> walks through the App Store side step by step.</p>
""",
},
{
"slug": "why-apple-rejects-ai-built-apps",
"date": "2026-12-04",
"title": "Why Apple Rejects AI-Built Apps (and How to Get Yours Approved)",
"h1": "Why Apple rejects AI-built apps, and how to get yours approved",
"meta": "Built your app with Lovable, Rork or another AI tool and got rejected by App Review? The most common reasons Apple says no, and how to fix each one before you resubmit.",
"category": "AI app builders",
"minutes": 8,
"lede": "AI tools can build an app in a weekend. Apple's reviewers don't care how fast it was built. They care whether it works, follows the rules and feels finished.",
"body": """
<p>Getting rejected by App Review is frustrating, especially when the app works fine on your phone. The good news: most rejections come from a short list of reasons, and nearly all of them are fixable. Here are the ones that catch AI-built apps most often, with the guideline Apple will usually point to.</p>

<h2>1. It's a website in a box (Guideline 4.2)</h2>
<p>If your app is mostly a web page inside an iPhone app, Apple may reject it for “minimum functionality.” This hits apps from web-first builders like Lovable hardest.</p>
<p><strong>The fix:</strong> make it feel like a real iPhone app. Add features that only make sense on a phone, like notifications, offline access or the camera, and make navigation feel native. Sometimes rebuilding the screens for iPhone is the faster path. I wrote more about this in <a href="/blog/lovable-app-to-app-store/">how to get a Lovable app on the App Store</a>.</p>

<h2>2. It crashes, or something doesn't work (Guideline 2.1)</h2>
<p>Reviewers tap around your app. If a button does nothing, a screen is empty or the app crashes, it's rejected for not being complete. AI-generated code often works on the “happy path” and breaks on the edges: no internet, a new user with no data, a very long name.</p>
<p><strong>The fix:</strong> test like a stranger. Delete the app, reinstall it, sign up as a brand-new user, turn on airplane mode and try everything. Remove any “coming soon” buttons and placeholder text.</p>

<h2>3. The reviewer can't get in</h2>
<p>If your app needs an account and you didn't give Apple a way in, they can't review it.</p>
<p><strong>The fix:</strong> in App Store Connect, add a working demo login in the App Review notes, and make sure it doesn't expire or need a code sent to your phone.</p>

<h2>4. Missing privacy basics (Guideline 5.1)</h2>
<p>Apple is strict about privacy. Common misses:</p>
<ul>
  <li>No privacy policy link, or one that doesn't load</li>
  <li>Privacy “nutrition labels” in App Store Connect that don't match what the app collects</li>
  <li>No way to delete an account inside the app, if people can create one</li>
  <li>Asking for camera, location or contacts access without a clear reason on the prompt</li>
</ul>
<p><strong>The fix:</strong> publish a real privacy policy, fill in the privacy details honestly, add “delete account” in settings, and write a plain explanation for every permission you ask for.</p>

<h2>5. Payments go around Apple (Guideline 3.1.1)</h2>
<p>If you sell digital things inside the app, like subscriptions, premium features or credits, Apple generally requires its own in-app purchase system. AI builders often wire up a regular web checkout, which can get you rejected.</p>
<p><strong>The fix:</strong> use in-app purchases for digital content and subscriptions. Physical goods and real-world services, like a meal kit or a haircut, can use a regular checkout.</p>

<h2>6. Social login without a private option (Guideline 4.8)</h2>
<p>If your app lets people sign in with Google or Facebook, Apple expects you to also offer a login option that protects privacy, and Sign in with Apple is the usual answer.</p>
<p><strong>The fix:</strong> add Sign in with Apple next to your other login buttons.</p>

<h2>7. Screenshots and description don't match the app (Guideline 2.3)</h2>
<p>Mockups of features that don't exist yet, screenshots from a different version, or a description that promises more than the app does will all get flagged.</p>
<p><strong>The fix:</strong> use real screenshots from the version you're submitting, and describe only what's in it today.</p>

<h2>8. It's too similar to other apps (Guideline 4.3)</h2>
<p>Apple rejects apps that feel like copies of what's already in the store. Generic templates, like one more to-do list or one more AI chat app, are at risk.</p>
<p><strong>The fix:</strong> make it obvious what's different, in the app and in your description. A specific audience and a specific problem go a long way.</p>

<h2>What to do after a rejection</h2>
<ol>
  <li><strong>Read the message carefully.</strong> Apple names the guideline. Look it up in the App Review Guidelines.</li>
  <li><strong>Fix the actual issue</strong>, not just the one screen they mentioned. Reviewers often stop at the first problem they find.</li>
  <li><strong>Reply in Resolution Center</strong> explaining what you changed. Be short and polite.</li>
  <li><strong>If you think they're wrong,</strong> you can ask for clarification or appeal. It's worth it when you're confident you meet the guideline.</li>
</ol>

<h2>Stuck in a rejection loop?</h2>
<p>That's what <a href="/services/#app-rescue">App Rescue</a> is for. I look at your app and the rejection, fix what's blocking it, and get it ready to resubmit, whether you built it in Lovable, Rork or something else. If your app already works and just needs the App Store side done right, see <a href="/services/#app-store-ready">App Store Ready</a>.</p>
""",
},
{
"slug": "how-to-turn-an-app-idea-into-a-real-app",
"title": "How to Turn an App Idea Into a Real App (Even If You Can't Code)",
"h1": "How to turn an app idea into a real app, even if you can't code",
"meta": "A plain-English, step-by-step guide to turning your app idea into a real iPhone or Android app: from validating it to launching on the App Store.",
"category": "Getting started",
"minutes": 7,
"lede": "Most apps start as a thought in the shower or a complaint at dinner. Here's the path from that first thought to an app people can actually download.",
"body": """
<p>If you've ever said “someone should make an app for that,” you already have the hardest part: a real problem you care about. What most people are missing isn't talent. It's a map. This guide walks through the same steps I use at Oddwell, whether I'm building one of my own apps or one for a client.</p>

<h2>1. Write the problem down in one sentence</h2>
<p>Before features, before a name, write a single sentence: <em>“[Who] struggles with [problem] when [situation].”</em> For my app Cook Club, it was “Busy families struggle to decide what to cook at 5 PM on a weeknight.”</p>
<p>If you can't fit it in one sentence, the idea probably isn't one app yet. It might be two, or it might need more thinking.</p>

<h2>2. Check that other people have the same problem</h2>
<p>Talk to five to ten people who fit your “who.” Don't pitch them. Ask how they deal with the problem today and what annoys them about it. If they light up and start telling you stories, that's a great sign. If they shrug, keep digging before you spend money. I wrote a whole guide on <a href="/blog/how-to-validate-an-app-idea/">how to validate an app idea</a>.</p>

<h2>3. Decide what version one does, and what it doesn't</h2>
<p>The biggest mistake first-time founders make is trying to launch everything at once. Pick the one thing your app must do brilliantly. Everything else goes on a “later” list.</p>
<ul>
  <li><strong>Must have:</strong> the core action that solves the problem</li>
  <li><strong>Nice to have:</strong> accounts, sharing, settings, extra screens</li>
  <li><strong>Later:</strong> anything you're adding “just in case”</li>
</ul>
<p>A smaller first version launches sooner, costs less, and teaches you what real users want.</p>

<h2>4. Sketch the screens</h2>
<p>Grab paper and draw every screen your app needs, in order. Boxes and arrows are fine. This sketch becomes the starting point for design, and it's the fastest way to spot missing steps, like “wait, how does someone log back in?”</p>

<h2>5. Choose how it gets built</h2>
<p>You have three realistic options:</p>
<ul>
  <li><strong>Build it yourself</strong> with an AI app builder or no-code tool. Cheapest in cash, most expensive in time.</li>
  <li><strong>Hire a small studio or independent developer.</strong> A real person builds it with you at a moderate cost.</li>
  <li><strong>Hire an agency.</strong> A full team for large or complex products, usually at a much higher price.</li>
</ul>
<p>I compared these honestly in <a href="/blog/ai-app-builder-vs-hiring-a-developer/">Build your app with AI or hire someone?</a></p>

<h2>6. Design, then build</h2>
<p>Good builds start with a clickable prototype: a version of your app you can tap through on your phone before any real code is written. It's much cheaper to change a design than a finished feature. Once the design feels right, the build begins, ideally with test versions you can try on your own phone every week or two.</p>

<h2>7. Launch on the App Store and Google Play</h2>
<p>To publish, you'll need developer accounts. Apple's Developer Program costs $99 per year, and a Google Play developer account has a one-time $25 fee. Each store reviews your app before it goes live, and your listing (name, screenshots and description) affects whether people find it in search.</p>

<h2>8. Listen, then improve</h2>
<p>Launch day is the start, not the finish. Watch what people actually do, read every review, and use that to plan version two.</p>

<blockquote>The best app ideas come from people who are a little obsessed with a problem. That obsession is your advantage.</blockquote>
""",
},
{
"slug": "how-much-does-it-cost-to-build-an-app",
"title": "How Much Does It Cost to Build an App? A Plain-English Guide",
"h1": "How much does it cost to build an app?",
"meta": "What really drives the cost of building an app, the hidden costs most people miss, and how to get an app built on a small budget without cutting corners.",
"category": "Pricing",
"minutes": 6,
"lede": "“It depends” is a frustrating answer, so here's what it actually depends on, and how to keep the cost of your first app down.",
"body": """
<p>Ask ten developers what an app costs and you'll get ten different answers. That's not because they're dodging the question. App costs genuinely swing a lot depending on a few key decisions. Once you know what those are, you can make smart trade-offs and get a fair quote.</p>

<h2>What drives the cost of an app</h2>
<h3>1. How many screens and features it has</h3>
<p>This is the biggest factor. An app that does one thing well, like logging a habit or showing a daily recipe, is far cheaper than one with messaging, profiles, payments and an admin dashboard. Every feature needs designing, building, testing and maintaining.</p>

<h3>2. Whether it needs accounts and stored data</h3>
<p>If users sign in and their information is saved and synced across devices, the app needs a backend: a server and database behind the scenes. That adds work up front and a small running cost every month.</p>

<h3>3. iPhone, Android, or both</h3>
<p>Launching on one platform first is a common way to save money. Modern tools can also share most of the code between iPhone and Android, which keeps the cost of doing both lower than it used to be.</p>

<h3>4. Payments and subscriptions</h3>
<p>Charging users inside your app means working with Apple's and Google's in-app purchase systems, which takes extra setup and testing.</p>

<h3>5. Who builds it</h3>
<p>Large agencies have bigger teams and higher overhead, and their quotes often reflect that. Independent developers and small studios usually cost less because you're paying for the people doing the work, not the office around them.</p>

<h2>The costs people forget</h2>
<ul>
  <li><strong>Developer accounts:</strong> Apple charges $99 per year and Google charges a one-time $25 fee.</li>
  <li><strong>Hosting and services:</strong> if your app stores data or sends emails, expect small monthly bills that grow with your users.</li>
  <li><strong>Updates:</strong> Apple and Google update their systems every year, and apps need occasional updates to keep working smoothly.</li>
  <li><strong>Your time:</strong> answering questions, testing builds and reviewing designs. Budget a few hours a week.</li>
</ul>

<h2>How to keep your first app affordable</h2>
<ol>
  <li><strong>Start with the smallest useful version.</strong> Launch the core feature, then add more once people are using it.</li>
  <li><strong>Get a fixed quote.</strong> Hourly billing on an open-ended project is how budgets spiral.</li>
  <li><strong>Pick one platform first</strong> if your users mostly use iPhone or mostly use Android.</li>
  <li><strong>Use proven building blocks</strong> for things like sign-in and payments instead of custom-building them.</li>
  <li><strong>Work with someone who will tell you “not yet.”</strong> A good builder helps you cut what doesn't matter.</li>
</ol>

<h2>So what would your app cost?</h2>
<p>The honest answer is that it depends on your app. To give you a real starting point, my <a href="/services/">services page</a> lists “from” prices for each type of project, from getting an existing app App Store ready to a custom build. If you'd rather build it yourself, the <a href="/launch-kit/">App Launch Kit</a> walks you through every step with AI.</p>
""",
},
{
"slug": "ai-app-builder-vs-hiring-a-developer",
"title": "Build Your App With AI or Hire Someone? An Honest Comparison",
"h1": "Build your app with AI or hire someone? An honest comparison",
"meta": "AI app builders like Rork and Lovable, building it yourself with AI coding tools, or hiring a developer: an honest look at the cost, time and trade-offs of each way to build your first app.",
"category": "Comparisons",
"minutes": 7,
"lede": "There are now three realistic ways to get your app built. I've used AI to build my own apps, and I build apps for clients, so here's how I'd choose.",
"body": """
<p>A few years ago, getting an app built meant hiring a developer or learning to code. Now you can describe an idea and watch AI build something. That's genuinely exciting. It's also left a lot of people with half-finished apps they don't know how to launch. The trick is picking the path that fits your idea, your budget and your time.</p>

<h2>Path 1: An all-in-one AI app builder</h2>
<p>Tools like <strong>Rork</strong> let you describe an app in plain English and generate a working mobile app you keep editing by chatting. They're usually priced as a monthly subscription. <strong>Lovable</strong> works the same way for web apps, which run in a browser instead of as an iPhone app. Tools like <strong>MadeThis</strong> go further and pitch an AI “co-founder” that sets up a whole online business from a chat.</p>
<p><strong>Great for:</strong> seeing an idea on a screen in an afternoon, and showing people what you mean.</p>
<p><strong>Watch out for:</strong> the last 20% (edge cases, small-screen layouts, sign-in problems), App Store review, and costs that grow with how much you chat.</p>

<h2>Path 2: Build it yourself with AI coding tools</h2>
<p>This is how I build my own apps. Instead of a closed builder, you use an AI coding assistant to write a real app project on your own computer, step by step. You own every file, and you learn how your app actually works.</p>
<p><strong>Great for:</strong> people who want to own their app, keep costs low and are happy to learn as they go.</p>
<p><strong>Watch out for:</strong> it takes real time, and you need a clear sequence to follow. Without one, it's easy to get lost. That's exactly why I'm putting together the <a href="/launch-kit/">App Launch Kit</a>: the prompts, checklists and starter files I use, in order.</p>

<h2>Path 3: Hire someone to build it</h2>
<p>A developer or small studio builds and launches the app with you. You spend your time on decisions and customers instead of code.</p>
<p><strong>Great for:</strong> people who want the app launched properly and soon, or who tried building it themselves and got stuck.</p>
<p><strong>Watch out for:</strong> price and fit. Agencies can be expensive. Look for someone who gives clear prices up front and has launched real apps.</p>

<h2>Side by side</h2>
<div class="table-scroll" tabindex="0" role="region" aria-label="Comparison table">
<table class="compare">
  <thead><tr><th scope="col"></th><th scope="col">AI app builder</th><th scope="col" class="us">Build it yourself with AI</th><th scope="col">Hire someone</th></tr></thead>
  <tbody>
    <tr><th scope="row">Cash cost</th><td>Monthly subscription</td><td class="us">Lowest</td><td>Highest</td></tr>
    <tr><th scope="row">Your time</th><td>Medium</td><td class="us">High</td><td>Low</td></tr>
    <tr><th scope="row">You own the code</th><td>Depends on the tool</td><td class="us">Yes</td><td>Should be yes, so check the contract</td></tr>
    <tr><th scope="row">App Store launch</th><td>Mostly up to you</td><td class="us">Up to you, with a checklist</td><td>Handled for you</td></tr>
    <tr><th scope="row">Best for</th><td>Quick experiments</td><td class="us">Learning and owning it</td><td>Launching fast</td></tr>
  </tbody>
</table>
</div>

<h2>How I'd choose</h2>
<p>If you just want to see whether an idea feels right, try an AI app builder for a weekend. If you want to own your app and don't mind learning, build it yourself with AI and a good plan. If your time is worth more than the cost, or you're stuck, hire help.</p>
<p>Many people mix them: prototype with a tool, build the real thing themselves, then bring in help for the App Store part. That's why my smallest service, <a href="/services/">App Store Ready</a>, exists.</p>
""",
},
{
"slug": "how-to-validate-an-app-idea",
"title": "How to Validate Your App Idea Before You Spend a Dollar Building It",
"h1": "How to validate your app idea before you spend a dollar building it",
"meta": "Six simple, low-cost ways to find out if people actually want your app before you build it, from customer conversations to a one-page waitlist.",
"category": "Getting started",
"minutes": 5,
"lede": "The cheapest app is the one you find out you shouldn't build. The second cheapest is the one you know people are waiting for.",
"body": """
<p>Validation sounds like startup jargon, but it just means checking that real people want what you're about to make. Doing it first saves money, sharpens your idea, and gives you an audience ready for launch day.</p>

<h2>1. Talk to the people with the problem</h2>
<p>Find five to ten people who match your target user and ask about their life, not your app. Good questions include:</p>
<ul>
  <li>“When did this last happen to you?”</li>
  <li>“What did you do about it?”</li>
  <li>“What's annoying about how you handle it now?”</li>
</ul>
<p>Avoid “Would you use an app that…?” People are polite, and almost everyone says yes.</p>

<h2>2. Look at what people already use</h2>
<p>Search the App Store and Google Play for your idea. Competition is usually a good sign because it proves demand. Read the one- and two-star reviews of similar apps. They're a free list of what users wish existed.</p>

<h2>3. Search what people are searching</h2>
<p>Type your problem into Google, Pinterest and TikTok search and look at the suggestions that pop up. If lots of people are asking about it, there's an audience you can reach later with content.</p>

<h2>4. Put up a one-page waitlist</h2>
<p>Create a simple page with your one-sentence promise and a “join the waitlist” form. Share it in the places your users hang out. Sign-ups from strangers are much stronger evidence than compliments from friends.</p>

<h2>5. Share the idea before it exists</h2>
<p>Post about the problem on social media and see who responds. A relatable post about the problem, like the nightly “what's for dinner?” spiral behind my app Cook Club, invites people to comment with their own stories. Those comments are free research, and the people leaving them are your first users.</p>

<h2>6. Fake the app by hand</h2>
<p>Before automating anything, try delivering the result manually. If your app would suggest weekly meal plans, send a few people a meal plan by text for two weeks. If they keep asking for more, you've found something.</p>

<h2>What “validated” looks like</h2>
<ul>
  <li>People describe the problem without being prompted</li>
  <li>Strangers join your waitlist</li>
  <li>Someone asks, “When can I use it?”</li>
  <li>Even better, someone offers to pay</li>
</ul>
<p>If you're seeing those signs, it's time to plan version one. If you're not, adjust the idea and test again. That's not failure, it's the process.</p>
""",
},
]
