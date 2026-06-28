"""
Chapter content for THE DEVELOPER SYSTEM reference guide.
Chapters 1-10: Arc 1 (Awakening) + Arc 2 (Shadow Army) + start of Arc 3.
"""

from dev_system_pdf import (
    h1, h2, h3, h4, body, body_tight, spacer, code, callout, data_table,
    references, bullet_list, chapter_header, cond_page_break, PageBreak,
    STYLE_BODY, STYLE_BODY_TIGHT,
)


def chapter_01_html_css():
    """01. HTML & CSS Fundamentals"""
    return [
        *chapter_header(1, 'HTML &amp; CSS Fundamentals',
                        'Arc 1: The Awakening', 'Rank: F → F+  ·  +100 XP',
                        'Frontend Foundations'),

        callout('system',
            '"You woke up one day and the world looked different. Code wasn\'t just text anymore. '
            'It was power. Every HTML tag was a bone. Every CSS property was skin. The System had appeared." '
            '— The Developer System')[0],
        spacer(10),

        h2('1. The System Awakens — Your First Quest'),
        body('You were nobody. A regular person with no special abilities. Then one day, you sat down '
             'at a computer, opened a text editor, and a message appeared: <b>NEW QUEST AVAILABLE — '
             'Build Your First Webpage.</b> That notification is the beginning of your journey. Like '
             'Sung Jin-Woo waking up in the hospital after the Double Dungeon incident, you are waking '
             'up to a new reality where every line of code you write reshapes the digital world.'),
        body('Every website you have ever visited — YouTube, Instagram, Google, GitHub — is built on '
             'three core technologies that work together like the body, skin, and blood of a living '
             'organism. <b>HTML</b> provides the skeleton (structure), <b>CSS</b> provides the skin '
             '(appearance), and <b>JavaScript</b> provides the blood (behavior). Mastering all three '
             'is non-negotiable for any full-stack developer, and the skeleton always comes first.'),
        body('This chapter establishes the foundation: how to write semantic HTML, how to apply CSS '
             'through external stylesheets, how the box model governs every element on the page, and '
             'how modern layout systems like Flexbox and CSS Grid replace the brittle hacks of the '
             'float-era web. By the end, you will be able to build a responsive, animated portfolio '
             'page from scratch — your first "shadow soldier."'),

        h2('2. HTML: The Skeleton of Every Website'),
        body('HTML stands for <b>HyperText Markup Language</b>. It is not a programming language — '
             'it is a markup language that tells the browser what each piece of content IS: a heading, '
             'a paragraph, an image, a link, a list item. Think of HTML as the architectural blueprint '
             'of a building. It defines where the walls go, where the doors are, where the windows sit. '
             'Without it, you just have a pile of raw materials with no structure.'),
        body('Modern HTML is a <b>living standard</b> maintained by WHATWG (Web Hypertext Application '
             'Technology Working Group). The version previously called "HTML5" is now simply "HTML" — '
             'the WHATWG abandoned version numbers in 2019 in favor of a continuously updated spec. '
             'Browsers implement features as they mature, so the practical question is never "is this '
             'HTML5?" but "is this feature supported in my target browsers?"'),
        h4('Your First HTML Document'),
        *code('''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>My First Webpage</title>
</head>
<body>
  <h1>Hello, World!</h1>
  <p>This is my first webpage.</p>
</body>
</html>''', 'html'),
        body('The <code>&lt;!DOCTYPE html&gt;</code> declaration tells the browser to render in '
             'standards mode (not quirks mode). The <code>&lt;html lang="en"&gt;</code> element is '
             'the root, with the <code>lang</code> attribute helping screen readers and search '
             'engines. <code>&lt;head&gt;</code> contains metadata the browser reads but users do not '
             'see (charset, viewport, title, links to CSS/JS). <code>&lt;body&gt;</code> contains '
             'everything the user sees.'),
        h4('Essential HTML Elements'),
        *data_table(
            ['Element', 'What It Does', 'Example'],
            [
                ['<code>&lt;h1&gt;</code> to <code>&lt;h6&gt;</code>', 'Headings (h1 = biggest, h6 = smallest)', '<code>&lt;h1&gt;Main Title&lt;/h1&gt;</code>'],
                ['<code>&lt;p&gt;</code>', 'Paragraph of text', '<code>&lt;p&gt;This is a paragraph.&lt;/p&gt;</code>'],
                ['<code>&lt;a&gt;</code>', 'Hyperlink to another page', '<code>&lt;a href="url"&gt;Click me&lt;/a&gt;</code>'],
                ['<code>&lt;img&gt;</code>', 'Display an image (self-closing)', '<code>&lt;img src="photo.jpg" alt="desc"&gt;</code>'],
                ['<code>&lt;div&gt;</code>', 'Generic block container', '<code>&lt;div&gt;Groups content&lt;/div&gt;</code>'],
                ['<code>&lt;span&gt;</code>', 'Generic inline container', '<code>&lt;span&gt;Inline text&lt;/span&gt;</code>'],
                ['<code>&lt;ul&gt;</code> <code>&lt;ol&gt;</code>', 'Unordered / ordered list', '<code>&lt;ul&gt;&lt;li&gt;Item&lt;/li&gt;&lt;/ul&gt;</code>'],
                ['<code>&lt;button&gt;</code>', 'Clickable button', '<code>&lt;button&gt;Click me&lt;/button&gt;</code>'],
            ],
            col_ratios=[0.28, 0.42, 0.30],
        ),
        callout('tip', 'HTML elements are case-insensitive, but lowercase is the universal convention. '
                'Always use lowercase tag names — uppercase is a tell-tale sign of legacy code.')[0],

        h2('3. Semantic HTML: Giving Meaning to Structure'),
        body('In the early days of the web, developers used <code>&lt;div&gt;</code> for everything. '
             'It was like building a body with only one type of bone. But the human body has skulls, '
             'ribs, femurs — each with a specific purpose. Semantic HTML gives your webpage that same '
             'clarity by telling the browser, screen readers, and search engines what each piece of '
             'content IS, not just where it goes.'),
        body('Semantic elements dramatically improve <b>accessibility</b> (screen readers can navigate '
             'by landmarks), <b>SEO</b> (search engines understand content hierarchy), and '
             '<b>code readability</b> (other developers can scan your markup in seconds). They cost '
             'nothing to use and pay dividends forever. There is no excuse for a modern site built '
             'entirely out of <code>&lt;div&gt;</code> tags.'),
        *data_table(
            ['Semantic Element', 'What It Means', 'When to Use'],
            [
                ['<code>&lt;header&gt;</code>', 'Introductory content or navigation', 'Top of page or section'],
                ['<code>&lt;nav&gt;</code>', 'Navigation links', 'Main menu, sidebar links'],
                ['<code>&lt;main&gt;</code>', 'Main content of the page', 'Only one per page'],
                ['<code>&lt;article&gt;</code>', 'Self-contained content', 'Blog posts, news articles'],
                ['<code>&lt;section&gt;</code>', 'Thematic grouping of content', 'Chapters, tab panels'],
                ['<code>&lt;aside&gt;</code>', 'Content tangentially related', 'Sidebars, callouts'],
                ['<code>&lt;footer&gt;</code>', 'Footer information', 'Bottom of page or section'],
                ['<code>&lt;figure&gt;</code> / <code>&lt;figcaption&gt;</code>', 'Illustration with caption', 'Images, code snippets'],
            ],
            col_ratios=[0.30, 0.40, 0.30],
        ),

        h2('4. CSS: The Skin That Makes It Beautiful'),
        body('CSS stands for <b>Cascading Style Sheets</b>. It controls how HTML elements look — '
             'colors, fonts, spacing, layout, animations. The word "cascading" refers to the algorithm '
             'that decides which rule wins when multiple rules target the same element: specificity '
             'and source order resolve conflicts, with later rules of equal specificity overriding '
             'earlier ones.'),
        body('Note on terminology: the version previously called "CSS3" is now just "CSS" — since '
             'CSS3, the W3C abandoned monolithic versioning in favor of independent module versioning. '
             'Features like Flexbox, Grid, Container Queries, and <code>:has()</code> are all just '
             '"CSS" now, each with its own module level.'),
        body('There are three ways to apply CSS to HTML:'),
        *bullet_list([
            '<b>Inline</b> — <code>&lt;p style="color: red;"&gt;</code> — Not recommended; impossible to maintain and overrides everything.',
            '<b>Internal</b> — Inside a <code>&lt;style&gt;</code> tag in <code>&lt;head&gt;</code> — OK for single-page demos only.',
            '<b>External</b> — A separate <code>.css</code> file linked via <code>&lt;link rel="stylesheet" href="styles.css"&gt;</code> — Recommended for all real projects.',
        ]),
        *code('''/* styles.css */
body {
  font-family: system-ui, -apple-system, sans-serif;
  background-color: #f8fafc;
  color: #1e293b;
  line-height: 1.6;
}
h1 {
  color: #6366f1;
  font-size: 2.5rem;
  font-weight: 700;
}
.card {
  background: white;
  border-radius: 8px;
  padding: 1rem;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}''', 'css'),

        h2('5. The Box Model: How Everything Is Built'),
        body('Every element on a webpage is a rectangular box. Even text is a box. Even an image is '
             'a box inside a box. The Box Model is the fundamental law of CSS geometry, and '
             'understanding it is the difference between a developer who can build layouts and one '
             'who fights CSS every step of the way.'),
        body('Every HTML element has four layers, from inside out:'),
        *data_table(
            ['Layer', 'What It Is', 'Controls'],
            [
                ['Content', 'The actual text or image', 'width, height'],
                ['Padding', 'Space inside the border', 'Inner spacing'],
                ['Border', 'The visible edge of the box', 'Thickness, style, color'],
                ['Margin', 'Space outside the border', 'Outer spacing between elements'],
            ],
            col_ratios=[0.20, 0.45, 0.35],
        ),
        h4('box-sizing: border-box'),
        body('By default, CSS uses <code>content-box</code> sizing, which means <code>padding</code> '
             'and <code>border</code> are ADDED to the declared <code>width</code>. This is confusing '
             'and causes layout breakage. Always use <code>border-box</code> instead — it makes '
             'width include padding and border, so a <code>width: 300px</code> element is exactly '
             '300px wide regardless of padding or border. This is the single most important CSS reset '
             'in existence.'),
        *code('''/* Universal reset — put this at the top of every CSS file */
*, *::before, *::after {
  box-sizing: border-box;
}

/* Now width includes padding and border */
.card {
  width: 300px;
  padding: 20px;
  border: 2px solid black;
  /* Total rendered width = 300px (not 344px) */
}''', 'css'),

        h2('6. Flexbox: The Modern Layout System'),
        body('Before Flexbox, developers used floats, clearfixes, and table hacks to lay out pages. '
             'It was painful, fragile, and required endless debugging. Flexbox, finalized in 2018, '
             'is the modern one-dimensional layout system — it arranges items in a row OR a column '
             '(not both at once). It is the go-to for navbars, card rows, button groups, and any '
             'other linear layout.'),
        *code('''.container {
  display: flex;
  justify-content: center;    /* Horizontal alignment */
  align-items: center;        /* Vertical alignment */
  gap: 1rem;                  /* Space between items */
  flex-wrap: wrap;            /* Allow items to wrap to next line */
}''', 'css'),
        *data_table(
            ['Property', 'Common Values', 'What It Does'],
            [
                ['<code>justify-content</code>', 'flex-start, center, space-between, space-around, space-evenly', 'Horizontal alignment (along main axis)'],
                ['<code>align-items</code>', 'flex-start, center, stretch, flex-end', 'Vertical alignment (along cross axis)'],
                ['<code>flex-direction</code>', 'row, column, row-reverse, column-reverse', 'Main axis direction'],
                ['<code>flex-wrap</code>', 'nowrap, wrap, wrap-reverse', 'Allow items to wrap to next line'],
                ['<code>gap</code>', '1rem, 10px, 2ch, etc.', 'Space between items (replaces old margin hacks)'],
            ],
            col_ratios=[0.25, 0.45, 0.30],
            mono_cols={1},
        ),
        callout('tip', 'Flexbox is ONE-dimensional (row OR column). If you need both dimensions at once '
                '(rows AND columns simultaneously), use CSS Grid instead.')[0],

        h2('7. CSS Grid: Two-Dimensional Power'),
        body('CSS Grid, finalized in 2017, is the two-dimensional layout system. Where Flexbox '
             'arranges items in one direction, Grid arranges them in rows AND columns simultaneously. '
             'This makes it the right tool for page-level layouts, dashboards, photo galleries, and '
             'any design where you need precise control over both axes.'),
        *code('''.grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);  /* 3 equal columns */
  gap: 1rem;
}

/* Responsive grid — no media queries needed! */
.responsive {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 1rem;
}''', 'css'),
        body('The <code>fr</code> unit stands for "fraction" — <code>repeat(3, 1fr)</code> means '
             '"three equal columns." The <code>auto-fit</code> with <code>minmax(300px, 1fr)</code> '
             'pattern creates responsive grids that automatically adjust column count based on '
             'available width, with no media queries. This is one of the most powerful CSS techniques '
             'in modern web development.'),

        h2('8. Responsive Design: One Site, Every Screen'),
        body('Your website will be viewed on phones (375px), tablets (768px), laptops (1366px), '
             'and ultrawide monitors (2560px+). If it only looks good on YOUR screen, you have '
             'failed. Responsive design is non-negotiable in the mobile-first era, where more than '
             '60% of web traffic comes from phones.'),
        body('The mobile-first approach means you write your base CSS for the smallest screen, then '
             'use <code>min-width</code> media queries to add styles for larger screens. This forces '
             'you to prioritize content and progressively enhance the experience, rather than '
             'designing a desktop site and awkwardly shrinking it down.'),
        *code('''/* Mobile first — base styles apply to all screens */
.container {
  padding: 1rem;
}

/* Tablet and up (≥ 768px) */
@media (min-width: 768px) {
  .container {
    padding: 2rem;
  }
}

/* Desktop and up (≥ 1024px) */
@media (min-width: 1024px) {
  .container {
    max-width: 1200px;
    margin: 0 auto;   /* center on larger screens */
  }
}''', 'css'),

        h2('9. CSS Animations: Bringing It to Life'),
        body('Static skeletons are boring. CSS animations bring them to life. <b>Transitions</b> '
             'smooth changes between states (hover, focus, active). <b>Keyframe animations</b> '
             'define complex multi-step sequences. Used sparingly, motion guides the user\'s '
             'attention and makes interfaces feel responsive; overused, it becomes noise.'),
        *code('''/* Transition — smooth hover effect */
.button {
  background: #6366f1;
  color: white;
  transition: all 0.3s ease;
}
.button:hover {
  background: #4f46e5;
  transform: translateY(-2px);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
}

/* Keyframe animation — multi-step */
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(20px); }
  to   { opacity: 1; transform: translateY(0); }
}
.animate-in {
  animation: fadeIn 0.5s ease forwards;
}''', 'css'),

        h2('10. Your First Project: The Shadow Soldier'),
        callout('boss', 'Build a personal portfolio page with the following requirements. This is '
                'your first "shadow soldier" — proof that you can summon something from nothing.')[0],
        *bullet_list([
            'A <code>&lt;header&gt;</code> with your name and a navigation menu',
            'An "About Me" <code>&lt;section&gt;</code> with a paragraph about yourself',
            'A "Projects" <code>&lt;section&gt;</code> with at least 3 project cards',
            'A <code>&lt;footer&gt;</code> with your social links',
            'Responsive layout using Flexbox or Grid',
            'Use semantic HTML throughout — no <code>&lt;div&gt;</code> soup',
        ]),
        callout('quest', '<b>QUEST COMPLETE: HTML &amp; CSS Fundamentals</b><br/>'
                '+100 Developer XP  ·  Skill Unlocked: Frontend Foundations  ·  '
                'Rank: F → F+  ·  New Title: "The Awakened"<br/>'
                'The System has noticed your potential. Your next Gate awaits: JavaScript.')[0],

        *references([
            ('MDN HTML Documentation', 'https://developer.mozilla.org/en-US/docs/Web/HTML'),
            ('MDN CSS Documentation', 'https://developer.mozilla.org/en-US/docs/Web/CSS'),
            ('MDN Flexbox Guide', 'https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_flexible_box_layout'),
            ('MDN CSS Grid Guide', 'https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout'),
            ('MDN Responsive Design', 'https://developer.mozilla.org/en-US/docs/Learn/CSS/CSS_layout/Responsive_Design'),
            ('WHATWG HTML Living Standard', 'https://html.spec.whatwg.org/'),
        ]),
        PageBreak(),
    ]


def chapter_02_javascript():
    """02. JavaScript Fundamentals"""
    return [
        *chapter_header(2, 'JavaScript Fundamentals',
                        'Arc 1: The Awakening', 'Rank: F+ → E  ·  +150 XP',
                        'Dynamic Programming'),

        callout('system',
            '"HTML gives the body. CSS gives the skin. But JavaScript? JavaScript gives the soul. '
            'Without it, your website is just a statue — beautiful, but lifeless." — The Developer System')[0],
        spacer(10),

        h2('1. The System Awakens Again — A New Quest'),
        body('You have learned the skeleton (HTML) and the skin (CSS). But a body without blood '
             'cannot move. The System has detected your progress and is unlocking a new power: '
             'JavaScript, the language that makes websites think, react, and breathe. From this '
             'point forward, every page you build will be alive — responding to clicks, fetching '
             'data, validating forms, and updating in real time.'),
        body('JavaScript is the most widely deployed programming language in the world. It runs in '
             'every web browser, on every device, on every operating system. With Node.js, it also '
             'runs on servers, in CLIs, in desktop apps (Electron), and on embedded devices. No '
             'other language offers this reach, which is why JavaScript is often the first language '
             'new developers learn and the one most full-stack developers use daily.'),

        h2('2. What is JavaScript?'),
        body('JavaScript is a high-level, dynamically typed, multi-paradigm programming language '
             'created by <b>Brendan Eich</b> at Netscape in May 1995. He wrote the first prototype '
             'in 10 days. Despite its rushed origin, JavaScript became the de facto language of the '
             'web and has since evolved into one of the most powerful and widely-used languages ever '
             'created. Despite the name, it has nothing to do with Java — the naming was a marketing '
             'decision in 1995 to capitalize on Java\'s popularity.'),
        body('JavaScript is standardized as <b>ECMAScript</b> (spec at tc39.es/ecma262/), with new '
             'features added annually by TC39. The 2015 spec (ES6/ES2015) was the largest single '
             'update, adding classes, modules, arrows, let/const, Promises, and more. Modern '
             'browsers support ES2023+ natively, and transpilers like Babel or SWC handle older '
             'browsers when needed.'),
        *data_table(
            ['Aspect', 'Detail'],
            [
                ['Created by', 'Brendan Eich at Netscape (May 1995)'],
                ['Standardized as', 'ECMAScript (ECMA-262) by TC39'],
                ['Typed', 'Dynamically typed (no compile-time type checking)'],
                ['Paradigms', 'Multi-paradigm: OOP, functional, imperative'],
                ['Runs in', 'Browsers, Node.js, Deno, Bun, embedded devices'],
                ['Major update', 'ES2015 (ES6) — classes, modules, arrows, Promises'],
            ],
            col_ratios=[0.25, 0.75],
        ),
        callout('note', 'JavaScript is the only programming language that runs natively in all web '
                'browsers. (WebAssembly also runs in browsers, but it is a compile target, not a '
                'language humans write directly.) With Node.js/Deno/Bun, JavaScript also runs on '
                'servers, making it the most versatile language in web development.')[0],

        h2('3. Variables — Storing Power'),
        body('Variables are containers for storing data values. Modern JavaScript provides three '
             'ways to declare variables, and choosing the right one is the first habit you must '
             'build. The rule is simple: <b>default to <code>const</code></b>, use <code>let</code> '
             'when you know the value will change, and never use <code>var</code> in modern code.'),
        *data_table(
            ['Keyword', 'Scope', 'Reassignable', 'Hoisted', 'Use Case'],
            [
                ['<code>var</code>', 'Function', 'Yes', 'Yes (undefined)', 'Legacy code only — never use in new code'],
                ['<code>let</code>', 'Block', 'Yes', 'No (TDZ)', 'Values that will change'],
                ['<code>const</code>', 'Block', 'No', 'No (TDZ)', 'Default choice — values that stay the same'],
            ],
            col_ratios=[0.13, 0.13, 0.14, 0.16, 0.44],
        ),
        *code('''// var — function scoped, can be reassigned and redeclared (avoid!)
var name = "Sung Jin-Woo";
var name = "Shadow Monarch";  // allowed — but confusing

// let — block scoped, can be reassigned but not redeclared
let level = 1;
level = 2;                     // allowed
// let level = 3;             // ERROR: cannot redeclare in same scope

// const — block scoped, cannot be reassigned or redeclared
const RANK = "S-Rank";
// RANK = "Shadow Monarch";  // ERROR: cannot reassign

// Note: const objects/arrays are still mutable!
const hunter = { name: "Jin-Woo" };
hunter.name = "Monarch";       // allowed (object content can change)
// hunter = { name: "Monarch" };  // ERROR (binding is immutable)''', 'javascript'),

        h2('4. Data Types — The Building Blocks'),
        body('JavaScript has <b>8 data types</b>, organized into two categories. There are '
             '<b>7 primitive types</b> (String, Number, Boolean, null, undefined, Symbol, BigInt) '
             'and <b>1 structural type</b> (Object). Arrays, Functions, Dates, and Regular '
             'Expressions are all subtypes of Object — they are not separate types at the language '
             'level, even though <code>typeof</code> reports <code>"function"</code> for functions '
             '(a historical quirk).'),
        *data_table(
            ['Category', 'Types', 'Example'],
            [
                ['Primitive', 'String, Number, Boolean, null, undefined, Symbol, BigInt', '<code>"Hello", 42, true, null</code>'],
                ['Structural', 'Object (includes Array, Function, Date, Map, Set, RegExp)', '<code>{name: "Jin-Woo"}, [1,2,3]</code>'],
            ],
            col_ratios=[0.20, 0.50, 0.30],
        ),
        *code('''// Primitives
const name = "Sung Jin-Woo";        // String
const level = 99;                   // Number (no separate int/float)
const isShadowMonarch = true;       // Boolean
const emptyValue = null;            // null (intentional absence)
let notDefined;                     // undefined (no value assigned)
const unique = Symbol("id");        // Symbol (unique identifier)
const huge = 9007199254740993n;     // BigInt (arbitrary precision)

// Structural (Object subtypes)
const hunter = { name: "Sung Jin-Woo", level: 99, rank: "S" };
const inventory = ["sword", "armor", "potion"];
const getStatus = function() { return "active"; };
const now = new Date();''', 'javascript'),

        h2('5. Functions — Your Weapons'),
        body('Functions are reusable blocks of code. In Solo Leveling terms, they are your weapons — '
             'you forge them once and use them in every battle. JavaScript supports three primary '
             'function forms: <b>declarations</b> (hoisted, named), <b>expressions</b> (not hoisted, '
             'can be anonymous), and <b>arrow functions</b> (concise, no own <code>this</code>).'),
        *code('''// Function Declaration — hoisted, can be called before definition
function fightMonster(monster, damage) {
  return `${monster} took ${damage} damage!`;
}

// Function Expression — not hoisted, stored in variable
const heal = function(amount) {
  return `Healed ${amount} HP`;
};

// Arrow Function (ES6+) — concise, no own `this` binding
const calculateXP = (level) => level * 100;

console.log(fightMonster("Goblin", 50));  // "Goblin took 50 damage!"
console.log(heal(30));                     // "Healed 30 HP"
console.log(calculateXP(10));              // 1000''', 'javascript'),
        h4('Parameters vs Arguments'),
        body('<b>Parameters</b> are the variables listed in the function definition. <b>Arguments</b> '
             'are the actual values passed when calling the function. Mixing up these terms is '
             'common but imprecise.'),
        *code('''// a and b are PARAMETERS
function add(a, b) {
  return a + b;
}

// 5 and 3 are ARGUMENTS
add(5, 3);  // returns 8''', 'javascript'),

        h2('6. Arrays &amp; Objects — Inventory System'),
        body('Every hunter has an inventory. Arrays are your item slots — ordered, indexed, and '
             'ready to use. Objects are your equipment — each with specific properties and values. '
             'Mastering array methods is essential because they form the backbone of most data '
             'manipulation in modern JavaScript applications.'),
        *data_table(
            ['Method', 'What It Does', 'Returns'],
            [
                ['<code>push(item)</code>', 'Adds item to end of array', 'New length'],
                ['<code>pop()</code>', 'Removes last item', 'Removed item'],
                ['<code>map(fn)</code>', 'Transforms each item via function', 'New array'],
                ['<code>filter(fn)</code>', 'Keeps items matching condition', 'New array'],
                ['<code>find(fn)</code>', 'Finds first match', 'Item or <code>undefined</code>'],
                ['<code>reduce(fn, init)</code>', 'Reduces to single value', 'Accumulated value'],
                ['<code>forEach(fn)</code>', 'Runs function on each item', '<code>undefined</code>'],
                ['<code>some(fn)</code> / <code>every(fn)</code>', 'Test if any/all items match', 'Boolean'],
            ],
            col_ratios=[0.28, 0.45, 0.27],
            mono_cols={0},
        ),
        *code('''const inventory = ["sword", "shield", "potion"];

// Map — transform each item into a new array
const upgraded = inventory.map(item => `Enhanced ${item}`);
// ["Enhanced sword", "Enhanced shield", "Enhanced potion"]

// Filter — keep only items matching a condition
const numbers = [1, 2, 3, 4, 5, 6];
const evens = numbers.filter(n => n % 2 === 0);
// [2, 4, 6]

// Reduce — combine all items into a single value
const total = numbers.reduce((sum, n) => sum + n, 0);
// 21

// Object literal with method
const hunter = {
  name: "Sung Jin-Woo",
  level: 99,
  skills: ["Shadow Exchange", "Ruler's Authority"],
  getStatus() {
    return `${this.name} — Level ${this.level}`;
  }
};
console.log(hunter.getStatus());  // "Sung Jin-Woo — Level 99"''', 'javascript'),

        h2('7. DOM Manipulation — Changing Reality'),
        body('The <b>Document Object Model (DOM)</b> is a tree-like representation of your HTML page. '
             'JavaScript can read and modify every element in this tree, which is what makes dynamic '
             'web pages possible. The DOM is one of the most important concepts in frontend '
             'development — master it, and you can change anything on screen dynamically without '
             'relying on a framework.'),
        *code('''// Select elements
const title = document.getElementById("title");
const buttons = document.querySelectorAll(".btn");

// Change content
title.textContent = "Shadow Monarch";
title.innerHTML = "<em>Shadow Monarch</em>";

// Change styles (use sparingly — prefer CSS classes)
title.style.color = "#6366F1";
title.style.fontSize = "2rem";

// Add/remove classes (preferred approach)
title.classList.add("active");
title.classList.remove("hidden");
title.classList.toggle("visible");

// Create and append new elements
const newCard = document.createElement("div");
newCard.className = "card";
newCard.textContent = "New Hunter";
document.body.appendChild(newCard);''', 'javascript'),
        *data_table(
            ['Selector', 'Returns', 'Use Case'],
            [
                ['<code>getElementById()</code>', 'Single element', 'Unique ID'],
                ['<code>querySelector()</code>', 'First match', 'CSS selector (most flexible)'],
                ['<code>querySelectorAll()</code>', 'NodeList', 'Multiple elements'],
                ['<code>getElementsByClassName()</code>', 'HTMLCollection (live)', 'By class name (legacy)'],
                ['<code>getElementsByTagName()</code>', 'HTMLCollection (live)', 'By tag name (legacy)'],
            ],
            col_ratios=[0.30, 0.30, 0.40],
            mono_cols={0, 1},
        ),

        h2('8. Events — Reacting to the World'),
        body('Events are how your code responds to user interactions — clicks, key presses, form '
             'submissions, mouse movements, page loads, and more. The <code>addEventListener()</code> '
             'method is the modern way to attach event handlers, replacing the legacy inline '
             '<code>onclick="..."</code> attribute pattern.'),
        *code('''const btn = document.querySelector("#fightBtn");

// Click event
btn.addEventListener("click", () => {
  console.log("Battle started!");
});

// Keyboard event
document.addEventListener("keydown", (e) => {
  if (e.key === "Enter") {
    console.log("Attack!");
  }
});

// Form submission
const form = document.querySelector("#loginForm");
form.addEventListener("submit", (e) => {
  e.preventDefault();  // stops page reload
  const data = new FormData(form);
  console.log(Object.fromEntries(data));
});''', 'javascript'),
        callout('note', '<b>Event Flow:</b> When an event occurs, it travels DOWN from the window '
                'to the target element (capturing phase), reaches the target (target phase), then '
                'travels back UP to the window (bubbling phase). Most handlers run during bubbling. '
                'Use <code>e.stopPropagation()</code> to prevent the event from continuing.')[0],

        h2('9. Async JavaScript — Patience &amp; Power'),
        body('Not every attack lands instantly. Some skills have cooldowns. Asynchronous JavaScript '
             'lets your code wait for operations — API calls, file reads, timers — without freezing '
             'everything else. This is critical because JavaScript is single-threaded: a long-running '
             'synchronous operation blocks the entire page.'),
        body('Modern async JavaScript is built on <b>Promises</b> (introduced in ES2015) and the '
             '<b>async/await</b> syntax (introduced in ES2017). Promises represent a value that may '
             'not be available yet; async/await is syntactic sugar that makes Promise-based code '
             'read like synchronous code.'),
        *code('''// Promises — the foundation
const fetchHunter = () => {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      resolve({ name: "Jin-Woo", level: 99 });
    }, 1000);
  });
};

fetchHunter()
  .then(hunter => console.log(hunter))
  .catch(err => console.error(err));

// Async/await — cleaner syntax for Promise chains
async function getHunter() {
  try {
    const response = await fetch("/api/hunter");
    const hunter = await response.json();
    console.log(hunter);
  } catch (error) {
    console.error("Failed to fetch:", error);
  }
}

getHunter();''', 'javascript'),
        callout('tip', 'Always use <code>try/catch</code> with <code>async/await</code>. Unhandled '
                'promise rejections crash Node.js apps and cause silent failures in browsers. In '
                'Node.js 15+, unhandled rejections terminate the process by default.')[0],

        h2('10. ES6+ — Modern Techniques'),
        body('ECMAScript 2015 (ES6) and later versions introduced powerful features that make '
             'JavaScript cleaner, more expressive, and less error-prone. These features are now '
             'universally supported in modern browsers and Node.js — there is no reason to write '
             'pre-ES6 JavaScript today.'),
        *code('''// Template Literals — string interpolation
const name = "Jin-Woo";
const msg = `Hello, ${name}! You are level ${99}.`;

// Destructuring — extract values from arrays/objects
const { level, rank } = hunter;
const [first, second] = inventory;

// Spread Operator — expand iterables
const newInventory = [...inventory, "scroll"];
const updatedHunter = { ...hunter, level: 100 };

// Rest Parameters — collect remaining args
const sum = (...nums) => nums.reduce((a, b) => a + b, 0);

// Optional Chaining (ES2020) — safe property access
const city = hunter?.address?.city ?? "Unknown";

// Nullish Coalescing (ES2020) — default values
const power = hunter.power ?? 100;  // only falls back on null/undefined

// Top-level await (ES2022, in modules)
// const data = await fetch("/api").then(r => r.json());''', 'javascript'),

        h2('11. Your Quest: Build an Interactive App'),
        callout('boss', 'Build a "Shadow Army Manager" — a single-page app where users can: '
                '(1) add shadow soldiers with name and level, (2) display them in a list, '
                '(3) remove soldiers from the list, (4) calculate total army power. '
                'Use DOM manipulation, event listeners, and array methods.')[0],
        callout('quest', '<b>QUEST COMPLETE: JavaScript Fundamentals</b><br/>'
                '+150 Developer XP  ·  Skill Unlocked: Dynamic Programming  ·  '
                'Rank: F+ → E  ·  New Title: "The Blood Weaver"<br/>'
                'Your code now has a pulse. The next Gate awaits: React.')[0],

        *references([
            ('MDN JavaScript Guide', 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide'),
            ('MDN async/await', 'https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Asynchronous/Promises'),
            ('JavaScript.info', 'https://javascript.info/'),
            ('ECMAScript Specification (TC39)', 'https://tc39.es/ecma262/'),
            ('MDN DOM Manipulation', 'https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model'),
            ('MDN Events Reference', 'https://developer.mozilla.org/en-US/docs/Web/Events'),
        ]),
        PageBreak(),
    ]


def chapter_03_react():
    """03. React Fundamentals"""
    return [
        *chapter_header(3, 'React Fundamentals',
                        'Arc 1: The Awakening', 'Rank: E → D  ·  +200 XP',
                        'Component Architecture'),

        callout('system',
            '"You have mastered HTML, CSS, and JavaScript. Now it is time to summon your first '
            'companion. React is not just a library — it is a contract between you and the UI. '
            'When state changes, React rebuilds reality." — The Developer System')[0],
        spacer(10),

        h2('1. A New Gate Opens — The Summoning'),
        body('React is a JavaScript library for building user interfaces, created by <b>Meta '
             '(Facebook)</b> and open-sourced in May 2013. Jordan Walke, the original developer, '
             'was inspired by XHP (a PHP framework at Facebook). React popularized the '
             '<b>component-based architecture</b> that now defines modern frontend development, and '
             'it introduced the <b>Virtual DOM</b> — a technique for efficiently updating only the '
             'parts of the UI that changed.'),
        body('Today React is the most popular frontend library in the world, used by Meta, Netflix, '
             'Airbnb, Discord, and millions of other companies. The React team at Meta continues to '
             'drive innovation with features like Server Components (2023), the React Compiler (2024), '
             'and progressive enhancement of the rendering model.'),

        h2('2. What is React?'),
        *data_table(
            ['Feature', 'Description'],
            [
                ['Component-Based', 'UI is built from small, reusable pieces'],
                ['Virtual DOM', 'Efficiently updates only what changed (in-memory diffing)'],
                ['Declarative', 'You describe WHAT the UI should look like; React handles the HOW'],
                ['Unidirectional Data Flow', 'Data flows parent → child via props (one-way binding)'],
                ['Hooks (since React 16.8)', 'Use state and lifecycle in functional components'],
                ['JSX', 'HTML-like syntax that compiles to JavaScript function calls'],
            ],
            col_ratios=[0.30, 0.70],
        ),

        h2('3. JSX — HTML Meets JavaScript'),
        body('JSX is a syntax extension that looks like HTML but is actually JavaScript. It gets '
             'compiled (by Babel, SWC, or TypeScript) to regular JavaScript function calls. JSX is '
             'not required to use React, but it is the universal convention — every React codebase '
             'you encounter will use JSX.'),
        *code('''// JSX — looks like HTML, works like JS
const element = (
  <div className="hunter-card">
    <h1>Sung Jin-Woo</h1>
    <p>Level: 99</p>
    <p>Rank: S</p>
  </div>
);

// Compiles to:
const element = React.createElement(
  "div",
  { className: "hunter-card" },
  React.createElement("h1", null, "Sung Jin-Woo"),
  React.createElement("p", null, "Level: 99"),
  React.createElement("p", null, "Rank: S")
);''', 'jsx'),
        callout('note', '<b>JSX Rules:</b> (1) Must return a single root element (use '
                '<code>&lt;&gt;...&lt;/&gt;</code> fragment if needed). (2) All tags must be closed '
                '(self-closing: <code>&lt;br /&gt;</code>). (3) Use <code>className</code> instead '
                'of <code>class</code>. (4) JavaScript expressions go in curly braces: '
                '<code>{variable}</code>.')[0],

        h2('4. Components — Your Shadows'),
        body('Every shadow soldier is a piece of your power given form. Every React component is a '
             'piece of your UI given form. Components are JavaScript functions that return JSX. '
             'Modern React (since 16.8) uses <b>functional components</b> exclusively — class '
             'components are still supported but rarely written in new code.'),
        *code('''// HunterCard.jsx — a functional component
function HunterCard({ name, level, rank }) {
  return (
    <div className="hunter-card">
      <h2>{name}</h2>
      <p>Level: {level}</p>
      <span className={`rank rank-${rank.toLowerCase()}`}>
        {rank}-Rank
      </span>
    </div>
  );
}

// Using the component
function App() {
  return (
    <div>
      <HunterCard name="Sung Jin-Woo" level={99} rank="S" />
      <HunterCard name="Cha Hae-In" level={85} rank="A" />
    </div>
  );
}''', 'jsx'),

        h2('5. Props — Passing Information'),
        body('Props (properties) are how data flows from parent to child components. They are '
             '<b>read-only</b> — a child component cannot modify its own props. This is a core '
             'React principle called <b>unidirectional data flow</b>, and it is what makes React '
             'applications predictable and debuggable.'),
        *code('''// Parent passes props
<HunterCard name="Jin-Woo" level={99} />

// Child receives props (destructured for clarity)
function HunterCard({ name, level }) {
  return <div>{name} — Level {level}</div>;
}

// Default props (inline)
function HunterCard({ name, level = 1, rank = "F" }) {
  return (
    <div>
      <h3>{name}</h3>
      <p>Lv.{level} — {rank}-Rank</p>
    </div>
  );
}''', 'jsx'),

        h2('6. State — The Memory System'),
        body('State is data that belongs to a component and changes over time. When state changes, '
             'React re-renders the component (and any children that depend on it). The '
             '<code>useState</code> hook is the primary way to add state to functional components.'),
        *code('''import { useState } from "react";

function HunterCounter() {
  // const [currentValue, setterFunction] = useState(initialValue)
  const [count, setCount] = useState(0);

  return (
    <div>
      <p>Monsters Defeated: {count}</p>
      <button onClick={() => setCount(count + 1)}>Attack!</button>
      <button onClick={() => setCount(0)}>Reset</button>
    </div>
  );
}''', 'jsx'),
        callout('boss', '<b>State Rules:</b> (1) Never modify state directly — always use the setter '
                'function. (2) State updates are asynchronous — the new value is available on next '
                'render. (3) When updating based on previous state, use the callback form: '
                '<code>setCount(prev =&gt; prev + 1)</code>. This avoids stale closure bugs when '
                'multiple updates are batched.')[0],

        h2('7. useEffect — Side Effects'),
        body('The <code>useEffect</code> hook lets you perform side effects in functional components '
             '— API calls, subscriptions, timers, manual DOM manipulation, and more. Side effects '
             'are anything that reaches outside the component: network requests, browser APIs, '
             'global state, etc.'),
        *code('''import { useState, useEffect } from "react";

function HunterProfile({ hunterId }) {
  const [hunter, setHunter] = useState(null);

  useEffect(() => {
    fetch(`/api/hunters/${hunterId}`)
      .then(res => res.json())
      .then(data => setHunter(data));
  }, [hunterId]);  // Only re-runs if hunterId changes

  if (!hunter) return <p>Loading...</p>;
  return <h1>{hunter.name}</h1>;
}''', 'jsx'),
        *data_table(
            ['Dependency Array', 'Behavior'],
            [
                ['Not provided', 'Runs after EVERY render (rarely what you want)'],
                ['Empty array <code>[]</code>', 'Runs ONCE after first render (mount)'],
                ['<code>[value1, value2]</code>', 'Runs when any dependency changes'],
            ],
            col_ratios=[0.35, 0.65],
            mono_cols={0},
        ),

        h2('8. Handling Events &amp; Conditional Rendering'),
        *code('''// Event handling
function AttackButton() {
  const handleClick = () => {
    console.log("Attack!");
  };
  return <button onClick={handleClick}>Attack</button>;
}

// Conditional rendering — three patterns
function HunterStatus({ hunter }) {
  // Pattern 1: early return
  if (!hunter) return <p>No hunter selected</p>;

  return (
    <div>
      <h2>{hunter.name}</h2>
      {/* Pattern 2: ternary */}
      {hunter.level >= 50 ? (
        <span className="elite">Elite Hunter</span>
      ) : (
        <span className="rookie">Rookie Hunter</span>
      )}
      {/* Pattern 3: logical AND */}
      {hunter.guild && <p>Guild: {hunter.guild}</p>}
    </div>
  );
}''', 'jsx'),

        h2('9. Lists &amp; Keys'),
        body('When rendering lists of items, React requires a <code>key</code> prop on each item. '
             'Keys help React identify which items changed, were added, or were removed, enabling '
             'efficient re-renders. Use stable IDs from your data — never array indices, because '
             'they break when items are reordered or inserted.'),
        *code('''function ShadowArmy({ soldiers }) {
  return (
    <ul>
      {soldiers.map((soldier) => (
        <li key={soldier.id}>
          {soldier.name} — Level {soldier.level}
        </li>
      ))}
    </ul>
  );
}''', 'jsx'),
        callout('note', '<b>Key Rules:</b> (1) Keys must be unique among siblings. (2) Use stable IDs '
                'from your data, not array indices. (3) Keys do not need to be globally unique — only '
                'unique within the list.')[0],

        h2('10. Setting Up Your First React Project'),
        body('Vite is the modern recommended way to scaffold new React projects. It is dramatically '
             'faster than Create React App (which is now deprecated) and supports Hot Module '
             'Replacement out of the box. For production-grade apps with routing and SSR, use '
             'Next.js instead.'),
        *code('''# Create new project with Vite
npm create vite@latest my-app -- --template react

# Navigate into project
cd my-app

# Install dependencies
npm install

# Start dev server (with HMR)
npm run dev

# Build for production
npm run build''', 'bash'),

        h2('11. Your Quest: Build a Hunter Dashboard'),
        callout('boss', 'Build a "Hunter Dashboard" with: (1) a <code>HunterCard</code> component '
                'showing name, level, rank; (2) a list of hunters using <code>.map()</code>; '
                '(3) a button to add new hunters (<code>useState</code>); (4) conditional rendering '
                'for rank badges; (5) a counter for total hunters.')[0],
        callout('quest', '<b>QUEST COMPLETE: React Fundamentals</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Component Architecture  ·  '
                'Rank: E → D  ·  New Title: "Shadow Summoner"<br/>'
                'Your first companion has been summoned. The next Gate awaits: Next.js.')[0],

        *references([
            ('React Official Documentation', 'https://react.dev/'),
            ('React Hooks Reference', 'https://react.dev/reference/react'),
            ('React GitHub Repository', 'https://github.com/facebook/react'),
            ('Vite Documentation', 'https://vitejs.dev/'),
            ('MDN React Tutorial', 'https://developer.mozilla.org/en-US/docs/Learn/Tools_and_frameworks/Client-side_tools_frameworks/React_getting_started'),
        ]),
        PageBreak(),
    ]


def chapter_04_nextjs():
    """04. Next.js Full Stack"""
    return [
        *chapter_header(4, 'Next.js Full Stack',
                        'Arc 1: The Awakening', 'Rank: D → C  ·  +250 XP',
                        'Full-Stack React'),

        callout('system',
            '"React gave you the power to summon shadows. Next.js gives you the throne from which '
            'to command them. Server and client, frontend and backend — all under one roof." — '
            'The Developer System')[0],
        spacer(10),

        h2('1. The Throne Room — Next.js Unveiled'),
        body('Next.js is a React framework created by <b>Vercel</b> (founded by Guillermo Rauch). '
             'It adds server-side rendering, file-based routing, API routes, image optimization, '
             'and many other production features out of the box. While plain React (via Vite) gives '
             'you a client-side single-page app, Next.js gives you a full-stack framework with SEO, '
             'performance, and developer experience baked in.'),
        body('The <b>App Router</b>, introduced in Next.js 13 (October 2022), is the modern way to '
             'build Next.js apps. It uses the <code>app/</code> directory, supports React Server '
             'Components by default, and provides built-in support for layouts, loading states, '
             'error boundaries, and streaming. The older Pages Router (<code>pages/</code> directory) '
             'is still supported but not recommended for new projects.'),

        h2('2. Why Next.js?'),
        *data_table(
            ['Feature', 'Next.js', 'Plain React (Vite)'],
            [
                ['Rendering', 'SSR + SSG + ISR + CSR', 'CSR only'],
                ['Routing', 'File-based (App Router)', 'Manual (React Router)'],
                ['API Routes', 'Built-in', 'Needs separate backend'],
                ['Server Components', 'Yes (default in App Router)', 'No'],
                ['Image Optimization', 'Built-in <code>&lt;Image&gt;</code>', 'Manual'],
                ['SEO', 'Excellent (pre-rendering)', 'Poor (SPA)'],
                ['Deployment', 'Vercel (optimized) or self-host', 'Any static host'],
            ],
            col_ratios=[0.25, 0.40, 0.35],
        ),

        h2('3. Rendering Strategies — SSR, SSG, ISR'),
        body('Next.js supports four rendering strategies, and you can mix them within a single app. '
             'Choosing the right strategy per route is the key to good performance and SEO.'),
        h4('Server-Side Rendering (SSR)'),
        body('HTML is generated on the server for every request. Good for dynamic, personalized '
             'content that changes per user.'),
        *code('''// app/dashboard/page.tsx — SSR (fresh data every request)
export default async function Dashboard() {
  const data = await fetch("https://api.example.com/data", {
    cache: "no-store"  // SSR — fetch fresh on every request
  });
  const items = await data.json();
  return (
    <div>
      <h1>Dashboard</h1>
      {items.map(item => <p key={item.id}>{item.name}</p>)}
    </div>
  );
}''', 'tsx'),
        h4('Static Site Generation (SSG)'),
        body('HTML is generated at build time. Fast, cacheable, but content is static until '
             'rebuild. Best for blogs, marketing pages, docs.'),
        *code('''// app/blog/[slug]/page.tsx — SSG
export async function generateStaticParams() {
  const posts = await fetch("https://api.example.com/posts").then(r => r.json());
  return posts.map(post => ({ slug: post.slug }));
}

export default async function BlogPost({ params }) {
  const post = await fetch(`https://api.example.com/posts/${params.slug}`);
  const data = await post.json();
  return <article><h1>{data.title}</h1><p>{data.content}</p></article>;
}''', 'tsx'),
        h4('Incremental Static Regeneration (ISR)'),
        body('Pages are regenerated in the background after a set time interval. Best of both '
             'worlds — static speed with dynamic freshness.'),
        *code('''// Revalidate every 60 seconds (ISR)
const data = await fetch("https://api.example.com/products", {
  next: { revalidate: 60 }
});''', 'tsx'),

        h2('4. App Router &amp; File-Based Routing'),
        body('Next.js 13+ uses the App Router with the <code>app/</code> directory. Every folder '
             'becomes a route segment, and special files like <code>page.tsx</code>, '
             '<code>layout.tsx</code>, <code>loading.tsx</code>, and <code>error.tsx</code> have '
             'specific roles.'),
        *data_table(
            ['File', 'Route', 'Purpose'],
            [
                ['<code>app/page.tsx</code>', '<code>/</code>', 'Home page'],
                ['<code>app/about/page.tsx</code>', '<code>/about</code>', 'About page'],
                ['<code>app/blog/[slug]/page.tsx</code>', '<code>/blog/:slug</code>', 'Dynamic blog post'],
                ['<code>app/layout.tsx</code>', 'All routes', 'Shared root layout'],
                ['<code>app/loading.tsx</code>', 'All routes', 'Loading UI (Suspense fallback)'],
                ['<code>app/error.tsx</code>', 'All routes', 'Error boundary (must be client component)'],
                ['<code>app/not-found.tsx</code>', 'All routes', '404 page'],
            ],
            col_ratios=[0.35, 0.25, 0.40],
            mono_cols={0, 1},
        ),

        h2('5. Server vs Client Components'),
        body('Server Components run on the server — they can access databases, read files, and keep '
             'secrets safe. Client Components run in the browser — they handle interactivity, '
             'state, and events. By default, all components in the App Router are Server Components. '
             'Add the <code>"use client"</code> directive at the top of a file to make it a Client '
             'Component.'),
        *code('''// Server Component (default in App Router)
async function ServerComponent() {
  // Direct DB access — runs only on server
  const data = await db.query("SELECT * FROM hunters");
  return <div>{data.map(h => <p key={h.id}>{h.name}</p>)}</div>;
}

// Client Component
"use client";
import { useState } from "react";

function ClientComponent() {
  const [count, setCount] = useState(0);
  return <button onClick={() => setCount(c => c + 1)}>Count: {count}</button>;
}''', 'tsx'),
        *data_table(
            ['Aspect', 'Server Component', 'Client Component'],
            [
                ['Directive', 'None (default)', '<code>"use client"</code>'],
                ['Hooks (<code>useState</code>, <code>useEffect</code>)', 'Cannot use', 'Can use all hooks'],
                ['Data Access', 'Direct DB/file access', 'Must use API routes'],
                ['Interactivity', 'No event handlers', 'Full interactivity'],
                ['Bundle Size', 'Not sent to client', 'Sent to client'],
            ],
            col_ratios=[0.30, 0.35, 0.35],
        ),

        h2('6. Layouts, Loading, Error Boundaries'),
        *code('''// app/layout.tsx — wraps all pages
export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>
        <nav>Navigation</nav>
        {children}
        <footer>Footer</footer>
      </body>
    </html>
  );
}

// app/loading.tsx — shown while page loads (Suspense)
export default function Loading() {
  return <div>Loading hunter data...</div>;
}

// app/error.tsx — catches errors (must be client component)
"use client";
export default function Error({ error, reset }) {
  return (
    <div>
      <p>Something went wrong: {error.message}</p>
      <button onClick={reset}>Try again</button>
    </div>
  );
}''', 'tsx'),

        h2('7. API Routes — Backend in Frontend'),
        body('Next.js API routes let you build backend endpoints without a separate server. In the '
             'App Router, these live in <code>app/api/*/route.ts</code> files and export HTTP method '
             'handlers (<code>GET</code>, <code>POST</code>, <code>PUT</code>, <code>DELETE</code>, '
             'etc.).'),
        *code('''// app/api/hunters/route.ts
import { NextResponse } from "next/server";

export async function GET() {
  const hunters = await db.query("SELECT * FROM hunters");
  return NextResponse.json(hunters);
}

export async function POST(request: Request) {
  const body = await request.json();
  const result = await db.query(
    "INSERT INTO hunters (name, level) VALUES ($1, $2)",
    [body.name, body.level]
  );
  return NextResponse.json(result, { status: 201 });
}''', 'tsx'),

        h2('8. Image Optimization &amp; Metadata'),
        body('The <code>next/image</code> component automatically optimizes images: resizing, '
             'compressing, lazy-loading, and serving modern formats (WebP, AVIF) based on the '
             'browser. The <code>metadata</code> export handles SEO, Open Graph, and Twitter Card '
             'tags.'),
        *code('''// app/page.tsx
import Image from "next/image";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Shadow Army Dashboard",
  description: "Manage your shadow soldiers",
  openGraph: {
    title: "Shadow Army Dashboard",
    images: ["/og-image.png"],
  },
};

export default function Home() {
  return (
    <Image
      src="/shadow-monarch.jpg"
      alt="Shadow Monarch"
      width={800}
      height={600}
      priority  // load eagerly (above the fold)
    />
  );
}''', 'tsx'),

        h2('9. Middleware — Request Interceptors'),
        body('Middleware runs before every request, allowing you to redirect, rewrite, or modify '
             'requests. Common use cases: authentication checks, A/B testing, geolocation-based '
             'routing, and feature flags.'),
        *code('''// middleware.ts (in project root, NOT in app/)
import { NextResponse } from "next/server";
import type { NextRequest } from "next/server";

export function middleware(request: NextRequest) {
  const token = request.cookies.get("token");
  if (!token && request.nextUrl.pathname.startsWith("/dashboard")) {
    return NextResponse.redirect(new URL("/login", request.url));
  }
  return NextResponse.next();
}

export const config = {
  matcher: ["/dashboard/:path*"],
};''', 'tsx'),

        h2('10. Deploying to Vercel'),
        body('Vercel is the company behind Next.js and the easiest deployment target. Connect your '
             'GitHub repo, push to main, and Vercel auto-deploys with preview URLs for each PR. '
             'Next.js can also be self-hosted via Docker or deployed to Netlify, Railway, AWS, '
             'Cloudflare Pages, and other platforms.'),
        *code('''# Install Vercel CLI
npm i -g vercel

# Deploy (interactive — links to Vercel project)
vercel

# Deploy to production
vercel --prod''', 'bash'),

        h2('11. Your Quest: Build a Full-Stack App'),
        callout('boss', 'Build a "Hunter Guild" app with: (1) a Server Component that fetches '
                'hunters from an API route; (2) a Client Component for adding new hunters; '
                '(3) dynamic routes for individual hunter profiles; (4) middleware for '
                'authentication; (5) deploy to Vercel.')[0],
        callout('quest', '<b>QUEST COMPLETE: Next.js Full-Stack Development</b><br/>'
                '+250 Developer XP  ·  Skill Unlocked: Full-Stack React  ·  '
                'Rank: D → C  ·  New Title: "Shadow Monarch"<br/>'
                'You now command both frontend and backend. The next Gate awaits: TypeScript.')[0],

        *references([
            ('Next.js Official Documentation', 'https://nextjs.org/docs'),
            ('Next.js App Router', 'https://nextjs.org/docs/app'),
            ('Next.js Learn Course', 'https://nextjs.org/learn'),
            ('Vercel Deployment Docs', 'https://vercel.com/docs'),
            ('Next.js GitHub Repository', 'https://github.com/vercel/next.js'),
        ]),
        PageBreak(),
    ]


def chapter_05_typescript():
    """05. TypeScript Fundamentals"""
    return [
        *chapter_header(5, 'TypeScript Fundamentals',
                        'Arc 1: The Awakening', 'Rank: D → C  ·  +300 XP',
                        'Type Safety'),

        callout('system',
            '"JavaScript is powerful, but unchecked power leads to chaos. TypeScript is the '
            'System\'s language — it gives structure to chaos, type safety to flexibility, and '
            'predictability to the unpredictable." — The Developer System')[0],
        spacer(10),

        h2('1. The System Speaks — TypeScript Unlocked'),
        body('TypeScript is a strict syntactical superset of JavaScript developed by <b>Microsoft</b>, '
             'led by <b>Anders Hejlsberg</b> (the designer of C# and Turbo Pascal). It was first '
             'released in October 2012 and adds optional static type checking to JavaScript, '
             'catching errors at compile time rather than runtime. Every valid JavaScript file is '
             'also a valid TypeScript file — TypeScript just adds an optional type layer on top.'),
        body('TypeScript compiles down to plain JavaScript (via <code>tsc</code>, the TypeScript '
             'compiler, or via Babel/SWC for faster builds). The compiled output is plain JS that '
             'runs in any browser or Node.js environment. The types are erased at compile time — '
             'they exist only during development, where they provide autocomplete, refactor safety, '
             'and documentation.'),

        h2('2. Why TypeScript?'),
        *data_table(
            ['Aspect', 'JavaScript', 'TypeScript'],
            [
                ['Type System', 'Dynamic (runtime)', 'Static (compile-time)'],
                ['Error Detection', 'At runtime', 'At compile-time (in your editor)'],
                ['IDE Support', 'Basic', 'Excellent (autocomplete, refactoring, inline docs)'],
                ['Learning Curve', 'Lower', 'Higher initially, pays off fast'],
                ['Code Clarity', 'Comments for types', 'Types ARE documentation'],
                ['Refactoring', 'Risky (no compile-time safety)', 'Safe and automated'],
                ['Compilation', 'Interpreted', 'Compiled to JS (types erased)'],
            ],
            col_ratios=[0.22, 0.39, 0.39],
        ),
        callout('note', 'TypeScript does NOT replace JavaScript — it enhances it. Every valid '
                'JavaScript file is also a valid TypeScript file. TypeScript compiles down to plain '
                'JavaScript for browsers. The types exist only during development.')[0],

        h2('3. Basic Types'),
        *code('''// Primitives
let name: string = "Sung Jin-Woo";
let level: number = 99;
let isShadowMonarch: boolean = true;
let empty: null = null;
let notDefined: undefined = undefined;

// Arrays
let skills: string[] = ["Shadow Exchange", "Ruler's Authority"];
let levels: Array<number> = [1, 2, 3];

// Tuple — fixed-length array with known types
let hunter: [string, number] = ["Jin-Woo", 99];

// Object type (inline)
let hunterObj: { name: string; level: number } = {
  name: "Jin-Woo",
  level: 99
};

// any — DISABLES type checking (avoid!)
let danger: any = "could be anything";
danger = 42;  // no error — defeats the purpose of TS

// unknown — safer alternative to any
let safe: unknown = "something";
// safe.toUpperCase();  // ERROR: must narrow first
if (typeof safe === "string") {
  safe.toUpperCase();  // OK
}''', 'typescript'),
        callout('boss', '<b>AVOID <code>any</code> TYPE.</b> The <code>any</code> type disables type '
                'checking entirely, defeating the purpose of TypeScript. Use <code>unknown</code> '
                'for truly unknown types and narrow with type guards. Enable <code>"strict": true</code> '
                'in <code>tsconfig.json</code> to catch <code>any</code> usage.')[0],

        h2('4. Interfaces &amp; Type Aliases'),
        body('Interfaces and type aliases define the shape of objects. Interfaces can be extended '
             'and merged (declaration merging); type aliases are more flexible (can use unions, '
             'intersections, conditional types). Use interfaces for object shapes that might be '
             'extended; use type aliases for unions and complex compositions.'),
        *code('''// Interface — preferred for object shapes
interface Hunter {
  name: string;
  level: number;
  rank: "F" | "E" | "D" | "C" | "B" | "A" | "S";  // literal union
  skills?: string[];  // optional property
}

// Type alias — preferred for unions and compositions
type ShadowSoldier = {
  name: string;
  level: number;
  master: Hunter;
};

// Extending interfaces
interface EliteHunter extends Hunter {
  title: string;
  guild: string;
}

const jinWoo: EliteHunter = {
  name: "Sung Jin-Woo",
  level: 99,
  rank: "S",
  title: "Shadow Monarch",
  guild: "Ahjin"
};''', 'typescript'),

        h2('5. Generics — Adaptive Power'),
        body('Generics are like adaptive weapons — they change their type based on what you feed '
             'them. Write one function, and it works with any type, while preserving type safety. '
             'Generics are essential for reusable utility functions, data structures, and API '
             'response wrappers.'),
        *code('''// Generic function — T is a type parameter
function getLevel<T>(entity: T): string {
  return `Level of ${JSON.stringify(entity)}`;
}

// Generic interface — common pattern for API responses
interface ApiResponse<T> {
  data: T;
  status: number;
  message: string;
}

// Using generics with concrete types
const response: ApiResponse<Hunter> = {
  data: { name: "Jin-Woo", level: 99, rank: "S" },
  status: 200,
  message: "Success"
};

// Generic with constraints — T must have a property K
function getProperty<T, K extends keyof T>(obj: T, key: K): T[K] {
  return obj[key];
}

getProperty(jinWoo, "name");   // returns string
getProperty(jinWoo, "level");  // returns number
// getProperty(jinWoo, "foo");  // ERROR: not a valid key''', 'typescript'),

        h2('6. Union &amp; Intersection Types'),
        *code('''// Union — A OR B
type Status = "active" | "inactive" | "pending";
type Id = string | number;

function setStatus(status: Status) { /* ... */ }
setStatus("active");      // OK
// setStatus("unknown");  // ERROR: not in the union

// Intersection — A AND B (combine multiple types)
interface HasName { name: string; }
interface HasLevel { level: number; }

type Hunter = HasName & HasLevel;
const h: Hunter = { name: "Jin-Woo", level: 99 };  // must have both''', 'typescript'),

        h2('7. Type Narrowing'),
        body('Type narrowing is how TypeScript refines a broad type (like a union) into a narrower '
             'type based on runtime checks. The two main patterns are <code>typeof</code> checks '
             'and <b>discriminated unions</b> (using a common <code>type</code> field).'),
        *code('''// typeof narrowing
function processValue(value: string | number) {
  if (typeof value === "string") {
    return value.toUpperCase();  // TS knows it's a string here
  } else {
    return value.toFixed(2);     // TS knows it's a number here
  }
}

// Discriminated union — the "type" field narrows the variant
type Attack =
  | { type: "melee"; damage: number }
  | { type: "ranged"; damage: number; range: number };

function executeAttack(attack: Attack) {
  switch (attack.type) {
    case "melee":
      console.log(`Melee: ${attack.damage}`);       // no .range access
      break;
    case "ranged":
      console.log(`Ranged: ${attack.damage} at ${attack.range}`);  // .range OK
      break;
  }
}''', 'typescript'),

        h2('8. Utility Types'),
        body('TypeScript ships with built-in utility types that transform existing types. These are '
             'the most-used tools in real-world TypeScript code — mastering them dramatically '
             'reduces boilerplate.'),
        *data_table(
            ['Utility Type', 'What It Does', 'Example'],
            [
                ['<code>Partial&lt;T&gt;</code>', 'All properties optional', '<code>Partial&lt;Hunter&gt;</code>'],
                ['<code>Required&lt;T&gt;</code>', 'All properties required', '<code>Required&lt;Hunter&gt;</code>'],
                ['<code>Pick&lt;T, K&gt;</code>', 'Only selected properties', '<code>Pick&lt;Hunter, "name" | "level"&gt;</code>'],
                ['<code>Omit&lt;T, K&gt;</code>', 'All except selected', '<code>Omit&lt;Hunter, "skills"&gt;</code>'],
                ['<code>Record&lt;K, V&gt;</code>', 'Object with key K, value V', '<code>Record&lt;string, number&gt;</code>'],
                ['<code>Readonly&lt;T&gt;</code>', 'All properties readonly', '<code>Readonly&lt;Hunter&gt;</code>'],
                ['<code>ReturnType&lt;T&gt;</code>', 'Return type of function', '<code>ReturnType&lt;typeof fetch&gt;</code>'],
            ],
            col_ratios=[0.25, 0.40, 0.35],
            mono_cols={0, 2},
        ),
        *code('''interface Hunter {
  name: string;
  level: number;
  rank: string;
  skills: string[];
}

// Partial — for updates (all fields optional)
function updateHunter(id: string, updates: Partial<Hunter>) { /* ... */ }
updateHunter("1", { level: 100 });  // OK — only level required

// Pick — for previews (subset of fields)
type HunterPreview = Pick<Hunter, "name" | "rank">;

// Omit — for creation (remove auto-generated fields)
type CreateHunter = Omit<Hunter, "id">;  // wait, no id in original — but idea stands''', 'typescript'),

        h2('9. TypeScript with React'),
        *code('''// Typed component props
interface HunterCardProps {
  name: string;
  level: number;
  rank: string;
  onSelect?: (name: string) => void;  // optional callback
}

function HunterCard({ name, level, rank, onSelect }: HunterCardProps) {
  return (
    <div onClick={() => onSelect?.(name)}>
      <h3>{name}</h3>
      <p>Level {level} — {rank}-Rank</p>
    </div>
  );
}

// Typed useState
const [hunters, setHunters] = useState<Hunter[]>([]);
const [selected, setSelected] = useState<Hunter | null>(null);

// Typed event handler
const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
  e.preventDefault();
};''', 'tsx'),

        h2('10. Your Quest: Type-Safe Application'),
        callout('boss', 'Convert a JavaScript React app to TypeScript: (1) define interfaces for '
                'all data models; (2) type all component props; (3) type all <code>useState</code> '
                'hooks; (4) add discriminated unions for complex state; (5) use utility types for '
                'API responses.')[0],
        callout('quest', '<b>QUEST COMPLETE: TypeScript Fundamentals</b><br/>'
                '+300 Developer XP  ·  Skill Unlocked: Type Safety  ·  '
                'Rank: D → C  ·  New Title: "The Typed"<br/>'
                'Your code now has armor against bugs. The next Arc awaits: The Shadow Army.')[0],

        *references([
            ('TypeScript Official Documentation', 'https://www.typescriptlang.org/docs/'),
            ('TypeScript Handbook', 'https://www.typescriptlang.org/docs/handbook/'),
            ('TypeScript Playground', 'https://www.typescriptlang.org/play'),
            ('TypeScript GitHub Repository', 'https://github.com/microsoft/TypeScript'),
            ('React TypeScript Cheatsheet', 'https://react-typescript-cheatsheet.netlify.app/'),
            ('Total TypeScript', 'https://www.totaltypescript.com/'),
        ]),
        PageBreak(),
    ]


def chapter_06_nodejs():
    """06. Node.js Backend"""
    return [
        *chapter_header(6, 'Node.js Backend',
                        'Arc 2: The Shadow Army', 'Rank: C → C+  ·  +200 XP',
                        'Server-Side Mastery'),

        callout('system',
            '"Frontend is the face of your application. Backend is the brain. Node.js lets you run '
            'JavaScript on the server — the same language you already know, now commanding databases, '
            'APIs, and servers." — The Developer System')[0],
        spacer(10),

        h2('1. The Army Gathers — Node.js Unveiled'),
        body('Node.js is a JavaScript runtime built on Chrome\'s <b>V8 engine</b>. It was created '
             'by <b>Ryan Dahl</b> in 2009, who famously gave a talk later titled "10 Things I '
             'Regret About Node.js" at JSConf EU 2018 — which led to the creation of <b>Deno</b>, '
             'a modern secure-by-default alternative. Despite this, Node.js remains the dominant '
             'server-side JavaScript runtime, used by Netflix, PayPal, LinkedIn, Uber, and millions '
             'of others.'),
        body('Node.js allows you to run JavaScript outside the browser — on servers, in CLIs, in '
             'desktop apps (Electron), and even on embedded devices. Its event-driven, non-blocking '
             'I/O model makes it especially well-suited for I/O-heavy workloads: web servers, '
             'real-time apps, streaming pipelines, and microservices. It is less suited for '
             'CPU-intensive work, where Go, Rust, or Python with C extensions often win.'),
        *data_table(
            ['Feature', 'Description'],
            [
                ['Event-Driven', 'Non-blocking I/O model for high concurrency'],
                ['Single-Threaded', 'One main thread handles requests via event loop (worker threads for CPU work)'],
                ['NPM', 'World\'s largest package registry (3M+ packages as of 2024)'],
                ['Cross-Platform', 'Runs on Windows, macOS, Linux, ARM, embedded devices'],
                ['V8 Engine', 'Compiles JavaScript to native machine code (JIT)'],
                ['LTS Releases', 'Even-numbered versions get 30-month Long-Term Support'],
            ],
            col_ratios=[0.25, 0.75],
        ),

        h2('2. Modules &amp; Package Management (npm)'),
        body('Node.js has two module systems: <b>CommonJS</b> (legacy, <code>require</code> / '
             '<code>module.exports</code>) and <b>ES Modules</b> (modern, <code>import</code> / '
             '<code>export</code>). ES Modules are the standard going forward and work in both '
             'browsers and Node.js. Use ES Modules for all new projects.'),
        *code('''# Initialize a new project (creates package.json)
npm init -y

# Install a runtime dependency
npm install express

# Install a dev dependency (not shipped to production)
npm install --save-dev nodemon

# Install globally (CLI tools)
npm install -g typescript

# Run scripts defined in package.json
npm run dev
npm run build
npm start''', 'bash'),
        *code('''// ES Modules (modern — set "type": "module" in package.json)
import express from "express";
export const handler = () => { /* ... */ };
export default function App() { /* ... */ }

// CommonJS (legacy — still works, but avoid in new code)
const express = require("express");
module.exports = { handler };
module.exports.default = App;''', 'javascript'),

        h2('3. Express.js — Building the API Server'),
        body('Express.js is the most popular Node.js web framework. It provides a minimal, '
             'flexible foundation for building APIs and web applications. Newer alternatives like '
             'Fastify, Hono, and Elysia offer better performance and TypeScript support, but '
             'Express remains the most widely-deployed option with the largest ecosystem of '
             'middleware.'),
        *code('''import express from "express";

const app = express();
const PORT = process.env.PORT || 3000;

// Built-in middleware
app.use(express.json());              // parse JSON bodies
app.use(express.urlencoded({ extended: true }));  // parse form data

// Routes
app.get("/", (req, res) => {
  res.json({ message: "Shadow Army API" });
});

app.get("/hunters", (req, res) => {
  res.json([
    { id: 1, name: "Sung Jin-Woo", rank: "S" },
    { id: 2, name: "Cha Hae-In", rank: "A" }
  ]);
});

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});''', 'javascript'),

        h2('4. Routing &amp; Middleware'),
        body('Express uses a middleware pipeline: each request passes through a chain of functions, '
             'each of which can modify the request, send a response, or pass control to the next '
             'middleware via <code>next()</code>. The <code>Router</code> class lets you modularize '
             'routes into separate files.'),
        *code('''import { Router } from "express";

const hunterRouter = Router();

hunterRouter.get("/", getAllHunters);
hunterRouter.get("/:id", getHunterById);
hunterRouter.post("/", createHunter);
hunterRouter.put("/:id", updateHunter);
hunterRouter.delete("/:id", deleteHunter);

app.use("/api/hunters", hunterRouter);''', 'javascript'),
        h4('Custom Middleware Example'),
        *code('''// Auth middleware — verifies JWT and attaches user to request
function authenticate(req, res, next) {
  const token = req.headers.authorization?.split(" ")[1];
  if (!token) return res.status(401).json({ error: "No token" });

  try {
    const decoded = jwt.verify(token, process.env.JWT_SECRET);
    req.user = decoded;  // attach to request for downstream handlers
    next();              // pass control to next middleware
  } catch (err) {
    res.status(403).json({ error: "Invalid token" });
  }
}

// Apply to specific routes
router.get("/profile", authenticate, getProfile);

// Apply to all routes under a path
app.use("/api/admin", authenticate, adminRouter);''', 'javascript'),

        h2('5. File System Operations'),
        body('Node.js provides two APIs for file system operations: <code>fs</code> (callback-based, '
             'legacy) and <code>fs/promises</code> (Promise-based, modern). Always use '
             '<code>fs/promises</code> for new code — async/await is cleaner than callbacks.'),
        *code('''import fs from "fs/promises";
import { existsSync } from "fs";

// Read a file
const data = await fs.readFile("hunters.json", "utf-8");
const hunters = JSON.parse(data);

// Write a file (overwrites)
await fs.writeFile("log.txt", "Shadow army deployed\\n");

// Append to a file
await fs.appendFile("log.txt", "New soldier added\\n");

// Check if file exists (sync, throws if not)
try {
  await fs.access("config.json");
  console.log("Config exists");
} catch {
  console.log("No config found — using defaults");
}

// Read directory
const files = await fs.readdir("./src");
console.log(files);  // ["index.ts", "utils.ts", ...]''', 'javascript'),

        h2('6. Event Loop — The Heartbeat'),
        body('The event loop is the heartbeat of Node.js. It continuously checks: Are there any '
             'timers ready? Any I/O callbacks pending? Any promises to resolve? It never sleeps, '
             'and it never blocks — which is why Node.js can handle thousands of concurrent '
             'connections on a single thread.'),
        *data_table(
            ['Phase', 'What Happens'],
            [
                ['Timers', '<code>setTimeout</code> and <code>setInterval</code> callbacks'],
                ['Pending callbacks', 'I/O callbacks deferred to next loop iteration'],
                ['Idle/Prepare', 'Internal use only'],
                ['Poll', 'Retrieve new I/O events, execute callbacks'],
                ['Check', '<code>setImmediate</code> callbacks'],
                ['Close', 'Close callbacks (e.g., <code>socket.on("close")</code>)'],
            ],
            col_ratios=[0.30, 0.70],
        ),

        h2('7. Error Handling Patterns'),
        body('Unhandled errors crash Node.js processes. Always wrap async route handlers in '
             'try/catch, or use an <code>asyncHandler</code> wrapper that catches rejected '
             'promises and forwards them to Express\'s error middleware.'),
        *code('''// Express error handling middleware (must be last app.use)
function errorHandler(err, req, res, next) {
  console.error(err.stack);
  res.status(err.status || 500).json({
    error: err.message || "Internal Server Error"
  });
}
app.use(errorHandler);

// Async wrapper — catches promise rejections automatically
function asyncHandler(fn) {
  return (req, res, next) => {
    Promise.resolve(fn(req, res, next)).catch(next);
  };
}

// Usage — no try/catch needed in the handler
app.get("/hunters", asyncHandler(async (req, res) => {
  const hunters = await db.query("SELECT * FROM hunters");
  res.json(hunters);
}));''', 'javascript'),

        h2('8. Your Quest: Build a REST API'),
        callout('boss', 'Build a "Hunter Registry API" with: (1) an Express server with JSON '
                'middleware; (2) CRUD routes for hunters (<code>GET</code>, <code>POST</code>, '
                '<code>PUT</code>, <code>DELETE</code>); (3) authentication middleware; '
                '(4) error handling middleware; (5) use <code>Router</code> for modular '
                'organization.')[0],
        callout('quest', '<b>QUEST COMPLETE: Node.js Backend Development</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Server-Side Mastery  ·  '
                'Rank: C → C+  ·  New Title: "Army Commander"<br/>'
                'Your backend army is assembled. The next Gate awaits: Databases.')[0],

        *references([
            ('Node.js Official Documentation', 'https://nodejs.org/docs/latest/'),
            ('npm Documentation', 'https://docs.npmjs.com/'),
            ('Express.js Guide', 'https://expressjs.com/'),
            ('MDN Node.js Overview', 'https://developer.mozilla.org/en-US/docs/Learn/Server-side/Node_server_without_framework'),
            ('Fastify (modern alternative)', 'https://fastify.dev/'),
            ('Node.js Best Practices', 'https://github.com/goldbergyoni/nodebestpractices'),
        ]),
        PageBreak(),
    ]


def chapter_07_databases():
    """07. Databases"""
    return [
        *chapter_header(7, 'Databases',
                        'Arc 2: The Shadow Army', 'Rank: C+ → B  ·  +200 XP',
                        'Data Architecture'),

        callout('system',
            '"Every battle must be remembered. Every hunter, every shadow soldier, every quest — '
            'they all live in the database. Without memory, power is meaningless." — The Developer System')[0],
        spacer(10),

        h2('1. The Memory Core — Databases Unveiled'),
        body('A database is an organized collection of structured data. The database management '
             'system (DBMS) is the software that stores, retrieves, and manages that data. '
             'Choosing the right database is one of the most consequential architectural decisions '
             'in any application — it determines how you model your domain, how you scale, and what '
             'kinds of queries you can run efficiently.'),
        body('Modern applications often use <b>multiple databases</b> specialized for different '
             'workloads: PostgreSQL for transactional data, Redis for caching and sessions, '
             'Elasticsearch for full-text search, S3 for object storage. The "one database for '
             'everything" approach is increasingly rare in production systems.'),

        h2('2. SQL vs NoSQL — Two Paths'),
        *data_table(
            ['Aspect', 'SQL (PostgreSQL, MySQL)', 'NoSQL (MongoDB, Redis)'],
            [
                ['Structure', 'Tables with rows/columns', 'Documents, key-value, graphs'],
                ['Schema', 'Fixed schema (migrations)', 'Flexible schema'],
                ['Queries', 'Structured Query Language (SQL)', 'API-specific queries'],
                ['Relationships', 'JOINs, foreign keys', 'Embedded docs or references'],
                ['Scaling', 'Vertical (bigger server)', 'Horizontal (more servers)'],
                ['ACID', 'Full ACID compliance', 'Eventual consistency (usually)'],
                ['Best For', 'Complex relations, finance, ERP', 'Flexible data, rapid prototyping'],
            ],
            col_ratios=[0.18, 0.41, 0.41],
        ),

        h2('3. PostgreSQL — The Relational Giant'),
        body('PostgreSQL is the world\'s most advanced open-source relational database. It has been '
             'in active development since 1996 and is renowned for its standards compliance, '
             'extensibility, and feature richness. Modern Postgres supports JSON columns, full-text '
             'search, geospatial data (PostGIS), time-series (TimescaleDB), and even machine '
             'learning (pgvector for embeddings).'),
        *code('''-- Create a table
CREATE TABLE hunters (
  id          SERIAL PRIMARY KEY,
  name        VARCHAR(100) NOT NULL,
  level       INTEGER DEFAULT 1,
  rank        VARCHAR(5) CHECK (rank IN ('F','E','D','C','B','A','S')),
  created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert data
INSERT INTO hunters (name, level, rank) VALUES
  ('Sung Jin-Woo', 99, 'S'),
  ('Cha Hae-In',   85, 'A');

-- Query with JOIN
SELECT h.name, h.level, s.name AS shadow
FROM hunters h
LEFT JOIN shadow_soldiers s ON s.master_id = h.id
WHERE h.rank = 'S';

-- Index for faster lookups
CREATE INDEX idx_hunters_rank ON hunters(rank);

-- Add a JSONB column for flexible metadata
ALTER TABLE hunters ADD COLUMN metadata JSONB;
UPDATE hunters SET metadata = '{"skills": ["extraction", "domination"]}'
  WHERE name = 'Sung Jin-Woo';''', 'sql'),

        h2('4. MongoDB — The Document Store'),
        body('MongoDB is the most popular NoSQL document database. It stores data as flexible '
             'JSON-like documents (BSON internally), making it natural for JavaScript applications '
             'where data already flows as JSON. MongoDB is excellent for content management, '
             'real-time analytics, and rapid prototyping where schema flexibility matters.'),
        *code('''// Schema definition with Mongoose (ODM for Node.js)
const hunterSchema = new Schema({
  name:     { type: String, required: true },
  level:    { type: Number, default: 1 },
  rank:     { type: String, enum: ["F","E","D","C","B","A","S"] },
  skills:   [{ name: String, power: Number }],
  createdAt:{ type: Date, default: Date.now }
});

const Hunter = model("Hunter", hunterSchema);

// CRUD Operations
const hunter  = await Hunter.create({ name: "Jin-Woo", rank: "S" });
const found   = await Hunter.findOne({ rank: "S" });
const updated = await Hunter.findByIdAndUpdate(id, { level: 100 }, { new: true });
const deleted = await Hunter.findByIdAndDelete(id);

// Aggregation pipeline (MongoDB's power feature)
const stats = await Hunter.aggregate([
  { $group:   { _id: "$rank", count: { $sum: 1 } } },
  { $sort:    { count: -1 } },
  { $limit:   5 }
]);''', 'javascript'),

        h2('5. Prisma ORM — Type-Safe Database Access'),
        body('Prisma is a modern ORM for Node.js and TypeScript. It generates type-safe query '
             'builders from a declarative schema file, eliminating the boilerplate and runtime '
             'errors of traditional ORMs. Prisma supports PostgreSQL, MySQL, SQLite, MongoDB, and '
             'SQL Server.'),
        *code('''// schema.prisma — declarative schema
model Hunter {
  id        Int      @id @default(autoincrement())
  name      String
  level     Int      @default(1)
  rank      String
  shadows   Shadow[]
  createdAt DateTime @default(now())
}

model Shadow {
  id       Int    @id @default(autoincrement())
  name     String
  power    Int
  hunter   Hunter @relation(fields: [hunterId], references: [id])
  hunterId Int
}

// Query with full type safety
const hunter = await prisma.hunter.findUnique({
  where: { id: 1 },
  include: { shadows: true }  // fetch related shadows
});

// Type-safe creates
const newHunter = await prisma.hunter.create({
  data: {
    name: "Jin-Woo",
    rank: "S",
    shadows: {
      create: [{ name: "Igris", power: 95 }]
    }
  }
});''', 'typescript'),

        h2('6. Caching with Redis'),
        body('Redis is an in-memory data structure store, used as a database, cache, message '
             'broker, and streaming engine. Its sub-millisecond latency makes it ideal for caching '
             'frequently-accessed data, session storage, rate limiting, and real-time leaderboards.'),
        *code('''import Redis from "ioredis";

const redis = new Redis();

// Set with expiration (seconds)
await redis.set("hunter:1", JSON.stringify(hunter), "EX", 3600);

// Get cached data
const cached = await redis.get("hunter:1");
if (cached) return JSON.parse(cached);

// Cache-aside pattern (most common caching strategy)
async function getHunter(id) {
  const key = `hunter:${id}`;
  const cached = await redis.get(key);
  if (cached) return JSON.parse(cached);

  // Cache miss — fetch from DB, then cache
  const hunter = await prisma.hunter.findUnique({ where: { id } });
  await redis.set(key, JSON.stringify(hunter), "EX", 3600);
  return hunter;
}''', 'javascript'),

        h2('7. Key Concepts'),
        body('Understanding these database fundamentals separates a junior developer who can use '
             'an ORM from a senior engineer who can design scalable data systems. Each concept '
             'addresses a specific class of problem you will encounter in production.'),
        *data_table(
            ['Concept', 'What It Means', 'When It Matters'],
            [
                ['Indexing', 'B-tree, Hash, GIN indexes speed up queries', 'Any column you filter/sort on'],
                ['ACID Compliance', 'Atomicity, Consistency, Isolation, Durability', 'Financial transactions, ordering'],
                ['Replication', 'Master-replica setup for read scaling', 'High-traffic read workloads'],
                ['Sharding', 'Horizontal partitioning across nodes', 'When one server can\'t hold all data'],
                ['Caching', 'Redis/Memcached for hot data', 'Frequently-read, rarely-changed data'],
                ['Connection Pooling', 'Reuse DB connections (PgBouncer)', 'High-concurrency apps'],
                ['Migrations', 'Versioned schema changes', 'Every production database'],
            ],
            col_ratios=[0.22, 0.43, 0.35],
        ),

        h2('8. Your Quest: Design a Data Layer'),
        callout('boss', 'Design a database layer for a hunter guild: (1) PostgreSQL schema with '
                '<code>hunters</code>, <code>guilds</code>, <code>missions</code> tables; '
                '(2) Prisma schema with relations; (3) Redis caching layer for frequently accessed '
                'data; (4) seed script to populate test data.')[0],
        callout('quest', '<b>QUEST COMPLETE: Database Mastery</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Data Architecture  ·  '
                'Rank: C+ → B  ·  New Title: "Memory Keeper"<br/>'
                'Your data now has a home. The next Gate awaits: Authentication.')[0],

        *references([
            ('PostgreSQL Documentation', 'https://www.postgresql.org/docs/'),
            ('MongoDB Manual', 'https://www.mongodb.com/docs/'),
            ('Prisma Documentation', 'https://www.prisma.io/docs'),
            ('Redis Documentation', 'https://redis.io/docs/'),
            ('Mongoose Documentation', 'https://mongoosejs.com/docs/'),
            ('Use The Index, Luke!', 'https://use-the-index-luke.com/'),
        ]),
        PageBreak(),
    ]


def chapter_08_auth():
    """08. Authentication"""
    return [
        *chapter_header(8, 'Authentication',
                        'Arc 2: The Shadow Army', 'Rank: C+ → B  ·  +250 XP',
                        'Security Mastery'),

        callout('system',
            '"Every shadow army needs a gatekeeper. Authentication is the lock on your front door. '
            'Without it, anyone can walk in and steal your power." — The Developer System')[0],
        spacer(10),

        h2('1. The Gatekeeper — Authentication Unveiled'),
        body('Authentication and authorization are two distinct but related concepts that are '
             'often conflated. <b>Authentication</b> answers "who are you?" — verifying identity '
             'via passwords, biometrics, OAuth tokens, etc. <b>Authorization</b> answers "what can '
             'you do?" — determining permissions like admin vs regular user, read vs write access, '
             'or ownership of a specific resource. A secure system handles both correctly.'),
        *data_table(
            ['Concept', 'Question Answered', 'Example'],
            [
                ['Authentication', '"Who are you?"', 'Login with email/password'],
                ['Authorization', '"What can you do?"', 'Admin vs regular user permissions'],
                ['Authentication factor', 'Something you know/have/are', 'Password / phone / fingerprint'],
            ],
            col_ratios=[0.25, 0.35, 0.40],
        ),

        h2('2. Password Hashing with bcrypt'),
        body('Never store plain-text passwords. Never. The standard practice is to hash passwords '
             'with a slow, salted hash function designed specifically for passwords. <b>bcrypt</b> '
             'is the historical standard; <b>Argon2id</b> won the 2015 Password Hashing Competition '
             'and is the modern recommendation per OWASP. Both make brute-force attacks '
             'computationally expensive.'),
        *code('''import bcrypt from "bcrypt";

// Hash password — 12 rounds is a good baseline (2024).
// OWASP recommends Argon2id for new systems; bcrypt with ≥10 rounds is still acceptable.
const SALT_ROUNDS = 12;
const hashedPassword = await bcrypt.hash("myPassword", SALT_ROUNDS);

// Verify password (constant-time comparison, prevents timing attacks)
const isMatch = await bcrypt.compare("myPassword", hashedPassword);
console.log(isMatch);  // true or false''', 'javascript'),
        callout('boss', '<b>SECURITY RULES:</b> (1) NEVER store plain-text passwords. (2) Use '
                'bcrypt with at least 12 salt rounds, or Argon2id for new systems. (3) Each '
                'password gets its own salt (bcrypt handles this automatically). (4) Never log '
                'passwords or expose them in error messages. (5) Use HTTPS everywhere — without '
                'TLS, passwords travel in plain text over the wire.')[0],

        h2('3. JWT — JSON Web Tokens'),
        body('A JSON Web Token (JWT, RFC 7519) is a compact, URL-safe token format used for '
             'stateless authentication. JWTs consist of three parts — header, payload, signature — '
             'separated by dots. The signature is computed using the header, payload, and a secret '
             'key, so any tampering invalidates the token.'),
        body('JWTs are <b>stateless</b>: the server does not need to look up the token in a '
             'database on every request — the signature alone proves authenticity. This is great '
             'for scalability but makes <b>revocation</b> hard (you need a blacklist, which '
             'defeats the stateless benefit). For apps that need easy revocation, use session-based '
             'auth instead.'),
        *code('''import jwt from "jsonwebtoken";

// Generate token (sign with secret)
const token = jwt.sign(
  { userId: 1, role: "admin" },          // payload (public — base64 encoded, not encrypted)
  process.env.JWT_SECRET,                 // secret key (must be long & random)
  { expiresIn: "7d" }                     // options
);

// Verify token (in middleware)
function authenticate(req, res, next) {
  const token = req.headers.authorization?.split(" ")[1];
  if (!token) return res.status(401).json({ error: "No token" });
  try {
    const decoded = jwt.verify(token, process.env.JWT_SECRET);
    req.user = decoded;
    next();
  } catch (err) {
    res.status(403).json({ error: "Invalid token" });
  }
}''', 'javascript'),
        *data_table(
            ['JWT Part', 'Contains', 'Example'],
            [
                ['Header', 'Algorithm &amp; token type', '<code>{"alg":"HS256","typ":"JWT"}</code>'],
                ['Payload', 'Claims (user data, expiry)', '<code>{"userId":1,"exp":1234567890}</code>'],
                ['Signature', 'Verification hash', 'HMAC-SHA256 of header.payload'],
            ],
            col_ratios=[0.20, 0.35, 0.45],
        ),
        callout('note', 'JWT payloads are <b>base64-encoded, not encrypted</b>. Anyone who intercepts '
                'the token can read its contents. Never put secrets (passwords, API keys) in a JWT. '
                'For sensitive data, use encrypted tokens (JWE) or store the data server-side with '
                'an opaque session ID.')[0],

        h2('4. OAuth 2.0 — Third-Party Login'),
        body('OAuth 2.0 (RFC 6749) lets users authenticate with third-party providers (Google, '
             'GitHub, Apple, Microsoft) without sharing their password with your app. The user '
             'logs in to the provider, the provider gives your app an access token, and your app '
             'uses that token to fetch user info. <b>OAuth 2.1</b> (still in draft as of 2024) '
             'consolidates and simplifies the spec, deprecating several less-secure flows.'),
        body('The flow: User clicks "Login with Google" → Redirect to Google → User approves → '
             'Google returns an authorization code → Your server exchanges the code for an access '
             'token → Your server uses the token to fetch user profile info. See Chapter 36 for '
             'a deep dive on OAuth 2.0 flows.'),

        h2('5. Session-Based Auth'),
        body('Session-based auth stores a session ID in a cookie on the client and the full '
             'session data on the server (typically in Redis for scalability). Each request sends '
             'the cookie, and the server looks up the session. This is the traditional pattern for '
             'web apps and is still preferred for many use cases — especially when you need easy '
             'revocation or server-side session control.'),
        *code('''import session from "express-session";
import { RedisStore } from "connect-redis";

app.use(session({
  store: new RedisStore({ client: redisClient }),
  secret: process.env.SESSION_SECRET,
  resave: false,
  saveUninitialized: false,
  cookie: {
    secure:   process.env.NODE_ENV === "production",  // HTTPS only in prod
    httpOnly: true,        // JS can't access cookie (XSS protection)
    sameSite: "strict",    // CSRF protection
    maxAge:   1000 * 60 * 60 * 24 * 7   // 7 days
  }
}));''', 'javascript'),
        *data_table(
            ['Aspect', 'JWT', 'Session'],
            [
                ['Storage', 'Client-side (cookie/localStorage)', 'Server-side (Redis/DB)'],
                ['Scalability', 'Excellent (stateless)', 'Good (needs shared store)'],
                ['Revocation', 'Difficult (blacklist needed)', 'Easy (delete session)'],
                ['Use Case', 'APIs, SPAs, microservices', 'Traditional web apps'],
            ],
            col_ratios=[0.20, 0.40, 0.40],
        ),

        h2('6. Supabase Auth — Managed Solution'),
        body('Supabase Auth is a managed authentication service built on PostgreSQL. It provides '
             'email/password, magic links, OAuth providers (Google, GitHub, Apple, etc.), and '
             'row-level security (RLS) out of the box. For new projects that don\'t want to '
             'build auth from scratch, Supabase, Clerk, and Auth0 are the leading options.'),
        *code('''import { createClient } from "@supabase/supabase-js";

const supabase = createClient(
  process.env.SUPABASE_URL,
  process.env.SUPABASE_ANON_KEY
);

// Sign up with email/password
const { data, error } = await supabase.auth.signUp({
  email: "hunter@example.com",
  password: "securePassword123"
});

// Sign in
const { data: session } = await supabase.auth.signInWithPassword({
  email: "hunter@example.com",
  password: "securePassword123"
});

// OAuth login (Google, GitHub, etc.)
const { data } = await supabase.auth.signInWithOAuth({
  provider: "google"
});''', 'javascript'),

        h2('7. Security Best Practices'),
        callout('boss', '<b>Authentication Security Checklist:</b><br/>'
                '(1) Hash passwords with bcrypt (12+ rounds) or Argon2id.<br/>'
                '(2) Use HTTPS everywhere — no exceptions in production.<br/>'
                '(3) Set <code>httpOnly</code>, <code>secure</code>, <code>sameSite</code> on cookies.<br/>'
                '(4) Implement rate limiting on auth endpoints (5 attempts/hour).<br/>'
                '(5) Use CSRF protection for form-based auth.<br/>'
                '(6) Validate and sanitize all inputs.<br/>'
                '(7) Never expose secrets in client-side code.<br/>'
                '(8) Rotate JWT secrets periodically.<br/>'
                '(9) Use short-lived access tokens + long-lived refresh tokens.')[0],

        h2('8. Your Quest: Build Auth System'),
        callout('boss', 'Build a complete auth system: (1) signup/login with bcrypt-hashed '
                'passwords; (2) JWT issuance on login; (3) authentication middleware; '
                '(4) protected routes; (5) optional OAuth provider integration (Google or GitHub).')[0],
        callout('quest', '<b>QUEST COMPLETE: Authentication Mastery</b><br/>'
                '+250 Developer XP  ·  Skill Unlocked: Security Mastery  ·  '
                'Rank: C+ → B  ·  New Title: "Gatekeeper"<br/>'
                'Your gates are now secure. The next Gate awaits: API Design.')[0],

        *references([
            ('JWT.io (JSON Web Tokens)', 'https://jwt.io/'),
            ('OWASP Authentication Cheat Sheet', 'https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html'),
            ('bcrypt.js Documentation', 'https://www.npmjs.com/package/bcrypt'),
            ('Supabase Auth Docs', 'https://supabase.com/docs/guides/auth'),
            ('OAuth 2.0 RFC 6749', 'https://datatracker.ietf.org/doc/html/rfc6749'),
            ('OWASP Password Storage Cheat Sheet', 'https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html'),
        ]),
        PageBreak(),
    ]


def chapter_09_api_design():
    """09. API Design"""
    return [
        *chapter_header(9, 'API Design',
                        'Arc 2: The Shadow Army', 'Rank: B → B+  ·  +200 XP',
                        'API Architecture'),

        callout('system',
            '"An API is a contract between your frontend and backend. Break the contract, and both '
            'sides crumble. Design it well, and your application flows like a well-coordinated army." '
            '— The Developer System')[0],
        spacer(10),

        h2('1. The Protocol — API Design Unveiled'),
        body('An Application Programming Interface (API) defines how software components '
             'communicate. In web development, "API" usually means an HTTP API — a set of endpoints '
             'that return JSON (or XML, Protocol Buffers, etc.) over HTTP. A well-designed API is '
             'consistent, predictable, versioned, and well-documented. A poorly-designed API causes '
             'endless pain for both frontend developers and external integrators.'),
        body('The two dominant API styles are <b>REST</b> (Representational State Transfer) and '
             '<b>GraphQL</b> (created by Meta in 2012, publicly released in 2015). REST is simpler '
             'and more widely adopted; GraphQL gives clients more flexibility in what data they '
             'fetch. For most applications, REST is the right default — choose GraphQL only when '
             'you have genuinely complex data-fetching needs.'),

        h2('2. REST API Principles'),
        body('REST, defined by Roy Fielding in his 2000 PhD dissertation, is an architectural '
             'style for distributed hypermedia systems. True REST has six constraints, though many '
             '"RESTful" APIs in practice only loosely follow them.'),
        *data_table(
            ['Principle', 'Description', 'Example'],
            [
                ['Stateless', 'No client context stored on server', 'Each request has all needed info (token)'],
                ['Client-Server', 'Separation of concerns', 'Frontend and backend independent'],
                ['Cacheable', 'Responses define cacheability', '<code>Cache-Control</code> headers'],
                ['Uniform Interface', 'Consistent resource naming', '<code>/api/hunters/{id}</code>'],
                ['Layered System', 'Intermediaries possible', 'Load balancers, proxies, CDNs'],
                ['Code on Demand (optional)', 'Server can ship executable code', 'JavaScript widgets'],
            ],
            col_ratios=[0.22, 0.40, 0.38],
        ),

        h2('3. HTTP Methods &amp; Status Codes'),
        body('HTTP methods (verbs) define the action; status codes communicate the result. Using '
             'them correctly is essential for a RESTful API that other developers can understand '
             'without reading your docs.'),
        *data_table(
            ['Method', 'Purpose', 'Success Code', 'Idempotent'],
            [
                ['<code>GET</code>', 'Read resource', '200 OK', 'Yes'],
                ['<code>POST</code>', 'Create resource', '201 Created', 'No'],
                ['<code>PUT</code>', 'Replace resource', '200 OK', 'Yes'],
                ['<code>PATCH</code>', 'Partial update', '200 OK', 'No'],
                ['<code>DELETE</code>', 'Remove resource', '204 No Content', 'Yes'],
            ],
            col_ratios=[0.15, 0.30, 0.30, 0.25],
        ),
        *data_table(
            ['Status Code', 'Meaning', 'When to Use'],
            [
                ['200', 'OK', 'Successful GET/PUT/PATCH'],
                ['201', 'Created', 'Resource created successfully (POST)'],
                ['204', 'No Content', 'Successful DELETE (no body returned)'],
                ['400', 'Bad Request', 'Invalid input data, malformed JSON'],
                ['401', 'Unauthorized', 'Missing or invalid auth token'],
                ['403', 'Forbidden', 'Valid auth but no permission'],
                ['404', 'Not Found', 'Resource doesn\'t exist'],
                ['409', 'Conflict', 'Duplicate resource, version conflict'],
                ['422', 'Unprocessable Entity', 'Validation failed (some APIs use 400)'],
                ['429', 'Too Many Requests', 'Rate limit exceeded'],
                ['500', 'Internal Server Error', 'Unexpected server failure'],
                ['502', 'Bad Gateway', 'Upstream service failed'],
                ['503', 'Service Unavailable', 'Maintenance, overload'],
            ],
            col_ratios=[0.15, 0.30, 0.55],
        ),

        h2('4. Request/Response Patterns'),
        body('Consistent response envelopes make client code simpler — every response has the same '
             'shape, so error handling and data extraction can be standardized. The two most common '
             'patterns are the "envelope" pattern (with <code>success</code>, <code>data</code>, '
             '<code>meta</code>) and the "bare" pattern (just the data, with HTTP status codes '
             'carrying success/error info).'),
        *code('''// Standard response envelope (success)
{
  "success": true,
  "data": {
    "id": 1,
    "name": "Sung Jin-Woo",
    "rank": "S"
  },
  "meta": {
    "page": 1,
    "total": 50,
    "perPage": 10
  }
}

// Standard error response
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Name is required",
    "details": [
      { "field": "name", "issue": "empty" }
    ]
  }
}''', 'json'),

        h2('5. API Versioning'),
        body('Versioning lets you make breaking changes without breaking existing clients. There '
             'are three common strategies: URL versioning (most popular), header versioning '
             '(cleaner URLs but harder to test), and query parameter versioning (rarely used).'),
        *code('''# URL versioning (recommended — explicit, cacheable, easy to test)
/api/v1/hunters
/api/v2/hunters

# Header versioning (cleaner URLs, but harder to test in browser)
Accept: application/vnd.myapp.v2+json

# Query parameter (rarely used — breaks HTTP caching)
/api/hunters?version=2''', 'bash'),

        h2('6. Rate Limiting &amp; Throttling'),
        body('Rate limiting protects your API from abuse — brute-force attacks, scraping, '
             'accidental DDoS from a misconfigured client. The <code>express-rate-limit</code> '
             'middleware is the standard solution for Node.js. Use stricter limits on auth '
             'endpoints (5 logins/hour) and looser limits on read endpoints (1000 req/hour).'),
        *code('''import rateLimit from "express-rate-limit";

// General limiter — 100 requests per 15 minutes per IP
const limiter = rateLimit({
  windowMs: 15 * 60 * 1000,
  max: 100,
  message: "Too many requests"
});

// Strict limiter for auth routes — 5 attempts per hour
const authLimiter = rateLimit({
  windowMs: 60 * 60 * 1000,
  max: 5,
  message: "Too many login attempts"
});

app.use("/api/", limiter);
app.use("/api/auth/login", authLimiter);''', 'javascript'),

        h2('7. Documentation with OpenAPI/Swagger'),
        body('OpenAPI (formerly Swagger) is the standard for describing REST APIs in a '
             'machine-readable format (YAML or JSON). The latest version is <b>OpenAPI 3.1.0</b> '
             '(released February 2021), which aligns with JSON Schema 2020-12. Tools like '
             'Swagger UI and Redoc render interactive documentation from your OpenAPI spec, and '
             'clients can be auto-generated for dozens of languages.'),
        *code('''// swagger.js — generate OpenAPI spec from JSDoc comments
const swaggerJsdoc = require("swagger-jsdoc");

const options = {
  definition: {
    openapi: "3.1.0",
    info: {
      title: "Hunter Registry API",
      version: "1.0.0",
      description: "Manage hunters and their shadow armies"
    },
    servers: [{ url: "https://api.example.com" }]
  },
  apis: ["./routes/*.js"]  // JSDoc comments in route files
};

const swaggerSpec = swaggerJsdoc(options);
app.use("/api-docs", swaggerUi.serve, swaggerUi.setup(swaggerSpec));''', 'javascript'),

        h2('8. GraphQL — An Alternative'),
        body('GraphQL was created by Meta (Facebook) in 2012 and publicly released in 2015. It '
             'lets clients request exactly the data they need — no more, no less — through a '
             'single endpoint. GraphQL is excellent for applications with complex data needs '
             '(mobile apps with limited bandwidth, dashboards with many views), but adds '
             'complexity in caching, authorization, and performance monitoring.'),
        *code('''# GraphQL Query — client specifies exactly what fields to fetch
query {
  hunter(id: 1) {
    name
    level
    shadows {
      name
      power
    }
  }
}

# GraphQL Mutation — modifies data
mutation {
  createHunter(name: "Jin-Woo", rank: "S") {
    id
    name
  }
}''', 'graphql'),
        *data_table(
            ['Aspect', 'REST', 'GraphQL'],
            [
                ['Endpoints', 'Multiple URLs (one per resource)', 'Single endpoint'],
                ['Data Fetching', 'Over/under-fetching common', 'Exact data requested'],
                ['Versioning', 'URL versioning needed', 'Schema evolution (deprecate fields)'],
                ['Caching', 'HTTP caching built-in', 'Needs custom caching (Apollo Client)'],
                ['Learning Curve', 'Lower', 'Higher (schema, resolvers, types)'],
                ['Tooling', 'OpenAPI, Postman', 'Apollo, Relay, GraphiQL'],
            ],
            col_ratios=[0.20, 0.40, 0.40],
        ),

        h2('9. Your Quest: Design a Production API'),
        callout('boss', 'Design a RESTful API for a hunter guild: (1) resource naming '
                '(<code>/api/v1/hunters</code>, <code>/api/v1/missions</code>); (2) proper HTTP '
                'methods and status codes; (3) pagination, filtering, sorting; (4) rate limiting '
                'middleware; (5) OpenAPI/Swagger documentation; (6) consistent error response format.')[0],
        callout('quest', '<b>QUEST COMPLETE: API Design Mastery</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: API Architecture  ·  '
                'Rank: B → B+  ·  New Title: "Protocol Master"<br/>'
                'Your APIs are now production-ready. The next Arc awaits: Demon Slayer Corps.')[0],

        *references([
            ('REST API Tutorial', 'https://restfulapi.net/'),
            ('OpenAPI Specification 3.1', 'https://spec.openapis.org/oas/v3.1.0'),
            ('MDN HTTP Status Codes', 'https://developer.mozilla.org/en-US/docs/Web/HTTP/Status'),
            ('GraphQL Official Docs', 'https://graphql.org/learn/'),
            ('express-rate-limit', 'https://www.npmjs.com/package/express-rate-limit'),
            ('Roy Fielding\'s REST Dissertation', 'https://www.ics.uci.edu/~fielding/pubs/dissertation/top.htm'),
        ]),
        PageBreak(),
    ]


def chapter_10_git():
    """10. Git & Version Control"""
    return [
        *chapter_header(10, 'Git &amp; Version Control',
                        'Arc 3: Demon Slayer Corps', 'Rank: B+ → A  ·  +200 XP',
                        'Code Archaeology'),

        callout('system',
            '"Every demon slayer keeps a record of every battle. Every developer keeps a record '
            'of every change. Git is your memory — it remembers everything, so you never lose '
            'progress." — The System')[0],
        spacer(10),

        h2('1. The Demon Slayer Corps — Git Unveiled'),
        body('Git is a distributed version control system created by <b>Linus Torvalds</b> in '
             '2005 (the same Linus Torvalds who created Linux). He wrote it in 10 days to replace '
             'BitKeeper after a licensing dispute. Today, Git is the de facto standard for version '
             'control in software development — used by 90%+ of professional developers and '
             'underpinning GitHub, GitLab, and Bitbucket.'),
        body('Version control tracks changes to files over time. It lets you revert mistakes, '
             'collaborate with others, maintain a complete history of your project, and experiment '
             'with new features in isolated branches without affecting the main codebase. Without '
             'version control, professional software development is essentially impossible at '
             'scale.'),
        *data_table(
            ['System', 'Type', 'Features'],
            [
                ['Git', 'Distributed', 'Branching, merging, speed, offline work'],
                ['SVN', 'Centralized', 'Simpler, but single point of failure'],
                ['Mercurial', 'Distributed', 'Similar to Git, simpler CLI, less popular'],
                ['Perforce', 'Centralized', 'Used in game dev for large binary assets'],
            ],
            col_ratios=[0.20, 0.20, 0.60],
        ),

        h2('2. Git Basics — Init, Add, Commit'),
        body('A Git <b>repository</b> (repo) is a directory with a hidden <code>.git/</code> '
             'folder that stores the full history. The three-stage workflow is: Working Directory '
             '→ Staging Area → Repository. You modify files in the working directory, stage them '
             'with <code>git add</code>, and commit them with <code>git commit</code>.'),
        *code('''# Initialize a new repository in the current directory
git init

# Check the status of your working directory
git status

# Stage files (add to the index)
git add index.html              # single file
git add .                       # all changes in current dir
git add src/                    # entire folder
git add -p                      # interactive staging (hunk by hunk)

# Commit with a message (use conventional commits format!)
git commit -m "feat: add hunter dashboard"
git commit -m "fix: correct level calculation"

# View commit history
git log --oneline
git log --graph --oneline --all
git log --author="Jin-Woo" --since="2 weeks ago"''', 'bash'),

        h2('3. Branching — Parallel Worlds'),
        body('Every branch is a parallel timeline. On one branch, you fight the demon. On another, '
             'you train. Git lets you exist in both timelines and choose which one becomes reality. '
             'Branching is Git\'s killer feature — it makes experimentation cheap and collaboration '
             'possible.'),
        *code('''# List branches
git branch                      # local branches
git branch -a                   # include remote branches

# Create a new branch
git branch feature/hunter-profile

# Switch to a branch (modern syntax)
git switch feature/hunter-profile
# Or use the legacy command (still works)
git checkout feature/hunter-profile

# Create AND switch in one command
git switch -c feature/shadow-army
git checkout -b feature/shadow-army   # legacy

# Delete a branch (after merge)
git branch -d feature/old-feature
# Force-delete an unmerged branch (use with caution!)
git branch -D feature/abandoned''', 'bash'),

        h2('4. Merging &amp; Conflict Resolution'),
        body('Merging combines changes from one branch into another. Most merges are fast-forward '
             '(no divergence) or automatic (Git can figure out how to combine changes). Conflicts '
             'happen when the same lines were changed in both branches — Git cannot decide which '
             'version wins, so a human must resolve the conflict.'),
        *code('''# Merge a feature branch into main
git switch main
git merge feature/hunter-profile

# When conflicts occur, Git marks them in the files:
# <<<<<<< HEAD
# your changes (current branch)
# =======
# incoming changes (branch being merged)
# >>>>>>> feature/hunter-profile

# Steps to resolve:
# 1. Open conflicted files in your editor
# 2. Edit to keep the desired version (or combine both)
# 3. Remove the conflict markers (<<<<<<<, =======, >>>>>>>)
# 4. Stage the resolved files
git add .

# 5. Complete the merge
git commit -m "merge: integrate hunter-profile feature"

# Abort a messy merge and start over
git merge --abort''', 'bash'),

        h2('5. GitHub — The Cloud Repository'),
        body('GitHub (acquired by Microsoft in 2018 for $7.5B) is the most popular Git hosting '
             'service, with 100M+ developers and 420M+ repositories. Alternatives include GitLab '
             '(self-hostable, popular in enterprise), Bitbucket (Atlassian), and Gitea (lightweight, '
             'self-hosted). All provide remote Git storage plus collaboration features like pull '
             'requests, issues, and CI/CD.'),
        *code('''# Connect a local repo to a remote (GitHub/GitLab/etc.)
git remote add origin https://github.com/user/repo.git

# Push to remote (first push: -u sets upstream tracking)
git push -u origin main

# Pull from remote (fetch + merge)
git pull origin main

# Clone an existing remote repo to your machine
git clone https://github.com/user/repo.git
git clone git@github.com:user/repo.git   # SSH (better for daily use)

# Fetch (download remote changes without merging)
git fetch origin
git fetch --all --prune   # fetch all, delete dead branches''', 'bash'),

        h2('6. Pull Requests &amp; Code Review'),
        body('A Pull Request (PR) on GitHub / Merge Request (MR) on GitLab is how you propose '
             'changes from a feature branch to the main branch. PRs enable code review, discussion, '
             'automated testing, and approval workflows before code lands in production. A '
             'well-run PR process is the difference between a healthy codebase and a chaotic one.'),
        body('PR best practices: keep PRs small (under 400 lines if possible), write a clear '
             'description explaining <i>why</i> the change was made (not just <i>what</i> '
             'changed), include screenshots for UI changes, link related issues, and respond '
             'gracefully to review feedback. Reviewers should focus on correctness, readability, '
             'test coverage, and architectural fit — not personal style preferences.'),

        h2('7. Git Best Practices'),
        callout('boss', '<b>Git Workflow Rules:</b><br/>'
                '(1) Never commit directly to <code>main</code> — always use feature branches.<br/>'
                '(2) Write meaningful commit messages (Conventional Commits format).<br/>'
                '(3) Keep commits small and focused (one logical change per commit).<br/>'
                '(4) Use <code>.gitignore</code> for <code>node_modules</code>, <code>.env</code>, '
                'build files.<br/>'
                '(5) Pull before push, resolve conflicts locally.<br/>'
                '(6) Use feature branches for all new work (<code>feature/</code>, <code>fix/</code>, '
                '<code>chore/</code> prefixes).<br/>'
                '(7) Squash-merge small feature branches; merge-commit long-lived ones.')[0],
        h4('Conventional Commits'),
        body('Conventional Commits is a specification for commit messages that enables automatic '
             'changelog generation and semantic versioning. The format is '
             '<code>type(scope): description</code>.'),
        *code('''feat: add hunter profile page
fix: correct level calculation in XP formula
docs: update API documentation for v2
style: format CSS with Prettier
refactor: extract HunterCard into separate component
test: add unit tests for authentication middleware
chore: bump dependencies to latest patch versions
perf: optimize database query for hunter list
ci: add GitHub Actions workflow for deploy
build: update webpack config for production''', 'bash'),

        h2('8. Your Quest: Set Up a Professional Workflow'),
        callout('boss', 'Set up a professional Git workflow: (1) create a GitHub repository; '
                '(2) clone it locally; (3) create a feature branch; (4) make changes with '
                'conventional commits; (5) push and open a pull request; (6) review and merge.')[0],
        callout('quest', '<b>QUEST COMPLETE: Version Control Mastery</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Code Archaeology  ·  '
                'Rank: B+ → A  ·  New Title: "Time Walker"<br/>'
                'You can now travel through code history. The next Gate awaits: Docker.')[0],

        *references([
            ('Git Official Documentation', 'https://git-scm.com/doc'),
            ('GitHub Docs', 'https://docs.github.com/'),
            ('Pro Git Book (free)', 'https://git-scm.com/book/'),
            ('Conventional Commits', 'https://www.conventionalcommits.org/'),
            ('Atlassian Git Tutorial', 'https://www.atlassian.com/git/tutorials'),
            ('Learn Git Branching (interactive)', 'https://learngitbranching.js.org/'),
        ]),
        PageBreak(),
    ]
