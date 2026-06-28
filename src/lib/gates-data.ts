/**
 * THE DEVELOPER SYSTEM — Game Data
 * All 46 gates (chapters) across 7 arcs.
 * Each gate has: title, arc, rank info, XP, skill, intro, key concepts, code sample, quiz.
 */

export type QuizQuestion = {
  question: string;
  options: string[];
  correct: number; // index into options
  explanation: string;
};

export type Gate = {
  id: number;
  arc: number;
  arcName: string;
  arcColor: string;
  title: string;
  rankFrom: string;
  rankTo: string;
  xp: number;
  skill: string;
  titleUnlocked: string;
  intro: string;           // "System Says" quote
  questDescription: string;
  concepts: { heading: string; body: string }[];
  codeSample: { language: string; code: string };
  quiz: QuizQuestion[];
};

export const ARCS = [
  { num: 1, name: 'The Awakening',       color: '#a78bfa', subtitle: 'HTML, CSS, JS, React, Next.js, TypeScript' },
  { num: 2, name: 'The Shadow Army',     color: '#c084fc', subtitle: 'Node, DBs, Auth, API Design' },
  { num: 3, name: 'Demon Slayer Corps',  color: '#f472b6', subtitle: 'Git, Docker, Linux, Network, Cloudflare' },
  { num: 4, name: 'The Monarchs',        color: '#fb923c', subtitle: 'Python, OOP, DSA, Patterns, System Design' },
  { num: 5, name: 'Jujutsu Corps',       color: '#22d3ee', subtitle: 'Testing, CI/CD, K8s, Terraform, Monitoring' },
  { num: 6, name: 'Kaiju Defense',       color: '#ef4444', subtitle: 'MQ, gRPC, Serverless, Microservices, Security' },
  { num: 7, name: 'Shadow Throne',       color: '#fbbf24', subtitle: 'AI/ML, Mobile, Automation, Agile, Capstone' },
] as const;

export const GATES: Gate[] = [
  // ─── ARC 1: THE AWAKENING ─────────────────────────────────────────────
  {
    id: 1, arc: 1, arcName: 'The Awakening', arcColor: '#a78bfa',
    title: 'HTML & CSS Fundamentals',
    rankFrom: 'F', rankTo: 'F+', xp: 100, skill: 'Frontend Foundations',
    titleUnlocked: 'The Awakened',
    intro: 'You woke up one day and the world looked different. Code wasn\'t just text anymore. It was power. Every HTML tag was a bone. Every CSS property was skin. The System had appeared.',
    questDescription: 'Build your first webpage. Learn the skeleton (HTML), the skin (CSS), the box model, Flexbox, Grid, and responsive design.',
    concepts: [
      { heading: 'HTML = Skeleton', body: 'HyperText Markup Language. Not a programming language — a markup language that tells the browser what each piece of content IS (heading, paragraph, image, link). Modern HTML is a living standard maintained by WHATWG (no more version numbers).' },
      { heading: 'Semantic HTML', body: 'Use <header>, <nav>, <main>, <article>, <section>, <aside>, <footer> instead of <div> everywhere. Improves accessibility, SEO, and code readability — costs nothing.' },
      { heading: 'CSS Box Model', body: 'Every element is a box with 4 layers: Content → Padding → Border → Margin. Always set `box-sizing: border-box` so width includes padding and border.' },
      { heading: 'Flexbox & Grid', body: 'Flexbox = 1D layout (row OR column). Grid = 2D layout (rows AND columns). Use Flexbox for navbars and card rows; Grid for page layouts and dashboards.' },
      { heading: 'Mobile-First Responsive', body: 'Write base CSS for the smallest screen, then add `min-width` media queries for larger screens. Forces you to prioritize content.' },
    ],
    codeSample: {
      language: 'css',
      code: `/* Universal reset — top of every CSS file */
*, *::before, *::after {
  box-sizing: border-box;
}

/* Flexbox center */
.container {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 1rem;
}

/* Responsive Grid (no media queries!) */
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 1rem;
}`,
    },
    quiz: [
      {
        question: 'What does HTML stand for?',
        options: ['Hyper Tool Multi Language', 'HyperText Markup Language', 'High Tech Modern Language', 'Home Tool Markup Language'],
        correct: 1,
        explanation: 'HTML = HyperText Markup Language. It\'s a markup language, not a programming language.',
      },
      {
        question: 'Which CSS property makes width include padding and border?',
        options: ['box-model: include', 'box-sizing: border-box', 'width: full', 'padding: inclusive'],
        correct: 1,
        explanation: '`box-sizing: border-box` is the universal reset that makes layouts predictable.',
      },
      {
        question: 'When should you use CSS Grid over Flexbox?',
        options: ['Always — Grid is newer', 'For 2D layouts (rows AND columns)', 'For single-row navbars', 'Never — Flexbox is better'],
        correct: 1,
        explanation: 'Flexbox is 1D (row OR column). Grid is 2D (rows AND columns simultaneously).',
      },
    ],
  },
  {
    id: 2, arc: 1, arcName: 'The Awakening', arcColor: '#a78bfa',
    title: 'JavaScript Fundamentals',
    rankFrom: 'F+', rankTo: 'E', xp: 150, skill: 'Dynamic Programming',
    titleUnlocked: 'The Blood Weaver',
    intro: 'HTML gives the body. CSS gives the skin. But JavaScript? JavaScript gives the soul. Without it, your website is just a statue — beautiful, but lifeless.',
    questDescription: 'Master variables, data types, functions, DOM manipulation, events, async/await, and ES6+ features.',
    concepts: [
      { heading: 'Created by Brendan Eich', body: 'JavaScript was created by Brendan Eich at Netscape in May 1995 — he wrote the first prototype in 10 days. Standardized as ECMAScript (ECMA-262) by TC39. ES2015 (ES6) was the biggest update.' },
      { heading: '8 Data Types', body: '7 primitives (String, Number, Boolean, null, undefined, Symbol, BigInt) + 1 structural (Object). Arrays, Functions, Dates are all subtypes of Object.' },
      { heading: 'let vs const vs var', body: 'Default to `const`. Use `let` when value changes. Never use `var` in modern code (it\'s function-scoped, not block-scoped, and hoists weirdly).' },
      { heading: 'Array Methods', body: 'map() transforms, filter() selects, reduce() combines, find() gets first match, forEach() iterates. These are the backbone of modern JS data manipulation.' },
      { heading: 'async/await', body: 'Syntactic sugar over Promises. Makes async code read like synchronous code. Always wrap in try/catch — unhandled rejections crash Node.js apps.' },
    ],
    codeSample: {
      language: 'javascript',
      code: `// Arrow function with array methods
const totals = hunters
  .filter(h => h.rank === "S")
  .map(h => h.level)
  .reduce((sum, level) => sum + level, 0);

// async/await with error handling
async function getHunter(id) {
  try {
    const res = await fetch(\`/api/hunters/\${id}\`);
    return await res.json();
  } catch (err) {
    console.error("Failed:", err);
    return null;
  }
}`,
    },
    quiz: [
      {
        question: 'Who created JavaScript and in what year?',
        options: ['Guido van Rossum, 1991', 'Brendan Eich, 1995', 'James Gosling, 1995', 'Linus Torvalds, 2005'],
        correct: 1,
        explanation: 'Brendan Eich created JavaScript at Netscape in May 1995, writing the first prototype in just 10 days.',
      },
      {
        question: 'How many primitive data types does JavaScript have?',
        options: ['5', '6', '7', '8'],
        correct: 2,
        explanation: '7 primitives: String, Number, Boolean, null, undefined, Symbol, BigInt. Plus Object as the structural type.',
      },
      {
        question: 'Which keyword should you use by default in modern JavaScript?',
        options: ['var', 'let', 'const', 'static'],
        correct: 2,
        explanation: 'Default to `const`. Use `let` only when the value will change. Never use `var` in modern code.',
      },
    ],
  },
  {
    id: 3, arc: 1, arcName: 'The Awakening', arcColor: '#a78bfa',
    title: 'React Fundamentals',
    rankFrom: 'E', rankTo: 'D', xp: 200, skill: 'Component Architecture',
    titleUnlocked: 'Shadow Summoner',
    intro: 'You have mastered HTML, CSS, and JavaScript. Now it is time to summon your first companion. React is not just a library — it is a contract between you and the UI. When state changes, React rebuilds reality.',
    questDescription: 'Learn JSX, components, props, state (useState), effects (useEffect), events, conditional rendering, and lists with keys.',
    concepts: [
      { heading: 'Created by Meta (2013)', body: 'React was created by Jordan Walke at Facebook, open-sourced in May 2013. It popularized component-based architecture and the Virtual DOM.' },
      { heading: 'JSX = HTML in JS', body: 'Syntax extension that compiles to React.createElement() calls. Rules: single root element, all tags must close, use className not class, JS expressions in {}.' },
      { heading: 'Props vs State', body: 'Props are read-only data passed parent → child. State is data owned by a component that changes over time (useState hook). When state changes, React re-renders.' },
      { heading: 'useEffect', body: 'Performs side effects (API calls, subscriptions, timers). Dependency array: [] = run once, [val] = run when val changes, no array = run every render.' },
      { heading: 'Lists & Keys', body: 'When rendering lists, use a stable `key` prop (data ID, never array index). Keys help React identify which items changed, added, or removed.' },
    ],
    codeSample: {
      language: 'tsx',
      code: `import { useState, useEffect } from "react";

function HunterCard({ name, level, rank }) {
  const [count, setCount] = useState(0);
  return (
    <div className="card">
      <h2>{name}</h2>
      <p>Level: {level} | {rank}-Rank</p>
      <button onClick={() => setCount(c => c + 1)}>
        Attacks: {count}
      </button>
    </div>
  );
}`,
    },
    quiz: [
      {
        question: 'When was React open-sourced and by whom?',
        options: ['Google, 2010', 'Meta (Facebook), 2013', 'Microsoft, 2015', 'Twitter, 2012'],
        correct: 1,
        explanation: 'React was created by Jordan Walke at Facebook/Meta and open-sourced in May 2013.',
      },
      {
        question: 'What\'s the difference between props and state?',
        options: ['They\'re the same', 'Props are read-only from parent; state is owned by component', 'State comes from parent; props are local', 'Props change; state doesn\'t'],
        correct: 1,
        explanation: 'Props flow parent → child and are read-only. State is internal to the component and changes over time via setState.',
      },
      {
        question: 'What should you use as a key when rendering a list?',
        options: ['Array index', 'A stable unique ID from your data', 'Random number', 'The item name'],
        correct: 1,
        explanation: 'Use stable unique IDs from your data. Array indices break when items are reordered or inserted.',
      },
    ],
  },
  {
    id: 4, arc: 1, arcName: 'The Awakening', arcColor: '#a78bfa',
    title: 'Next.js Full Stack',
    rankFrom: 'D', rankTo: 'C', xp: 250, skill: 'Full-Stack React',
    titleUnlocked: 'Shadow Monarch',
    intro: 'React gave you the power to summon shadows. Next.js gives you the throne from which to command them. Server and client, frontend and backend — all under one roof.',
    questDescription: 'Master SSR/SSG/ISR, the App Router, Server vs Client Components, API routes, middleware, and deployment to Vercel.',
    concepts: [
      { heading: 'Created by Vercel', body: 'Next.js is a React framework by Vercel. The App Router (introduced in Next.js 13, Oct 2022) is the modern way to build Next.js apps.' },
      { heading: '4 Rendering Strategies', body: 'CSR (client-side), SSR (server-side per request), SSG (static at build), ISR (revalidate every N seconds). Mix them within a single app.' },
      { heading: 'Server vs Client Components', body: 'Server Components (default) can access DB/files but no hooks. Client Components (`"use client"`) have hooks/interactivity but ship to browser.' },
      { heading: 'File-Based Routing', body: 'app/page.tsx = home. app/about/page.tsx = /about. app/blog/[slug]/page.tsx = dynamic. Folders = route segments.' },
      { heading: 'API Routes', body: 'Backend endpoints live in app/api/*/route.ts. Export GET, POST, PUT, DELETE handlers. No separate backend server needed.' },
    ],
    codeSample: {
      language: 'tsx',
      code: `// app/hunters/page.tsx — Server Component (default)
export default async function Hunters() {
  const hunters = await db.hunter.findMany();
  return (
    <ul>
      {hunters.map(h => <li key={h.id}>{h.name}</li>)}
    </ul>
  );
}

// app/hunters/[id]/page.tsx — Dynamic route
export default async function Hunter({ params }) {
  const hunter = await db.hunter.findUnique({
    where: { id: Number(params.id) }
  });
  return <HunterDetail hunter={hunter} />;
}`,
    },
    quiz: [
      {
        question: 'When was the Next.js App Router introduced?',
        options: ['Next.js 10 (2020)', 'Next.js 12 (2021)', 'Next.js 13 (October 2022)', 'Next.js 15 (2024)'],
        correct: 2,
        explanation: 'App Router was introduced in Next.js 13, released October 2022. It uses the app/ directory and supports React Server Components.',
      },
      {
        question: 'Which directive makes a component a Client Component?',
        options: ['"use server"', '"use client"', '"client-side"', '"isomorphic"'],
        correct: 1,
        explanation: 'Add "use client" at the top of a file to make it a Client Component that can use hooks and interactivity.',
      },
      {
        question: 'What does ISR stand for?',
        options: ['Instant Server Rendering', 'Incremental Static Regeneration', 'Internal State Refresh', 'Integrated Service Route'],
        correct: 1,
        explanation: 'ISR = Incremental Static Regeneration. Pages regenerate in the background after a set interval (e.g., revalidate: 60).',
      },
    ],
  },
  {
    id: 5, arc: 1, arcName: 'The Awakening', arcColor: '#a78bfa',
    title: 'TypeScript Fundamentals',
    rankFrom: 'D', rankTo: 'C', xp: 300, skill: 'Type Safety',
    titleUnlocked: 'The Typed',
    intro: 'JavaScript is powerful, but unchecked power leads to chaos. TypeScript is the System\'s language — it gives structure to chaos, type safety to flexibility, and predictability to the unpredictable.',
    questDescription: 'Master basic types, interfaces, generics, union/intersection types, type narrowing, and utility types.',
    concepts: [
      { heading: 'By Microsoft (2012)', body: 'TypeScript was created by Microsoft, led by Anders Hejlsberg (designer of C#). Released October 2012. Strict syntactical superset of JavaScript — every valid JS file is valid TS.' },
      { heading: 'Interfaces vs Type Aliases', body: 'Use interfaces for object shapes (can be extended/merged). Use type aliases for unions, intersections, and complex compositions.' },
      { heading: 'Generics', body: 'Like adaptive weapons — write one function, works with any type while preserving type safety. <T> is a type parameter.' },
      { heading: 'Utility Types', body: 'Partial<T> (all optional), Pick<T,K> (subset), Omit<T,K> (exclude), Record<K,V> (map). Built-in tools that reduce boilerplate.' },
      { heading: 'Avoid `any`', body: 'The `any` type disables type checking entirely. Use `unknown` for truly unknown types and narrow with type guards. Enable "strict": true in tsconfig.' },
    ],
    codeSample: {
      language: 'typescript',
      code: `interface Hunter {
  name: string;
  level: number;
  rank: "F" | "E" | "D" | "C" | "B" | "A" | "S";
  skills?: string[];
}

// Generic with constraint
function getProperty<T, K extends keyof T>(obj: T, key: K): T[K] {
  return obj[key];
}

// Utility types
type HunterPreview = Pick<Hunter, "name" | "rank">;
type CreateHunter  = Omit<Hunter, "id">;
type HunterUpdate  = Partial<Hunter>;`,
    },
    quiz: [
      {
        question: 'Who led the TypeScript team at Microsoft?',
        options: ['Anders Hejlsberg', 'Scott Guthrie', 'Steve Ballmer', 'Satya Nadella'],
        correct: 0,
        explanation: 'Anders Hejlsberg, also the designer of C# and Turbo Pascal, led TypeScript\'s design at Microsoft.',
      },
      {
        question: 'What does `Partial<T>` do?',
        options: ['Removes all properties', 'Makes all properties optional', 'Makes all properties readonly', 'Converts to array'],
        correct: 1,
        explanation: 'Partial<T> makes every property of T optional. Useful for update operations where only some fields change.',
      },
      {
        question: 'Why should you avoid the `any` type?',
        options: ['It\'s slow at runtime', 'It disables type checking entirely', 'It\'s deprecated', 'It only works in strict mode'],
        correct: 1,
        explanation: '`any` opts out of type checking. Use `unknown` and narrow with type guards for genuinely unknown values.',
      },
    ],
  },

  // ─── ARC 2: THE SHADOW ARMY ───────────────────────────────────────────
  {
    id: 6, arc: 2, arcName: 'The Shadow Army', arcColor: '#c084fc',
    title: 'Node.js Backend',
    rankFrom: 'C', rankTo: 'C+', xp: 200, skill: 'Server-Side Mastery',
    titleUnlocked: 'Army Commander',
    intro: 'Frontend is the face of your application. Backend is the brain. Node.js lets you run JavaScript on the server — the same language you already know, now commanding databases, APIs, and servers.',
    questDescription: 'Build REST APIs with Express, use middleware, handle async errors, work with the file system, and understand the event loop.',
    concepts: [
      { heading: 'Created by Ryan Dahl (2009)', body: 'Node.js was created by Ryan Dahl in 2009, built on Chrome\'s V8 engine. He later created Deno (2018) to address Node\'s regrets. Node is single-threaded with an event loop.' },
      { heading: 'NPM = 3M+ packages', body: 'World\'s largest package registry. Use `npm install` for deps, `npm ci` for reproducible installs (CI), `npm run` for scripts defined in package.json.' },
      { heading: 'Express.js', body: 'Most popular Node web framework. Minimal, flexible. Use Router for modular routes, middleware for cross-cutting concerns (auth, logging, error handling).' },
      { heading: 'Event Loop', body: 'Single-threaded but non-blocking. Phases: timers → pending callbacks → poll → check → close. Heavy CPU work blocks the loop — use worker_threads.' },
      { heading: 'ES Modules', body: 'Modern `import`/`export` syntax (set "type": "module" in package.json). CommonJS (`require`) is legacy but still works.' },
    ],
    codeSample: {
      language: 'javascript',
      code: `import express from "express";

const app = express();
app.use(express.json());

// Modular router
const hunterRouter = express.Router();
hunterRouter.get("/",    listHunters);
hunterRouter.post("/",   createHunter);
hunterRouter.get("/:id", getHunter);
app.use("/api/hunters", hunterRouter);

// Async error wrapper
const wrap = fn => (req, res, next) =>
  Promise.resolve(fn(req, res, next)).catch(next);

app.get("/async", wrap(async (req, res) => {
  const data = await db.query("SELECT * FROM hunters");
  res.json(data);
}));`,
    },
    quiz: [
      {
        question: 'Who created Node.js and in what year?',
        options: ['Ryan Dahl, 2009', 'Brendan Eich, 1995', 'Linus Torvalds, 2005', 'Isaac Schlueter, 2010'],
        correct: 0,
        explanation: 'Ryan Dahl created Node.js in 2009, built on Chrome\'s V8 JavaScript engine.',
      },
      {
        question: 'What does the Node.js event loop do?',
        options: ['Creates new threads for every request', 'Handles async callbacks on a single thread', 'Manages garbage collection only', 'Compiles JavaScript to machine code'],
        correct: 1,
        explanation: 'Node is single-threaded. The event loop handles async operations via callbacks/Promises without blocking.',
      },
      {
        question: 'What does `npm ci` do differently from `npm install`?',
        options: ['Installs only critical packages', 'Faster, reproducible install from lockfile', 'Cleans the cache first', 'Installs globally'],
        correct: 1,
        explanation: '`npm ci` does a clean install from package-lock.json — faster and reproducible. Ideal for CI/CD pipelines.',
      },
    ],
  },
  {
    id: 7, arc: 2, arcName: 'The Shadow Army', arcColor: '#c084fc',
    title: 'Databases',
    rankFrom: 'C+', rankTo: 'B', xp: 200, skill: 'Data Architecture',
    titleUnlocked: 'Memory Keeper',
    intro: 'Every battle must be remembered. Every hunter, every shadow soldier, every quest — they all live in the database. Without memory, power is meaningless.',
    questDescription: 'Master SQL vs NoSQL, PostgreSQL, MongoDB, Prisma ORM, Redis caching, indexing, and ACID compliance.',
    concepts: [
      { heading: 'SQL vs NoSQL', body: 'SQL (PostgreSQL, MySQL): fixed schema, ACID, complex JOINs, vertical scaling. NoSQL (MongoDB, Redis): flexible schema, horizontal scaling, eventual consistency. Often both are used together.' },
      { heading: 'PostgreSQL', body: 'World\'s most advanced open-source RDBMS, since 1996. Supports JSON columns, full-text search, geospatial (PostGIS), ML (pgvector). The default choice for new apps.' },
      { heading: 'Prisma ORM', body: 'Modern TypeScript ORM. Generates type-safe query builders from schema.prisma file. Supports PostgreSQL, MySQL, SQLite, MongoDB, SQL Server.' },
      { heading: 'Redis Caching', body: 'In-memory key-value store, sub-millisecond latency. Patterns: cache-aside (check cache, miss → fetch DB, populate), write-through, write-behind. Use for sessions, rate limiting, hot data.' },
      { heading: 'ACID', body: 'Atomicity (all or nothing), Consistency (valid state), Isolation (concurrent tx don\'t interfere), Durability (committed = permanent). Traditional RDBMS guarantees all four.' },
    ],
    codeSample: {
      language: 'typescript',
      code: `// schema.prisma
model Hunter {
  id        Int      @id @default(autoincrement())
  name      String
  level     Int      @default(1)
  rank      String
  shadows   Shadow[]
  createdAt DateTime @default(now())
}

// Type-safe query
const hunter = await prisma.hunter.findUnique({
  where: { id: 1 },
  include: { shadows: true }
});

// Redis cache-aside
async function getHunter(id) {
  const cached = await redis.get(\`hunter:\${id}\`);
  if (cached) return JSON.parse(cached);
  const hunter = await prisma.hunter.findUnique({ where: { id } });
  await redis.set(\`hunter:\${id}\`, JSON.stringify(hunter), "EX", 3600);
  return hunter;
}`,
    },
    quiz: [
      {
        question: 'Which database is best for flexible schema and horizontal scaling?',
        options: ['PostgreSQL', 'MongoDB', 'MySQL', 'SQLite'],
        correct: 1,
        explanation: 'MongoDB (NoSQL document store) has flexible schema and scales horizontally. PostgreSQL has fixed schema and scales vertically.',
      },
      {
        question: 'What does ACID stand for in database transactions?',
        options: ['Atomic, Consistent, Isolated, Durable', 'Async, Cached, Indexed, Distributed', 'Auto, Commit, Iterate, Delete', 'Available, Consistent, Idempotent, Distributed'],
        correct: 0,
        explanation: 'ACID = Atomicity, Consistency, Isolation, Durability. Guarantees for reliable database transactions.',
      },
      {
        question: 'What is the cache-aside pattern?',
        options: ['Write to cache before DB', 'Check cache first, on miss fetch DB and populate cache', 'Cache everything automatically', 'Use cache only for writes'],
        correct: 1,
        explanation: 'Cache-aside: app checks cache first. On miss, fetches from DB, writes to cache, returns. Most common caching strategy.',
      },
    ],
  },
  {
    id: 8, arc: 2, arcName: 'The Shadow Army', arcColor: '#c084fc',
    title: 'Authentication',
    rankFrom: 'C+', rankTo: 'B', xp: 250, skill: 'Security Mastery',
    titleUnlocked: 'Gatekeeper',
    intro: 'Every shadow army needs a gatekeeper. Authentication is the lock on your front door. Without it, anyone can walk in and steal your power.',
    questDescription: 'Learn auth vs authz, password hashing (bcrypt/Argon2id), JWT, OAuth 2.0, session auth, and security best practices.',
    concepts: [
      { heading: 'Auth vs Authz', body: 'Authentication = "Who are you?" (login). Authorization = "What can you do?" (permissions). Both are required for security.' },
      { heading: 'Password Hashing', body: 'NEVER store plain-text passwords. Use bcrypt (12+ rounds) or Argon2id (OWASP\'s 2022 recommendation, PHC winner). Both are slow to brute-force.' },
      { heading: 'JWT (RFC 7519)', body: 'JSON Web Token = Header.Payload.Signature. Stateless: server doesn\'t need to look up token. Payload is base64-encoded (NOT encrypted) — never put secrets in JWT.' },
      { heading: 'OAuth 2.0 (RFC 6749)', body: 'Delegated authorization. User logs in to provider (Google, GitHub), provider gives your app access token. OAuth 2.1 (draft) deprecates insecure flows.' },
      { heading: 'Session vs JWT', body: 'Sessions: server-side (Redis), easy revocation, needs shared store. JWT: client-side, stateless, hard to revoke. Use sessions for traditional web apps, JWT for APIs/SPAs.' },
    ],
    codeSample: {
      language: 'javascript',
      code: `import bcrypt from "bcrypt";
import jwt from "jsonwebtoken";

// Hash password (Argon2id preferred for new systems)
const hash = await bcrypt.hash(password, 12);

// Verify password
const valid = await bcrypt.compare(password, hash);

// Sign JWT (short-lived access token)
const token = jwt.sign(
  { userId: user.id, role: user.role },
  process.env.JWT_SECRET,
  { expiresIn: "15m" }
);

// Auth middleware
function auth(req, res, next) {
  const token = req.headers.authorization?.split(" ")[1];
  if (!token) return res.status(401).json({ error: "No token" });
  try {
    req.user = jwt.verify(token, process.env.JWT_SECRET);
    next();
  } catch {
    res.status(403).json({ error: "Invalid token" });
  }
}`,
    },
    quiz: [
      {
        question: 'What\'s the difference between authentication and authorization?',
        options: ['They\'re the same thing', 'Auth = who you are; Authz = what you can do', 'Auth = permissions; Authz = identity', 'Auth is server-side; Authz is client-side'],
        correct: 1,
        explanation: 'Authentication verifies identity (who are you?). Authorization determines permissions (what can you do?).',
      },
      {
        question: 'Which password hashing algorithm does OWASP recommend (2022+)?',
        options: ['MD5', 'SHA-256', 'Argon2id', 'bcrypt with 4 rounds'],
        correct: 2,
        explanation: 'OWASP recommends Argon2id (PHC winner 2015) for new systems. bcrypt with 12+ rounds is still acceptable.',
      },
      {
        question: 'Why should you NEVER put secrets in a JWT payload?',
        options: ['It\'s too large', 'Payload is base64-encoded, not encrypted — anyone can read it', 'It slows down verification', 'JWTs don\'t support payloads'],
        correct: 1,
        explanation: 'JWT payloads are base64-encoded (readable by anyone who intercepts the token). Only the signature is cryptographic. Use JWE for encrypted tokens.',
      },
    ],
  },
  {
    id: 9, arc: 2, arcName: 'The Shadow Army', arcColor: '#c084fc',
    title: 'API Design',
    rankFrom: 'B', rankTo: 'B+', xp: 200, skill: 'API Architecture',
    titleUnlocked: 'Protocol Master',
    intro: 'An API is a contract between your frontend and backend. Break the contract, and both sides crumble. Design it well, and your application flows like a well-coordinated army.',
    questDescription: 'Master REST principles, HTTP methods, status codes, versioning, rate limiting, OpenAPI/Swagger, and GraphQL.',
    concepts: [
      { heading: 'REST Principles', body: 'Stateless, client-server, cacheable, uniform interface, layered system. Defined by Roy Fielding in 2000 PhD dissertation.' },
      { heading: 'HTTP Methods', body: 'GET (read, 200), POST (create, 201), PUT (replace, 200), PATCH (partial update, 200), DELETE (remove, 204). GET/PUT/DELETE are idempotent.' },
      { heading: 'Status Codes', body: '2xx success, 3xx redirect, 4xx client error (400 bad, 401 unauth, 403 forbidden, 404 not found, 429 rate limit), 5xx server error.' },
      { heading: 'API Versioning', body: 'URL versioning (/api/v1/) is most common and cacheable. Header versioning is cleaner but harder to test. Always version breaking changes.' },
      { heading: 'OpenAPI 3.1', body: 'Standard for describing REST APIs (formerly Swagger). Auto-generates interactive docs (Swagger UI, Redoc) and client SDKs. Latest: 3.1.0 (Feb 2021).' },
    ],
    codeSample: {
      language: 'javascript',
      code: `// Standard response envelope
{
  "success": true,
  "data": { "id": 1, "name": "Jin-Woo" },
  "meta": { "page": 1, "total": 50 }
}

// Rate limiting with express-rate-limit
import rateLimit from "express-rate-limit";

const limiter = rateLimit({
  windowMs: 15 * 60 * 1000,  // 15 min
  max: 100,                   // 100 req per IP
  message: "Too many requests"
});
app.use("/api/", limiter);

// Strict limiter for auth
const authLimit = rateLimit({
  windowMs: 60 * 60 * 1000,  // 1 hour
  max: 5                      // 5 attempts
});
app.use("/api/auth/login", authLimit);`,
    },
    quiz: [
      {
        question: 'Which HTTP method is NOT idempotent?',
        options: ['GET', 'PUT', 'DELETE', 'POST'],
        correct: 3,
        explanation: 'POST is not idempotent — repeating it creates multiple resources. GET, PUT, DELETE are idempotent (same result no matter how many times).',
      },
      {
        question: 'What HTTP status code means "Rate Limit Exceeded"?',
        options: ['401', '403', '404', '429'],
        correct: 3,
        explanation: '429 Too Many Requests. Include Retry-After header to tell clients when to try again.',
      },
      {
        question: 'What is the latest OpenAPI Specification version (as of 2024)?',
        options: ['2.0 (Swagger)', '3.0', '3.1.0', '4.0'],
        correct: 2,
        explanation: 'OpenAPI 3.1.0 was released February 2021, aligned with JSON Schema 2020-12.',
      },
    ],
  },

  // ─── ARC 3: DEMON SLAYER CORPS ───────────────────────────────────────
  {
    id: 10, arc: 3, arcName: 'Demon Slayer Corps', arcColor: '#f472b6',
    title: 'Git & Version Control',
    rankFrom: 'B+', rankTo: 'A', xp: 200, skill: 'Code Archaeology',
    titleUnlocked: 'Time Walker',
    intro: 'Every demon slayer keeps a record of every battle. Every developer keeps a record of every change. Git is your memory — it remembers everything, so you never lose progress.',
    questDescription: 'Learn Git basics (init, add, commit), branching, merging, conflict resolution, GitHub, pull requests, and conventional commits.',
    concepts: [
      { heading: 'Created by Linus Torvalds (2005)', body: 'Git was created by Linus Torvalds (also creator of Linux) in 2005, in 10 days, to replace BitKeeper after a licensing dispute. Distributed VCS — every clone has full history.' },
      { heading: 'Three-Stage Workflow', body: 'Working Directory → Staging Area (git add) → Repository (git commit). Staging lets you craft clean, focused commits.' },
      { heading: 'Branching', body: 'Branches are parallel timelines. `git switch -c feature/x` creates and switches. Never commit directly to main — use feature branches.' },
      { heading: 'Conventional Commits', body: 'Format: `type(scope): description`. Types: feat, fix, docs, style, refactor, test, chore, perf, ci, build. Enables auto-changelog generation.' },
      { heading: 'Pull Requests', body: 'Propose changes from feature branch to main. Enable code review, automated testing, approval workflows. Keep PRs small (<400 lines) with clear descriptions.' },
    ],
    codeSample: {
      language: 'bash',
      code: `# Initialize and first commit
git init
git add .
git commit -m "feat: initial commit"

# Feature branch workflow
git switch -c feature/hunter-profile
# ... make changes ...
git add .
git commit -m "feat: add hunter profile page"
git push -u origin feature/hunter-profile

# Open PR on GitHub → review → merge

# Resolve merge conflict
git switch main
git merge feature/hunter-profile
# Edit conflicted files, remove <<<<<<< ======= >>>>>>>
git add .
git commit -m "merge: integrate hunter-profile"`,
    },
    quiz: [
      {
        question: 'Who created Git and when?',
        options: ['Linus Torvalds, 2005', 'GitHub, 2008', 'Brendan Eich, 1995', 'Microsoft, 2010'],
        correct: 0,
        explanation: 'Linus Torvalds created Git in 2005 (same person who created Linux), written in 10 days.',
      },
      {
        question: 'What is the correct conventional commit format for a new feature?',
        options: ['new: feature description', 'feat: feature description', 'feature: description', 'add: description'],
        correct: 1,
        explanation: 'Conventional commits use `feat:`, `fix:`, `docs:`, `chore:`, etc. as type prefixes.',
      },
      {
        question: 'What should you NEVER do in a professional Git workflow?',
        options: ['Use feature branches', 'Commit directly to main', 'Write commit messages', 'Push to remote'],
        correct: 1,
        explanation: 'Never commit directly to main. Always use feature branches and merge via reviewed pull requests.',
      },
    ],
  },
  {
    id: 11, arc: 3, arcName: 'Demon Slayer Corps', arcColor: '#f472b6',
    title: 'Docker Containerization',
    rankFrom: 'A', rankTo: 'A+', xp: 200, skill: 'Environment Mastery',
    titleUnlocked: 'Container Master',
    intro: 'A demon slayer adapts to any breathing technique. Docker lets your application run anywhere — the same container on your laptop, a server, or the cloud. No more "it works on my machine".',
    questDescription: 'Learn containers vs VMs, Dockerfile, multi-stage builds, Docker Compose, networking, volumes, and production best practices.',
    concepts: [
      { heading: 'Released 2013 by Solomon Hykes', body: 'Docker was created at dotCloud and open-sourced in March 2013. Popularized Linux containers (cgroups + namespaces) by making them developer-friendly.' },
      { heading: 'Containers vs VMs', body: 'Containers: MBs, seconds to start, share host kernel. VMs: GBs, minutes to start, full guest OS. Containers are lighter and faster.' },
      { heading: 'Dockerfile', body: 'Text file with build instructions. Each instruction = one layer. FROM, WORKDIR, COPY, RUN, CMD. Use multi-stage builds for smaller final images.' },
      { heading: 'Docker Compose V2', body: 'Define multi-container apps in docker-compose.yml. `docker compose up -d` starts everything. The `version` field is now optional/ignored in V2.' },
      { heading: 'Production Best Practices', body: 'Multi-stage builds, run as non-root (USER node), pin versions (node:20.11-alpine not node:latest), .dockerignore, health checks, resource limits.' },
    ],
    codeSample: {
      language: 'dockerfile',
      code: `# Multi-stage build — smaller final image
FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

# Production stage — no dev deps
FROM node:20-alpine
WORKDIR /app
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/dist ./dist
USER node                          # non-root!
EXPOSE 3000
HEALTHCHECK CMD wget --spider http://localhost:3000/health
CMD ["node", "dist/server.js"]`,
    },
    quiz: [
      {
        question: 'When was Docker released and by whom?',
        options: ['2010 by Google', '2013 by Solomon Hykes at dotCloud', '2015 by Microsoft', '2018 by Red Hat'],
        correct: 1,
        explanation: 'Docker was created by Solomon Hykes at dotCloud and open-sourced in March 2013.',
      },
      {
        question: 'What\'s the main advantage of containers over VMs?',
        options: ['Better isolation', 'Share host kernel — much smaller and faster', 'More secure', 'Easier to debug'],
        correct: 1,
        explanation: 'Containers share the host OS kernel, so they\'re MBs (not GBs) and start in seconds (not minutes).',
      },
      {
        question: 'In Docker Compose V2, what is the `version` field?',
        options: ['Required, must be "3"', 'Optional and ignored', 'Must match Docker version', 'Deprecated and errors'],
        correct: 1,
        explanation: 'In Compose V2, the `version` field at the top of compose files is optional and ignored. Just start with `services:`.',
      },
    ],
  },
  {
    id: 12, arc: 3, arcName: 'Demon Slayer Corps', arcColor: '#f472b6',
    title: 'Linux Fundamentals',
    rankFrom: 'A', rankTo: 'A+', xp: 150, skill: 'Terminal Mastery',
    titleUnlocked: 'Terminal Master',
    intro: 'Every great slayer masters the basics. Linux is the foundation of nearly every server, every cloud platform, every container. Master Linux, and you master the battlefield.',
    questDescription: 'Master file system navigation, file operations, permissions, process management, package managers, and environment variables.',
    concepts: [
      { heading: 'Created by Linus Torvalds (1991)', body: 'Linux kernel created in 1991 by Linus Torvalds as a 21-year-old student in Finland. Combined with GNU userspace tools, forms GNU/Linux. Runs 96% of top 1M web servers.' },
      { heading: 'Distributions', body: 'Ubuntu (beginners), Debian (stability), CentOS/RHEL/Rocky (enterprise), Alpine (Docker, ~5MB), Arch (advanced users), Fedora (cutting-edge).' },
      { heading: 'Permissions', body: 'rwx (read/write/execute) for user/group/others. Numerical: r=4, w=2, x=1. chmod 755 = rwxr-xr-x. chown changes ownership.' },
      { heading: 'Process Management', body: 'ps aux lists all processes. kill PID (graceful) or kill -9 PID (force). htop for real-time monitoring. & runs in background, nohup survives logout.' },
      { heading: 'Package Managers', body: 'Ubuntu/Debian: apt. RHEL/Rocky: dnf. Alpine: apk. Arch: pacman. Node.js: npm. All install, update, and remove software.' },
    ],
    codeSample: {
      language: 'bash',
      code: `# Navigation
pwd && ls -la && cd ~

# Find files
find . -name "*.conf" -type f -mtime -7

# Permissions
chmod 755 script.sh       # rwxr-xr-x
chmod +x script.sh        # add execute for all
chown user:group file.txt

# Process management
ps aux | grep node
kill -9 12345
htop

# Environment variables
export NODE_ENV=production
echo 'export NODE_ENV=production' >> ~/.bashrc
source ~/.bashrc`,
    },
    quiz: [
      {
        question: 'In what year was the Linux kernel created?',
        options: ['1985', '1991', '1995', '2001'],
        correct: 1,
        explanation: 'Linus Torvalds created Linux in 1991 as a 21-year-old student in Finland.',
      },
      {
        question: 'What does `chmod 755` set permissions to?',
        options: ['rwxrwxrwx', 'rwxr-xr-x', 'rw-r--r--', 'r--------'],
        correct: 1,
        explanation: '7=rwx (user), 5=r-x (group), 5=r-x (other). So 755 = rwxr-xr-x.',
      },
      {
        question: 'Which package manager does Alpine Linux use?',
        options: ['apt', 'dnf', 'apk', 'pacman'],
        correct: 2,
        explanation: 'Alpine uses `apk` — popular in Docker containers because Alpine is tiny (~5MB).',
      },
    ],
  },
  {
    id: 13, arc: 3, arcName: 'Demon Slayer Corps', arcColor: '#f472b6',
    title: 'Networking',
    rankFrom: 'A', rankTo: 'A+', xp: 200, skill: 'Network Mastery',
    titleUnlocked: 'Network Master',
    intro: 'A slayer must understand the terrain. Networks are the terrain of the digital world. Master the protocols, and you command the flow of information.',
    questDescription: 'Learn OSI vs TCP/IP models, HTTP/HTTPS, TCP vs UDP, ports, SSH, TLS/SSL, and WebSockets.',
    concepts: [
      { heading: 'OSI vs TCP/IP', body: 'OSI = 7 layers (theoretical). TCP/IP = 4 layers (practical, what internet uses). Most discussion references OSI layer numbers.' },
      { heading: 'HTTP/3 over QUIC', body: 'HTTP/3 (2021) runs over QUIC (RFC 9000), built on UDP. Eliminates head-of-line blocking. HTTP/2 (2015) still widely used. HTTP/1.1 (1999) baseline.' },
      { heading: 'TCP vs UDP', body: 'TCP: reliable, ordered, connection-oriented (web, email). UDP: unreliable, unordered, connectionless (DNS, video, gaming). QUIC = modern reliable UDP.' },
      { heading: 'Common Ports', body: '22 SSH, 53 DNS, 80 HTTP, 443 HTTPS, 3306 MySQL, 5432 PostgreSQL, 6379 Redis, 27017 MongoDB. Ports <1024 need root.' },
      { heading: 'TLS 1.3 (2018)', body: 'Transport Layer Security. TLS 1.3 (RFC 8446) simplified handshake, removed weak crypto. HTTPS = HTTP over TLS. Let\'s Encrypt gives free certs.' },
    ],
    codeSample: {
      language: 'bash',
      code: `# SSH key generation (ED25519 recommended)
ssh-keygen -t ed25519 -C "you@example.com"
ssh-copy-id user@server.com

# SSH config file (~/.ssh/config)
Host myserver
  HostName server.example.com
  User deploy
  Port 2222
  IdentityFile ~/.ssh/id_ed25519

# Port forward through SSH
ssh -L 5432:localhost:5432 user@server

# Free TLS certs with Let's Encrypt
sudo certbot --nginx -d example.com -d www.example.com

# Test TLS config (aim for A or A+)
# https://www.ssllabs.com/ssltest/`,
    },
    quiz: [
      {
        question: 'How many layers does the OSI model have?',
        options: ['4', '5', '7', '9'],
        correct: 2,
        explanation: 'OSI has 7 layers: Physical, Data Link, Network, Transport, Session, Presentation, Application.',
      },
      {
        question: 'Which protocol does HTTP/3 use for transport?',
        options: ['TCP', 'UDP', 'QUIC', 'WebSocket'],
        correct: 2,
        explanation: 'HTTP/3 runs over QUIC (built on UDP). QUIC combines TCP\'s reliability with TLS 1.3 encryption.',
      },
      {
        question: 'What port does PostgreSQL use by default?',
        options: ['3306', '5432', '6379', '27017'],
        correct: 1,
        explanation: 'PostgreSQL = 5432. MySQL = 3306. Redis = 6379. MongoDB = 27017.',
      },
    ],
  },
  {
    id: 14, arc: 3, arcName: 'Demon Slayer Corps', arcColor: '#f472b6',
    title: 'DNS & CDN',
    rankFrom: 'A', rankTo: 'A+', xp: 150, skill: 'Domain Mastery',
    titleUnlocked: 'Domain Master',
    intro: 'Before a battle begins, you must know where the enemy is. DNS tells your browser where to find the server. CDN brings the battle closer to the user. Master both, and your site loads instantly anywhere.',
    questDescription: 'Learn DNS resolution, record types (A, AAAA, CNAME, MX, TXT), TTL, CDN caching strategies, and providers.',
    concepts: [
      { heading: 'DNS = Phonebook of Internet', body: 'Invented 1983 by Paul Mockapetris. Translates domain names (example.com) to IP addresses (93.184.216.34). Hierarchical: root → TLD → authoritative.' },
      { heading: 'Record Types', body: 'A (IPv4), AAAA (IPv6), CNAME (alias), MX (mail), TXT (SPF/DKIM/verification), NS (nameservers), SOA (admin), SRV (service), CAA (cert authority).' },
      { heading: 'TTL (Time To Live)', body: 'Seconds a record should be cached. Long TTL (1hr-1day): less DNS load, slower propagation. Short TTL (60-300s): fast changes, more query volume. Default: 3600s.' },
      { heading: 'CDN Benefits', body: 'Edge locations worldwide (lower latency), caches static assets (less origin load), DDoS protection, WAF, TLS termination at edge, image optimization, video streaming.' },
      { heading: 'Caching Strategies', body: 'Static assets (hashed): cache 1 year immutable. HTML SSG: 5min-1hr. HTML SSR: no cache or 60s. API reads: varies. API writes: never cache.' },
    ],
    codeSample: {
      language: 'bash',
      code: `# DNS lookup from CLI
dig example.com              # A record
dig example.com AAAA         # IPv6
dig example.com MX           # mail servers
dig example.com TXT          # text records
dig @8.8.8.8 example.com     # use Google DNS

# Cloudflare DNS via Wrangler
npm i -g wrangler
wrangler dns create example.com \\
  --type A --name api --content 1.2.3.4

# CDN cache headers
Cache-Control: public, max-age=31536000, immutable
# (for static assets with hashed filenames)

# Check propagation worldwide
# https://whatsmydns.net`,
    },
    quiz: [
      {
        question: 'What does a CNAME record do?',
        options: ['Maps domain to IPv4', 'Aliases one domain to another', 'Stores mail server info', 'Holds verification tokens'],
        correct: 1,
        explanation: 'CNAME = Canonical Name. Aliases one domain to another (e.g., www.example.com → example.com).',
      },
      {
        question: 'What TTL should you use for fast DNS changes (e.g., failover)?',
        options: ['3600 seconds (1 hour)', '86400 seconds (1 day)', '60-300 seconds', '0 seconds'],
        correct: 2,
        explanation: 'Short TTLs (60-300s) enable fast DNS changes but increase query volume. Use for failover scenarios.',
      },
      {
        question: 'What\'s the main benefit of a CDN?',
        options: ['Cheaper hosting', 'Serves content from edge locations close to users', 'Replaces your database', 'Provides free domains'],
        correct: 1,
        explanation: 'CDNs cache content at edge servers worldwide, reducing latency for global users and offloading origin traffic.',
      },
    ],
  },
  {
    id: 15, arc: 3, arcName: 'Demon Slayer Corps', arcColor: '#f472b6',
    title: 'Hosting & Deployment',
    rankFrom: 'A', rankTo: 'A+', xp: 150, skill: 'Deployment Mastery',
    titleUnlocked: 'Deployment Master',
    intro: 'A weapon unused is no weapon at all. Code undeployed is no code at all. Deployment is the act that makes your work real — visible, useful, alive.',
    questDescription: 'Compare hosting tiers (static, PaaS, IaaS, K8s, serverless), learn Vercel/Railway/Render/Fly.io, environment variables, and CI/CD pipelines.',
    concepts: [
      { heading: 'Hosting Tiers', body: 'Static (GitHub Pages, Cloudflare Pages), PaaS (Vercel, Railway, Render), Container PaaS (Fly.io, Cloud Run), VPS/IaaS (EC2, DigitalOcean), Kubernetes (EKS, GKE), Serverless (Lambda, Workers).' },
      { heading: 'Vercel for Next.js', body: 'Vercel is the company behind Next.js. Connect GitHub repo → auto-deploy on push. Preview URLs per PR. Free tier is generous. Optimized for Next.js.' },
      { heading: 'Environment Variables', body: 'Config that varies between envs (dev/staging/prod) lives in env vars, never in code. Use .env locally (gitignored!), platform secret managers in prod.' },
      { heading: 'CI/CD Pipeline', body: 'Source → Build → Test → Scan → Publish → Deploy Staging → Acceptance → Deploy Prod → Verify. GitHub Actions is the modern default for new projects.' },
      { heading: 'Deployment Strategies', body: 'Blue/Green (two envs, switch traffic), Canary (small % first, expand), Rolling (replace instances one by one). All zero-downtime.' },
    ],
    codeSample: {
      language: 'yaml',
      code: `# .github/workflows/deploy.yml
name: Deploy to Production
on:
  push:
    branches: [main]
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'
      - run: npm ci
      - run: npm run build
      - run: npm test
      - name: Deploy to Vercel
        run: npx vercel --prod --token=\${{ secrets.VERCEL_TOKEN }}`,
    },
    quiz: [
      {
        question: 'Which hosting platform is optimized for Next.js and created by the same company?',
        options: ['Netlify', 'Vercel', 'Railway', 'Render'],
        correct: 1,
        explanation: 'Vercel created Next.js and is the optimal deployment platform for it. Connect GitHub → auto-deploy on push.',
      },
      {
        question: 'What should you NEVER do with .env files?',
        options: ['Use them locally', 'Commit them to Git', 'List them in .gitignore', 'Use them for secrets'],
        correct: 1,
        explanation: 'NEVER commit .env files. They contain secrets. Add .env to .gitignore and use .env.example as documentation.',
      },
      {
        question: 'Which deployment strategy uses two identical environments and switches traffic instantly?',
        options: ['Canary', 'Rolling', 'Blue/Green', 'Recreate'],
        correct: 2,
        explanation: 'Blue/Green deployment: two identical envs, only one serves traffic. Switch router to deploy, switch back to rollback.',
      },
    ],
  },
  {
    id: 16, arc: 3, arcName: 'Demon Slayer Corps', arcColor: '#f472b6',
    title: 'Shell Scripting',
    rankFrom: 'A', rankTo: 'A+', xp: 150, skill: 'Automation Mastery',
    titleUnlocked: 'Automation Master',
    intro: 'Repetition is the enemy of progress. Shell scripts turn hours of manual work into seconds of automation. The slayer who automates wins a thousand battles while others fight one.',
    questDescription: 'Learn bash scripting: shebang, variables, conditionals, loops, functions, pipes, redirection, cron jobs, and exit codes.',
    concepts: [
      { heading: 'Shebang & Strict Mode', body: 'First line: `#!/usr/bin/env bash`. Add `set -euo pipefail` for "strict mode" — exit on error, undefined vars error, pipeline failures propagate.' },
      { heading: 'Variables', body: 'No spaces around =. `name="Jin-Woo"`. Use with `$name` or `${name}`. `$(command)` for command substitution. Read input: `read -p "Prompt: " var`.' },
      { heading: 'Conditionals', body: '`if [[ ... ]]; then ... elif ... else ... fi`. `[[ ]]` is modern (supports regex). Case statement for multi-branch: `case "$x" in a|b) ... ;; esac`.' },
      { heading: 'Loops', body: '`for x in a b c; do ... done`. `for i in {1..5}`. C-style: `for ((i=0; i<10; i++))`. While: `while [[ $n -lt 5 ]]; do ... done`.' },
      { heading: 'Cron Jobs', body: 'Schedule with `crontab -e`. Format: `minute hour day-of-month month day-of-week command`. `*/15 * * * *` = every 15 min. Use crontab.guru to build expressions.' },
    ],
    codeSample: {
      language: 'bash',
      code: `#!/usr/bin/env bash
set -euo pipefail   # strict mode

# Variables
NAME="Sung Jin-Woo"
LEVEL=99

# Conditional
if [[ $LEVEL -ge 90 ]]; then
  echo "Elite: $NAME"
fi

# Loop
for hunter in "Jin-Woo" "Cha-Hae-In" "Thomas"; do
  echo "Hunter: $hunter"
done

# Function with error handling
backup() {
  local src=$1
  local dest="backup-$(date +%Y%m%d).tar.gz"
  tar -czf "$dest" "$src" || {
    echo "ERROR: backup failed" >&2
    exit 1
  }
}

# Cron: every day at 2 AM
# 0 2 * * * /home/user/backup.sh`,
    },
    quiz: [
      {
        question: 'What does `set -euo pipefail` do in a bash script?',
        options: ['Enables strict mode (exit on error, etc.)', 'Sets the user to "euo"', 'Pipes output to a file', 'Enables UTF-8 encoding'],
        correct: 0,
        explanation: '`set -e` exits on error, `set -u` errors on undefined vars, `set -o pipefail` makes pipelines fail if any command fails. Together = strict mode.',
      },
      {
        question: 'What does the cron expression `0 2 * * *` mean?',
        options: ['Every 2 minutes', 'Every day at 2 AM', 'On the 2nd of every month', 'Every 2 hours'],
        correct: 1,
        explanation: 'Format: minute hour day-of-month month day-of-week. `0 2 * * *` = minute 0, hour 2, every day = 2:00 AM daily.',
      },
      {
        question: 'Which is the correct way to assign a variable in bash?',
        options: ['name = "Jin-Woo"', 'name="Jin-Woo"', 'name: "Jin-Woo"', 'const name="Jin-Woo"'],
        correct: 1,
        explanation: 'Bash variables need NO spaces around `=`. `name="Jin-Woo"` is correct; `name = "Jin-Woo"` would try to run command `name`.',
      },
    ],
  },
  {
    id: 17, arc: 3, arcName: 'Demon Slayer Corps', arcColor: '#f472b6',
    title: 'Cloudflare',
    rankFrom: 'A', rankTo: 'A+', xp: 150, skill: 'Edge Mastery',
    titleUnlocked: 'Edge Master',
    intro: 'The edge of the network is the new battlefield. Cloudflare gives you power at the edge — DNS, CDN, compute, storage, security — all closer to your users than ever.',
    questDescription: 'Learn Cloudflare services: DNS, CDN, Workers, Pages, R2, D1, KV, Turnstile, WAF, and DDoS protection.',
    concepts: [
      { heading: 'Founded 2009', body: 'Cloudflare operates in 320+ cities across 100+ countries, routes ~20% of all internet traffic. Started as CDN/DDoS protection, now full edge platform.' },
      { heading: 'Workers = Edge Compute', body: 'Run JS/TS/WASM at the edge in 300+ locations. V8 isolates (not containers) start in <5ms — NO cold starts. Free tier: 100K requests/day.' },
      { heading: 'R2 = S3 without egress', body: 'S3-compatible object storage with ZERO egress fees. AWS S3 charges $0.09/GB egress — R2 charges $0. Game-changer for image/video-heavy apps.' },
      { heading: 'D1 = SQLite at Edge', body: 'Serverless SQLite database. Reads from nearest location (fast), writes replicate globally. Great for read-heavy apps, blogs, admin panels.' },
      { heading: 'Pages + Turnstile', body: 'Pages: JAMstack hosting (Next.js, Astro, etc.) with auto-build from GitHub. Turnstile: invisible CAPTCHA alternative — better UX, no Google tracking.' },
    ],
    codeSample: {
      language: 'typescript',
      code: `// Cloudflare Worker — runs at the edge
export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);

    if (url.pathname === "/api/hunters") {
      // Read from D1 (SQLite at edge)
      const { results } = await env.DB.prepare(
        "SELECT * FROM hunters WHERE rank = ?"
      ).bind("S").all();
      return Response.json(results);
    }

    // Read from R2 (object storage)
    if (url.pathname.startsWith("/images/")) {
      const key = url.pathname.slice(1);
      const obj = await env.MY_BUCKET.get(key);
      if (!obj) return new Response("Not found", { status: 404 });
      return new Response(obj.body, {
        headers: { "Content-Type": obj.httpMetadata.contentType }
      });
    }

    return new Response("Hello from the edge!");
  }
};`,
    },
    quiz: [
      {
        question: 'What makes Cloudflare R2 different from AWS S3?',
        options: ['R2 is faster', 'R2 has no egress fees', 'R2 is more secure', 'R2 supports more regions'],
        correct: 1,
        explanation: 'R2 charges $0 for egress (data leaving storage). S3 charges $0.09/GB — for 1TB/month egress, that\'s $90 on S3 vs $0 on R2.',
      },
      {
        question: 'Why do Cloudflare Workers have no cold start problem?',
        options: ['They use containers', 'They use V8 isolates (start in <5ms)', 'They pre-warm instances', 'They don\'t support JS'],
        correct: 1,
        explanation: 'Workers use V8 isolates (same engine as Chrome), which start in <5ms — unlike container-based FaaS (Lambda) which has cold starts.',
      },
      {
        question: 'What is Cloudflare Turnstile?',
        options: ['A new DNS record type', 'A CAPTCHA alternative (invisible)', 'A CDN caching mode', 'A type of Worker'],
        correct: 1,
        explanation: 'Turnstile is an invisible CAPTCHA alternative — better UX than hCaptcha/reCaptcha, no Google tracking, free.',
      },
    ],
  },

  // ─── ARC 4: THE MONARCHS ──────────────────────────────────────────────
  {
    id: 18, arc: 4, arcName: 'The Monarchs', arcColor: '#fb923c',
    title: 'Python Fundamentals',
    rankFrom: 'A+', rankTo: 'S', xp: 200, skill: 'Python Mastery',
    titleUnlocked: 'Python Master',
    intro: 'Beyond the world of JavaScript lies another kingdom — Python. The Monarch\'s language. Powerful in data, AI, scripting, science. Add it to your arsenal.',
    questDescription: 'Learn Python variables, data structures, functions, classes, virtual environments, and FastAPI for web development.',
    concepts: [
      { heading: 'Created by Guido van Rossum (1991)', body: 'Python was created by Guido van Rossum, released February 1991. Named after Monty Python\'s Flying Circus. Current: Python 3.12. Python 2 EOL January 2020.' },
      { heading: 'Data Structures', body: 'list (mutable, ordered), tuple (immutable), dict (key-value), set (unique). List comprehensions: `[x*2 for x in nums if x>0]`.' },
      { heading: 'Virtual Environments', body: 'Always use venv: `python3 -m venv .venv && source .venv/bin/activate`. Isolates project deps from global site-packages. Modern alt: `uv` (Rust-based, faster).' },
      { heading: 'FastAPI (2018)', body: 'Modern Python web framework by Sebastián Ramírez. Built on Starlette + Pydantic. Auto-generates OpenAPI docs from type hints. Async, type-safe, fast.' },
      { heading: 'Zen of Python (PEP 20)', body: '"Beautiful is better than ugly. Explicit is better than implicit. Simple is better than complex." Read with `import this`.' },
    ],
    codeSample: {
      language: 'python',
      code: `from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Hunter API")

class Hunter(BaseModel):
    id: int
    name: str
    level: int = 1
    rank: str = "F"

@app.get("/hunters", response_model=list[Hunter])
async def list_hunters():
    return hunters_db

@app.post("/hunters", response_model=Hunter, status_code=201)
async def create_hunter(hunter: HunterCreate):
    new = Hunter(id=len(hunters_db)+1, **hunter.dict())
    hunters_db.append(new.dict())
    return new

# Run: uvicorn main:app --reload
# Docs: http://localhost:8000/docs (auto-generated!)`,
    },
    quiz: [
      {
        question: 'When was Python first released?',
        options: ['1985', '1991', '1995', '2000'],
        correct: 1,
        explanation: 'Guido van Rossum released Python in February 1991. Named after Monty Python\'s Flying Circus.',
      },
      {
        question: 'Which Python web framework auto-generates OpenAPI docs from type hints?',
        options: ['Flask', 'Django', 'FastAPI', 'Bottle'],
        correct: 2,
        explanation: 'FastAPI uses Pydantic models and type hints to auto-generate OpenAPI/Swagger docs at /docs.',
      },
      {
        question: 'Why should you always use a virtual environment (venv)?',
        options: ['It\'s faster', 'It isolates project dependencies from global site-packages', 'It\'s required by Python', 'It enables async'],
        correct: 1,
        explanation: 'venv isolates each project\'s dependencies. Without it, all projects share global packages, causing version conflicts.',
      },
    ],
  },
  {
    id: 19, arc: 4, arcName: 'The Monarchs', arcColor: '#fb923c',
    title: 'Object-Oriented Programming',
    rankFrom: 'S', rankTo: 'S+', xp: 200, skill: 'Software Design Mastery',
    titleUnlocked: 'Design Master',
    intro: 'Object-Oriented Programming is the martial art of software. Encapsulation is your armor. Inheritance is your lineage. Polymorphism is your adaptability. Master these, and you build systems that scale.',
    questDescription: 'Master the four pillars (encapsulation, inheritance, polymorphism, abstraction) and SOLID principles.',
    concepts: [
      { heading: 'Four Pillars', body: 'Encapsulation (hide internal state), Inheritance (reuse parent behavior), Polymorphism (same interface, different impl), Abstraction (hide complexity behind interface).' },
      { heading: 'S — Single Responsibility', body: 'A class should have one reason to change. Don\'t make a UserManager that handles auth, hashing, email, AND persistence — split into focused classes.' },
      { heading: 'O — Open/Closed', body: 'Open for extension (add new behavior), closed for modification (don\'t change existing code). Achieved via abstractions and strategy pattern.' },
      { heading: 'L — Liskov Substitution', body: 'Subtypes must be substitutable for base types without breaking correctness. If Square extends Rectangle but breaks width≠height invariant, it violates LSP.' },
      { heading: 'I + D', body: 'I = Interface Segregation (many small interfaces beat one large). D = Dependency Inversion (depend on abstractions, not concretions — use DI).' },
    ],
    codeSample: {
      language: 'python',
      code: `from abc import ABC, abstractmethod

# Abstract base class — defines interface
class Shape(ABC):
    @abstractmethod
    def area(self) -> float: pass

# Concrete implementations (polymorphism)
class Circle(Shape):
    def __init__(self, r): self.r = r
    def area(self): return 3.14159 * self.r ** 2

class Rectangle(Shape):
    def __init__(self, w, h): self.w, self.h = w, h
    def area(self): return self.w * self.h

# Polymorphic function — works with any Shape
def print_area(shape: Shape):
    print(f"Area: {shape.area():.2f}")

for s in [Circle(5), Rectangle(4, 6)]:
    print_area(s)  # Same call, different behavior`,
    },
    quiz: [
      {
        question: 'What does the "S" in SOLID stand for?',
        options: ['Single-threaded', 'Single Responsibility Principle', 'Static typing', 'Synchronous'],
        correct: 1,
        explanation: 'S = Single Responsibility Principle. A class should have one reason to change.',
      },
      {
        question: 'What does "polymorphism" mean in OOP?',
        options: ['Many forms — same interface, different implementations', 'Multiple inheritance', 'Static method binding', 'Memory management'],
        correct: 0,
        explanation: 'Polymorphism = "many forms." Same interface (e.g., Shape.area()) can have different implementations (Circle.area, Rectangle.area).',
      },
      {
        question: 'Which SOLID principle says "depend on abstractions, not concretions"?',
        options: ['S', 'O', 'L', 'D'],
        correct: 3,
        explanation: 'D = Dependency Inversion. High-level modules should depend on abstractions (interfaces), not concrete classes. Use dependency injection.',
      },
    ],
  },
  {
    id: 20, arc: 4, arcName: 'The Monarchs', arcColor: '#fb923c',
    title: 'Data Structures & Algorithms',
    rankFrom: 'SS', rankTo: 'SS+', xp: 300, skill: 'Problem Solving',
    titleUnlocked: 'Algorithm Master',
    intro: 'Every battle has a strategy. Every problem has an algorithm. DSA is your battle strategy — it tells you which move to make and when. Master it, and no problem is too complex.',
    questDescription: 'Learn Big O notation, arrays, linked lists, stacks, queues, hash tables, trees, graphs, sorting, and searching.',
    concepts: [
      { heading: 'Big O Notation', body: 'Describes how runtime grows with input size. O(1) constant, O(log n) binary search, O(n) linear, O(n log n) merge sort, O(n²) bubble sort, O(2ⁿ) naive Fibonacci.' },
      { heading: 'Arrays vs Linked Lists', body: 'Arrays: O(1) access, O(n) insert/delete in middle. Linked Lists: O(n) access, O(1) insert/delete at known position.' },
      { heading: 'Hash Tables', body: 'O(1) average insert/lookup/delete. Backed by array + hash function. Handle collisions via chaining (linked list per slot) or open addressing (probe).' },
      { heading: 'Trees & Graphs', body: 'BST: left < node < right, O(log n) operations. BFS uses queue, finds shortest path. DFS uses stack/recursion, explores deeply.' },
      { heading: 'Sorting', body: 'Python\'s sort is Timsort (O(n log n), stable). Quicksort avg O(n log n), worst O(n²). Mergesort always O(n log n) but needs O(n) space.' },
    ],
    codeSample: {
      language: 'python',
      code: `# Binary search — O(log n) on sorted array
def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

# BFS on graph — finds shortest path
from collections import deque
def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for n in graph[node]:
            if n not in visited:
                visited.add(n)
                queue.append(n)
    return visited`,
    },
    quiz: [
      {
        question: 'What is the time complexity of binary search?',
        options: ['O(1)', 'O(log n)', 'O(n)', 'O(n²)'],
        correct: 1,
        explanation: 'Binary search halves the search space each step — O(log n). Requires sorted input.',
      },
      {
        question: 'Which data structure gives O(1) average lookup, insert, and delete?',
        options: ['Sorted array', 'Linked list', 'Hash table', 'Binary search tree'],
        correct: 2,
        explanation: 'Hash tables (dicts, maps) provide O(1) average operations via hashing. Worst case O(n) with many collisions.',
      },
      {
        question: 'Which traversal algorithm finds the shortest path in an unweighted graph?',
        options: ['DFS (Depth-First Search)', 'BFS (Breadth-First Search)', 'Binary search', 'Quick sort'],
        correct: 1,
        explanation: 'BFS explores level by level, so it finds the shortest path in unweighted graphs. DFS may find a longer path first.',
      },
    ],
  },
  {
    id: 21, arc: 4, arcName: 'The Monarchs', arcColor: '#fb923c',
    title: 'Design Patterns',
    rankFrom: 'SS', rankTo: 'SS+', xp: 250, skill: 'Architectural Mastery',
    titleUnlocked: 'Pattern Master',
    intro: 'Patterns are the ancient techniques passed down by master slayers. Each one solves a problem that has been faced a thousand times before. Learn them, and you stand on the shoulders of giants.',
    questDescription: 'Learn the 23 Gang of Four patterns: creational, structural, and behavioral.',
    concepts: [
      { heading: 'Gang of Four (1994)', body: 'Design Patterns book by Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides. Cataloged 23 patterns in 3 categories: Creational, Structural, Behavioral.' },
      { heading: 'Creational', body: 'Singleton (one instance), Factory Method (create via interface), Builder (step-by-step complex objects), Abstract Factory (families of objects), Prototype (clone).' },
      { heading: 'Structural', body: 'Adapter (bridge incompatible interfaces), Decorator (add behavior without subclassing), Facade (simplified interface to complex system), Composite (tree structures), Proxy (controlled access).' },
      { heading: 'Behavioral', body: 'Observer (pub/sub), Strategy (swap algorithms), Command (encapsulate request), Iterator, Template Method, State, Chain of Responsibility, Mediator.' },
      { heading: 'Composition over Inheritance', body: 'Gang of Four: "Favor object composition over class inheritance." Inheritance creates tight coupling; composition is flexible. A Car HAS an Engine, not IS an Engine.' },
    ],
    codeSample: {
      language: 'typescript',
      code: `// Observer pattern — pub/sub
interface Observer { update(data: any): void; }

class Subject {
  private observers: Observer[] = [];
  subscribe(o: Observer) { this.observers.push(o); }
  notify(data: any) {
    this.observers.forEach(o => o.update(data));
  }
}

// Strategy pattern — swap algorithms
interface SortStrategy { sort(data: number[]): number[]; }
class QuickSort implements SortStrategy {
  sort(d: number[]) { /* ... */ return d; }
}

class Sorter {
  constructor(private strategy: SortStrategy) {}
  setStrategy(s: SortStrategy) { this.strategy = s; }
  sort(d: number[]) { return this.strategy.sort(d); }
}`,
    },
    quiz: [
      {
        question: 'How many design patterns are in the original Gang of Four book?',
        options: ['12', '23', '33', '46'],
        correct: 1,
        explanation: '23 patterns across 3 categories: Creational (5), Structural (7), Behavioral (11).',
      },
      {
        question: 'Which pattern lets you add behavior to an object without subclassing?',
        options: ['Singleton', 'Factory', 'Decorator', 'Observer'],
        correct: 2,
        explanation: 'Decorator wraps an object to add behavior. Used in middleware (Express), React HOCs, Python decorators.',
      },
      {
        question: 'What does "favor composition over inheritance" mean?',
        options: ['Use more classes, not fewer', 'Build objects from smaller components rather than deep class hierarchies', 'Never use inheritance', 'Prefer interfaces over classes'],
        correct: 1,
        explanation: 'Composition (HAS-a) is more flexible than inheritance (IS-a). A Car HAS an Engine (swappable), not IS an Engine.',
      },
    ],
  },
  {
    id: 22, arc: 4, arcName: 'The Monarchs', arcColor: '#fb923c',
    title: 'Functional Programming',
    rankFrom: 'SS', rankTo: 'SS+', xp: 200, skill: 'Functional Thinking',
    titleUnlocked: 'Functional Master',
    intro: 'Where OOP organizes by nouns, Functional Programming organizes by verbs. Pure functions, immutability, composition — a different way to think that complements your OOP skills.',
    questDescription: 'Master pure functions, immutability, higher-order functions, currying, composition, and recursion.',
    concepts: [
      { heading: 'Pure Functions', body: 'Same input → same output (deterministic), no side effects (no mutation, no I/O). Easy to test, cache, parallelize, compose.' },
      { heading: 'Immutability', body: 'Never modify data in place — create new copies. Enables change detection (React useState, Redux), thread-safety. Spread syntax: `{...obj, field: newVal}`.' },
      { heading: 'Higher-Order Functions', body: 'Functions that take or return functions. JS built-ins: map, filter, reduce, sort, forEach. Enable function composition.' },
      { heading: 'Currying', body: 'Convert f(a,b,c) → f(a)(b)(c). Enables partial application: `const addTen = add(10); addTen(5)`. Useful for configuration reuse.' },
      { heading: 'Composition', body: 'Combine small functions into pipelines. `pipe(fn1, fn2, fn3)` = left-to-right. Unix pipe philosophy applied to functions.' },
    ],
    codeSample: {
      language: 'javascript',
      code: `// Pure function — no side effects
const add = (a, b) => a + b;

// Immutable update
const upgraded = { ...hunter, level: hunter.level + 1 };

// Higher-order functions
const totalPower = hunters
  .filter(h => h.rank === "S")
  .map(h => h.level)
  .reduce((sum, lvl) => sum + lvl, 0);

// Function composition
const pipe = (...fns) => x => fns.reduce((acc, fn) => fn(acc), x);

const slugify = pipe(
  s => s.trim(),
  s => s.toLowerCase(),
  s => s.replace(/\\s+/g, "-")
);
slugify("  Hello World  ");  // "hello-world"`,
    },
    quiz: [
      {
        question: 'What makes a function "pure"?',
        options: ['It uses only one parameter', 'Same input always gives same output, no side effects', 'It\'s written in pure JS', 'It doesn\'t use classes'],
        correct: 1,
        explanation: 'Pure functions are deterministic (same input → same output) and have no side effects (no mutation, no I/O, no external state).',
      },
      {
        question: 'What does the `map` array method return?',
        options: ['The original array', 'A new array with transformed values', 'A single value', 'A boolean'],
        correct: 1,
        explanation: 'map() returns a NEW array (immutability) where each element is the result of applying the function to the original.',
      },
      {
        question: 'What is currying?',
        options: ['Adding curry flavor to code', 'Converting f(a,b,c) to f(a)(b)(c)', 'A type of Indian food', 'Recursion with no base case'],
        correct: 1,
        explanation: 'Currying transforms a multi-arg function into a chain of single-arg functions. Enables partial application.',
      },
    ],
  },
  {
    id: 23, arc: 4, arcName: 'The Monarchs', arcColor: '#fb923c',
    title: 'System Design',
    rankFrom: 'SS', rankTo: 'SS+', xp: 300, skill: 'Architectural Thinking',
    titleUnlocked: 'System Architect',
    intro: 'Building one component is craftsmanship. Building a system of components is architecture. System design is the art of arranging software so that it scales, survives failure, and serves millions without breaking a sweat.',
    questDescription: 'Master scalability, CAP theorem, load balancing, caching, database sharding, and real-world architectures.',
    concepts: [
      { heading: 'CAP Theorem', body: 'Distributed systems provide at most 2 of 3: Consistency, Availability, Partition Tolerance. Since partitions are unavoidable, real choice is CP (banks) vs AP (social feeds).' },
      { heading: 'Load Balancing', body: 'Distribute requests across servers. Algorithms: round-robin, least connections, IP hash (sticky), weighted. Tools: NGINX, HAProxy, AWS ALB, Cloudflare.' },
      { heading: 'Caching', body: 'Most effective perf optimization. Patterns: cache-aside (most common), write-through, write-behind. Redis/Memcached for app cache, CDN for edge cache.' },
      { heading: 'Database Scaling', body: 'Read replicas (scales reads), sharding (scales writes, partitions by key), federation (split by function), denormalization (trade space for speed).' },
      { heading: 'Microservices vs Monolith', body: 'Start monolith, extract microservices only when scaling demands it. Microservices add network complexity, distributed transactions, observability challenges.' },
    ],
    codeSample: {
      language: 'bash',
      code: `# URL Shortener Design (classic interview question)

# Requirements:
# - Shorten long URLs
# - Redirect short → long
# - 100M URLs, 100M redirects/month

# Components:
1. API server (POST /shorten, GET /:code)
2. PostgreSQL (short_code -> long_url, created_at)
3. Redis cache (hot URLs, 90%+ hit rate)
4. CDN (Cloudflare, cache redirects at edge)
5. Kafka → ClickHouse (analytics pipeline)

# Short code generation:
# Option D (best): Key generation service pre-generates IDs

# Scale estimate:
# 100M URLs × 100 bytes = 10GB (fits in one DB)
# 100M redirects/month = ~40/sec avg, ~400/sec peak
# Cache hit rate >90% → DB load manageable`,
    },
    quiz: [
      {
        question: 'In the CAP theorem, what must distributed systems give up?',
        options: ['One of: Consistency, Availability, Partition Tolerance', 'Speed', 'Security', 'Cost'],
        correct: 0,
        explanation: 'CAP says you can have at most 2 of 3. Since network partitions are unavoidable, the real choice is CP (consistency) vs AP (availability).',
      },
      {
        question: 'When should you adopt microservices over a monolith?',
        options: ['Always — microservices are modern', 'When your team is large enough that monolithic deploys cause coordination pain', 'For MVPs', 'When you have <5 developers'],
        correct: 1,
        explanation: 'Premature microservices are a costly mistake. Start with a monolith, extract microservices only when scaling pain demands it.',
      },
      {
        question: 'What\'s the most common caching pattern?',
        options: ['Write-through', 'Cache-aside', 'Write-behind', 'Refresh-ahead'],
        correct: 1,
        explanation: 'Cache-aside: app checks cache first, on miss fetches from DB and populates cache. Simple, works for most read-heavy workloads.',
      },
    ],
  },
  {
    id: 24, arc: 4, arcName: 'The Monarchs', arcColor: '#fb923c',
    title: 'Technical Writing',
    rankFrom: 'SS', rankTo: 'SS+', xp: 150, skill: 'Documentation Mastery',
    titleUnlocked: 'Documentation Master',
    intro: 'Code is for machines. Documentation is for humans — including future you. A skill undocumented is a skill lost. Master technical writing, and your work outlives you.',
    questDescription: 'Master README.md, API docs (OpenAPI), changelogs (Keep a Changelog), semantic versioning, Markdown, and Mermaid diagrams.',
    concepts: [
      { heading: 'README = Front Door', body: 'First thing visitors see on GitHub. Quick Start, Features, Tech Stack, API Endpoints, Configuration, Contributing, License. Answer essential questions in 30 seconds.' },
      { heading: 'OpenAPI 3.1', body: 'Standard for describing REST APIs (formerly Swagger). Auto-generates interactive docs (Swagger UI, Redoc) and client SDKs. FastAPI generates it from type hints.' },
      { heading: 'Keep a Changelog', body: 'Format: Added, Changed, Deprecated, Removed, Fixed, Security. Pair with Semantic Versioning (SemVer): MAJOR.MINOR.PATCH.' },
      { heading: 'SemVer', body: 'MAJOR = breaking changes, MINOR = new features (backward-compatible), PATCH = bug fixes. e.g., 1.4.2 → 1.4.3 = bug fix, 1.4.3 → 1.5.0 = new feature, 1.5.0 → 2.0.0 = breaking.' },
      { heading: 'Mermaid Diagrams', body: 'Render diagrams from text in Markdown. Supported by GitHub, GitLab, Notion. graph TD (flowchart), sequenceDiagram, erDiagram, gantt.' },
    ],
    codeSample: {
      language: 'markdown',
      code: `# Hunter Registry

> REST API for managing hunters. Built with FastAPI + PostgreSQL.

## Quick Start
\`\`\`bash
git clone https://github.com/you/hunter-registry.git
cd hunter-registry
cp .env.example .env
docker compose up -d
# API at http://localhost:8000, docs at /docs
\`\`\`

## API Endpoints
| Method | Path | Description |
|--------|------|-------------|
| GET    | /hunters | List all hunters |
| POST   | /hunters | Create hunter |

## Changelog
## [1.2.0] - 2024-03-15
### Added
- OAuth login (Google, GitHub)
### Fixed
- Shadow count bug after deletion`,
    },
    quiz: [
      {
        question: 'In Semantic Versioning, what does incrementing MINOR (1.4.2 → 1.5.0) mean?',
        options: ['Breaking change', 'New backward-compatible feature', 'Bug fix only', 'Pre-release'],
        correct: 1,
        explanation: 'MAJOR = breaking, MINOR = new feature (backward-compatible), PATCH = bug fix. 1.4.2 → 1.5.0 = new feature added.',
      },
      {
        question: 'What is OpenAPI (formerly Swagger)?',
        options: ['A Python web framework', 'A standard for describing REST APIs', 'A database type', 'A testing library'],
        correct: 1,
        explanation: 'OpenAPI is the standard spec for describing REST APIs in YAML/JSON. Auto-generates docs and SDKs. Latest: 3.1.0.',
      },
      {
        question: 'Which sections should every good README have?',
        options: ['Just the project name', 'Quick Start, Features, Tech Stack, API, Config', 'Only installation', 'Only license'],
        correct: 1,
        explanation: 'A good README answers: What is this? Why does it exist? How do I use it? Quick Start, Features, Tech Stack, API, Config, Contributing, License.',
      },
    ],
  },

  // ─── ARC 5: JUJUTSU CORPS ─────────────────────────────────────────────
  {
    id: 25, arc: 5, arcName: 'Jujutsu Corps', arcColor: '#22d3ee',
    title: 'Testing',
    rankFrom: 'SS', rankTo: 'SS+', xp: 200, skill: 'Quality Mastery',
    titleUnlocked: 'Quality Master',
    intro: 'Untested code is broken code. You just don\'t know it yet. Testing is the act of proving your work — to yourself, to your team, to the future. A Jujutsu sorcerer does not deploy without verifying their technique.',
    questDescription: 'Master the testing pyramid, TDD (Red/Green/Refactor), Jest/Vitest, Playwright for E2E, and code coverage.',
    concepts: [
      { heading: 'Testing Pyramid', body: 'Many unit tests (fast, cheap) → fewer integration tests → very few E2E tests (slow, expensive). Plus static analysis (types, lint) at the base.' },
      { heading: 'TDD Cycle', body: 'Red (write failing test) → Green (write minimum code to pass) → Refactor (improve without changing behavior). Produces high coverage by construction.' },
      { heading: 'Vitest (2021)', body: 'Modern alternative to Jest. Vite-native, faster, Jest-compatible API. Created by Anthony Fu. Default choice for new JS/TS projects.' },
      { heading: 'Playwright (2020)', body: 'E2E testing by Microsoft (same team as Puppeteer). Cross-browser (Chromium, Firefox, WebKit), parallel execution, auto-waiting. Replaced Cypress/Selenium for new projects.' },
      { heading: 'Testing Library', body: 'Test what users see, not implementation details. "The more your tests resemble how software is used, the more confidence they give you." — Kent C. Dodds.' },
    ],
    codeSample: {
      language: 'javascript',
      code: `// Vitest unit test
import { describe, it, expect } from "vitest";
import { calculateXp } from "./hunter";

describe("calculateXp", () => {
  it("returns level * 100", () => {
    expect(calculateXp(50)).toBe(5000);
  });

  it("throws on negative level", () => {
    expect(() => calculateXp(-1))
      .toThrow("Level cannot be negative");
  });
});

// Playwright E2E test
import { test, expect } from "@playwright/test";

test("user can log in", async ({ page }) => {
  await page.goto("/login");
  await page.fill('[data-testid="email"]', "user@example.com");
  await page.fill('[data-testid="password"]', "pass123");
  await page.click('[data-testid="submit"]');
  await expect(page).toHaveURL(/.*\\/dashboard/);
});`,
    },
    quiz: [
      {
        question: 'What is the TDD cycle?',
        options: ['Test → Code → Deploy', 'Red → Green → Refactor', 'Plan → Code → Test', 'Write → Run → Fix'],
        correct: 1,
        explanation: 'TDD: Red (write failing test), Green (make it pass), Refactor (improve code). Ensures tests exist before code.',
      },
      {
        question: 'Which testing framework is best for cross-browser E2E testing in 2024?',
        options: ['Jest', 'Selenium', 'Playwright', 'Mocha'],
        correct: 2,
        explanation: 'Playwright (by Microsoft, 2020) supports Chromium, Firefox, WebKit with one API. Replaced Cypress and Selenium for new projects.',
      },
      {
        question: 'What\'s a reasonable code coverage target for most projects?',
        options: ['100%', '70-80%', '50%', '30%'],
        correct: 1,
        explanation: '70-80% is reasonable. 100% coverage doesn\'t mean tests are good — just that every line ran. Focus on critical paths with meaningful assertions.',
      },
    ],
  },
  {
    id: 26, arc: 5, arcName: 'Jujutsu Corps', arcColor: '#22d3ee',
    title: 'CI/CD Pipelines',
    rankFrom: 'SS', rankTo: 'SS+', xp: 200, skill: 'Pipeline Mastery',
    titleUnlocked: 'Pipeline Master',
    intro: 'Manual deployment is a ritual for the obsolete. CI/CD pipelines turn seconds of commit into hours of automation — building, testing, deploying, monitoring — while you sleep. The slayer who automates deploys wins every battle.',
    questDescription: 'Learn CI/CD concepts, GitHub Actions, deployment strategies (Blue/Green, Canary, Rolling), and pipeline stages.',
    concepts: [
      { heading: 'CI vs CD', body: 'CI (Continuous Integration): auto build+test on every commit. CD (Continuous Delivery): every build is deployable. CD (Continuous Deployment): every build auto-deploys.' },
      { heading: 'GitHub Actions (2019)', body: 'Most popular CI/CD platform. YAML in .github/workflows/. Tight GitHub integration, generous free tier, huge marketplace of reusable actions.' },
      { heading: 'Pipeline Stages', body: 'Source → Build → Test → Scan → Publish → Deploy Staging → Acceptance → Deploy Prod → Verify. Each stage gates the next.' },
      { heading: 'Blue/Green', body: 'Two identical envs (Blue + Green), only one serves traffic. Deploy to idle env, test, switch router. Zero downtime, instant rollback.' },
      { heading: 'Canary', body: 'Deploy to small % of servers (5%), monitor metrics, gradually expand to 100%. If metrics degrade, abort. Used by Google, Netflix, Meta.' },
    ],
    codeSample: {
      language: 'yaml',
      code: `# .github/workflows/ci.yml
name: CI
on:
  push:
    branches: [main]
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        node: [18, 20, 22]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: \${{ matrix.node }}
          cache: 'npm'
      - run: npm ci
      - run: npm run lint
      - run: npm test -- --coverage
      - run: npm run build

  deploy:
    needs: test
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - run: npx vercel --prod --token=\${{ secrets.VERCEL_TOKEN }}`,
    },
    quiz: [
      {
        question: 'What\'s the difference between Continuous Delivery and Continuous Deployment?',
        options: ['They\'re the same', 'Delivery = every build is deployable (manual); Deployment = auto-deploys', 'Delivery is for code, Deployment is for infra', 'Delivery is faster'],
        correct: 1,
        explanation: 'Continuous Delivery: every successful build CAN be deployed (manual trigger). Continuous Deployment: every successful build IS deployed automatically.',
      },
      {
        question: 'Which deployment strategy uses two identical environments and switches traffic?',
        options: ['Canary', 'Rolling', 'Blue/Green', 'Recreate'],
        correct: 2,
        explanation: 'Blue/Green: two identical envs, switch the router. Zero downtime, instant rollback (switch back).',
      },
      {
        question: 'Where do GitHub Actions workflow files live?',
        options: ['In .github/actions/', 'In .github/workflows/', 'In the repo root', 'In package.json'],
        correct: 1,
        explanation: 'GitHub Actions workflows live in `.github/workflows/*.yml`. They trigger on push, PR, schedule, etc.',
      },
    ],
  },
  {
    id: 27, arc: 5, arcName: 'Jujutsu Corps', arcColor: '#22d3ee',
    title: 'Kubernetes',
    rankFrom: 'SS', rankTo: 'SS+', xp: 250, skill: 'Orchestration Mastery',
    titleUnlocked: 'K8s Master',
    intro: 'When your army grows beyond what one commander can manage, you need an orchestrator. Kubernetes conducts containers like a maestro conducts an orchestra — every service in tune, every note in time.',
    questDescription: 'Learn K8s architecture, Pods, Deployments, Services, Ingress, ConfigMaps, Secrets, and Helm.',
    concepts: [
      { heading: 'Created by Google (2014)', body: 'Kubernetes (K8s) originated from Google\'s internal Borg system. Open-sourced 2014, donated to CNCF, graduated 2018. Used by Google, Netflix, Uber, Spotify.' },
      { heading: 'Control Plane + Worker Nodes', body: 'Control plane: API Server, etcd (state), Scheduler, Controller Manager. Worker nodes: kubelet, kube-proxy, container runtime (containerd).' },
      { heading: 'Core Objects', body: 'Pod (1+ containers), Deployment (manages replicas), Service (network endpoint), Ingress (HTTP routing), ConfigMap (config), Secret (sensitive), PersistentVolume (storage).' },
      { heading: 'Declarative', body: 'You declare desired state in YAML. K8s continuously reconciles reality to match. If a pod dies, K8s restarts it. If you scale to 5, K8s creates 5.' },
      { heading: 'Helm', body: 'Package manager for K8s. Charts = templated YAML collections. `helm install my-postgres bitnami/postgresql` installs complex apps with one command.' },
    ],
    codeSample: {
      language: 'yaml',
      code: `# deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: hunter-api
spec:
  replicas: 3
  selector:
    matchLabels: { app: hunter-api }
  template:
    metadata:
      labels: { app: hunter-api }
    spec:
      containers:
      - name: api
        image: ghcr.io/myorg/hunter-api:1.0.0
        ports: [{ containerPort: 3000 }]
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef: { name: db-secret, key: url }
        resources:
          requests: { cpu: "100m", memory: "128Mi" }
          limits:   { cpu: "500m", memory: "512Mi" }
        livenessProbe:
          httpGet: { path: /health, port: 3000 }
---
apiVersion: v1
kind: Service
metadata: { name: hunter-api }
spec:
  selector: { app: hunter-api }
  ports: [{ port: 80, targetPort: 3000 }]`,
    },
    quiz: [
      {
        question: 'Where did Kubernetes originate?',
        options: ['Amazon AWS', 'Google (from Borg)', 'Microsoft Azure', 'CNCF'],
        correct: 1,
        explanation: 'K8s originated from Google\'s internal Borg system, open-sourced in 2014 and donated to CNCF.',
      },
      {
        question: 'What is the smallest deployable unit in Kubernetes?',
        options: ['Container', 'Pod', 'Deployment', 'Service'],
        correct: 1,
        explanation: 'A Pod is the smallest deployable unit — it contains 1+ containers that share network and storage.',
      },
      {
        question: 'What does Helm do for Kubernetes?',
        options: ['Monitors clusters', 'Package manager — installs complex apps via charts', 'Auto-scales pods', 'Provides TLS'],
        correct: 1,
        explanation: 'Helm is the package manager for K8s. Charts are templated YAML bundles. `helm install` deploys complex apps with one command.',
      },
    ],
  },
  {
    id: 28, arc: 5, arcName: 'Jujutsu Corps', arcColor: '#22d3ee',
    title: 'Terraform',
    rankFrom: 'SSS', rankTo: 'SSS+', xp: 250, skill: 'Infrastructure as Code',
    titleUnlocked: 'IaC Master',
    intro: 'Manual infrastructure is fragile, undocumented, and irreproducible. Terraform turns infrastructure into code — versioned, reviewable, automatable. The Binding Vow between developer and operator.',
    questDescription: 'Learn IaC concepts, HCL syntax, Terraform workflow (init/plan/apply), state management, variables, and modules.',
    concepts: [
      { heading: 'Created by HashiCorp (2014)', body: 'Terraform is an IaC tool by HashiCorp. Declarative — describe desired infrastructure, Terraform creates/updates/destroys it. Supports 200+ providers.' },
      { heading: 'HCL (HashiCorp Config Language)', body: 'Declarative language for infrastructure. Block types: terraform, provider, resource, variable, output. Resources are the main building blocks.' },
      { heading: 'State File', body: 'terraform.tfstate — JSON record of what exists. Terraform compares state vs config to compute a plan. Store remotely (S3+DynamoDB) for team use. NEVER commit to Git.' },
      { heading: 'Workflow', body: '`terraform init` (download providers) → `plan` (preview changes) → `apply` (execute) → `destroy` (tear down). Always review the plan before applying.' },
      { heading: 'OpenTofu Fork (2023)', body: 'HashiCorp changed Terraform license to BSL in 2023 (restrictive). Linux Foundation forked it as OpenTofu (truly open source, MPL 2.0). Mostly interchangeable.' },
    ],
    codeSample: {
      language: 'hcl',
      code: `# main.tf
terraform {
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 5.0" }
  }
  backend "s3" {
    bucket = "my-terraform-state"
    key    = "prod/terraform.tfstate"
    region = "us-east-1"
  }
}

provider "aws" { region = "us-east-1" }

resource "aws_instance" "api" {
  ami           = "ami-0c55b159cbfafe1f0"
  instance_type = var.env == "prod" ? "t3.large" : "t3.micro"
  tags          = { Name = "HunterAPI" }
}

variable "env" { type = string, default = "dev" }
output "ip"    { value = aws_instance.api.public_ip }`,
    },
    quiz: [
      {
        question: 'Why must Terraform state NOT be committed to Git?',
        options: ['It\'s too large', 'It may contain secrets and concurrent edits corrupt it', 'It changes too often', 'Git doesn\'t support JSON'],
        correct: 1,
        explanation: 'State files may contain secrets (DB passwords, keys). Concurrent edits cause corruption. Store remotely (S3+DynamoDB for locking) instead.',
      },
      {
        question: 'What does `terraform plan` do?',
        options: ['Applies changes', 'Previews what will change without applying', 'Deletes infrastructure', 'Initializes providers'],
        correct: 1,
        explanation: '`terraform plan` compares your config to current state and shows what will be added/changed/destroyed. Does NOT execute — always review before `apply`.',
      },
      {
        question: 'What is OpenTofu?',
        options: ['A new programming language', 'Open-source fork of Terraform (2023, MPL 2.0)', 'Terraform\'s successor by HashiCorp', 'A container format'],
        correct: 1,
        explanation: 'After HashiCorp changed Terraform\'s license to BSL (2023), the Linux Foundation forked it as OpenTofu — truly open source under MPL 2.0.',
      },
    ],
  },
  {
    id: 29, arc: 5, arcName: 'Jujutsu Corps', arcColor: '#22d3ee',
    title: 'Monitoring & Observability',
    rankFrom: 'SSS', rankTo: 'SSS+', xp: 200, skill: 'Observability Mastery',
    titleUnlocked: 'Observability Master',
    intro: 'In the dark, you cannot fight what you cannot see. Monitoring turns the dark into light — every error, every slow query, every dropped packet becomes visible. The Jujutsu sorcerer who monitors wins the battles others don\'t even know they\'re in.',
    questDescription: 'Learn the three pillars (metrics, logs, traces), Prometheus, Grafana, Sentry, OpenTelemetry, and SLOs/SLIs/SLAs.',
    concepts: [
      { heading: 'Three Pillars', body: 'Metrics (numeric data over time — CPU, req/sec), Logs (discrete events with context), Traces (request flow across services). All three for full observability.' },
      { heading: 'Prometheus + Grafana', body: 'Prometheus (SoundCloud, 2012) = metrics collection, pull model, PromQL. Grafana = visualization dashboards. De facto standard for K8s monitoring.' },
      { heading: 'Sentry', body: 'Error tracking. Captures exceptions with stack traces, request context, user info, breadcrumbs. Groups similar errors. Supports JS, Python, Java, Go, 70+ platforms.' },
      { heading: 'OpenTelemetry', body: 'CNCF project, vendor-neutral API for metrics/logs/traces. Instrument once, ship to any backend (Jaeger, Datadog, Honeycomb). De facto standard since 2024.' },
      { heading: 'SLO/SLI/SLA', body: 'SLI = metric you measure (99.9% requests <500ms). SLO = target (99.9% uptime/month). SLA = contract with customers (99.5% or refund). Error budget = 100% - SLO.' },
    ],
    codeSample: {
      language: 'yaml',
      code: `# Prometheus alerting rules
groups:
  - name: api
    rules:
      - alert: HighErrorRate
        expr: |
          rate(http_requests_total{status_code=~"5.."}[5m])
          / rate(http_requests_total[5m]) > 0.05
        for: 5m
        labels: { severity: critical }
        annotations:
          summary: "5xx errors >5% on {{ $labels.service }}"

      - alert: HighLatency
        expr: |
          histogram_quantile(0.95,
            rate(http_request_duration_seconds_bucket[5m])) > 1
        for: 10m
        labels: { severity: warning }`,
    },
    quiz: [
      {
        question: 'What are the three pillars of observability?',
        options: ['CPU, Memory, Disk', 'Metrics, Logs, Traces', 'Frontend, Backend, Database', 'Alerts, Dashboards, Reports'],
        correct: 1,
        explanation: 'Metrics (numeric over time), Logs (discrete events), Traces (request flow). Together they provide full observability.',
      },
      {
        question: 'What is an SLO (Service Level Objective)?',
        options: ['A type of error', 'Internal target for an SLI (e.g., 99.9% uptime/month)', 'A contract with customers', 'A monitoring tool'],
        correct: 1,
        explanation: 'SLO = internal target for an SLI. SLI = metric measured. SLA = external contract. Error budget = 100% - SLO.',
      },
      {
        question: 'What is OpenTelemetry?',
        options: ['A specific monitoring backend', 'A vendor-neutral API for instrumenting metrics/logs/traces', 'A type of database', 'A logging library only'],
        correct: 1,
        explanation: 'OpenTelemetry (CNCF) provides a single API to instrument code. Ship data to any backend (Jaeger, Datadog, Honeycomb). De facto standard since 2024.',
      },
    ],
  },

  // ─── ARC 6: KAIJU DEFENSE ─────────────────────────────────────────────
  {
    id: 30, arc: 6, arcName: 'Kaiju Defense', arcColor: '#ef4444',
    title: 'Message Queues',
    rankFrom: 'SSS', rankTo: 'SSS+', xp: 250, skill: 'Asynchronous Messaging',
    titleUnlocked: 'Message Master',
    intro: 'When a Kaiju attacks, you cannot fight alone. Message queues let your services communicate without waiting — every soldier fights independently, coordinated by messages flowing through the ranks.',
    questDescription: 'Learn queues vs topics vs streams, Kafka, RabbitMQ, AWS SQS/SNS, delivery semantics, and patterns like DLQ and Saga.',
    concepts: [
      { heading: 'Async Decoupling', body: 'Producer posts message in 1ms, moves on. Consumer processes when ready. Queue absorbs throughput differences. Enables retries, workload leveling.' },
      { heading: 'Queue vs Topic vs Stream', body: 'Queue (point-to-point, one consumer): SQS, RabbitMQ. Topic (pub/sub, all subscribers): SNS, NATS. Stream (append-only log, replay): Kafka, Kinesis.' },
      { heading: 'Apache Kafka (2011)', body: 'Created at LinkedIn. Distributed, partitioned, replicated append-only log. High throughput (millions/sec), durability, replay. Used by Netflix, Uber, Twitter.' },
      { heading: 'RabbitMQ (2007)', body: 'AMQP broker. More feature-rich than Kafka for traditional messaging: routing, topics, priorities, dead-letter queues. Lower throughput but more flexible.' },
      { heading: 'Delivery Semantics', body: 'At-most-once (may lose), at-least-once (may duplicate, consumers must be idempotent), exactly-once (theoretically impossible — emulated via idempotent consumers + transactional writes).' },
    ],
    codeSample: {
      language: 'javascript',
      code: `// Kafka producer (kafkajs)
import { Kafka } from "kafkajs";

const kafka = new Kafka({
  clientId: "hunter-service",
  brokers: ["kafka:9092"]
});

const producer = kafka.producer();
await producer.connect();
await producer.send({
  topic: "hunter-events",
  messages: [{
    key: "hunter-1",
    value: JSON.stringify({
      event: "level_up",
      hunterId: 1,
      newLevel: 99
    })
  }]
});

// Consumer (idempotent — same message twice = same result)
const consumer = kafka.consumer({ groupId: "analytics" });
await consumer.subscribe({ topic: "hunter-events" });
await consumer.run({
  eachMessage: async ({ message }) => {
    const event = JSON.parse(message.value.toString());
    await processEvent(event);  // MUST be idempotent!
  }
});`,
    },
    quiz: [
      {
        question: 'What\'s the difference between a queue and a topic?',
        options: ['They\'re the same', 'Queue = one consumer; Topic = all subscribers', 'Queue is faster', 'Topic is for errors only'],
        correct: 1,
        explanation: 'Queue = point-to-point (one consumer gets each message). Topic = pub/sub (all subscribers get each message).',
      },
      {
        question: 'Which message system is designed for high-throughput streaming with replay?',
        options: ['RabbitMQ', 'AWS SQS', 'Apache Kafka', 'Redis pub/sub'],
        correct: 2,
        explanation: 'Kafka is a distributed append-only log. Consumers can replay from any offset. Designed for millions of messages/sec.',
      },
      {
        question: 'Why must message consumers be idempotent?',
        options: ['For better performance', 'At-least-once delivery may deliver duplicates; idempotent processing = same result', 'To save memory', 'It\'s required by Kafka'],
        correct: 1,
        explanation: 'Most systems provide at-least-once delivery (may duplicate). Idempotent consumers ensure processing the same message twice has the same effect as once.',
      },
    ],
  },
  {
    id: 31, arc: 6, arcName: 'Kaiju Defense', arcColor: '#ef4444',
    title: 'gRPC & Protocol Buffers',
    rankFrom: 'SSS', rankTo: 'SSS+', xp: 200, skill: 'High-Performance RPC',
    titleUnlocked: 'RPC Master',
    intro: 'REST speaks the language of documents. gRPC speaks the language of programs — binary, typed, fast. When microseconds matter, when services talk to services, gRPC is the weapon of choice.',
    questDescription: 'Learn Protocol Buffers (proto3), gRPC communication patterns, code generation, and gRPC vs REST.',
    concepts: [
      { heading: 'gRPC by Google (2015)', body: 'High-performance RPC framework. Uses HTTP/2 (multiplexing, binary framing) + Protocol Buffers (binary serialization). 5-10x faster than REST+JSON.' },
      { heading: 'Protocol Buffers (proto3)', body: 'Google\'s language-neutral serialization format. Smaller + faster than JSON. Strongly typed via .proto files. Field numbers (not names) identify fields in binary.' },
      { heading: '4 Communication Patterns', body: 'Unary (single req/resp), Server streaming (one req, stream of resp), Client streaming (stream req, single resp), Bidirectional streaming (both stream).' },
      { heading: 'Code Generation', body: 'protoc compiler generates client + server stubs from .proto files. Both sides get type-safe code matching the contract. Eliminates entire classes of bugs.' },
      { heading: 'gRPC vs REST', body: 'gRPC: 5-10x faster, typed, streaming, code-gen. REST: human-readable, universal browser support, mature tooling. Use gRPC for service-to-service, REST for public APIs.' },
    ],
    codeSample: {
      language: 'protobuf',
      code: `// hunter.proto
syntax = "proto3";
package hunter.v1;

message Hunter {
  int32 id = 1;
  string name = 2;
  int32 level = 3;
  string rank = 4;
  repeated string skills = 5;
}

message GetHunterRequest { int32 id = 1; }
message ListHuntersResponse { repeated Hunter hunters = 1; }

service HunterService {
  rpc GetHunter(GetHunterRequest) returns (Hunter);
  rpc ListHunters(ListHuntersRequest) returns (ListHuntersResponse);
  rpc StreamHunters(StreamRequest) returns (stream Hunter);  // server streaming
}

// Generate code: protoc --go_out=. --go-grpc_out=. hunter.proto`,
    },
    quiz: [
      {
        question: 'Why is gRPC faster than REST+JSON?',
        options: ['It uses better algorithms', 'HTTP/2 multiplexing + Protobuf binary serialization', 'It skips TLS', 'It uses UDP'],
        correct: 1,
        explanation: 'gRPC uses HTTP/2 (multiplexing, header compression) and Protocol Buffers (binary, smaller than JSON text). Typically 5-10x faster.',
      },
      {
        question: 'In a .proto file, what identifies a field in the binary encoding?',
        options: ['Field name', 'Field number', 'Field type', 'Field order'],
        correct: 1,
        explanation: 'Field numbers (1, 2, 3...) identify fields in binary. Once in use, never reuse — would break backward compatibility. Reserve removed numbers.',
      },
      {
        question: 'Which gRPC pattern lets the server stream many responses to one request?',
        options: ['Unary', 'Server streaming', 'Client streaming', 'Bidirectional streaming'],
        correct: 1,
        explanation: 'Server streaming: client sends one request, server streams many responses. Useful for large result sets, live logs, real-time updates.',
      },
    ],
  },
  {
    id: 32, arc: 6, arcName: 'Kaiju Defense', arcColor: '#ef4444',
    title: 'Serverless Architecture',
    rankFrom: 'SSS', rankTo: 'SSS+', xp: 200, skill: 'Function-as-a-Service',
    titleUnlocked: 'Serverless Master',
    intro: 'Serverless is not about no servers — it\'s about not thinking about servers. The cloud provider handles them; you write functions. Pay per execution. Scale to zero. The ultimate flexibility.',
    questDescription: 'Learn FaaS concepts, AWS Lambda, Cloudflare Workers, cold starts, the cost model, and when to use serverless.',
    concepts: [
      { heading: 'AWS Lambda (2014)', body: 'First major FaaS. Pay per invocation + per GB-second. Free tier: 1M requests/month. Supports Node.js, Python, Java, Go, Rust, .NET. 15-min max execution.' },
      { heading: 'Cloudflare Workers', body: 'Run JS/TS/WASM at the edge (300+ locations). V8 isolates (not containers) — start in <5ms, NO cold starts. Free tier: 100K req/day.' },
      { heading: 'Cold Starts', body: 'Latency penalty when function invoked after idle. Provider provisions container, loads code, initializes runtime. Typically 500ms-3s. Reduce via: smaller bundles, lighter runtimes, provisioned concurrency.' },
      { heading: 'Cost Model', body: 'Per-invocation + per-GB-second. Cheap for sporadic workloads (1M req/month = ~$0.60). Expensive for steady high-traffic (a $20 VPS may be cheaper).' },
      { heading: 'When to Use', body: 'Good: sporadic traffic, event-driven, prototypes, batch processing. Bad: steady high traffic, long-running tasks, latency-sensitive, stateful apps.' },
    ],
    codeSample: {
      language: 'typescript',
      code: `// Cloudflare Worker — runs at the edge, no cold start
export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);

    if (url.pathname === "/api/hunters") {
      // Read from D1 (SQLite at edge)
      const { results } = await env.DB.prepare(
        "SELECT * FROM hunters"
      ).all();
      return Response.json(results);
    }

    // Edge A/B testing
    const variant = Math.random() < 0.5 ? "A" : "B";
    const response = await fetch(
      variant === "A" ? "https://a.example.com" : "https://b.example.com"
    );
    response.headers.set("Set-Cookie", \`variant=\${variant}\`);
    return response;
  }
};`,
    },
    quiz: [
      {
        question: 'Why don\'t Cloudflare Workers have cold starts?',
        options: ['They use containers', 'They use V8 isolates that start in <5ms', 'They pre-warm instances', 'They don\'t run real code'],
        correct: 1,
        explanation: 'Workers use V8 isolates (same engine as Chrome) — start in <5ms. Traditional FaaS (Lambda) uses containers, which have cold starts.',
      },
      {
        question: 'When is serverless MORE expensive than a VPS?',
        options: ['Never — serverless is always cheaper', 'For steady high-traffic workloads', 'For sporadic workloads', 'For event-driven workloads'],
        correct: 1,
        explanation: 'Serverless is per-invocation. For steady high traffic, reserved capacity (VPS, dedicated) is cheaper. Serverless wins for sporadic workloads.',
      },
      {
        question: 'What is a "cold start" in serverless?',
        options: ['A server reboot', 'Latency penalty when function invoked after idle (provider provisions container)', 'A type of error', 'Cold weather affecting servers'],
        correct: 1,
        explanation: 'Cold start = provider must provision container, load code, initialize runtime. Adds 500ms-3s to first request after idle. Subsequent requests are "warm."',
      },
    ],
  },
  {
    id: 33, arc: 6, arcName: 'Kaiju Defense', arcColor: '#ef4444',
    title: 'Microservices',
    rankFrom: 'SSS', rankTo: 'SSS+', xp: 250, skill: 'Distributed Architecture',
    titleUnlocked: 'Distributed Architect',
    intro: 'A monolith is one giant Kaiju — powerful but vulnerable. Microservices are an army of specialized soldiers — each small, focused, replaceable. Together they achieve what no single Kaiju could.',
    questDescription: 'Learn microservices vs monolith, service decomposition, API Gateway, distributed transactions (Saga), and resilience patterns.',
    concepts: [
      { heading: 'Term coined 2011', body: 'Popularized by Martin Fowler and James Lewis in 2014. Small, independent services that deploy separately, owned by small teams, built around business capabilities.' },
      { heading: 'Service Decomposition', body: 'Cut by business capability (orders, users, billing), NOT by technical layer (UI, DB). Use Domain-Driven Design (DDD) to find Bounded Contexts.' },
      { heading: 'API Gateway', body: 'Single entry point for clients. Handles auth, rate limiting, routing, response aggregation, TLS termination. Tools: Kong, AWS API Gateway, NGINX, Traefik, Envoy.' },
      { heading: 'Saga Pattern', body: 'Distributed transaction = sequence of local transactions, each emitting an event. If any fails, compensating transactions roll back. Better than 2PC (which is slow and blocking).' },
      { heading: 'Circuit Breaker', body: 'Stop calling failing services to prevent cascading failures. After N failures, "open" circuit (fail fast). Periodically test recovery. Libraries: opossum (Node), resilience4j (Java).' },
    ],
    codeSample: {
      language: 'javascript',
      code: `// Circuit breaker (Node.js, opossum)
import CircuitBreaker from "opossum";

const options = {
  timeout: 5000,                       // fail if >5s
  errorThresholdPercentage: 50,        // open at 50% errors
  resetTimeout: 30000                  // try again after 30s
};

const breaker = new CircuitBreaker(callExternalService, options);

breaker.on("open",  () => console.log("Circuit OPEN — failing fast"));
breaker.on("close", () => console.log("Circuit CLOSED — recovered"));

// Falls back when circuit is open
const result = await breaker.fire()
  .catch(() => ({ cached: true, data: getCached() }));

// Retry with exponential backoff + jitter
async function fetchWithRetry(url, max = 3) {
  for (let i = 0; i < max; i++) {
    try { return await fetch(url); }
    catch (e) {
      if (i === max - 1) throw e;
      const delay = Math.pow(2, i) * 1000 + Math.random() * 500;
      await new Promise(r => setTimeout(r, delay));
    }
  }
}`,
    },
    quiz: [
      {
        question: 'When should you adopt microservices over a monolith?',
        options: ['Always for new projects', 'When team is large enough that monolithic deploys cause coordination pain', 'For MVPs', 'When you have <5 developers'],
        correct: 1,
        explanation: 'Start with a monolith. Extract microservices only when team size and scaling demands justify the complexity. Premature microservices are a costly mistake.',
      },
      {
        question: 'What pattern solves distributed transactions in microservices?',
        options: ['2PC (Two-Phase Commit)', 'Saga pattern', 'ACID transactions', 'Database joins'],
        correct: 1,
        explanation: 'Saga breaks distributed tx into local transactions + events. If any fails, compensating transactions roll back. Better than 2PC (slow, blocking).',
      },
      {
        question: 'What does a circuit breaker do?',
        options: ['Encrypts traffic', 'Stops calling failing services to prevent cascading failures', 'Routes requests', 'Caches responses'],
        correct: 1,
        explanation: 'Circuit breaker stops calling a failing service after N failures, "opening" the circuit (fail fast). Periodically tests recovery, "closes" when healthy.',
      },
    ],
  },
  {
    id: 34, arc: 6, arcName: 'Kaiju Defense', arcColor: '#ef4444',
    title: 'Penetration Testing',
    rankFrom: 'SSS', rankTo: 'SSS+', xp: 200, skill: 'Offensive Security',
    titleUnlocked: 'Security Auditor',
    intro: 'To defend against a Kaiju, you must think like a Kaiju. Penetration testing is the art of attacking your own systems — finding weaknesses before the enemy does. The best defender is a reformed attacker.',
    questDescription: 'Learn OWASP Top 10 (2021), pentesting methodology, Burp Suite, OWASP ZAP, Nmap, and common vulnerabilities.',
    concepts: [
      { heading: 'OWASP Top 10:2021', body: 'A01 Broken Access Control, A02 Cryptographic Failures, A03 Injection, A04 Insecure Design, A05 Security Misconfiguration, A06 Vulnerable Components, A07 Auth Failures, A08 Integrity Failures, A09 Logging Failures, A10 SSRF.' },
      { heading: 'Pentesting Methodology', body: 'Reconnaissance → Scanning (Nmap) → Vulnerability Assessment → Exploitation (Metasploit) → Post-Exploitation → Reporting. Only test apps you own or have written permission to test.' },
      { heading: 'Burp Suite', body: 'Leading web pentesting tool by PortSwigger. Intercepting proxy — inspect/modify/replay requests. Repeater for manual testing, Intruder for fuzzing, Scanner (Pro) for auto-detection.' },
      { heading: 'OWASP ZAP', body: 'Open-source alternative to Burp. Free, scriptable, integrates with CI/CD. Good for automated security scanning in pipelines.' },
      { heading: 'Nmap', body: 'Network scanner. Discovers open ports, identifies services/versions, detects OS. `nmap -sV -A example.com` for aggressive scan. NSE scripting engine for advanced detection.' },
    ],
    codeSample: {
      language: 'javascript',
      code: `// VULNERABLE to SQL injection
app.get("/hunters", (req, res) => {
  // Attacker: ?name=' OR '1'='1
  db.query("SELECT * FROM hunters WHERE name = '" + req.query.name + "'");
});

// SECURE — parameterized query
app.get("/hunters", (req, res) => {
  db.query("SELECT * FROM hunters WHERE name = $1", [req.query.name]);
});

// VULNERABLE to XSS
element.innerHTML = "Hello, " + userInput;
// Attacker: <script>steal(document.cookie)</script>

// SECURE — textContent doesn't parse HTML
element.textContent = "Hello, " + userInput;

// SECURE (React) — auto-escapes
return <div>Hello, {name}</div>;  // safe by default`,
    },
    quiz: [
      {
        question: 'What is A01 in the OWASP Top 10:2021?',
        options: ['Injection', 'Broken Access Control', 'XSS', 'CSRF'],
        correct: 1,
        explanation: 'A01 = Broken Access Control (users accessing resources they shouldn\'t, IDOR, missing auth). Moved to #1 in 2021 (was #5 in 2017).',
      },
      {
        question: 'How do you prevent SQL injection?',
        options: ['Use regex validation', 'Use parameterized queries (placeholders, not string concat)', 'Encrypt the database', 'Use HTTPS'],
        correct: 1,
        explanation: 'Parameterized queries (placeholders like $1) separate code from data. The DB driver handles escaping. Never string-concatenate user input into SQL.',
      },
      {
        question: 'Which tool is the leading open-source web app scanner (free, CI/CD-friendly)?',
        options: ['Burp Suite', 'OWASP ZAP', 'Nmap', 'Metasploit'],
        correct: 1,
        explanation: 'OWASP ZAP (Zed Attack Proxy) is the leading open-source web app scanner. Free, scriptable, integrates well with CI/CD pipelines.',
      },
    ],
  },
  {
    id: 35, arc: 6, arcName: 'Kaiju Defense', arcColor: '#ef4444',
    title: 'Encryption & Cryptography',
    rankFrom: 'SSS', rankTo: 'SSS+', xp: 200, skill: 'Cryptographic Mastery',
    titleUnlocked: 'Crypto Master',
    intro: 'Cryptography is the art of secrets. It turns readable into unreadable, known into unknown. Without it, every secret you transmit is public. Master crypto, and your data stays yours.',
    questDescription: 'Learn symmetric vs asymmetric encryption, AES, RSA, ECC, hashing (bcrypt/Argon2id), TLS, and digital signatures.',
    concepts: [
      { heading: 'Symmetric vs Asymmetric', body: 'Symmetric (AES, ChaCha20): same key for encrypt+decrypt, fast, hard key distribution. Asymmetric (RSA, ECC): public/private keypair, slow, enables key exchange + signatures.' },
      { heading: 'AES-256-GCM', body: 'Advanced Encryption Standard (NIST 2001). Symmetric, hardware-accelerated, universally supported. GCM mode = authenticated encryption (confidentiality + integrity). Use AES-256-GCM, NOT plain AES-CBC.' },
      { heading: 'Password Hashing', body: 'NEVER use plain SHA-256 for passwords — too fast, GPU brute-forceable. Use bcrypt (12+ rounds) or Argon2id (OWASP 2022 recommendation, PHC winner 2015). Slow = secure.' },
      { heading: 'TLS 1.3 (2018)', body: 'Transport Layer Security, RFC 8446. Simplified handshake, removed weak crypto. HTTPS = HTTP over TLS. Let\'s Encrypt gives free certs. Test with ssllabs.com.' },
      { heading: 'Never Invent Crypto', body: 'Use established, audited libraries (OpenSSL, libsodium, Web Crypto API). Crypto bugs are subtle and catastrophic. Even experts get it wrong — amateurs definitely will.' },
    ],
    codeSample: {
      language: 'javascript',
      code: `// Password hashing with Argon2id (recommended)
import argon2 from "argon2";

// Hash (auto-generates salt)
const hash = await argon2.hash(password, {
  type: argon2.argon2id,
  memoryCost: 65536,   // 64 MB
  timeCost: 3,
  parallelism: 4
});

// Verify (constant-time, prevents timing attacks)
const valid = await argon2.verify(hash, password);

// Free TLS with Let's Encrypt
// sudo certbot --nginx -d example.com
// Auto-renews every 90 days

// Digital signatures (RSA)
import { sign, verify } from "node:crypto";
const signature = sign("sha256", Buffer.from(msg), privateKey);
const isValid = verify("sha256", Buffer.from(msg), publicKey, signature);`,
    },
    quiz: [
      {
        question: 'Why should you NEVER use plain SHA-256 for password hashing?',
        options: ['It\'s too slow', 'It\'s too fast — vulnerable to GPU brute force', 'It\'s broken', 'It\'s deprecated'],
        correct: 1,
        explanation: 'SHA-256 is designed to be fast — bad for passwords because attackers can brute-force millions/sec. Use slow algorithms: bcrypt (12+ rounds) or Argon2id.',
      },
      {
        question: 'What\'s the difference between symmetric and asymmetric encryption?',
        options: ['Symmetric is more secure', 'Symmetric uses one key; asymmetric uses public/private keypair', 'Asymmetric is faster', 'They\'re the same'],
        correct: 1,
        explanation: 'Symmetric (AES): same key for encrypt+decrypt, fast, key distribution hard. Asymmetric (RSA, ECC): public/private keypair, slow, enables key exchange + signatures.',
      },
      {
        question: 'Which password hashing algorithm does OWASP recommend (2022+)?',
        options: ['MD5', 'SHA-256', 'bcrypt with 4 rounds', 'Argon2id'],
        correct: 3,
        explanation: 'OWASP recommends Argon2id (PHC winner 2015) for new systems. bcrypt with 12+ rounds is still acceptable for existing systems.',
      },
    ],
  },
  {
    id: 36, arc: 6, arcName: 'Kaiju Defense', arcColor: '#ef4444',
    title: 'OAuth 2.0 Deep Dive',
    rankFrom: 'SSS', rankTo: 'SSS+', xp: 250, skill: 'Authorization Mastery',
    titleUnlocked: 'Auth Master',
    intro: 'OAuth 2.0 is the language of delegated access. "Let this app read my GitHub repos, but not my password." Master the flows, and you give users control over their data without sacrificing security.',
    questDescription: 'Learn OAuth 2.0 roles, flows (Auth Code + PKCE, Client Credentials), token types, OpenID Connect, and implementation.',
    concepts: [
      { heading: 'OAuth 2.0 (RFC 6749, 2012)', body: 'Authorization framework — lets users grant third-party apps limited access without sharing passwords. "Login with Google" = OAuth 2.0. OAuth 2.1 (draft) deprecates insecure flows.' },
      { heading: 'Authorization, NOT Authentication', body: 'OAuth = "what can this app do?" OpenID Connect (OIDC) = "who is this user?" (adds id_token JWT). Most "Login with X" buttons use OIDC.' },
      { heading: 'Auth Code + PKCE', body: 'Recommended flow for ALL client types (web, mobile, SPA). PKCE (RFC 7636) prevents code interception by binding code to a verifier only the original client knows.' },
      { heading: 'Client Credentials', body: 'Server-to-server flow (no user). Client authenticates with client_id + client_secret, gets access token scoped to its own permissions.' },
      { heading: 'Token Security', body: 'Access tokens: memory or sessionStorage (NOT localStorage — XSS). Refresh tokens: httpOnly, secure, SameSite=Strict cookies. Short access (15min) + long refresh (7 days).' },
    ],
    codeSample: {
      language: 'typescript',
      code: `// NextAuth.js — easiest OAuth in Next.js
import NextAuth from "next-auth";
import GitHubProvider from "next-auth/providers/github";

const handler = NextAuth({
  providers: [
    GitHubProvider({
      clientId: process.env.GITHUB_ID,
      clientSecret: process.env.GITHUB_SECRET,
      scope: "read:user user:email"
    })
  ],
  callbacks: {
    async jwt({ token, account }) {
      if (account) token.accessToken = account.access_token;
      return token;
    },
    async session({ session, token }) {
      session.accessToken = token.accessToken;
      return session;
    }
  }
});

export { handler as GET, handler as POST };

// PKCE flow (manual):
// 1. Generate code_verifier (random 64 chars)
// 2. code_challenge = base64url(sha256(code_verifier))
// 3. Redirect to provider with code_challenge
// 4. Exchange code + code_verifier for tokens`,
    },
    quiz: [
      {
        question: 'What\'s the difference between OAuth 2.0 and OpenID Connect?',
        options: ['They\'re the same', 'OAuth = authorization; OIDC = authentication (adds id_token)', 'OAuth is newer', 'OIDC replaces OAuth'],
        correct: 1,
        explanation: 'OAuth 2.0 = authorization (what can this app do?). OIDC = authentication layer on top (who is this user?), adds id_token JWT with user claims.',
      },
      {
        question: 'Which OAuth flow is recommended for ALL client types in 2024?',
        options: ['Implicit', 'Resource Owner Password', 'Authorization Code + PKCE', 'Client Credentials'],
        correct: 2,
        explanation: 'Auth Code + PKCE is recommended for all clients (web, mobile, SPA). PKCE prevents code interception. Implicit and ROPC are deprecated in OAuth 2.1.',
      },
      {
        question: 'Where should you store refresh tokens in a web app?',
        options: ['localStorage', 'sessionStorage', 'httpOnly, secure, SameSite=Strict cookies', 'In the URL'],
        correct: 2,
        explanation: 'Refresh tokens are long-lived and high-value. Store in httpOnly (no JS access), secure (HTTPS only), SameSite=Strict (CSRF protection) cookies.',
      },
    ],
  },

  // ─── ARC 7: SHADOW THRONE ─────────────────────────────────────────────
  {
    id: 37, arc: 7, arcName: 'Shadow Throne', arcColor: '#fbbf24',
    title: 'LLM Fine-tuning',
    rankFrom: 'SSS', rankTo: 'SSS+', xp: 300, skill: 'AI Mastery',
    titleUnlocked: 'AI Master',
    intro: 'The throne of shadows is built on intelligence — artificial and human. Large Language Models are the new sorcery. Master them, and your apps gain powers that were science fiction a decade ago.',
    questDescription: 'Learn LLM providers, calling APIs, RAG (Retrieval-Augmented Generation), fine-tuning methods (LoRA/QLoRA), and embeddings.',
    concepts: [
      { heading: 'GPT-3 (2020) → ChatGPT (2022)', body: 'Modern LLM era began with GPT-3 (OpenAI, June 2020). ChatGPT (Nov 2022) brought LLMs to mainstream. Current leaders: GPT-4o, Claude 3.5, Gemini 1.5, Llama 3.1 (open).' },
      { heading: 'Prompting vs RAG vs Fine-tuning', body: 'Prompting: free, quick. RAG: retrieve docs, inject into prompt (90% of "know my data" use cases). Fine-tuning: train on your data (for behavior/style, not knowledge). Pre-training: train from scratch (millions of $).' },
      { heading: 'RAG Pattern', body: 'Embed documents → store in vector DB (Pinecone, Chroma) → at query, embed question → find similar docs → inject into LLM prompt → grounded answer. Reduces hallucinations.' },
      { heading: 'LoRA (2021)', body: 'Low-Rank Adaptation (Hu et al., arxiv 2106.09685). Train small "adapter" matrices on top of frozen model. Near-full quality at fraction of cost. QLoRA = LoRA on quantized (4-bit) model.' },
      { heading: 'Embeddings', body: 'Numerical representations of text as high-dim vectors (e.g., 1536 dims for OpenAI text-embedding-3-small). Similar texts have similar vectors. Power semantic search, RAG, clustering.' },
    ],
    codeSample: {
      language: 'javascript',
      code: `// OpenAI API call
import OpenAI from "openai";
const openai = new OpenAI();

const response = await openai.chat.completions.create({
  model: "gpt-4o-mini",
  messages: [
    { role: "system", content: "You are a hunter guide." },
    { role: "user", content: "What's a gate?" }
  ],
  temperature: 0.7,
  stream: true  // token-by-token streaming
});

// RAG: retrieve docs, inject into prompt
const questionEmbedding = await openai.embeddings.create({
  model: "text-embedding-3-small",
  input: question
});

const similarDocs = await vectorDB.query({
  vector: questionEmbedding.data[0].embedding,
  topK: 5
});

const context = similarDocs.map(d => d.text).join("\\n\\n");
const prompt = \`Context: \${context}\\n\\nQuestion: \${question}\`;`,
    },
    quiz: [
      {
        question: 'What does RAG stand for?',
        options: ['Random Access Generation', 'Retrieval-Augmented Generation', 'Rapid API Gateway', 'Recursive Algorithm Graph'],
        correct: 1,
        explanation: 'RAG = Retrieval-Augmented Generation. Retrieve relevant docs from knowledge base, inject into LLM prompt. Reduces hallucinations, enables domain-specific answers.',
      },
      {
        question: 'When should you choose RAG over fine-tuning?',
        options: ['Never — fine-tuning is always better', 'For domain-specific knowledge that changes often (90% of "know my data" cases)', 'For changing the model\'s tone/style', 'When you have unlimited compute'],
        correct: 1,
        explanation: 'RAG is cheaper, faster to iterate, and works for 90% of knowledge-injection use cases. Fine-tune only for behavior/style customization, not knowledge.',
      },
      {
        question: 'What does LoRA do?',
        options: ['Trains a model from scratch', 'Trains small adapter matrices on top of a frozen model', 'Quantizes a model to 4-bit', 'Generates embeddings'],
        correct: 1,
        explanation: 'LoRA (Low-Rank Adaptation) trains small adapter matrices on a frozen base model. Near-full quality at fraction of cost. QLoRA = LoRA on quantized model.',
      },
    ],
  },
  {
    id: 38, arc: 7, arcName: 'Shadow Throne', arcColor: '#fbbf24',
    title: 'MLOps',
    rankFrom: 'SSS', rankTo: 'SSS+', xp: 250, skill: 'ML Operations',
    titleUnlocked: 'ML Commander',
    intro: 'A model trained but not deployed is theory. A model deployed but not monitored is a ticking bomb. MLOps turns ML from notebook experiments to production systems.',
    questDescription: 'Learn ML pipelines, MLflow, model deployment patterns, monitoring for drift, DVC, and Weights & Biases.',
    concepts: [
      { heading: 'DevOps for ML', body: 'MLOps applies DevOps principles (CI/CD, automation, observability) to ML\'s unique challenges: data drift, model degradation, reproducibility. 85% of ML projects never reach production.' },
      { heading: 'ML Pipeline', body: 'Data ingestion → validation → preprocessing → feature store → training → evaluation → registry → deployment → monitoring → retraining. Each stage automated.' },
      { heading: 'MLflow (Databricks, 2018)', body: 'Leading open-source MLOps platform. Tracking (log experiments), Projects (reproducible runs), Models (packaging), Model Registry (versioning). Framework-agnostic.' },
      { heading: 'Data Drift', body: 'Production data distribution changes from training data. Model performance degrades silently. Detect with KS test, PSI, KL divergence. Fix: retrain with recent data.' },
      { heading: 'Concept Drift', body: 'Relationship between features and target changes. E.g., customer behavior shifts during COVID. Track accuracy over time, retrain (possibly re-engineer features).' },
    ],
    codeSample: {
      language: 'python',
      code: `import mlflow
import mlflow.sklearn

# Track experiment
with mlflow.start_run(run_name="hunter_v1"):
    mlflow.log_param("n_estimators", 100)
    mlflow.log_param("max_depth", 10)

    model = RandomForestClassifier(n_estimators=100, max_depth=10)
    model.fit(X_train, y_train)

    accuracy = accuracy_score(y_test, model.predict(X_test))
    mlflow.log_metric("accuracy", accuracy)
    mlflow.sklearn.log_model(model, "rf_model")

# Deploy: load model from registry
model = mlflow.pyfunc.load_model("models:/hunter/Production")

# Monitor for drift (Evidently)
from evidently import Report
report = Report(metrics=["data_drift"])
report.run(reference_data=train, current=prod)
report.save_html("drift_report.html")`,
    },
    quiz: [
      {
        question: 'What percentage of ML projects never reach production?',
        options: ['10%', '50%', '85%', '95%'],
        correct: 2,
        explanation: 'Industry estimate: ~85% of ML projects never make it to production. Reasons: data pipelines, deployment complexity, monitoring gaps, organizational alignment — not model accuracy.',
      },
      {
        question: 'What is "data drift" in ML?',
        options: ['Model accuracy drops', 'Production data distribution changes from training data', 'Data is lost', 'Training takes too long'],
        correct: 1,
        explanation: 'Data drift = production input distribution changes from what the model was trained on. Model produces wrong predictions silently. Detect with statistical tests (KS, PSI).',
      },
      {
        question: 'What does MLflow\'s Model Registry do?',
        options: ['Trains models', 'Versions and stores trained models with stages (Dev/Staging/Prod)', 'Monitors models in production', 'Generates training data'],
        correct: 1,
        explanation: 'Model Registry versions models and tracks their stage (Dev/Staging/Production). Enables safe promotion of models through environments.',
      },
    ],
  },
  {
    id: 39, arc: 7, arcName: 'Shadow Throne', arcColor: '#fbbf24',
    title: 'Computer Vision',
    rankFrom: 'SSS', rankTo: 'SSS+', xp: 250, skill: 'Visual Intelligence',
    titleUnlocked: 'Six Eyes',
    intro: 'Computer Vision gives your AI the ability to see. Like the Six Eyes of Gojo Satoru, it perceives the world, identifies threats, and classifies everything in its gaze.',
    questDescription: 'Learn CV tasks, OpenCV, PyTorch/TensorFlow, Hugging Face, YOLO for detection, and image generation.',
    concepts: [
      { heading: 'AlexNet (2012) → ViT (2020)', body: 'Modern CV began with AlexNet (Krizhevsky, 2012) — deep CNN on GPUs won ImageNet by huge margin. Milestones: ResNet (2015), YOLO (2016), Vision Transformer (2020).' },
      { heading: 'CV Tasks', body: 'Classification (what?), Object Detection (where? — bounding boxes), Segmentation (pixel-level), OCR (text extraction), Face Recognition, Pose Estimation, Image Generation.' },
      { heading: 'OpenCV (Intel, 1999)', body: 'Most widely-used CV library for traditional (non-DL) operations: image I/O, filtering, edge detection, geometric transforms, feature extraction. Still essential for preprocessing.' },
      { heading: 'PyTorch vs TensorFlow', body: 'PyTorch (Meta, 2016): academic favorite, Pythonic, dynamic graphs. TensorFlow (Google, 2015): production deployments, Keras high-level API. PyTorch is the more common choice for new projects.' },
      { heading: 'YOLOv10 (2024)', body: 'You Only Look Once — leading real-time object detection. 30-60 FPS on consumer GPU. Used for security, retail analytics, autonomous vehicles. Current: YOLOv10.' },
    ],
    codeSample: {
      language: 'python',
      code: `# Hugging Face — easiest way to use pre-trained CV models
from transformers import pipeline

# Image classification
classifier = pipeline("image-classification",
                      model="google/vit-base-patch16-224")
result = classifier("cat.jpg")
# [{'score': 0.95, 'label': 'tabby cat'}, ...]

# Object detection
detector = pipeline("object-detection",
                    model="facebook/detr-resnet-50")
objects = detector("street.jpg")
# [{'score': 0.99, 'label': 'person',
#   'box': {'xmin': 100, 'ymin': 200, ...}}]

# YOLOv8 — real-time detection
from ultralytics import YOLO
model = YOLO("yolov8n.pt")
results = model("street.mp4", save=True, conf=0.5)`,
    },
    quiz: [
      {
        question: 'Which 2012 breakthrough launched the deep learning era for computer vision?',
        options: ['ResNet', 'AlexNet', 'VGG', 'Vision Transformer'],
        correct: 1,
        explanation: 'AlexNet (Krizhevsky, Sutskever, Hinton, 2012) won ImageNet by a huge margin using deep CNN + GPU. Launched the deep learning era.',
      },
      {
        question: 'What does object detection output that image classification does not?',
        options: ['Image quality', 'Bounding boxes (where objects are)', 'Color information', 'File size'],
        correct: 1,
        explanation: 'Classification = single label per image. Detection = bounding boxes around each object (where + what). Segmentation = pixel-level labels.',
      },
      {
        question: 'Which framework is the academic/research favorite for deep learning (2024)?',
        options: ['TensorFlow', 'PyTorch', 'Keras', 'JAX'],
        correct: 1,
        explanation: 'PyTorch (Meta, 2016) is the academic favorite — more Pythonic, dynamic graphs. TensorFlow is more common in production deployments. PyTorch for new projects.',
      },
    ],
  },
  {
    id: 40, arc: 7, arcName: 'Shadow Throne', arcColor: '#fbbf24',
    title: 'Natural Language Processing',
    rankFrom: 'SSS', rankTo: 'SSS+', xp: 200, skill: 'Language Understanding',
    titleUnlocked: 'Tongue Master',
    intro: 'NLP gives your AI the ability to understand human language. It reads, it interprets, it responds. Like a true shadow soldier — it understands your commands.',
    questDescription: 'Learn NLP tasks, spaCy, NLTK, Hugging Face Transformers, LLMs for NLP, and embeddings.',
    concepts: [
      { heading: 'Transformer (2017)', body: 'Paper "Attention Is All You Need" (Vaswani et al.) revolutionized NLP. Foundation of BERT, GPT, Llama — all modern LLMs. Line between "NLP" and "LLM" has blurred.' },
      { heading: 'NLP Tasks', body: 'Classification (spam/sentiment), NER (extract entities), Summarization, Translation, Question Answering, Text Generation, Speech Recognition (ASR), Speech Synthesis (TTS).' },
      { heading: 'spaCy (2014)', body: 'Leading industrial-strength NLP library. Fast, accurate, production-ready. Tokenization, POS tagging, NER, dependency parsing. Use for classical NLP (not LLM-based).' },
      { heading: 'Hugging Face Transformers', body: 'Unified API to 500K+ pre-trained models. pipeline() API for common tasks. Hub hosts community models. De facto standard for modern NLP.' },
      { heading: 'Embeddings & Semantic Search', body: 'Embeddings = numerical representations capturing semantic meaning. Similar texts have similar vectors. Power semantic search (find by meaning, not keyword), clustering, RAG.' },
    ],
    codeSample: {
      language: 'python',
      code: `from transformers import pipeline

# Sentiment analysis
classifier = pipeline("sentiment-analysis")
classifier("I love this anime!")
# [{'label': 'POSITIVE', 'score': 0.9998}]

# Named Entity Recognition
ner = pipeline("ner", aggregation_strategy="simple")
ner("Sung Jin-Woo founded the Ahjin Guild in Seoul.")
# [{'entity_group': 'PER', 'word': 'Sung Jin-Woo'},
#  {'entity_group': 'ORG', 'word': 'Ahjin Guild'},
#  {'entity_group': 'LOC', 'word': 'Seoul'}]

# Summarization
summarizer = pipeline("summarization")
summarizer(long_article, max_length=130, min_length=30)

# Question answering
qa = pipeline("question-answering")
qa(question="Who founded Ahjin?",
   context="Sung Jin-Woo founded the Ahjin Guild in Seoul.")
# {'answer': 'Sung Jin-Woo', 'score': 0.99}`,
    },
    quiz: [
      {
        question: 'Which 2017 paper revolutionized NLP and is the foundation of all modern LLMs?',
        options: ['"Sequence to Sequence Learning"', '"Attention Is All You Need" (Transformer)', '"BERT: Pre-training"', '"GPT-3: Language Models"'],
        correct: 1,
        explanation: '"Attention Is All You Need" (Vaswani et al., 2017) introduced the Transformer architecture. Foundation of BERT, GPT, Llama, Claude — every modern LLM.',
      },
      {
        question: 'Which library is the leading industrial-strength NLP library for traditional (non-LLM) tasks?',
        options: ['NLTK', 'spaCy', 'Transformers', 'Gensim'],
        correct: 1,
        explanation: 'spaCy (2014) is fast, accurate, production-ready. Tokenization, POS, NER, parsing. NLTK is for learning; spaCy is for production. Hugging Face for LLM-based NLP.',
      },
      {
        question: 'What do embeddings capture?',
        options: ['File size', 'Semantic meaning (similar texts → similar vectors)', 'Word count', 'Language syntax only'],
        correct: 1,
        explanation: 'Embeddings are numerical vectors capturing semantic meaning. Similar texts have similar vectors. Power semantic search, clustering, RAG.',
      },
    ],
  },
  {
    id: 41, arc: 7, arcName: 'Shadow Throne', arcColor: '#fbbf24',
    title: 'React Native Mobile',
    rankFrom: 'SSS', rankTo: 'SSS+', xp: 250, skill: 'Cross-Platform Mobile',
    titleUnlocked: 'Mobile Commander',
    intro: 'Your web skills are now your mobile weapons. React Native lets you build iOS and Android apps with the same React knowledge. One codebase, two platforms. The throne expands to every device.',
    questDescription: 'Learn React Native vs web, core components, Expo, React Navigation, state management, and native APIs.',
    concepts: [
      { heading: 'By Meta (2015)', body: 'React Native was created by Meta (Facebook) in 2015. Renders to native UI components (not webview) — apps look and feel native. Powers Facebook, Instagram, Shopify, Discord, Tesla.' },
      { heading: 'Core Components', body: '<View> (=div), <Text>, <Image>, <TextInput>, <FlatList> (efficient scrolling), <TouchableOpacity> (clickable), <SafeAreaView> (avoid notches), <Pressable> (better press states).' },
      { heading: 'Expo (2017)', body: 'Framework + platform for React Native. Managed workflow handles native complexity. Expo Go app for dev. EAS Build for production. Recommended starting point.' },
      { heading: 'React Navigation', body: 'Standard navigation library. Stack, Tab, Drawer navigators. Deep linking, state management. Every non-trivial RN app uses it.' },
      { heading: 'New Architecture (0.74+)', body: 'Fabric renderer + TurboModules — eliminates the JS bridge for faster, synchronous native calls. Hermes JS engine for better performance.' },
    ],
    codeSample: {
      language: 'tsx',
      code: `import { View, Text, FlatList, TouchableOpacity, StyleSheet } from "react-native";

function HunterList({ hunters }) {
  return (
    <FlatList
      data={hunters}
      keyExtractor={(item) => item.id.toString()}
      renderItem={({ item }) => (
        <TouchableOpacity
          style={styles.card}
          onPress={() => console.log("Selected:", item.name)}
        >
          <Text style={styles.name}>{item.name}</Text>
          <Text>Level {item.level} | {item.rank}-Rank</Text>
        </TouchableOpacity>
      )}
    />
  );
}

const styles = StyleSheet.create({
  card: { padding: 16, backgroundColor: "#fff", borderRadius: 8 },
  name: { fontSize: 18, fontWeight: "bold" }
});`,
    },
    quiz: [
      {
        question: 'When was React Native created and by whom?',
        options: ['Google, 2013', 'Meta (Facebook), 2015', 'Microsoft, 2017', 'Apple, 2014'],
        correct: 1,
        explanation: 'React Native was created by Meta (Facebook) in 2015. Renders to native UI components, not webview. Powers Instagram, Shopify, Discord.',
      },
      {
        question: 'What is Expo in React Native development?',
        options: ['A testing library', 'Framework + platform that handles native complexity (managed workflow)', 'A navigation library', 'A state management tool'],
        correct: 1,
        explanation: 'Expo (2017) provides a managed workflow that handles native iOS/Android complexity. Expo Go for dev, EAS Build for production. Recommended starting point.',
      },
      {
        question: 'Which React Native component is equivalent to <div> on web?',
        options: ['<Container>', '<View>', '<Div>', '<Box>'],
        correct: 1,
        explanation: '<View> is the fundamental container in React Native, equivalent to <div> on web. Other core components: <Text>, <Image>, <FlatList>.',
      },
    ],
  },
  {
    id: 42, arc: 7, arcName: 'Shadow Throne', arcColor: '#fbbf24',
    title: 'n8n Automation',
    rankFrom: 'SSS', rankTo: 'SSS+', xp: 200, skill: 'Visual Automation',
    titleUnlocked: 'Automation Mage',
    intro: 'n8n is the Automation Mage\'s spellbook. Visual workflows that connect any API, any service, any data source. No code required, but code is welcome. The throne automates itself.',
    questDescription: 'Learn n8n concepts (workflows, nodes, triggers), self-hosting, the Code node, and AI-powered workflows.',
    concepts: [
      { heading: 'Created 2019 by Jan Oberhauser', body: 'n8n (pronounced "n-eight-n") is open-source workflow automation. Node-based visual editor, 400+ integrations. Fair-code alternative to Zapier, Make, Workato.' },
      { heading: 'Core Concepts', body: 'Workflow = sequence of nodes. Node = single operation. Trigger = what starts it (webhook, cron, manual). Connection = data flow. Item = data unit. Expression = dynamic values via {{ }}.' },
      { heading: 'Self-Hosting', body: 'Run via Docker + PostgreSQL. Full data control (no third-party sees your data), no execution limits. Free for individuals.' },
      { heading: 'Code Node', body: 'Write JavaScript or Python directly in workflows. Killer feature: power of code + convenience of visual workflow. Transform, filter, call external APIs.' },
      { heading: 'AI Workflows', body: 'Deep LangChain integration. Build AI agents, RAG pipelines, LLM workflows visually. Prototyping AI applications without boilerplate code.' },
    ],
    codeSample: {
      language: 'yaml',
      code: `# docker-compose.yml — self-host n8n
services:
  n8n:
    image: n8nio/n8n:latest
    ports: ["5678:5678"]
    environment:
      - N8N_BASIC_AUTH_ACTIVE=true
      - N8N_BASIC_AUTH_USER=admin
      - N8N_BASIC_AUTH_PASSWORD=secure
      - DB_TYPE=postgresdb
      - DB_POSTGRESDB_HOST=postgres
      - N8N_ENCRYPTION_KEY=your-32-char-key
    volumes:
      - n8n_data:/home/node/.n8n
    depends_on: [postgres]

  postgres:
    image: postgres:16-alpine
    environment:
      - POSTGRES_DB=n8n
      - POSTGRES_USER=n8n
      - POSTGRES_PASSWORD=n8n_pass
    volumes:
      - pgdata:/var/lib/postgresql/data

volumes:
  n8n_data:
  pgdata:`,
    },
    quiz: [
      {
        question: 'What does n8n\'s Code node let you do?',
        options: ['Only run pre-built nodes', 'Write JavaScript or Python directly in workflows', 'Edit the n8n source code', 'Compile C code'],
        correct: 1,
        explanation: 'Code node = write JS or Python in your workflow. Power of code + convenience of visual editor. Transform, filter, call external APIs.',
      },
      {
        question: 'What advantage does self-hosting n8n have over Zapier?',
        options: ['More integrations', 'Full data control + no execution limits', 'Better UI', 'Free unlimited everything'],
        correct: 1,
        explanation: 'Self-hosting gives full data control (no third-party sees your data) and no execution limits. Free for individuals. Trade-off: you handle ops.',
      },
      {
        question: 'What is a "trigger" in n8n?',
        options: ['A type of error', 'What starts the workflow (webhook, cron, manual, app event)', 'A node type for filtering', 'A credential store'],
        correct: 1,
        explanation: 'Trigger = what starts the workflow. Types: webhook (HTTP), cron (schedule), manual (button), app event (e.g., new GitHub issue). Every workflow has one trigger.',
      },
    ],
  },
  {
    id: 43, arc: 7, arcName: 'Shadow Throne', arcColor: '#fbbf24',
    title: 'Agile & Scrum',
    rankFrom: 'SSS', rankTo: 'SSS+', xp: 150, skill: 'Team Leadership',
    titleUnlocked: 'Formation Master',
    intro: 'Agile is the battle formation of modern development. Adapt, iterate, deliver. Scrum is the specific formation — sprints, ceremonies, roles. Master both, and your team moves as one.',
    questDescription: 'Learn Agile Manifesto values, Scrum framework (roles, events, artifacts), user stories, and Kanban.',
    concepts: [
      { heading: 'Agile Manifesto (2001)', body: '17 developers at a Utah ski lodge codified Agile values: individuals over processes, working software over docs, customer collaboration over contracts, responding to change over plans.' },
      { heading: 'Scrum Roles', body: 'Product Owner (maximizes value, manages backlog), Scrum Master (facilitates, removes blockers), Developers (3-9 people who build the product, self-organizing).' },
      { heading: 'Scrum Events', body: 'Sprint Planning (2-4hr), Daily Scrum (15min), Sprint Review (1-2hr demo), Sprint Retrospective (1hr improve). Sprint = 1-4 weeks, 2 weeks common.' },
      { heading: 'Artifacts', body: 'Product Backlog (all desired work, ordered), Sprint Backlog (committed for this sprint), Increment (working software produced, must meet Definition of Done).' },
      { heading: 'User Stories', body: 'Format: "As a [role], I want [feature] so that [benefit]." Acceptance criteria in Given/When/Then. Estimate with Fibonacci story points (1, 2, 3, 5, 8, 13).' },
    ],
    codeSample: {
      language: 'markdown',
      code: `# User Story Format
As a [type of user]
I want [some feature]
So that [some benefit / value]

# Example
As a hunter,
I want to view my stats
so that I can track my progress.

# Acceptance Criteria (Given/When/Then)
Given I am on the dashboard
When I click "My Stats"
Then I should see my level, rank, and completed missions
And the data should be no older than 5 minutes

# Story Points (Fibonacci)
# 1 = trivial, 13 = "we don't really know, may need spike"
# Estimate RELATIVE complexity, not hours`,
    },
    quiz: [
      {
        question: 'In what year was the Agile Manifesto published?',
        options: ['1995', '2001', '2005', '2010'],
        correct: 1,
        explanation: 'The Agile Manifesto was published in February 2001 by 17 developers at a Utah ski lodge. Codified values that prioritize working software over documentation.',
      },
      {
        question: 'In Scrum, who is responsible for prioritizing the Product Backlog?',
        options: ['Scrum Master', 'Product Owner', 'Developers', 'Stakeholders'],
        correct: 1,
        explanation: 'Product Owner maximizes value and manages/prioritizes the Product Backlog. Represents stakeholders. Sole person accountable for what gets built.',
      },
      {
        question: 'What is the format of a user story?',
        options: ['Feature: description', 'As a [role], I want [feature] so that [benefit]', 'TODO: task', 'Requirement #N'],
        correct: 1,
        explanation: 'Standard format: "As a [role], I want [feature] so that [benefit]." Focuses on user perspective and value. Pair with Given/When/Then acceptance criteria.',
      },
    ],
  },
  {
    id: 44, arc: 7, arcName: 'Shadow Throne', arcColor: '#fbbf24',
    title: 'DevOps Culture',
    rankFrom: 'SSS', rankTo: 'SSS+', xp: 200, skill: 'Cultural Transformation',
    titleUnlocked: 'Culture Builder',
    intro: 'DevOps is not a tool. It is a culture. It breaks the wall between development and operations. When both sides fight as one, the kingdom thrives.',
    questDescription: 'Learn CALMS principles, DORA metrics, the DevOps toolchain, SRE vs DevOps, and blameless post-mortems.',
    concepts: [
      { heading: 'Coined 2009 by Patrick Debois', body: 'DevOps is a cultural movement emphasizing collaboration between Dev and Ops. Popularized by "The Phoenix Project" (2013) and "The DevOps Handbook" (2016).' },
      { heading: 'CALMS', body: 'Culture (shared responsibility), Automation (automate everything), Lean (minimize waste), Measurement (DORA metrics), Sharing (knowledge across teams).' },
      { heading: 'DORA Metrics', body: 'Deployment Frequency, Lead Time for Changes, Change Failure Rate, Time to Restore Service. Elite teams deploy multiple times/day, <1hr lead time, <15% failure, <1hr recovery.' },
      { heading: 'SRE = DevOps implementation', body: 'Site Reliability Engineering (Google, 2003) is what happens when software engineers design operations. SREs use software to solve ops problems. SLOs, error budgets, toil reduction.' },
      { heading: 'Blameless Post-Mortems', body: 'After incidents, focus on systems + processes, NOT individuals. Assumption: everyone did their best with info they had. The system failed them, not vice versa.' },
    ],
    codeSample: {
      language: 'markdown',
      code: `# Post-Mortem Template

## Incident Summary
- Date: 2024-03-15
- Duration: 2 hours 14 minutes
- Impact: 12% of users got 500 errors
- Severity: SEV-2

## Timeline (UTC)
- 14:32 — PagerDuty alert: error rate spike
- 14:35 — On-call acknowledges
- 14:50 — Identified: DB connection pool exhausted
- 15:05 — Rolled back migration
- 15:15 — Error rate returned to baseline

## Root Cause
New DB index caused query planner to choose worse
execution plan. Avg query time: 5ms → 800ms.

## Action Items
- [ ] P1: Add latency alerting (owner: Alice, due 3/22)
- [ ] P1: Production-representative staging data (Bob, 4/5)
- [ ] P2: EXPLAIN ANALYZE in migration review (Carol, 3/29)

# NEVER write: "Bob deployed the bad code"
# DO write: "Migration review process lacked query plan check"`,
    },
    quiz: [
      {
        question: 'What does CALMS stand for in DevOps?',
        options: ['Continuous, Agile, Lean, Modern, Scalable', 'Culture, Automation, Lean, Measurement, Sharing', 'Cloud, AWS, Linux, Microservices, Security', 'Code, API, Logic, Model, System'],
        correct: 1,
        explanation: 'CALMS = Culture, Automation, Lean, Measurement, Sharing. Framework for assessing DevOps maturity.',
      },
      {
        question: 'What are the four DORA metrics?',
        options: ['CPU, Memory, Disk, Network', 'Deployment Frequency, Lead Time, Change Failure Rate, Time to Restore', 'Lines of code, Commits, PRs, Reviews', 'Uptime, Latency, Throughput, Errors'],
        correct: 1,
        explanation: 'DORA metrics (from DevOps Research and Assessment): Deployment Frequency, Lead Time for Changes, Change Failure Rate, Time to Restore Service. Distinguish elite from low performers.',
      },
      {
        question: 'What is a "blameless" post-mortem?',
        options: ['No post-mortem is written', 'Focus on systems/processes, not individuals', 'Blame is shared equally', 'Only senior engineers write it'],
        correct: 1,
        explanation: 'Blameless post-mortems focus on systems and processes, not individuals. Assumption: everyone did their best with info they had. The system failed them.',
      },
    ],
  },
  {
    id: 45, arc: 7, arcName: 'Shadow Throne', arcColor: '#fbbf24',
    title: 'Portfolio Building',
    rankFrom: 'SSS', rankTo: 'SSS+', xp: 200, skill: 'Personal Branding',
    titleUnlocked: 'Showcase Master',
    intro: 'Your portfolio is your trophy room. Every project, every blog post, every contribution — they showcase your power to the world. Build it well, and opportunities will find you.',
    questDescription: 'Learn portfolio components, personal website, GitHub profile, blog, and ATS-friendly resume.',
    concepts: [
      { heading: 'Portfolio > Resume', body: 'Recruiters spend ~6 seconds on resumes; minutes on portfolios. Strong portfolio = "we really want you" = higher offer. Open-source contributions, blog posts, talks = new credentials.' },
      { heading: 'Personal Website', body: 'Central hub: name, bio, projects, contact. Stack: Next.js + Tailwind + Vercel (free) + $10/yr domain. Should be fast (<2s), mobile-responsive, accessible, custom domain.' },
      { heading: 'GitHub Profile README', body: 'Create repo named after your username. Pin 6 best repos. Show: currently working on, learning, ask me about, how to reach, fun fact. Keep contribution graph active.' },
      { heading: 'Blog (Compounding Asset)', body: 'Every post compounds — a 2022 post still drives traffic in 2026. Quality > quantity. Platforms: Dev.to, Hashnode, personal blog. Write about problems you solved, tech you learned.' },
      { heading: 'ATS-Friendly Resume', body: 'Simple formatting (no columns/images), clear headers, keyword-rich bullets, PDF format. Tools: reactive-resume, Google Docs, LaTeX. Optimize for Applicant Tracking Systems.' },
    ],
    codeSample: {
      language: 'markdown',
      code: `# GitHub Profile README (repo: yourusername/yourusername)

## Hi there 👋

I'm **Sung Jin-Woo**, a full-stack developer specializing in
**TypeScript, React, and AI integration**.

### 🔭 Currently working on
- [Hunter Registry](https://github.com/jinwoo/hunter-registry)

### 🌱 Currently learning
- Rust (systems programming)
- LangGraph (multi-agent LLM systems)

### 💬 Ask me about
- Next.js App Router and Server Components
- PostgreSQL optimization
- Building LLM-powered apps

### 📫 Reach me
- Twitter: [@jinwoo_dev](https://twitter.com/jinwoo_dev)
- LinkedIn: [sung-jin-woo](https://linkedin.com/in/sung-jin-woo)

### ⚡ Fun fact
Shipped 12 production apps reaching 1M+ users.`,
    },
    quiz: [
      {
        question: 'Why is a portfolio more important than a resume?',
        options: ['Resumes are obsolete', 'Recruiters spend ~6 sec on resumes; minutes on portfolios. Portfolio shows actual work', 'Portfolios are cheaper', 'Resumes are only for senior roles'],
        correct: 1,
        explanation: 'Recruiters spend ~6 seconds on resumes but minutes on portfolios. Portfolio shows working code, not just claims. Strong portfolio = higher offers.',
      },
      {
        question: 'What makes a GitHub profile README special?',
        options: ['It\'s the longest file', 'It\'s a repo named after your username; the README appears on your profile page', 'It\'s auto-generated', 'It requires admin access'],
        correct: 1,
        explanation: 'Create a repo named exactly your username (e.g., github.com/jinwoo/jinwoo). The README.md renders at the top of your profile page.',
      },
      {
        question: 'What does "ATS-friendly" resume mean?',
        options: ['Colorful and visual', 'Optimized for Applicant Tracking Systems — simple format, keywords, PDF', 'Long and detailed', 'Hand-written'],
        correct: 1,
        explanation: 'ATS = Applicant Tracking System. Most companies use them to parse resumes. ATS-friendly = simple formatting (no columns/images), keyword-rich, PDF format.',
      },
    ],
  },
  {
    id: 46, arc: 7, arcName: 'Shadow Throne', arcColor: '#fbbf24',
    title: 'Capstone Project — The Final Battle',
    rankFrom: 'SSS+', rankTo: 'SSS+ (MAX)', xp: 1000, skill: 'Full-Stack Mastery',
    titleUnlocked: 'Shadow Monarch',
    intro: 'This is the final battle. Everything you have learned — HTML, CSS, JavaScript, React, Node.js, databases, DevOps, AI — all of it comes together in one epic project. This is your capstone. This is your legacy.',
    questDescription: 'Plan and build a complete full-stack application: choose domain, define users, MVP scope, 4-week timeline, tech stack, architecture, testing, deployment.',
    concepts: [
      { heading: 'Plan Before Coding', body: 'Week of planning saves month of rework. Define: problem statement, user personas, prioritized features (MVP first), timeline, tech stack, wireframes, system diagram.' },
      { heading: 'Recommended Stack', body: 'Next.js + TypeScript + Tailwind + Vercel (frontend+API). Supabase (PostgreSQL + Auth). Upstash (Redis). OpenAI (AI). Sentry + Vercel Analytics (monitoring). GitHub Actions (CI/CD).' },
      { heading: '4-Week Timeline', body: 'Week 1: Foundation (setup, DB schema, auth, layout). Week 2: Core features (CRUD, API, forms). Week 3: Polish + AI (responsive, search, AI feature, tests). Week 4: Deploy + document.' },
      { heading: 'Pre-Deployment Checklist', body: 'Tests passing, env vars configured, error handling, loading states, validation, auth + authz, rate limiting, security headers, Lighthouse 90+, responsive, accessible, SEO, CI/CD green, Sentry.' },
      { heading: 'Deliverables', body: 'Live demo URL, GitHub repo (clean README), 2-3min video demo, blog post, slide deck, LinkedIn announcement. These multiply the project\'s impact.' },
    ],
    codeSample: {
      language: 'bash',
      code: `# Capstone architecture (Next.js full-stack)

USER → Vercel Edge (CDN, TLS, DDoS)
         ↓
    Next.js App (Vercel)
    ├── App Router (RSC + CSR)
    ├── API Routes
    └── Server Actions
         ↓
    ┌────┴────┬─────────┬──────────┐
    ↓         ↓         ↓          ↓
Supabase  Upstash    OpenAI    Sentry
(Postgres)(Redis)    (LLM)    (errors)

# 4-Week Timeline:
# W1: Setup, DB schema, auth, layout
# W2: CRUD, API, forms, error handling
# W3: Responsive, search, AI feature, tests
# W4: Deploy, monitor, document, demo video

# Deliverables:
# - Live demo (vercel URL)
# - GitHub repo (clean README)
# - 2-3min demo video
# - Blog post
# - LinkedIn announcement`,
    },
    quiz: [
      {
        question: 'How long should the MVP capstone timeline be?',
        options: ['1 week', '2-4 weeks', '3 months', '6 months'],
        correct: 1,
        explanation: '2-4 weeks is realistic for an MVP capstone. Shorter = rushed, longer = scope creep. Ship tight MVP first, iterate.',
      },
      {
        question: 'Which is NOT a required deliverable for a capstone project?',
        options: ['Live demo URL', 'GitHub repo with README', 'Video demo', 'A printed certificate'],
        correct: 3,
        explanation: 'Required: live demo, GitHub repo (clean README), video demo, blog post. A printed certificate isn\'t a project deliverable — it\'s a credential.',
      },
      {
        question: 'Before deploying to production, what MUST you verify?',
        options: ['The app looks pretty', 'Tests pass, env vars set, error handling, security headers, Lighthouse 90+', 'Your team likes it', 'It works on your machine'],
        correct: 1,
        explanation: 'Pre-deploy checklist: tests passing, env vars configured, error handling, loading/empty states, validation, auth/authz, security headers, Lighthouse 90+, responsive, accessible.',
      },
    ],
  },
];

// ─── Helpers ────────────────────────────────────────────────────────────
export const TOTAL_XP = GATES.reduce((sum, g) => sum + g.xp, 0);

export function getRankFromXp(xp: number): { rank: string; title: string } {
  // Map XP thresholds to ranks (Solo Leveling style)
  if (xp >= 6500) return { rank: 'SSS+', title: 'Shadow Monarch' };
  if (xp >= 5500) return { rank: 'SSS',  title: 'Sovereign' };
  if (xp >= 4500) return { rank: 'SS',   title: 'Monarch' };
  if (xp >= 3500) return { rank: 'S+',   title: 'Sage' };
  if (xp >= 2800) return { rank: 'S',    title: 'Elite' };
  if (xp >= 2200) return { rank: 'A+',   title: 'Veteran' };
  if (xp >= 1700) return { rank: 'A',    title: 'Skilled' };
  if (xp >= 1300) return { rank: 'B',    title: 'Adept' };
  if (xp >= 1000) return { rank: 'C',    title: 'Apprentice' };
  if (xp >= 700)  return { rank: 'D',    title: 'Initiate' };
  if (xp >= 400)  return { rank: 'E',    title: 'Novice' };
  if (xp >= 100)  return { rank: 'F+',   title: 'Awakened' };
  return { rank: 'F', title: 'The Awakened' };
}

export function getGateById(id: number): Gate | undefined {
  return GATES.find(g => g.id === id);
}

export function getGatesByArc(arcNum: number): Gate[] {
  return GATES.filter(g => g.arc === arcNum);
}
