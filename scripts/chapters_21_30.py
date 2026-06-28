"""
Chapter content for THE DEVELOPER SYSTEM reference guide.
Chapters 21-30: Arc 4 (Monarchs) continued + Arc 5 (Jujutsu Corps) + start of Arc 6.
"""

from dev_system_pdf import (
    h1, h2, h3, h4, body, body_tight, spacer, code, callout, data_table,
    references, bullet_list, chapter_header, cond_page_break, PageBreak,
    STYLE_BODY, STYLE_BODY_TIGHT,
)


def chapter_21_design_patterns():
    """21. Design Patterns"""
    return [
        *chapter_header(21, 'Design Patterns',
                        'Arc 4: The Monarchs', 'Rank: SS → SS+  ·  +250 XP',
                        'Architectural Mastery'),

        callout('system',
            '"Patterns are the ancient techniques passed down by master slayers. Each one solves '
            'a problem that has been faced a thousand times before. Learn them, and you stand on '
            'the shoulders of giants." — The Developer System')[0],
        spacer(10),

        h2('1. The Pattern Codex — Design Patterns Unveiled'),
        body('Design patterns are reusable solutions to common problems in software design. They '
             'are not code libraries you install — they are templates you adapt to your specific '
             'context. The classic catalog is <b>Design Patterns: Elements of Reusable '
             'Object-Oriented Software</b> (1994), written by the "Gang of Four" (GoF): Erich '
             'Gamma, Richard Helm, Ralph Johnson, and John Vlissides. The book cataloged 23 '
             'patterns that remain relevant today.'),
        body('Patterns are divided into three categories: <b>Creational</b> (how objects are '
             'created), <b>Structural</b> (how classes and objects are composed), and '
             '<b>Behavioral</b> (how objects communicate). Knowing when to apply a pattern — '
             'and when NOT to — is the mark of a senior engineer. Overusing patterns produces '
             'over-engineered code; underusing them leads to reinventing the wheel poorly.'),

        h2('2. Creational Patterns'),
        body('Creational patterns abstract the object instantiation process, making it more '
             'flexible and decoupled from the code that uses the objects.'),
        *data_table(
            ['Pattern', 'Purpose', 'When to Use'],
            [
                ['Singleton', 'Ensure only one instance exists', 'Configuration, logging, DB connection'],
                ['Factory Method', 'Create objects via interface, not concrete class', 'When exact type is decided at runtime'],
                ['Abstract Factory', 'Create families of related objects', 'Cross-platform UI toolkits'],
                ['Builder', 'Step-by-step construction of complex objects', 'Immutable objects with many optional fields'],
                ['Prototype', 'Clone existing objects instead of creating new', 'Expensive initialization, copies of complex objects'],
            ],
            col_ratios=[0.18, 0.42, 0.40],
        ),
        h4('Singleton Pattern'),
        *code('''// TypeScript Singleton
class Database {
  private static instance: Database;
  private connected: boolean = false;

  // Private constructor — cannot be instantiated with `new`
  private constructor() {}

  // Static method to get the single instance
  public static getInstance(): Database {
    if (!Database.instance) {
      Database.instance = new Database();
    }
    return Database.instance;
  }

  public connect(): void {
    if (this.connected) return;
    // ... connect logic ...
    this.connected = true;
  }
}

// Usage
const db1 = Database.getInstance();
const db2 = Database.getInstance();
console.log(db1 === db2);  // true — same instance

// WARNING: Singletons make testing harder (global state).
// In modern code, prefer dependency injection over singleton.''', 'typescript'),
        h4('Builder Pattern'),
        *code('''// TypeScript Builder — fluent API for complex object construction
class HunterBuilder {
  private name: string = "";
  private level: number = 1;
  private rank: string = "F";
  private skills: string[] = [];
  private guild?: string;

  setName(name: string): this {
    this.name = name;
    return this;
  }

  setLevel(level: number): this {
    this.level = level;
    return this;
  }

  setRank(rank: string): this {
    this.rank = rank;
    return this;
  }

  addSkill(skill: string): this {
    this.skills.push(skill);
    return this;
  }

  setGuild(guild: string): this {
    this.guild = guild;
    return this;
  }

  build(): Hunter {
    return new Hunter(this.name, this.level, this.rank, this.skills, this.guild);
  }
}

// Fluent construction — readable and immutable
const jinWoo = new HunterBuilder()
  .setName("Sung Jin-Woo")
  .setLevel(99)
  .setRank("S")
  .addSkill("Shadow Extraction")
  .addSkill("Ruler's Authority")
  .setGuild("Ahjin")
  .build();''', 'typescript'),

        h2('3. Structural Patterns'),
        body('Structural patterns describe how classes and objects are composed into larger '
             'structures, enabling new functionality through composition.'),
        *data_table(
            ['Pattern', 'Purpose', 'When to Use'],
            [
                ['Adapter', 'Bridge incompatible interfaces', 'Integrate third-party library with different API'],
                ['Bridge', 'Decouple abstraction from implementation', 'Cross-platform rendering, plugin systems'],
                ['Composite', 'Treat individual and composite objects uniformly', 'Tree structures, file systems, UI components'],
                ['Decorator', 'Add behavior without subclassing', 'Middleware, logging, caching wrappers'],
                ['Facade', 'Simplified interface to complex system', 'Wrap complex subsystem with clean API'],
                ['Flyweight', 'Share state across many objects', 'Large numbers of similar objects (game pieces, text chars)'],
                ['Proxy', 'Control access to another object', 'Lazy loading, access control, caching'],
            ],
            col_ratios=[0.18, 0.42, 0.40],
        ),
        h4('Adapter Pattern'),
        *code('''// Adapter — makes incompatible interfaces work together

// Third-party library with awkward interface
class LegacyHunterAPI {
  fetchHunterData(id: number): string {
    return JSON.stringify({ id, name: "Jin-Woo", level: 99 });
  }
}

// The interface our code expects
interface HunterService {
  getHunter(id: number): Promise<Hunter>;
}

// Adapter bridges the gap
class HunterAPIAdapter implements HunterService {
  constructor(private legacy: LegacyHunterAPI) {}

  async getHunter(id: number): Promise<Hunter> {
    const raw = this.legacy.fetchHunterData(id);
    return JSON.parse(raw);
  }
}

// Usage — our code uses the clean interface
const service = new HunterAPIAdapter(new LegacyHunterAPI());
const hunter = await service.getHunter(1);''', 'typescript'),
        h4('Decorator Pattern'),
        *code('''// Decorator — add behavior without modifying the original class

interface Hunter {
  attack(): number;
  describe(): string;
}

class BasicHunter implements Hunter {
  attack() { return 10; }
  describe() { return "Basic hunter"; }
}

// Decorator base class
abstract class HunterDecorator implements Hunter {
  constructor(protected hunter: Hunter) {}
  abstract attack(): number;
  abstract describe(): string;
}

class SwordDecorator extends HunterDecorator {
  attack() { return this.hunter.attack() + 15; }
  describe() { return this.hunter.describe() + " with sword"; }
}

class ShieldDecorator extends HunterDecorator {
  attack() { return this.hunter.attack(); }
  describe() { return this.hunter.describe() + " and shield"; }
}

// Stack decorators — flexible, no deep inheritance
const hero = new ShieldDecorator(new SwordDecorator(new BasicHunter()));
console.log(hero.attack());   // 25
console.log(hero.describe()); // "Basic hunter with sword and shield"''', 'typescript'),

        h2('4. Behavioral Patterns'),
        body('Behavioral patterns define how objects communicate and distribute responsibility.'),
        *data_table(
            ['Pattern', 'Purpose', 'When to Use'],
            [
                ['Observer', 'Notify dependents of state changes', 'Event systems, React state, pub/sub'],
                ['Strategy', 'Swap algorithms at runtime', 'Different sorting, payment methods, navigation'],
                ['Command', 'Encapsulate a request as an object', 'Undo/redo, job queues, macro recording'],
                ['Iterator', 'Sequential access to a collection', 'Custom data structures, lazy iteration'],
                ['Template Method', 'Define algorithm skeleton in base class', 'Frameworks with hooks for customization'],
                ['State', 'Behavior changes based on state', 'Vending machines, video players, network protocols'],
                ['Chain of Responsibility', 'Pass request along chain of handlers', 'Middleware, event bubbling, support escalations'],
                ['Mediator', 'Centralize communication between objects', 'Air traffic control, chat rooms'],
                ['Memento', 'Capture and restore object state', 'Save points, serialization'],
                ['Visitor', 'Add operations to object structure without modifying it', 'AST traversal, document processing'],
            ],
            col_ratios=[0.22, 0.40, 0.38],
        ),
        h4('Observer Pattern'),
        *code('''// Observer pattern — pub/sub, used in React state, event emitters, etc.

interface Observer {
  update(data: any): void;
}

class Subject {
  private observers: Observer[] = [];

  subscribe(observer: Observer): void {
    this.observers.push(observer);
  }

  unsubscribe(observer: Observer): void {
    this.observers = this.observers.filter(o => o !== observer);
  }

  notify(data: any): void {
    for (const observer of this.observers) {
      observer.update(data);
    }
  }
}

// Concrete subject — a hunter whose level changes
class Hunter extends Subject {
  constructor(public name: string, private level: number) {
    super();
  }

  levelUp(): void {
    this.level++;
    this.notify({ hunter: this.name, level: this.level });
  }
}

// Concrete observers — react to changes
class DiscordNotifier implements Observer {
  update(data: any) {
    console.log(`[Discord] ${data.hunter} reached level ${data.level}!`);
  }
}

class AchievementSystem implements Observer {
  update(data: any) {
    if (data.level === 100) {
      console.log(`[Achievement] ${data.hunter} unlocked: Centurion!`);
    }
  }
}

// Usage
const jinWoo = new Hunter("Sung Jin-Woo", 98);
jinWoo.subscribe(new DiscordNotifier());
jinWoo.subscribe(new AchievementSystem());
jinWoo.levelUp();   // [Discord] Sung Jin-Woo reached level 99!
jinWoo.levelUp();   // [Discord] Sung Jin-Woo reached level 100! + [Achievement] ...''', 'typescript'),
        h4('Strategy Pattern'),
        *code('''// Strategy pattern — swap algorithms at runtime

interface SortStrategy {
  sort(data: number[]): number[];
}

class BubbleSort implements SortStrategy {
  sort(data: number[]): number[] {
    // ... bubble sort implementation ...
    return [...data].sort((a, b) => a - b);
  }
}

class QuickSort implements SortStrategy {
  sort(data: number[]): number[] {
    if (data.length <= 1) return data;
    const pivot = data[0];
    const less = data.slice(1).filter(x => x < pivot);
    const more = data.slice(1).filter(x => x >= pivot);
    return [...this.sort(less), pivot, ...this.sort(more)];
  }
}

class Sorter {
  constructor(private strategy: SortStrategy) {}

  setStrategy(strategy: SortStrategy): void {
    this.strategy = strategy;
  }

  sort(data: number[]): number[] {
    return this.strategy.sort(data);
  }
}

// Swap algorithms without changing Sorter code
const sorter = new Sorter(new BubbleSort());
console.log(sorter.sort([3, 1, 4, 1, 5]));

sorter.setStrategy(new QuickSort());
console.log(sorter.sort([3, 1, 4, 1, 5]));''', 'typescript'),

        h2('5. Anti-Patterns to Avoid'),
        body('An anti-pattern is a common response to a recurring problem that is usually '
             'counterproductive. Recognizing them is as important as knowing good patterns.'),
        *data_table(
            ['Anti-Pattern', 'Problem', 'Fix'],
            [
                ['God Object', 'One class does everything (e.g., a 5000-line <code>UserManager</code>)', 'Apply SRP — split into focused classes'],
                ['Spaghetti Code', 'Unstructured, tangled control flow', 'Modularize, use clear interfaces'],
                ['Golden Hammer', 'One tool used for every problem', 'Choose the right tool for each job'],
                ['Premature Optimization', 'Optimizing before measuring', 'Profile first, then optimize hot paths'],
                ['Copy-Paste Programming', 'Duplicate code instead of abstraction', 'DRY — extract function/class'],
                ['Magic Numbers/Strings', 'Hardcoded values without context', 'Extract named constants'],
                ['Poltergeist', 'Object that exists only to pass info to another', 'Remove intermediate, call directly'],
                ['Boat Anchor', 'Code with no purpose, kept "just in case"', 'Delete dead code (use version control)'],
            ],
            col_ratios=[0.22, 0.45, 0.33],
        ),

        h2('6. Your Quest: Apply Patterns'),
        callout('boss', 'Apply design patterns to a real codebase: (1) identify at least 3 '
                'patterns that would improve an existing project; (2) refactor using Strategy, '
                'Observer, and Factory; (3) document your decisions; (4) ensure tests still pass.')[0],
        callout('quest', '<b>QUEST COMPLETE: Design Patterns Mastery</b><br/>'
                '+250 Developer XP  ·  Skill Unlocked: Architectural Mastery  ·  '
                'Rank: SS → SS+  ·  New Title: "Pattern Master"<br/>'
                'You stand on the shoulders of giants. The next Gate awaits: Functional Programming.')[0],

        *references([
            ('Refactoring Guru — Design Patterns', 'https://refactoring.guru/design-patterns'),
            ('Design Patterns (Gang of Four book)', 'https://en.wikipedia.org/wiki/Design_Patterns'),
            ('SourceMaking — Patterns', 'https://sourcemaking.com/design_patterns'),
            ('Head First Design Patterns', 'https://www.oreilly.com/library/view/head-first-design/0596007124/'),
            ('Game Programming Patterns', 'https://gameprogrammingpatterns.com/'),
        ]),
        PageBreak(),
    ]


def chapter_22_fp():
    """22. Functional Programming"""
    return [
        *chapter_header(22, 'Functional Programming',
                        'Arc 4: The Monarchs', 'Rank: SS → SS+  ·  +200 XP',
                        'Functional Thinking'),

        callout('system',
            '"Where OOP organizes by nouns, Functional Programming organizes by verbs. Pure '
            'functions, immutability, composition — a different way to think that complements '
            'your OOP skills." — The Developer System')[0],
        spacer(10),

        h2('1. The Functional Path — FP Unveiled'),
        body('Functional Programming (FP) is a programming paradigm built on a few core '
             'principles: <b>pure functions</b>, <b>immutability</b>, <b>first-class functions</b>, '
             'and <b>declarative composition</b>. FP has roots in lambda calculus (Alonzo Church, '
             '1930s) and was long confined to academic languages like Lisp, Haskell, and ML. In '
             'the 2010s, FP ideas entered mainstream languages — JavaScript, Python, Java, C#, '
             'Rust — and are now essential tools for every developer.'),
        body('You don\'t have to abandon OOP to use FP. Most modern codebases are multi-paradigm: '
             'OOP for the high-level architecture (domain models, services), FP for the data '
             'transformation layers (parsing, mapping, reducing). React itself is heavily '
             'functional — components are pure functions of props and state. Learning FP makes '
             'you a better developer regardless of your primary language.'),

        h2('2. Pure Functions'),
        body('A <b>pure function</b> is a function that (1) returns the same output for the same '
             'inputs (deterministic), and (2) has no side effects (doesn\'t modify external '
             'state, doesn\'t do I/O, doesn\'t mutate inputs). Pure functions are easy to test, '
             'easy to reason about, and can be cached, parallelized, and composed.'),
        *code('''// IMPURE — modifies external state
let total = 0;
function addToTotal(x) {
  total += x;  // side effect: modifies external variable
  return total;
}

// IMPURE — non-deterministic (returns different value each call)
function getTime() {
  return new Date();  // depends on system clock
}

// IMPURE — mutates input
function addItem(arr, item) {
  arr.push(item);  // mutates input array
  return arr;
}

// PURE — same input, same output, no side effects
function add(a, b) {
  return a + b;
}

// PURE — doesn't mutate input, returns new array
function addItemPure(arr, item) {
  return [...arr, item];  // new array, original unchanged
}

// PURE — deterministic, no I/O
function calculateXp(level, multiplier = 1) {
  return level * 100 * multiplier;
}''', 'javascript'),

        h2('3. Immutability'),
        body('In FP, you never modify data in place — you create a new copy with the changes. '
             'Immutable data is predictable, thread-safe by default, and enables change detection '
             '(React\'s <code>useState</code>, Redux\'s state). Modern JavaScript provides '
             '<code>const</code>, spread syntax, and methods like <code>map</code>/<code>filter</code> '
             'that return new arrays instead of mutating.'),
        *code('''// MUTABLE (avoid in FP) — modifies original
const hunter = { name: "Jin-Woo", level: 99 };
hunter.level = 100;  // mutates original

const list = [1, 2, 3];
list.push(4);  // mutates original

// IMMUTABLE (FP style) — creates new copy
const hunter = { name: "Jin-Woo", level: 99 };
const upgraded = { ...hunter, level: 100 };  // new object, original unchanged

const list = [1, 2, 3];
const extended = [...list, 4];  // new array

// Immutable update of nested data
const state = {
  user: { name: "Jin-Woo", skills: ["extraction"] }
};

// Mutable (bad):
state.user.skills.push("domination");

// Immutable (good):
const newState = {
  ...state,
  user: {
    ...state.user,
    skills: [...state.user.skills, "domination"]
  }
};''', 'javascript'),
        callout('note', 'Immutability has a performance cost (new objects created), but modern '
                'engines optimize this well. For truly performance-critical code, libraries like '
                'Immer (JavaScript) or persistent data structures (Clojure, Haskell) provide '
                'structural sharing — efficient immutable updates.')[0],

        h2('4. Higher-Order Functions'),
        body('A <b>higher-order function</b> is a function that takes another function as an '
             'argument, returns a function, or both. This is the heart of FP — functions are '
             'first-class values that can be passed around like data. JavaScript has many '
             'built-in HOFs: <code>map</code>, <code>filter</code>, <code>reduce</code>, '
             '<code>sort</code>, <code>forEach</code>.'),
        *code('''// map — transform each element, return new array
const levels = [1, 5, 10, 25, 50];
const doubled = levels.map(x => x * 2);  // [2, 10, 20, 50, 100]

// filter — keep elements matching predicate
const high = levels.filter(x => x >= 10);  // [10, 25, 50]

// reduce — combine all elements into single value
const sum = levels.reduce((acc, x) => acc + x, 0);  // 91
const max = levels.reduce((a, b) => Math.max(a, b));  // 50

// find — first matching element
const first = levels.find(x => x > 5);  // 10

// some / every — boolean tests
const hasHigh = levels.some(x => x > 40);  // true
const allPositive = levels.every(x => x > 0);  // true

// Custom higher-order function — function composition
const compose = (...fns) => (x) => fns.reduceRight((acc, fn) => fn(acc), x);

const addOne = x => x + 1;
const double = x => x * 2;
const square = x => x * x;

const transform = compose(square, double, addOne);
// transform(3) = square(double(addOne(3))) = square(double(4)) = square(8) = 64
console.log(transform(3));  // 64''', 'javascript'),

        h2('5. Currying &amp; Partial Application'),
        body('<b>Currying</b> is the technique of converting a function that takes multiple '
             'arguments into a sequence of functions that each take one argument. '
             '<b>Partial application</b> is similar but allows fixing some arguments while '
             'leaving others open. Both enable function reuse and composition.'),
        *code('''// Regular function — takes all args at once
function add(a, b, c) {
  return a + b + c;
}
add(1, 2, 3);  // 6

// Curried version — takes one arg at a time
function curriedAdd(a) {
  return function(b) {
    return function(c) {
      return a + b + c;
    };
  };
}
curriedAdd(1)(2)(3);  // 6

// Arrow function syntax (more concise)
const curriedAdd = a => b => c => a + b + c;

// Partial application — fix some args, leave others
const addTen = curriedAdd(10);
const addTenAndTwenty = addTen(20);
console.log(addTenAndTwenty(5));  // 35

// Practical example — configurable log function
const log = level => message => console.log(`[${level}] ${message}`);

const info = log("INFO");
const error = log("ERROR");
const debug = log("DEBUG");

info("Server started");    // [INFO] Server started
error("Connection failed"); // [ERROR] Connection failed''', 'javascript'),

        h2('6. Function Composition'),
        body('Composition is the act of combining simple functions to build more complex ones. '
             'It\'s the FP equivalent of chaining methods in OOP — but more flexible because '
             'functions are first-class values. The Unix pipe philosophy ("write small tools '
             'that do one thing well, connect them with pipes") is function composition at the '
             'shell level.'),
        *code('''// Pipe — left-to-right composition (most readable)
const pipe = (...fns) => (x) => fns.reduce((acc, fn) => fn(acc), x);

// Compose — right-to-left composition (mathematical)
const compose = (...fns) => (x) => fns.reduceRight((acc, fn) => fn(acc), x);

// Small, single-purpose functions
const trim = str => str.trim();
const lowercase = str => str.toLowerCase();
const replaceSpaces = str => str.replace(/\\s+/g, "-");
const encode = str => encodeURIComponent(str);

// Compose into a slugify function
const slugify = pipe(trim, lowercase, replaceSpaces, encode);

console.log(slugify("  Hello World Foo Bar  "));
// "hello-world-foo-bar"

// Pipeline operator (proposal, not yet standard)
// "Hello" |> lowercase |> uppercaseFirst  // would be ideal''', 'javascript'),

        h2('7. Recursion'),
        body('Recursion is when a function calls itself. In FP, recursion replaces loops (which '
             'require mutable state). Recursive functions must have a <b>base case</b> (when to '
             'stop) and a <b>recursive case</b> (when to call itself).'),
        *code('''// Iterative factorial (uses mutable state)
function factorialIterative(n) {
  let result = 1;
  for (let i = 1; i <= n; i++) {
    result *= i;
  }
  return result;
}

// Recursive factorial (FP style — no mutation)
function factorial(n) {
  if (n <= 1) return 1;          // base case
  return n * factorial(n - 1);   // recursive case
}

// Tail-recursive (optimized — engine can reuse stack frame)
function factorialTail(n, acc = 1) {
  if (n <= 1) return acc;
  return factorialTail(n - 1, acc * n);
}

// Fibonacci — naive recursion is O(2^n), terrible performance
function fib(n) {
  if (n < 2) return n;
  return fib(n - 1) + fib(n - 2);
}
// fib(40) takes seconds; fib(50) takes hours

// Memoized Fibonacci — caches results, becomes O(n)
const memo = {};
function fibMemo(n) {
  if (n in memo) return memo[n];
  if (n < 2) return n;
  return memo[n] = fibMemo(n - 1) + fibMemo(n - 2);
}
// fibMemo(100) is instant''', 'javascript'),

        h2('8. Lazy Evaluation'),
        body('Lazy evaluation means computing values only when needed. This enables infinite '
             'sequences, prevents wasted computation, and can dramatically improve performance. '
             'JavaScript doesn\'t have built-in lazy evaluation (it\'s strict/eager), but you '
             'can simulate it with generators or libraries like lodash.'),
        *code('''// Generator function — produces values lazily
function* naturals() {
  let n = 1;
  while (true) {
    yield n++;
  }
}

// Take first N from infinite sequence
function* take(iterable, n) {
  let i = 0;
  for (const x of iterable) {
    if (i++ >= n) return;
    yield x;
  }
}

// Use it — no infinite loop, values computed on demand
const firstTen = [...take(naturals(), 10)];
// [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]''', 'javascript'),

        h2('9. FP in Practice — JavaScript Array Methods'),
        *code('''// PROBLEM: Given a list of hunters, find total power of S-rank hunters
// their levels above 50.

// IMPERATIVE style (loops, mutation)
const hunters = [
  { name: "Jin-Woo", level: 99, rank: "S" },
  { name: "Cha", level: 85, rank: "A" },
  { name: "Thomas", level: 92, rank: "S" },
  { name: "Goto", level: 88, rank: "S" },
  { name: "Liu", level: 40, rank: "B" }
];

let total = 0;
for (const h of hunters) {
  if (h.rank === "S" && h.level > 50) {
    total += h.level;
  }
}
console.log(total);  // 99 + 92 + 88 = 279

// FUNCTIONAL style (declarative, no mutation)
const totalPower = hunters
  .filter(h => h.rank === "S")
  .filter(h => h.level > 50)
  .map(h => h.level)
  .reduce((sum, level) => sum + level, 0);

console.log(totalPower);  // 279

// Same logic, but: more readable, testable, parallelizable,
// and each step is a pure function you can reuse.''', 'javascript'),

        h2('10. Your Quest: Refactor to Functional Style'),
        callout('boss', 'Refactor an imperative codebase to functional style: (1) identify '
                'loops with mutation and replace with map/filter/reduce; (2) extract pure '
                'functions; (3) use immutable updates; (4) compose small functions into '
                'pipelines; (5) write tests for each pure function in isolation.')[0],
        callout('quest', '<b>QUEST COMPLETE: Functional Programming Mastery</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Functional Thinking  ·  '
                'Rank: SS → SS+  ·  New Title: "Functional Master"<br/>'
                'Your code is now declarative. The next Gate awaits: System Design.')[0],

        *references([
            ('Professor Frisby\'s Mostly Adequate Guide to FP', 'https://mostly-adequate.gitbook.io/mostly-adequate-guide/'),
            ('Learn You a Haskell for Great Good', 'http://learnyouahaskell.com/'),
            ('MDN Array Methods', 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array'),
            ('Ramda.js (FP library)', 'https://ramdajs.com/'),
            ('Lodash FP', 'https://github.com/lodash/lodash/wiki/FP-Guide'),
            ('_fp (functional programming subreddit)', 'https://www.reddit.com/r/functionalprogramming/'),
        ]),
        PageBreak(),
    ]


def chapter_23_system_design():
    """23. System Design"""
    return [
        *chapter_header(23, 'System Design',
                        'Arc 4: The Monarchs', 'Rank: SS → SS+  ·  +300 XP',
                        'Architectural Thinking'),

        callout('system',
            '"Building one component is craftsmanship. Building a system of components is '
            'architecture. System design is the art of arranging software so that it scales, '
            'survives failure, and serves millions without breaking a sweat." — The Developer System')[0],
        spacer(10),

        h2('1. The Blueprint — System Design Unveiled'),
        body('System design is the process of defining the architecture, components, modules, '
             'interfaces, and data for a system to satisfy specified requirements. It\'s the '
             'most-valued skill in senior engineering interviews at FAANG and other large '
             'companies — because scaling a system from 100 users to 10 million users requires '
             'fundamentally different architectures, not just more servers.'),
        body('System design is fundamentally about tradeoffs. Every choice has pros and cons: '
             'SQL vs NoSQL, microservices vs monolith, consistency vs availability, latency vs '
             'cost. There are no "right" answers — only answers that fit your specific '
             'requirements, constraints, and team. The skill is in knowing which tradeoffs '
             'matter for which problems.'),

        h2('2. Core Concepts'),
        *data_table(
            ['Concept', 'Description'],
            [
                ['Scalability', 'Ability to handle increased load (vertical vs horizontal scaling)'],
                ['Reliability', 'System continues to work correctly even when things fail'],
                ['Availability', 'Fraction of time system is operational (99.9% = ~9h downtime/yr)'],
                ['Latency', 'Time to respond to a single request'],
                ['Throughput', 'Requests per second the system can handle'],
                ['Consistency', 'All nodes see the same data at the same time'],
                ['Partition Tolerance', 'System continues to operate despite network partitions'],
                ['Idempotency', 'Same operation repeated gives same result (safe to retry)'],
            ],
            col_ratios=[0.25, 0.75],
        ),

        h2('3. CAP Theorem'),
        body('The <b>CAP theorem</b>, formulated by Eric Brewer (2000) and proved by Gilbert '
             'and Lynch (2002), states that a distributed system can provide at most two of '
             'three guarantees simultaneously: <b>Consistency</b>, <b>Availability</b>, and '
             '<b>Partition Tolerance</b>. Since network partitions are unavoidable in '
             'distributed systems, the practical choice is between CP (consistency + partition '
             'tolerance) and AP (availability + partition tolerance).'),
        *data_table(
            ['Choice', 'Guarantees', 'Examples', 'Use Case'],
            [
                ['CP', 'Consistency + Partition Tolerance', 'HBase, MongoDB (default), Redis Cluster', 'Financial systems, where stale data is unacceptable'],
                ['AP', 'Availability + Partition Tolerance', 'Cassandra, DynamoDB, CouchDB', 'Social media feeds, where stale data is OK briefly'],
                ['CA', 'Consistency + Availability (no partition tolerance)', 'Single-node RDBMS', 'Not possible in distributed systems'],
            ],
            col_ratios=[0.10, 0.30, 0.30, 0.30],
        ),
        body('Modern distributed databases often offer tunable consistency — you can choose '
             'strong consistency for critical writes and eventual consistency for read-heavy '
             'workloads. This is sometimes called "BASE" (Basically Available, Soft state, '
             'Eventual consistency) versus the "ACID" guarantees of traditional RDBMS.'),

        h2('4. Load Balancing'),
        body('A <b>load balancer</b> distributes incoming requests across multiple servers, '
             'improving availability and scalability. Load balancers can be hardware (F5, Citrix) '
             'or software (NGINX, HAProxy, AWS ALB, Cloudflare). They use various algorithms to '
             'pick a server: round-robin, least connections, IP hash, weighted.'),
        *data_table(
            ['Algorithm', 'How It Works', 'Best For'],
            [
                ['Round Robin', 'Distribute requests in rotation', 'Uniform server capacity, simple setups'],
                ['Least Connections', 'Send to server with fewest active requests', 'Variable request durations'],
                ['IP Hash', 'Same client always goes to same server', 'Session affinity (sticky sessions)'],
                ['Weighted', 'Servers get requests proportional to capacity', 'Mixed-capacity servers'],
                ['Random', 'Pick a random server', 'Simple, distributes evenly over time'],
                ['Geographic', 'Route based on client location', 'Global apps, latency reduction'],
            ],
            col_ratios=[0.22, 0.43, 0.35],
        ),

        h2('5. Caching Strategies'),
        body('Caching is the single most effective performance optimization in system design. '
             'A cache is a fast key-value store that sits between your application and a slower '
             'datastore (database, API, filesystem). Common caches: Redis, Memcached, browser '
             'cache, CDN.'),
        *data_table(
            ['Pattern', 'How It Works', 'Best For'],
            [
                ['Cache-Aside', 'App checks cache; on miss, fetches from DB and writes to cache', 'General purpose, read-heavy'],
                ['Write-Through', 'Write to cache and DB simultaneously', 'When consistency is critical'],
                ['Write-Behind', 'Write to cache; async write to DB', 'Write-heavy, eventual consistency OK'],
                ['Refresh-Ahead', 'Proactively refresh entries before expiry', 'Predictable access patterns'],
            ],
            col_ratios=[0.20, 0.50, 0.30],
        ),

        h2('6. Database Scaling'),
        body('When a single database can\'t handle the load, you scale. Two main strategies: '
             '<b>vertical scaling</b> (bigger server — more CPU, RAM, disk) and <b>horizontal '
             'scaling</b> (more servers). Vertical scaling has limits; horizontal scaling '
             'requires sharding or replication.'),
        *data_table(
            ['Strategy', 'Description', 'Pros', 'Cons'],
            [
                ['Read Replicas', 'Master writes; replicas serve reads', 'Scales reads, simple', 'Replication lag, single write point'],
                ['Sharding', 'Partition data across servers by key', 'Scales writes, infinite capacity', 'Complex routing, cross-shard queries hard'],
                ['Federation', 'Split by function (users DB, orders DB)', 'Isolates load, simpler than sharding', 'No cross-functional joins'],
                ['Denormalization', 'Duplicate data for faster reads', 'No joins needed, fast', 'Update anomalies, more storage'],
            ],
            col_ratios=[0.18, 0.30, 0.26, 0.26],
        ),

        h2('7. Microservices vs Monolith'),
        body('The <b>monolith vs microservices</b> debate is one of the most-discussed tradeoffs '
             'in system design. A monolith is a single deployable unit; microservices split '
             'the system into many small services that deploy independently. Most systems '
             'should start as monoliths and extract microservices only when scaling demands it.'),
        *data_table(
            ['Aspect', 'Monolith', 'Microservices'],
            [
                ['Deployment', 'Single unit', 'Many independent services'],
                ['Scaling', 'Whole app scales together', 'Scale each service independently'],
                ['Tech stack', 'One language/framework', 'Each service can use different stack'],
                ['Team org', 'Single team can build', 'Requires Conway\'s Law alignment'],
                ['Complexity', 'Lower (no network calls between modules)', 'Higher (network, distributed transactions)'],
                ['Failure isolation', 'One bug can crash whole app', 'Failure isolated to one service'],
                ['Best for', 'Small teams, MVPs, unknown domain', 'Large teams, well-understood domain'],
            ],
            col_ratios=[0.18, 0.41, 0.41],
        ),

        h2('8. Real-World Architectures'),
        h4('Netflix — Microservices Pioneer'),
        body('Netflix runs 1000+ microservices on AWS. Frontend is React; backend services are '
             'Java, Node.js, and Go. They pioneered Chaos Engineering (Chaos Monkey randomly '
             'kills production instances to test resilience). Their custom CDN, Open Connect, '
             'streams 250M+ hours of video daily from edge locations near ISPs. Scale: 280M+ '
             'subscribers across 190+ countries.'),
        h4('Google — Search to Cloud'),
        body('Google uses a monorepo (one giant codebase, millions of files) with '
             'microservices deployed on Borg (the predecessor to Kubernetes, which Google '
             'open-sourced in 2014). Stack: Go, C++, Java, Python on GCP. SRE (Site Reliability '
             'Engineering) practices originated here. Scale: billions of queries/day, exabytes '
             'of data.'),
        h4('Uber — Real-time at Scale'),
        body('Uber started as a Python monolith, then migrated to a microservices architecture '
             'as they scaled (1000+ services today). Stack: Go, Java, Python, Node.js. Heavy '
             'use of Kafka for event streaming. They built Schemaless (a custom sharded '
             'MySQL-based datastore) to handle their unique write patterns. Scale: ~26M+ '
             'trips/day across 10,000+ cities.'),
        h4('Meta (Facebook) — Social Scale'),
        body('Meta migrated from a PHP monolith to Hack (a PHP dialect with static typing) '
             'running on HHVM. They created React (2013 open-source), GraphQL (2015), and '
             'Cassandra. Their graph data store, TAO, serves billions of reads per second. '
             'Scale: 3B+ daily active users across Facebook, Instagram, WhatsApp.'),

        h2('9. Designing a URL Shortener (Example)'),
        body('Let\'s design a URL shortener (like bit.ly, TinyURL). Requirements: shorten long '
             'URLs, redirect short URLs to original, handle 100M URLs, 100M redirects/month. '
             'This is a classic system design interview question.'),
        *code('''# API Design
POST /api/v1/shorten
  Body: { "url": "https://example.com/very/long/url" }
  Response: { "short_url": "https://short.ly/abc123" }

GET /:code
  Redirect 302 to original URL (or 404 if not found)

# Components
1. API server (handles POST/GET)
2. URL database (PostgreSQL, store: short_code -> long_url, created_at, expires_at)
3. Cache (Redis) for hot URLs — most redirects served from cache
4. CDN (Cloudflare) — cache redirects at edge
5. Analytics pipeline (Kafka -> ClickHouse) for click tracking

# Short code generation
- Option A: Hash URL (MD5 first 6 chars) — collision risk
- Option B: Auto-increment ID encoded base62 — predictable
- Option C: Random 6-char string — check DB for collisions
- Option D: Key generation service (pre-generate IDs) — best

# Scaling
- 100M URLs * 100 bytes = 10GB (fits in one DB)
- 100M redirects/month = ~40/sec average, ~400/sec peak
- Cache hit rate > 90% expected, DB load manageable''', 'bash'),

        h2('10. Your Quest: Design a System'),
        callout('boss', 'Design a system end-to-end: (1) clarify requirements (functional and '
                'non-functional); (2) estimate scale (users, requests/sec, storage); (3) draw '
                'architecture diagram; (4) choose technologies with rationale; (5) identify '
                'bottlenecks and how to address them; (6) discuss tradeoffs. Pick from: Twitter, '
                'Netflix, Uber, WhatsApp, or your own idea.')[0],
        callout('quest', '<b>QUEST COMPLETE: System Design Mastery</b><br/>'
                '+300 Developer XP  ·  Skill Unlocked: Architectural Thinking  ·  '
                'Rank: SS → SS+  ·  New Title: "System Architect"<br/>'
                'You can now design systems that scale. The next Gate awaits: Technical Writing.')[0],

        *references([
            ('System Design Primer (GitHub)', 'https://github.com/donnemartin/system-design-primer'),
            ('ByteByteGo', 'https://bytebytego.com/'),
            ('High Scalability', 'https://highscalability.com/'),
            ('Designing Data-Intensive Applications (book)', 'https://dataintensive.net/'),
            ('System Design Interview (Alex Xu)', 'https://www.amazon.com/System-Design-Interview-insiders-Second/dp/B08CMF2CQF'),
            ('Google SRE Book (free)', 'https://sre.google/sre-book/table-of-contents/'),
            ('The Twelve-Factor App', 'https://12factor.net/'),
        ]),
        PageBreak(),
    ]


def chapter_24_tech_writing():
    """24. Technical Writing"""
    return [
        *chapter_header(24, 'Technical Writing',
                        'Arc 4: The Monarchs', 'Rank: SS → SS+  ·  +150 XP',
                        'Documentation Mastery'),

        callout('system',
            '"Code is for machines. Documentation is for humans — including future you. A skill '
            'undocumented is a skill lost. Master technical writing, and your work outlives you." '
            '— The Developer System')[0],
        spacer(10),

        h2('1. The Codex — Technical Writing Unveiled'),
        body('Technical writing is the practice of documenting how software works: how to use '
             'it, how it\'s structured, why decisions were made, and how to troubleshoot when '
             'things break. It\'s the most undervalued skill in software development — '
             'developers who write well ship faster (fewer support questions), onboard teammates '
             'easier, and get promoted more often (their work is visible).'),
        body('Good documentation answers four questions: <b>What</b> is this? <b>Why</b> does '
             'it exist? <b>How</b> do I use it? <b>What</b> if something goes wrong? Bad '
             'documentation answers only the first, leaves the rest to the reader\'s imagination, '
             'and rots over time as code changes but docs don\'t. The cure is treating docs as '
             'code: versioned, reviewed, tested, and updated alongside the code they describe.'),

        h2('2. README.md — The Front Door'),
        body('Every project needs a <code>README.md</code> at the repo root. It\'s the first '
             'thing visitors see on GitHub, the first thing new hires read, and the artifact '
             'most likely to be read by future you. A good README answers the essential questions '
             'in 30 seconds.'),
        *code('''# Hunter Registry

A REST API for managing hunters and their shadow armies. Built with FastAPI,
PostgreSQL, and Redis. Deployed on Railway.

## Quick Start

```bash
git clone https://github.com/yourusername/hunter-registry.git
cd hunter-registry
cp .env.example .env       # fill in your values
docker compose up -d        # starts API, Postgres, Redis
# API available at http://localhost:8000
# Swagger docs at http://localhost:8000/docs
```

## Features

- CRUD operations for hunters, shadows, and missions
- JWT authentication with refresh tokens
- Rate limiting (100 req/min per IP)
- OpenAPI 3.1 documentation auto-generated
- Prometheus metrics at /metrics

## Tech Stack

- **API**: FastAPI 0.110, Python 3.12
- **Database**: PostgreSQL 16, SQLAlchemy 2.0
- **Cache**: Redis 7
- **Auth**: JWT (PyJWT), bcrypt password hashing
- **Testing**: pytest, httpx
- **CI/CD**: GitHub Actions -> Railway

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST   | /api/v1/auth/register | Register new user |
| POST   | /api/v1/auth/login    | Login, returns JWT |
| GET    | /api/v1/hunters       | List all hunters |
| POST   | /api/v1/hunters       | Create hunter |
| GET    | /api/v1/hunters/:id   | Get hunter by ID |

See [docs/api.md](docs/api.md) for full reference.

## Configuration

Environment variables (see `.env.example`):

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| DATABASE_URL | Yes | — | PostgreSQL connection string |
| REDIS_URL | No | redis://localhost | Redis connection |
| JWT_SECRET | Yes | — | Secret for signing JWTs |
| LOG_LEVEL | No | INFO | Logging verbosity |

## Contributing

1. Fork the repo
2. Create a feature branch: `git switch -c feature/my-feature`
3. Run tests: `pytest`
4. Submit a pull request

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## License

MIT — see [LICENSE](LICENSE)
''', 'markdown'),

        h2('3. API Documentation'),
        body('For REST APIs, the gold standard is <b>OpenAPI</b> (formerly Swagger). Describe '
             'your endpoints, schemas, and examples in a machine-readable spec, then render it '
             'as interactive documentation with Swagger UI or Redoc. Tools like FastAPI, '
             'Springfox, and NestJS generate OpenAPI specs automatically from your code.'),
        *code('''# OpenAPI 3.1 spec (excerpt)
openapi: 3.1.0
info:
  title: Hunter Registry API
  version: 1.0.0
  description: Manage hunters and their shadow armies
servers:
  - url: https://api.hunter-registry.com/v1
paths:
  /hunters:
    get:
      summary: List all hunters
      parameters:
        - name: limit
          in: query
          schema:
            type: integer
            default: 20
            maximum: 100
        - name: offset
          in: query
          schema:
            type: integer
            default: 0
      responses:
        '200':
          description: Success
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/Hunter'
    post:
      summary: Create a new hunter
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/HunterCreate'
      responses:
        '201':
          description: Created
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Hunter' ''', 'yaml'),

        h2('4. Changelog &amp; Semantic Versioning'),
        body('A <b>changelog</b> documents what changed in each release. The standard format '
             'is <a href="https://keepachangelog.com">Keep a Changelog</a>, which organizes '
             'changes by type (Added, Changed, Deprecated, Removed, Fixed, Security). Pair it '
             'with <b>Semantic Versioning</b> (<a href="https://semver.org">SemVer</a>): '
             '<code>MAJOR.MINOR.PATCH</code>.'),
        *code('''# CHANGELOG.md

# Changelog

All notable changes to this project are documented in this file.
Format based on Keep a Changelog, adheres to Semantic Versioning.

## [Unreleased]

### Added
- Hunter profile images
- Mission assignment endpoint

### Changed
- Rate limit increased from 60 to 100 req/min

## [1.2.0] - 2024-03-15

### Added
- OAuth login (Google, GitHub)
- Pagination for list endpoints

### Changed
- Database migrations now run automatically on deploy

### Fixed
- Bug where shadow count was incorrect after deletion
- CORS error on production domain

## [1.1.0] - 2024-02-01

### Added
- Initial release with hunters CRUD
- JWT authentication

## Versioning Rules (SemVer)

Given a version number MAJOR.MINOR.PATCH, increment the:

1. MAJOR version when you make incompatible API changes
2. MINOR version when you add functionality in a backward-compatible manner
3. PATCH version when you make backward-compatible bug fixes

Additional labels for pre-release and build metadata are available as extensions
to the MAJOR.MINOR.PATCH format.''', 'markdown'),

        h2('5. Markdown — The Universal Format'),
        body('Markdown is the de facto standard for developer documentation. It\'s plain text, '
             'human-readable, version-controllable, and renders beautifully on GitHub, GitLab, '
             'Notion, Obsidian, and hundreds of other tools. Learn the basics in 10 minutes; '
             'use it for everything.'),
        *code('''# Heading 1
## Heading 2
### Heading 3

**Bold**, *italic*, ~~strikethrough~~

- Unordered list item
- Another item
  - Nested item

1. Ordered list
2. Second item

[Link text](https://example.com)

![Alt text](image.png)

> Blockquote
> for emphasis

`Inline code` and `` `code with backticks` ``

```javascript
// Code block with syntax highlighting
const x = 42;
```

| Table Header | Another |
|--------------|---------|
| Cell 1       | Cell 2  |

---  (horizontal rule)

Footnotes[^1]

[^1]: Footnote text''', 'markdown'),

        h2('6. Diagrams with Mermaid'),
        body('<b>Mermaid</b> is a JavaScript-based diagramming tool that renders diagrams from '
             'Markdown-like text. It\'s supported natively by GitHub, GitLab, Notion, and '
             'Obsidian — no image files to manage, just text in your docs.'),
        *code('''<!-- Mermaid diagram in Markdown -->

```mermaid
graph LR
    Client -->|HTTP| LoadBalancer
    LoadBalancer --> API1
    LoadBalancer --> API2
    API1 --> Database
    API2 --> Database
    API1 --> Cache
    API2 --> Cache
```

```mermaid
sequenceDiagram
    participant U as User
    participant F as Frontend
    participant A as API
    participant D as Database

    U->>F: Click "Login"
    F->>A: POST /auth/login
    A->>D: Verify password
    D-->>A: OK
    A-->>F: Return JWT
    F-->>U: Redirect to dashboard
```

```mermaid
erDiagram
    HUNTER ||--o{ SHADOW : commands
    HUNTER ||--o{ MISSION : assigned
    HUNTER {
        int id PK
        string name
        int level
        string rank
    }
    SHADOW {
        int id PK
        string name
        int power
        int hunter_id FK
    }
```''', 'markdown'),

        h2('7. Writing Style'),
        callout('tip', '<b>Writing Rules for Technical Docs:</b><br/>'
                '(1) Use active voice: "the API returns JSON" not "JSON is returned by the API."<br/>'
                '(2) Be specific: "500ms" not "fast."<br/>'
                '(3) One idea per sentence. Long sentences lose readers.<br/>'
                '(4) Show, don\'t tell: include code examples for every concept.<br/>'
                '(5) Use headings liberally — readers scan, they don\'t read.<br/>'
                '(6) Update docs when code changes. Stale docs are worse than no docs.<br/>'
                '(7) Include "Why" not just "What." Rationale outlives code.<br/>'
                '(8) Proofread. Typos undermine credibility.')[0],

        h2('8. Documentation Tools'),
        *data_table(
            ['Tool', 'Best For', 'Notable Feature'],
            [
                ['Markdown + GitHub', 'Open source projects', 'Universal, free, version-controlled'],
                ['Docusaurus', 'Product docs sites', 'React-based, versioned docs'],
                ['MkDocs Material', 'Simple doc sites', 'Python, beautiful themes'],
                ['GitBook', 'Polished doc sites', 'WYSIWYG editor, paid'],
                ['Notion', 'Internal docs, wikis', 'Flexible, collaborative'],
                ['Confluence', 'Enterprise wikis', 'Atlassian integration'],
                ['Read the Docs', 'Open source software docs', 'Auto-build from repo'],
                ['Storybook', 'Component libraries', 'Live component playground'],
            ],
            col_ratios=[0.22, 0.30, 0.48],
        ),

        h2('9. Your Quest: Document a Project'),
        callout('boss', 'Document an existing project: (1) write a comprehensive README; '
                '(2) generate API docs (OpenAPI/Swagger); (3) maintain a CHANGELOG with '
                'semantic versioning; (4) add architecture diagrams (Mermaid); (5) write a '
                'CONTRIBUTING guide for new contributors.')[0],
        callout('quest', '<b>QUEST COMPLETE: Technical Writing Mastery</b><br/>'
                '+150 Developer XP  ·  Skill Unlocked: Documentation Mastery  ·  '
                'Rank: SS → SS+  ·  New Title: "Documentation Master"<br/>'
                'Your work now outlives you. The next Arc awaits: Jujutsu Corps.')[0],

        *references([
            ('Write the Docs — Guide', 'https://www.writethedocs.org/guide/'),
            ('Keep a Changelog', 'https://keepachangelog.com/'),
            ('Semantic Versioning', 'https://semver.org/'),
            ('Markdown Guide', 'https://www.markdownguide.org/'),
            ('Mermaid Documentation', 'https://mermaid.js.org/'),
            ('Google Technical Writing Guide', 'https://developers.google.com/tech-writing'),
            ('OpenAPI Specification', 'https://spec.openapis.org/oas/v3.1.0'),
        ]),
        PageBreak(),
    ]


def chapter_25_testing():
    """25. Testing"""
    return [
        *chapter_header(25, 'Testing',
                        'Arc 5: Jujutsu Corps', 'Rank: SS → SS+  ·  +200 XP',
                        'Quality Mastery'),

        callout('system',
            '"Untested code is broken code. You just don\'t know it yet. Testing is the act of '
            'proving your work — to yourself, to your team, to the future. A Jujutsu sorcerer '
            'does not deploy without verifying their technique." — The Developer System')[0],
        spacer(10),

        h2('1. The Verification — Testing Unveiled'),
        body('Testing is the practice of verifying that your code works as expected, both now '
             'and after future changes. Without tests, every code change is a leap of faith — '
             'you might fix one bug and introduce three. With tests, you have a safety net: '
             'change the code, run the tests, and immediately see what broke.'),
        body('Testing is not optional in professional development. Companies that skip tests '
             'ship slower over time (more regressions, more manual QA, more fear of changes), '
             'while companies that test rigorously ship faster (refactor with confidence, '
             'deploy automatically, fewer production incidents). The "we don\'t have time to '
             'test" argument is backwards — you don\'t have time NOT to test.'),

        h2('2. The Testing Pyramid'),
        body('The <b>testing pyramid</b> is a heuristic for test suite composition: many fast '
             'unit tests at the base, fewer integration tests in the middle, very few '
             'end-to-end (E2E) tests at the top. The pyramid shape reflects both cost (E2E '
             'tests are expensive) and speed (unit tests are fast).'),
        *data_table(
            ['Test Type', 'What It Tests', 'Speed', 'Cost'],
            [
                ['Unit', 'A single function or class in isolation', 'Very fast (<10ms each)', 'Cheap'],
                ['Integration', 'Multiple components together (e.g., API + DB)', 'Medium (100ms-1s)', 'Medium'],
                ['E2E', 'Full user journey through the real app', 'Slow (seconds each)', 'Expensive'],
                ['Static', 'Type checking, linting (no execution)', 'Instant', 'Cheap'],
            ],
            col_ratios=[0.18, 0.42, 0.22, 0.18],
        ),
        callout('note', 'Modern thought (Kent C. Dodds, 2020) sometimes proposes a "testing '
                'trophy" with more integration tests and fewer E2E. The right shape depends on '
                'your app: SPAs benefit from more integration; microservices benefit from more '
                'contract tests. The pyramid remains a useful starting point.')[0],

        h2('3. TDD — Test-Driven Development'),
        body('<b>Test-Driven Development</b> (TDD) is the practice of writing tests before '
             'production code. The cycle is <b>Red → Green → Refactor</b>: write a failing test '
             '(red), write the minimum code to pass it (green), then improve the code without '
             'changing behavior (refactor). TDD produces high test coverage by construction and '
             'often yields better-designed code (because testable code is usually well-structured '
             'code).'),
        *code('''# TDD cycle for a Python function

# Step 1: RED — write a failing test
def test_calculate_xp_returns_level_times_100():
    assert calculate_xp(50) == 5000

# Run test: FAILS because calculate_xp doesn't exist yet

# Step 2: GREEN — write minimum code to pass
def calculate_xp(level):
    return level * 100

# Run test: PASSES

# Step 3: REFACTOR — improve without breaking
# (Already clean, nothing to refactor here. Add edge case:)
def test_calculate_xp_zero_level():
    assert calculate_xp(0) == 0

# Run test: PASSES (no code change needed)

# Add another test for negative levels (should error?)
import pytest

def test_calculate_xp_negative_raises():
    with pytest.raises(ValueError):
        calculate_xp(-1)

# Run test: FAILS

# Step 2 (again): Update code to pass
def calculate_xp(level):
    if level < 0:
        raise ValueError("Level cannot be negative")
    return level * 100

# Run test: PASSES''', 'python'),

        h2('4. Jest &amp; Vitest — JavaScript Testing'),
        body('<b>Jest</b> (created by Meta in 2014) was the dominant JavaScript test runner for '
             'years. <b>Vitest</b> (created by Anthony Fu in 2021) is the modern alternative — '
             'faster, Vite-native, with a Jest-compatible API. For new projects, prefer Vitest; '
             'for existing Jest projects, it\'s a near drop-in replacement.'),
        *code('''// Vitest example — testing a React hook
import { describe, it, expect, beforeEach } from "vitest";
import { renderHook, act } from "@testing-library/react";
import { useCounter } from "./useCounter";

describe("useCounter", () => {
  it("starts with initial value", () => {
    const { result } = renderHook(() => useCounter(5));
    expect(result.current.count).toBe(5);
  });

  it("increments", () => {
    const { result } = renderHook(() => useCounter(0));
    act(() => result.current.increment());
    expect(result.current.count).toBe(1);
  });

  it("decrements", () => {
    const { result } = renderHook(() => useCounter(3));
    act(() => result.current.decrement());
    expect(result.current.count).toBe(2);
  });

  it("resets to 0", () => {
    const { result } = renderHook(() => useCounter(10));
    act(() => result.current.reset());
    expect(result.current.count).toBe(0);
  });
});

// Run with: vitest
// Watch mode: vitest --watch
// Coverage: vitest --coverage''', 'javascript'),

        h2('5. Playwright — E2E Testing'),
        body('<b>Playwright</b> (created by Microsoft in 2020, by the same team that built '
             'Puppeteer at Google) is the leading end-to-end testing framework for web apps. '
             'It supports Chromium, Firefox, and WebKit (Safari), runs tests in parallel, and '
             'has excellent auto-waiting and debugging. Playwright has largely replaced Cypress '
             'and Selenium for new projects.'),
        *code('''// Playwright E2E test
import { test, expect } from "@playwright/test";

test("user can log in and see dashboard", async ({ page }) => {
  // Navigate to login page
  await page.goto("https://app.example.com/login");

  // Fill in credentials
  await page.fill('[data-testid="email"]', "hunter@example.com");
  await page.fill('[data-testid="password"]', "securePassword123");

  // Click login button
  await page.click('[data-testid="login-button"]');

  // Verify redirect to dashboard
  await expect(page).toHaveURL(/.*\/dashboard/);

  // Verify dashboard content
  await expect(page.locator("h1")).toHaveText("Hunter Dashboard");
  await expect(page.locator('[data-testid="user-name"]')).toContainText("Sung Jin-Woo");
});

test("invalid login shows error", async ({ page }) => {
  await page.goto("https://app.example.com/login");
  await page.fill('[data-testid="email"]', "hunter@example.com");
  await page.fill('[data-testid="password"]', "wrong-password");
  await page.click('[data-testid="login-button"]');

  await expect(page.locator('[data-testid="error"]'))
    .toHaveText("Invalid email or password");
});

// Run with: npx playwright test
// UI mode: npx playwright test --ui
// Headed mode: npx playwright test --headed''', 'typescript'),

        h2('6. Testing Library — Component Testing'),
        body('<b>Testing Library</b> (created by Kent C. Dodds in 2018) is a set of utilities '
             'for testing UI components without relying on implementation details. The core '
             'principle: "The more your tests resemble the way your software is used, the more '
             'confidence they can give you." Test what users see and do, not internal state.'),
        *code('''import { render, screen, fireEvent } from "@testing-library/react";
import { HunterCard } from "./HunterCard";

test("renders hunter information", () => {
  render(<HunterCard name="Jin-Woo" level={99} rank="S" />);

  // Test what the user SEES, not internal state
  expect(screen.getByText("Jin-Woo")).toBeInTheDocument();
  expect(screen.getByText(/Level: 99/)).toBeInTheDocument();
  expect(screen.getByText("S-Rank")).toBeInTheDocument();
});

test("calls onSelect when clicked", () => {
  const onSelect = jest.fn();
  render(<HunterCard name="Jin-Woo" level={99} rank="S" onSelect={onSelect} />);

  fireEvent.click(screen.getByText("Jin-Woo"));

  expect(onSelect).toHaveBeenCalledWith("Jin-Woo");
});

test("renders rank badge with correct class", () => {
  render(<HunterCard name="Jin-Woo" level={99} rank="S" />);

  const badge = screen.getByText("S-Rank");
  expect(badge).toHaveClass("rank-s");
});''', 'javascript'),

        h2('7. Code Coverage'),
        body('Code coverage measures what percentage of your code is exercised by tests. It\'s '
             'a useful metric, but a poor goal — 100% coverage doesn\'t mean your tests are '
             'good, just that every line ran. The right target is usually 70-80% coverage with '
             'meaningful assertions on critical paths.'),
        *data_table(
            ['Coverage Type', 'What It Measures'],
            [
                ['Line coverage', 'Did each line of code execute?'],
                ['Branch coverage', 'Did each branch (if/else) execute?'],
                ['Function coverage', 'Was each function called?'],
                ['Statement coverage', 'Did each statement execute?'],
            ],
            col_ratios=[0.30, 0.70],
        ),

        h2('8. Mocking &amp; Fixtures'),
        *code('''// Vitest mocking example
import { describe, it, expect, vi } from "vitest";
import { getUser } from "./userService";

// Mock the fetch function
vi.stubGlobal("fetch", vi.fn());

describe("getUser", () => {
  it("returns user on success", async () => {
    // Arrange — set up the mock
    fetch.mockResolvedValueOnce({
      ok: true,
      json: () => Promise.resolve({ id: 1, name: "Jin-Woo" })
    });

    // Act
    const user = await getUser(1);

    // Assert
    expect(user).toEqual({ id: 1, name: "Jin-Woo" });
    expect(fetch).toHaveBeenCalledWith("/api/users/1");
  });

  it("throws on 404", async () => {
    fetch.mockResolvedValueOnce({ ok: false, status: 404 });
    await expect(getUser(999)).rejects.toThrow("User not found");
  });
});

// Fixtures — reusable test data (vitest snapshot or fixtures file)
// tests/fixtures/hunter.json
{
  "id": 1,
  "name": "Sung Jin-Woo",
  "level": 99,
  "rank": "S"
}''', 'javascript'),

        h2('9. Your Quest: Test a Codebase'),
        callout('boss', 'Test an existing codebase: (1) achieve 70%+ line coverage with unit '
                'tests; (2) write integration tests for API endpoints; (3) write E2E tests for '
                'critical user flows (login, signup, main action); (4) set up CI to run tests '
                'on every PR; (5) block merges on test failures.')[0],
        callout('quest', '<b>QUEST COMPLETE: Testing Mastery</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Quality Mastery  ·  '
                'Rank: SS → SS+  ·  New Title: "Quality Master"<br/>'
                'Your code is now verified. The next Gate awaits: CI/CD Pipelines.')[0],

        *references([
            ('Vitest Documentation', 'https://vitest.dev/'),
            ('Jest Documentation', 'https://jestjs.io/'),
            ('Playwright Documentation', 'https://playwright.dev/'),
            ('Testing Library', 'https://testing-library.com/'),
            ('MDN Testing Guide', 'https://developer.mozilla.org/en-US/docs/Learn/Tools_and_testing/Cross_browser_testing/'),
            ('Kent C. Dodds — Testing Trophy', 'https://kentcdodds.com/blog/the-testing-trophy-and-testing-classifications'),
        ]),
        PageBreak(),
    ]


def chapter_26_cicd():
    """26. CI/CD Pipelines"""
    return [
        *chapter_header(26, 'CI/CD Pipelines',
                        'Arc 5: Jujutsu Corps', 'Rank: SS → SS+  ·  +200 XP',
                        'Pipeline Mastery'),

        callout('system',
            '"Manual deployment is a ritual for the obsolete. CI/CD pipelines turn seconds of '
            'commit into hours of automation — building, testing, deploying, monitoring — while '
            'you sleep. The slayer who automates deploys wins every battle." — The Developer System')[0],
        spacer(10),

        h2('1. The Pipeline — CI/CD Unveiled'),
        body('<b>CI/CD</b> stands for Continuous Integration and Continuous Deployment/Delivery. '
             'CI is the practice of merging all developers\' code into a shared branch frequently '
             '(multiple times per day), with automated tests verifying each merge. CD is the '
             'practice of automatically deploying merged code to production (Continuous '
             'Deployment) or staging (Continuous Delivery), usually after tests pass.'),
        body('CI/CD pipelines are the assembly line of modern software development. They turn '
             '"it works on my machine" into "it works in production, repeatably." Companies '
             'with mature CI/CD deploy dozens of times per day (Amazon deploys every 11 seconds '
             'on average); companies without it deploy weekly or monthly with dreaded "release '
             'days" full of stress and surprises.'),

        h2('2. CI/CD Concepts'),
        *data_table(
            ['Concept', 'Description'],
            [
                ['Continuous Integration (CI)', 'Automated build + test on every commit'],
                ['Continuous Delivery (CD)', 'Every successful build is deployable (manual deploy)'],
                ['Continuous Deployment (CD)', 'Every successful build is automatically deployed'],
                ['Pipeline', 'Series of stages: build → test → deploy'],
                ['Artifact', 'Build output (Docker image, JAR, dist/) deployed to environments'],
                ['Environment', 'dev → staging → production'],
                ['Rollback', 'Revert to previous deployment when something breaks'],
                ['Canary', 'Deploy to small % of users first, monitor, expand'],
                ['Blue/Green', 'Two identical envs; switch traffic instantly'],
            ],
            col_ratios=[0.32, 0.68],
        ),

        h2('3. GitHub Actions — The Modern Default'),
        body('<b>GitHub Actions</b> is GitHub\'s CI/CD product, launched in 2019. It\'s now the '
             'most popular CI/CD platform for open source and many companies, thanks to tight '
             'GitHub integration, generous free tier, and YAML-based config that lives in your '
             'repo (under <code>.github/workflows/</code>).'),
        *code('''# .github/workflows/ci.yml
name: CI

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main, develop]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        node-version: [18, 20, 22]
    steps:
      - uses: actions/checkout@v4

      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: ${{ matrix.node-version }}
          cache: 'npm'

      - name: Install dependencies
        run: npm ci

      - name: Lint
        run: npm run lint

      - name: Type check
        run: npm run typecheck

      - name: Run tests
        run: npm test -- --coverage

      - name: Build
        run: npm run build

      - name: Upload coverage
        uses: codecov/codecov-action@v4
        if: matrix.node-version == 20

  # Separate job that runs after test passes
  build-image:
    needs: test
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Log in to Container Registry
        uses: docker/login-action@v3
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - name: Build and push
        uses: docker/build-push-action@v5
        with:
          push: true
          tags: |
            ghcr.io/${{ github.repository }}:latest
            ghcr.io/${{ github.repository }}:${{ github.sha }}''', 'yaml'),

        h2('4. Deployment Strategies'),
        h4('Blue/Green Deployment'),
        body('Two identical production environments (Blue and Green) run simultaneously. At any '
             'time, only one serves live traffic. To deploy, push the new version to the idle '
             'environment, test it, then switch the router to point at it. Rollback is instant: '
             'switch the router back.'),
        h4('Canary Deployment'),
        body('Deploy the new version to a small percentage of servers (e.g., 5%), monitor metrics '
             '(error rate, latency, business KPIs), and gradually increase to 100% if everything '
             'looks good. If metrics degrade, abort and rollback. Used by Google, Netflix, Meta.'),
        h4('Rolling Deployment'),
        body('Replace instances one by one (or in small batches) with the new version. Simple, '
             'no extra capacity needed, but rollback is slow if you discover a problem late. '
             'Default for Kubernetes Deployments.'),
        *data_table(
            ['Strategy', 'Downtime', 'Rollback Speed', 'Cost', 'Complexity'],
            [
                ['Blue/Green', 'Zero', 'Instant', '2x capacity needed', 'Medium'],
                ['Canary', 'Zero', 'Fast', 'Slightly more', 'High (needs monitoring)'],
                ['Rolling', 'Zero (if stateless)', 'Slow', 'Minimal', 'Low'],
                ['Recreate', 'Yes (during deploy)', 'Manual', 'Lowest', 'Lowest'],
            ],
            col_ratios=[0.20, 0.18, 0.22, 0.20, 0.20],
        ),

        h2('5. CI/CD Pipeline Stages'),
        body('A typical CI/CD pipeline has these stages, each gating the next:'),
        *bullet_list([
            '<b>Source</b> — Trigger on commit/PR/merge to main.',
            '<b>Build</b> — Compile code, install deps, produce artifact.',
            '<b>Test</b> — Unit, integration, E2E tests. Lint and type-check.',
            '<b>Scan</b> — Security scan (Snyk, Dependabot), license check.',
            '<b>Publish</b> — Push artifact (Docker image, npm package) to registry.',
            '<b>Deploy Staging</b> — Auto-deploy to staging environment.',
            '<b>Acceptance</b> — Smoke tests, manual QA sign-off on staging.',
            '<b>Deploy Prod</b> — Manual approval, then canary or blue/green deploy.',
            '<b>Verify</b> — Post-deploy monitoring, alerts on regression.',
        ]),

        h2('6. Other CI/CD Platforms'),
        *data_table(
            ['Platform', 'Owner', 'Best For', 'Notable Feature'],
            [
                ['GitHub Actions', 'Microsoft/GitHub', 'GitHub-hosted projects', 'Tight GitHub integration, huge marketplace'],
                ['GitLab CI', 'GitLab', 'GitLab-hosted or self-hosted', 'Built into GitLab, no separate setup'],
                ['CircleCI', 'CircleCI', 'Polyglot, complex pipelines', 'Orbs (reusable config packages)'],
                ['Jenkins', 'Open source', 'Enterprise, on-premise', 'Self-hosted, huge plugin ecosystem'],
                ['Buildkite', 'Buildkite', 'Hybrid (control plane + your agents)', 'Runs on your own infrastructure'],
                ['Drone', 'Harness', 'Container-native', 'Docker-based pipeline steps'],
                ['Argo CD', 'CNCF', 'Kubernetes-native CD', 'GitOps, declarative deploys'],
            ],
            col_ratios=[0.18, 0.18, 0.32, 0.32],
        ),

        h2('7. Your Quest: Set Up CI/CD'),
        callout('boss', 'Set up a complete CI/CD pipeline: (1) write a GitHub Actions workflow '
                'that runs lint, tests, and build on every PR; (2) auto-deploy to staging on '
                'merge to main; (3) require manual approval for production deploy; (4) use '
                'semantic versioning tags to trigger releases; (5) set up Slack notifications '
                'for deploy success/failure.')[0],
        callout('quest', '<b>QUEST COMPLETE: CI/CD Mastery</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Pipeline Mastery  ·  '
                'Rank: SS → SS+  ·  New Title: "Pipeline Master"<br/>'
                'Your deploys are now automated. The next Gate awaits: Kubernetes.')[0],

        *references([
            ('GitHub Actions Documentation', 'https://docs.github.com/actions'),
            ('GitLab CI/CD Docs', 'https://docs.gitlab.com/ee/ci/'),
            ('CircleCI Docs', 'https://circleci.com/docs/'),
            ('Jenkins Documentation', 'https://www.jenkins.io/doc/'),
            ('Argo CD', 'https://argo-cd.readthedocs.io/'),
            ('GitHub Actions Marketplace', 'https://github.com/marketplace?type=actions'),
        ]),
        PageBreak(),
    ]


def chapter_27_kubernetes():
    """27. Kubernetes"""
    return [
        *chapter_header(27, 'Kubernetes',
                        'Arc 5: Jujutsu Corps', 'Rank: SS → SS+  ·  +250 XP',
                        'Orchestration Mastery'),

        callout('system',
            '"When your army grows beyond what one commander can manage, you need an orchestrator. '
            'Kubernetes conducts containers like a maestro conducts an orchestra — every service '
            'in tune, every note in time." — The Developer System')[0],
        spacer(10),

        h2('1. The Orchestrator — Kubernetes Unveiled'),
        body('<b>Kubernetes</b> (K8s) is a container orchestration platform originally developed '
             'at Google (lineage from Borg, Google\'s internal system) and open-sourced in '
             '2014. It was donated to the Cloud Native Computing Foundation (CNCF) in 2014 and '
             'graduated in 2018. Today Kubernetes is the standard for running containerized '
             'applications at scale — used by Google, AWS, Azure, Spotify, Uber, Pinterest, and '
             'thousands of others.'),
        body('Kubernetes solves the operational challenges of running containers in production: '
             'scheduling (which node runs which container?), scaling (replicate to handle load), '
             'self-healing (restart failed containers), rolling updates (deploy without '
             'downtime), service discovery (how do services find each other?), and storage '
             'orchestration (mount persistent volumes). For small apps, this is overkill; for '
             'apps running 50+ services across multiple servers, it\'s essential.'),

        h2('2. K8s Architecture'),
        body('A Kubernetes cluster has two types of nodes: the <b>control plane</b> (the "brain" '
             '— manages the cluster) and <b>worker nodes</b> (where your containers actually '
             'run). The control plane makes global decisions (scheduling, scaling), and worker '
             'nodes execute workloads.'),
        *data_table(
            ['Component', 'Type', 'Purpose'],
            [
                ['API Server', 'Control plane', 'Frontend for K8s API (kubectl talks to this)'],
                ['etcd', 'Control plane', 'Distributed key-value store (cluster state)'],
                ['Scheduler', 'Control plane', 'Assigns pods to nodes based on resources'],
                ['Controller Manager', 'Control plane', 'Runs controllers (replica set, deployment, etc.)'],
                ['Cloud Controller', 'Control plane', 'Integrates with cloud provider (AWS, GCP, Azure)'],
                ['kubelet', 'Worker node', 'Agent that ensures pods are running and healthy'],
                ['kube-proxy', 'Worker node', 'Network proxy for service routing'],
                ['Container Runtime', 'Worker node', 'Runs containers (containerd, CRI-O, Docker)'],
            ],
            col_ratios=[0.22, 0.20, 0.58],
        ),

        h2('3. Core K8s Objects'),
        body('Kubernetes is declarative: you describe the desired state in YAML manifests, and '
             'K8s works continuously to make reality match the desired state. Each object type '
             'serves a specific purpose.'),
        *data_table(
            ['Object', 'Purpose', 'Example Use Case'],
            [
                ['Pod', 'Smallest deployable unit (1+ containers)', 'Run a Node.js container'],
                ['Deployment', 'Manages a set of pods, handles rolling updates', 'Deploy 3 replicas of API'],
                ['Service', 'Stable network endpoint for pods', 'Expose API internally on port 80'],
                ['Ingress', 'HTTP/HTTPS routing from outside cluster', 'Route /api to API, / to frontend'],
                ['ConfigMap', 'Configuration data (non-secret)', 'Database URL, feature flags'],
                ['Secret', 'Sensitive data (base64-encoded)', 'API keys, passwords, certs'],
                ['PersistentVolume', 'Long-lived storage', 'Database data that survives pod restart'],
                ['StatefulSet', 'Like Deployment but for stateful apps', 'Databases with stable identities'],
                ['DaemonSet', 'Run a pod on every node', 'Log collector, monitoring agent'],
                ['Job / CronJob', 'Run to completion (one-off or scheduled)', 'Database migrations, nightly backup'],
            ],
            col_ratios=[0.18, 0.42, 0.40],
        ),

        h2('4. Your First Deployment'),
        *code('''# deployment.yaml — declares desired state
apiVersion: apps/v1
kind: Deployment
metadata:
  name: hunter-api
  labels:
    app: hunter-api
spec:
  replicas: 3                       # run 3 pods
  selector:
    matchLabels:
      app: hunter-api
  template:
    metadata:
      labels:
        app: hunter-api
    spec:
      containers:
      - name: api
        image: ghcr.io/myorg/hunter-api:1.0.0
        ports:
        - containerPort: 3000
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: hunter-secrets
              key: database-url
        - name: NODE_ENV
          value: "production"
        resources:
          requests:
            cpu: "100m"
            memory: "128Mi"
          limits:
            cpu: "500m"
            memory: "512Mi"
        livenessProbe:              # restart if unhealthy
          httpGet:
            path: /health
            port: 3000
          initialDelaySeconds: 10
          periodSeconds: 30
        readinessProbe:             # don't route traffic until ready
          httpGet:
            path: /ready
            port: 3000
          initialDelaySeconds: 5
          periodSeconds: 10

---
apiVersion: v1
kind: Service
metadata:
  name: hunter-api
spec:
  selector:
    app: hunter-api
  ports:
  - port: 80
    targetPort: 3000
  type: ClusterIP                  # internal only (default)''', 'yaml'),
        *code('''# Apply the manifest
kubectl apply -f deployment.yaml

# Check what got created
kubectl get deployments
kubectl get pods
kubectl get services

# View pod logs
kubectl logs deployment/hunter-api
kubectl logs -f pod/hunter-api-abc123   # follow one pod

# Execute into a pod
kubectl exec -it pod/hunter-api-abc123 -- sh

# Scale the deployment
kubectl scale deployment/hunter-api --replicas=5

# Rolling update to new image
kubectl set image deployment/hunter-api api=ghcr.io/myorg/hunter-api:2.0.0

# Rollback if something went wrong
kubectl rollout undo deployment/hunter-api
kubectl rollout status deployment/hunter-api''', 'bash'),

        h2('5. Helm — The Package Manager for K8s'),
        body('<b>Helm</b> is the package manager for Kubernetes. A Helm <b>chart</b> is a '
             'collection of templated YAML files that describe a complete deployable '
             'application. Charts make it easy to install complex applications (databases, '
             'monitoring stacks, your own microservices) with a single command and customize '
             'them via values.'),
        *code('''# Install Helm (macOS)
brew install helm

# Add a chart repository
helm repo add bitnami https://charts.bitnami.com/bitnami
helm repo update

# Install PostgreSQL
helm install my-postgres bitnami/postgresql \\
  --set auth.postgresPassword=secret \\
  --set auth.database=hunterdb

# List installed charts (releases)
helm list

# Upgrade with new values
helm upgrade my-postgres bitnami/postgresql \\
  --set primary.persistence.size=20Gi

# Uninstall
helm uninstall my-postgres''', 'bash'),

        h2('6. Ingress — HTTP Routing'),
        body('An <b>Ingress</b> exposes HTTP/HTTPS routes from outside the cluster to services '
             'inside it. It handles TLS termination, name-based virtual hosting, and path-based '
             'routing. Popular ingress controllers: NGINX Ingress, Traefik, HAProxy, '
             'Contour, AWS ALB Ingress.'),
        *code('''# ingress.yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: hunter-ingress
  annotations:
    cert-manager.io/cluster-issuer: letsencrypt
spec:
  tls:
  - hosts: [api.hunter.example.com]
    secretName: hunter-tls
  rules:
  - host: api.hunter.example.com
    http:
      paths:
      - path: /api
        pathType: Prefix
        backend:
          service:
            name: hunter-api
            port: { number: 80 }
      - path: /
        pathType: Prefix
        backend:
          service:
            name: hunter-frontend
            port: { number: 80 }''', 'yaml'),

        h2('7. ConfigMaps &amp; Secrets'),
        body('<b>ConfigMaps</b> store non-sensitive configuration. <b>Secrets</b> store '
             'sensitive data (passwords, tokens, certs) — base64-encoded (NOT encrypted by '
             'default). For production, enable encryption at rest (via etcd encryption) and '
             'use a secret manager (Vault, AWS Secrets Manager, External Secrets Operator).'),
        *code('''# Create a ConfigMap
kubectl create configmap app-config \\
  --from-literal=LOG_LEVEL=info \\
  --from-literal=MAX_CONNECTIONS=100

# Create a Secret
kubectl create secret generic db-secret \\
  --from-literal=password=supersecret \\
  --from-literal=api-key=abc123

# Or declaratively:
apiVersion: v1
kind: Secret
metadata:
  name: db-secret
type: Opaque
data:
  password: c3VwZXJzZWNyZXQ=    # base64 of "supersecret"
  api-key: YWJjMTIz              # base64 of "abc123"

# Use in a pod
env:
- name: DB_PASSWORD
  valueFrom:
    secretKeyRef:
      name: db-secret
      key: password''', 'bash'),

        h2('8. Your Quest: Deploy to K8s'),
        callout('boss', 'Deploy a multi-service app to Kubernetes: (1) write Deployment + '
                'Service manifests for each service (API, frontend, worker); (2) create '
                'ConfigMaps and Secrets; (3) set up Ingress with TLS; (4) add health checks '
                '(liveness + readiness probes); (5) use Helm for the database; (6) test '
                'rolling updates and rollbacks.')[0],
        callout('quest', '<b>QUEST COMPLETE: Kubernetes Mastery</b><br/>'
                '+250 Developer XP  ·  Skill Unlocked: Orchestration Mastery  ·  '
                'Rank: SS → SS+  ·  New Title: "K8s Master"<br/>'
                'Your containers are now orchestrated. The next Gate awaits: Terraform.')[0],

        *references([
            ('Kubernetes Official Documentation', 'https://kubernetes.io/docs/'),
            ('Kubernetes Interactive Tutorial', 'https://kubernetes.io/docs/tutorials/'),
            ('Helm Documentation', 'https://helm.sh/docs/'),
            ('Kubernetes Patterns (book)', 'https://www.redhat.com/en/resources/oreilly-kubernetes-patterns-cloud-native-apps'),
            ('CNCF Landscape', 'https://landscape.cncf.io/'),
            ('Kubernetes API Reference', 'https://kubernetes.io/docs/reference/kubernetes-api/'),
        ]),
        PageBreak(),
    ]


def chapter_28_terraform():
    """28. Terraform"""
    return [
        *chapter_header(28, 'Terraform',
                        'Arc 5: Jujutsu Corps', 'Rank: SSS → SSS+  ·  +250 XP',
                        'Infrastructure as Code'),

        callout('system',
            '"Manual infrastructure is fragile, undocumented, and irreproducible. Terraform '
            'turns infrastructure into code — versioned, reviewable, automatable. The Binding '
            'Vow between developer and operator." — The Developer System')[0],
        spacer(10),

        h2('1. The Binding Vow — Terraform Unveiled'),
        body('<b>Terraform</b> is an Infrastructure as Code (IaC) tool created by <b>HashiCorp</b> '
             'in 2014. It lets you define cloud infrastructure (servers, databases, networks, '
             'DNS, etc.) in declarative config files, then create/update/destroy that '
             'infrastructure with a single command. Terraform supports AWS, GCP, Azure, '
             'Cloudflare, DigitalOcean, GitHub, and 200+ other providers.'),
        body('Terraform\'s killer feature is its <b>state file</b> (<code>terraform.tfstate</code>) '
             '— a JSON record of what infrastructure currently exists and how it maps to your '
             'config. Terraform compares the state file with your config to compute a '
             '<b>plan</b> (what to add, change, destroy), then executes that plan. This '
             'idempotent approach is much safer than imperative scripts that might run twice '
             'and create duplicate resources.'),
        callout('note', 'In 2023, HashiCorp changed Terraform\'s license from MPL to BSL '
                '(Business Source License), restricting competitive use. In response, the '
                'Linux Foundation forked Terraform into <b>OpenTofu</b> (August 2023), which '
                'remains truly open source under MPL 2.0. For most users, the two are '
                'interchangeable.')[0],

        h2('2. IaC — Manual vs Code'),
        *data_table(
            ['Aspect', 'Manual Infrastructure', 'IaC (Terraform)'],
            [
                ['Setup', 'Click through cloud console', 'Write config files'],
                ['Reproducibility', 'Manual documentation, hard to reproduce', 'Run same code, get same result'],
                ['Version control', 'None (or screenshots)', 'Git tracks every change'],
                ['Collaboration', 'Screenshots & docs', 'Code review, PRs, branches'],
                ['Speed', 'Hours/days to set up complex env', 'Minutes'],
                ['Drift detection', 'Hard to detect', 'terraform plan shows drift'],
                ['Disaster recovery', 'Rebuild from docs (slow)', 'Re-apply code (fast)'],
            ],
            col_ratios=[0.20, 0.40, 0.40],
        ),

        h2('3. Terraform Basics'),
        body('Terraform uses <b>HCL</b> (HashiCorp Configuration Language), a declarative '
             'language designed for infrastructure. The four main block types are: '
             '<code>terraform</code> (provider config), <code>provider</code> (cloud '
             'connection), <code>resource</code> (an infrastructure object), and '
             '<code>variable</code> / <code>output</code> (inputs and outputs).'),
        *code('''# main.tf — basic Terraform config
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}

# Create an EC2 instance
resource "aws_instance" "hunter_api" {
  ami           = "ami-0c55b159cbfafe1f0"
  instance_type = "t3.micro"

  tags = {
    Name        = "HunterAPI"
    Environment = "production"
  }
}

# Create a PostgreSQL RDS database
resource "aws_db_instance" "hunter_db" {
  engine               = "postgres"
  engine_version       = "16"
  instance_class       = "db.t3.micro"
  allocated_storage    = 20
  db_name              = "hunterdb"
  username             = "admin"
  password             = var.db_password
  skip_final_snapshot  = true
}

# Reference attributes of one resource in another
resource "aws_security_group" "api_sg" {
  name = "hunter-api-sg"
}

resource "aws_instance" "hunter_api" {
  # ... (other config)
  vpc_security_group_ids = [aws_security_group.api_sg.id]
}''', 'hcl'),

        h2('4. The Terraform Workflow'),
        *code('''# 1. Initialize — download providers, set up backend
terraform init

# 2. Format and validate config
terraform fmt        # auto-format HCL files
terraform validate   # syntax check

# 3. Plan — preview what will change (DOES NOT apply)
terraform plan
terraform plan -out=tfplan    # save plan to file

# 4. Apply — execute the plan
terraform apply
terraform apply tfplan         # apply saved plan
terraform apply -auto-approve  # skip confirmation (CI/CD)

# 5. Destroy — tear down all resources (DANGEROUS)
terraform destroy

# 6. Output values
terraform output                # show all outputs
terraform output api_url        # show specific output''', 'bash'),

        h2('5. State Management'),
        body('The <b>state file</b> (<code>terraform.tfstate</code>) is Terraform\'s source of '
             'truth for what infrastructure exists. By default it\'s local — but for team use, '
             'it MUST be stored remotely (S3 + DynamoDB for locking, Terraform Cloud, '
             'Spacelift). Never commit state to Git — it may contain secrets, and concurrent '
             'edits cause corruption.'),
        *code('''# Store state in S3 (with DynamoDB for locking)
terraform {
  backend "s3" {
    bucket         = "my-terraform-state"
    key            = "prod/terraform.tfstate"
    region         = "us-east-1"
    dynamodb_table = "terraform-locks"
    encrypt        = true
  }
}

# Workspaces — multiple environments from same config
terraform workspace new staging
terraform workspace new production
terraform workspace select production
terraform workspace list''', 'hcl'),

        h2('6. Variables &amp; Outputs'),
        *code('''# variables.tf — declare inputs
variable "environment" {
  type        = string
  default     = "dev"
  description = "Deployment environment (dev, staging, production)"
}

variable "db_password" {
  type      = string
  sensitive = true   # won't show in logs
}

variable "instance_counts" {
  type = map(number)
  default = {
    api  = 3
    web  = 2
    worker = 1
  }
}

# Use variables
resource "aws_instance" "api" {
  count         = var.instance_counts.api
  instance_type = var.environment == "production" ? "t3.large" : "t3.micro"
}

# outputs.tf — expose useful values
output "api_public_ip" {
  value = aws_instance.hunter_api.public_ip
}

output "database_endpoint" {
  value     = aws_db_instance.hunter_db.endpoint
  sensitive = false
}

# Pass values via CLI
terraform apply -var="environment=production" -var="db_password=secret"
# Or via .tfvars file
echo 'environment = "production"' > prod.tfvars
terraform apply -var-file=prod.tfvars''', 'hcl'),

        h2('7. Modules — Reusable Infrastructure'),
        body('A Terraform <b>module</b> is a collection of resources that can be reused. You '
             'can write your own modules or use the <b>Terraform Registry</b> '
             '(registry.terraform.io), which has thousands of community modules for common '
             'patterns (VPC, EKS cluster, RDS instance, etc.).'),
        *code('''# Use a community module to create a VPC
module "vpc" {
  source  = "terraform-aws-modules/vpc/aws"
  version = "5.0.0"

  name = "hunter-vpc"
  cidr = "10.0.0.0/16"

  azs             = ["us-east-1a", "us-east-1b", "us-east-1c"]
  private_subnets = ["10.0.1.0/24", "10.0.2.0/24", "10.0.3.0/24"]
  public_subnets  = ["10.0.101.0/24", "10.0.102.0/24", "10.0.103.0/24"]

  enable_nat_gateway = true
  single_nat_gateway = true
}

# Reference module outputs
resource "aws_instance" "api" {
  subnet_id = module.vpc.public_subnets[0]
  # ...
}''', 'hcl'),

        h2('8. Your Quest: Provision Infrastructure'),
        callout('boss', 'Provision infrastructure with Terraform: (1) write a config that '
                'creates a VPC, subnet, security group, EC2 instance, and RDS database; '
                '(2) store state in S3 with locking; (3) use variables for environment-specific '
                'values; (4) create reusable modules for common patterns; (5) set up CI to run '
                '<code>terraform plan</code> on PRs and <code>terraform apply</code> on merge.')[0],
        callout('quest', '<b>QUEST COMPLETE: Terraform Mastery</b><br/>'
                '+250 Developer XP  ·  Skill Unlocked: Infrastructure as Code  ·  '
                'Rank: SSS → SSS+  ·  New Title: "IaC Master"<br/>'
                'Your infrastructure is now code. The next Gate awaits: Monitoring &amp; Observability.')[0],

        *references([
            ('Terraform Official Documentation', 'https://developer.hashicorp.com/terraform/docs'),
            ('Terraform Registry', 'https://registry.terraform.io/'),
            ('OpenTofu (open-source fork)', 'https://opentofu.org/'),
            ('Terraform Best Practices', 'https://www.terraform-best-practices.com/'),
            ('Awesome Terraform', 'https://github.com/shuaibiyy/awesome-terraform'),
            ('Terraform: Up &amp; Running (book)', 'https://www.terraformupandrunning.com/'),
        ]),
        PageBreak(),
    ]


def chapter_29_monitoring():
    """29. Monitoring & Observability"""
    return [
        *chapter_header(29, 'Monitoring &amp; Observability',
                        'Arc 5: Jujutsu Corps', 'Rank: SSS → SSS+  ·  +200 XP',
                        'Observability Mastery'),

        callout('system',
            '"In the dark, you cannot fight what you cannot see. Monitoring turns the dark into '
            'light — every error, every slow query, every dropped packet becomes visible. The '
            'Jujutsu sorcerer who monitors wins the battles others don\'t even know they\'re in." '
            '— The Developer System')[0],
        spacer(10),

        h2('1. The Watchtower — Monitoring Unveiled'),
        body('<b>Monitoring</b> is the practice of collecting metrics, logs, and traces from '
             'your systems to understand their behavior. <b>Observability</b> is a broader '
             'concept — a system is observable if you can answer any question about its '
             'internal state by examining its external outputs (logs, metrics, traces) without '
             'deploying new code. Monitoring is what you do; observability is the property you '
             'achieve.'),
        body('Production systems without observability are black boxes. When something breaks '
             '(and it will), you\'re flying blind — guessing at causes, restarting services '
             'hoping for the best, and explaining to users why the site was down for 4 hours. '
             'With proper observability, you see exactly what broke, when, and why — often '
             'before users notice. The difference between 4-hour incidents and 4-minute '
             'incidents is almost entirely about observability.'),

        h2('2. The Three Pillars of Observability'),
        *data_table(
            ['Pillar', 'What It Is', 'When You Need It', 'Tools'],
            [
                ['Metrics', 'Numeric data over time (CPU, requests/sec, error rate)', 'Always — high-level health', 'Prometheus, Grafana, Datadog'],
                ['Logs', 'Discrete events with timestamps and context', 'Debugging specific issues', 'ELK, Loki, Splunk'],
                ['Traces', 'Request flow across services (distributed)', 'Microservices, complex call chains', 'Jaeger, Zipkin, OpenTelemetry'],
            ],
            col_ratios=[0.13, 0.30, 0.27, 0.30],
        ),

        h2('3. SLOs, SLIs, SLAs'),
        body('These three terms define how you measure and commit to reliability:'),
        *data_table(
            ['Term', 'Meaning', 'Example'],
            [
                ['SLI (Service Level Indicator)', 'A specific metric you measure', '99.9% of requests return 200 in <500ms'],
                ['SLO (Service Level Objective)', 'Target you set for SLIs (internal)', '99.9% availability per month'],
                ['SLA (Service Level Agreement)', 'Contract with customers (external)', '99.5% or refund 10% of monthly fee'],
            ],
            col_ratios=[0.32, 0.40, 0.28],
        ),
        body('<b>Error budgets</b> are the inverse of SLOs: if your SLO is 99.9% uptime, you '
             'have 0.1% error budget per month (~43 minutes). You can "spend" this budget on '
             'risky deployments or planned downtime. When the budget runs out, freeze new '
             'features and focus on reliability. Error budgets balance feature velocity against '
             'reliability — without them, the only acceptable uptime is 100%, which is '
             'impossible.'),

        h2('4. Prometheus — Metrics Collection'),
        body('<b>Prometheus</b> is the leading open-source metrics system, created at SoundCloud '
             'in 2012, donated to CNCF in 2016. It uses a pull model (server scrapes metrics '
             'from instrumented apps), stores data in a time-series database, and supports '
             'PromQL for querying. Prometheus is the de facto standard for Kubernetes monitoring.'),
        *code('''# Prometheus config — prometheus.yml
global:
  scrape_interval: 15s

scrape_configs:
  - job_name: "hunter-api"
    static_configs:
      - targets: ["api:3000"]
        labels:
          service: "api"
          env: "production"

  - job_name: "node-exporter"
    static_configs:
      - targets: ["node-exporter:9100"]

# Instrument your app (Node.js example)
const client = require("prom-client");
const collectDefaultMetrics = client.collectDefaultMetrics;

collectDefaultMetrics({ register: client.register });

const httpRequestDuration = new client.Histogram({
  name: "http_request_duration_seconds",
  help: "Duration of HTTP requests in seconds",
  labelNames: ["method", "route", "status_code"],
  buckets: [0.001, 0.01, 0.1, 0.5, 1, 5]
});

app.use((req, res, next) => {
  const start = Date.now();
  res.on("finish", () => {
    const duration = (Date.now() - start) / 1000;
    httpRequestDuration
      .labels(req.method, req.route?.path || req.path, res.statusCode)
      .observe(duration);
  });
  next();
});

app.get("/metrics", (req, res) => {
  res.set("Content-Type", client.register.contentType);
  res.end(client.register.metrics());
});''', 'yaml'),

        h2('5. Grafana — Dashboards &amp; Visualization'),
        body('<b>Grafana</b> is the leading open-source visualization platform for metrics. It '
             'connects to Prometheus, InfluxDB, Elasticsearch, Loki, and dozens of other data '
             'sources, letting you build dashboards with charts, graphs, alerts, and annotations. '
             'Most production observability stacks use Prometheus + Grafana as the core.'),
        *code('''# docker-compose.yml — full observability stack
services:
  prometheus:
    image: prom/prometheus:latest
    ports: ["9090:9090"]
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml

  grafana:
    image: grafana/grafana:latest
    ports: ["3000:3000"]
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=admin
    volumes:
      - grafana-data:/var/lib/grafana

  loki:
    image: grafana/loki:latest
    ports: ["3100:3100"]

  promtail:
    image: grafana/promtail:latest
    volumes:
      - /var/log:/var/log
    command: -config.file=/etc/promtail/config.yml

volumes:
  grafana-data:''', 'yaml'),

        h2('6. Sentry — Error Tracking'),
        body('<b>Sentry</b> is the leading error-tracking service. When your app throws an '
             'exception in production, Sentry captures it with full stack trace, request '
             'context, user info, and breadcrumbs (events leading up to the error). Errors '
             'are grouped by similarity, so you see "this error affected 5,000 users" instead '
             'of 5,000 identical error logs. Sentry supports JavaScript, Python, Java, Go, '
             'Rust, and 70+ other platforms.'),
        *code('''// Install Sentry in a Node.js app
import * as Sentry from "@sentry/node";

Sentry.init({
  dsn: process.env.SENTRY_DSN,
  environment: process.env.NODE_ENV,
  tracesSampleRate: 0.1,  // 10% of transactions traced
  release: process.env.GIT_SHA,  // track releases
});

// Manual error capture
try {
  await riskyOperation();
} catch (err) {
  Sentry.captureException(err);
  throw err;
}

// Add user context
Sentry.setUser({ id: user.id, email: user.email });

// Custom breadcrumb (event leading to error)
Sentry.addBreadcrumb({
  category: "auth",
  message: "User logged in",
  level: "info",
});''', 'javascript'),

        h2('7. OpenTelemetry — The Universal Standard'),
        body('<b>OpenTelemetry</b> (OTel) is a CNCF project that provides a single, vendor-neutral '
             'API for instrumenting code with metrics, logs, and traces. Instead of locking '
             'into Jaeger, Datadog, or New Relic, you instrument once with OTel and ship to any '
             'backend. As of 2024, OTel is the de facto standard for new observability '
             'instrumentation.'),
        *code('''// OpenTelemetry in Node.js
import { NodeSDK } from "@opentelemetry/sdk-node";
import { OTLPTraceExporter } from "@opentelemetry/exporter-trace-otlp-http";
import { getNodeAutoInstrumentations } from "@opentelemetry/auto-instrumentations-node";

const sdk = new NodeSDK({
  traceExporter: new OTLPTraceExporter({
    url: "http://otel-collector:4318/v1/traces",
  }),
  instrumentations: [getNodeAutoInstrumentations()],
});

sdk.start();

// Your app now emits traces to the OpenTelemetry Collector,
// which can forward to Jaeger, Zipkin, Datadog, Honeycomb, etc.''', 'javascript'),

        h2('8. Alerting'),
        body('Alerts notify you when something goes wrong. Good alerts are <b>actionable</b> '
             '(you can do something about it) and <b>specific</b> (you know exactly what broke). '
             'Bad alerts wake you up at 3am for transient issues you can\'t fix. The art is '
             'in tuning alert thresholds to catch real problems without crying wolf.'),
        *code('''# Prometheus alerting rules — alerts.yml
groups:
  - name: api-alerts
    rules:
      - alert: HighErrorRate
        expr: |
          rate(http_requests_total{status_code=~"5.."}[5m])
          / rate(http_requests_total[5m]) > 0.05
        for: 5m
        labels:
          severity: critical
        annotations:
          summary: "High error rate on {{ $labels.service }}"
          description: "5xx errors are {{ $value | humanizePercentage }} of requests"

      - alert: HighLatency
        expr: |
          histogram_quantile(0.95,
            rate(http_request_duration_seconds_bucket[5m])) > 1
        for: 10m
        labels:
          severity: warning
        annotations:
          summary: "P95 latency above 1 second"

      - alert: ServiceDown
        expr: up == 0
        for: 1m
        labels:
          severity: critical
        annotations:
          summary: "{{ $labels.instance }} is down"''', 'yaml'),

        h2('9. Your Quest: Build Observability'),
        callout('boss', 'Build a complete observability stack: (1) instrument your app with '
                'Prometheus metrics; (2) set up Grafana dashboards (request rate, error rate, '
                'latency, saturation); (3) integrate Sentry for error tracking; (4) configure '
                'OpenTelemetry for distributed tracing; (5) define SLOs and alert on error '
                'budget burn; (6) test alerts by deliberately triggering errors.')[0],
        callout('quest', '<b>QUEST COMPLETE: Observability Mastery</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Observability Mastery  ·  '
                'Rank: SSS → SSS+  ·  New Title: "Observability Master"<br/>'
                'Your systems are now transparent. The next Arc awaits: Kaiju Defense.')[0],

        *references([
            ('Prometheus Documentation', 'https://prometheus.io/docs/'),
            ('Grafana Documentation', 'https://grafana.com/docs/'),
            ('Sentry Documentation', 'https://docs.sentry.io/'),
            ('OpenTelemetry Documentation', 'https://opentelemetry.io/docs/'),
            ('Google SRE Book (free)', 'https://sre.google/sre-book/table-of-contents/'),
            ('Honeycomb — Observability Engineering', 'https://www.honeycomb.io/learn/books/observability-engineering'),
        ]),
        PageBreak(),
    ]


def chapter_30_message_queues():
    """30. Message Queues"""
    return [
        *chapter_header(30, 'Message Queues',
                        'Arc 6: Kaiju Defense', 'Rank: SSS → SSS+  ·  +250 XP',
                        'Asynchronous Messaging'),

        callout('system',
            '"When a Kaiju attacks, you cannot fight alone. Message queues let your services '
            'communicate without waiting — every soldier fights independently, coordinated by '
            'messages flowing through the ranks." — The Developer System')[0],
        spacer(10),

        h2('1. The Courier — Message Queues Unveiled'),
        body('A <b>message queue</b> is a system that lets services communicate asynchronously '
             'by sending messages through an intermediary (the queue/broker). The producer '
             'sends a message and moves on; the consumer picks it up later at its own pace. '
             'This decoupling is essential for distributed systems: it smooths traffic spikes, '
             'enables retry on failure, and lets services scale independently.'),
        body('Without message queues, services must communicate synchronously (HTTP calls), '
             'which means: if service B is slow, service A waits; if service B is down, '
             'service A fails; service A and B must scale together. With queues, service A '
             'posts a message in 1ms and moves on; service B processes when it can, retrying '
             'on failure. The queue absorbs the difference in throughput.'),

        h2('2. Use Cases'),
        *data_table(
            ['Use Case', 'Description', 'Example'],
            [
                ['Async processing', 'Long-running tasks done in background', 'Image resize after upload'],
                ['Workload leveling', 'Smooth traffic spikes by buffering', 'Black Friday checkout queue'],
                ['Decoupling services', 'Producer and consumer don\'t need to know each other', 'Order service → shipping service'],
                ['Pub/Sub broadcasting', 'One event, multiple subscribers', 'User signup → email, analytics, CRM'],
                ['Reliable delivery', 'Retry until success, persist on failure', 'Payment processing'],
                ['Cross-system integration', 'Connect heterogeneous systems', 'Webhook → legacy SOAP service'],
            ],
            col_ratios=[0.22, 0.40, 0.38],
        ),

        h2('3. Queue vs Topic vs Stream'),
        *data_table(
            ['Pattern', 'Distribution', 'Example Tools'],
            [
                ['Queue (Point-to-Point)', 'One message → one consumer', 'AWS SQS, RabbitMQ (queue), Redis Lists'],
                ['Topic (Pub/Sub)', 'One message → all subscribers', 'RabbitMQ (topic exchange), SNS, NATS'],
                ['Stream (Log)', 'Append-only log, multiple consumers replay', 'Kafka, Kinesis, Pulsar, Redpanda'],
            ],
            col_ratios=[0.30, 0.40, 0.30],
        ),

        h2('4. Apache Kafka — The Streaming Heavyweight'),
        body('<b>Apache Kafka</b> was created at LinkedIn in 2011 (named after Franz Kafka, the '
             'writer). It\'s a distributed, partitioned, replicated, append-only log. Kafka is '
             'designed for high-throughput (millions of messages/sec), durability (replicated '
             'across brokers), and replayability (consumers can re-read from any offset). Used '
             'by LinkedIn, Netflix, Uber, Twitter for event streaming, log aggregation, '
             'real-time analytics.'),
        *code('''# Kafka CLI basics
# Create a topic (3 partitions, replication factor 2)
kafka-topics.sh --create \\
  --bootstrap-server localhost:9092 \\
  --topic hunter-events \\
  --partitions 3 \\
  --replication-factor 2

# Produce messages
kafka-console-producer.sh \\
  --bootstrap-server localhost:9092 \\
  --topic hunter-events

# Consume messages
kafka-console-consumer.sh \\
  --bootstrap-server localhost:9092 \\
  --topic hunter-events \\
  --from-beginning''', 'bash'),
        *code('''// Node.js Kafka producer (using kafkajs)
import { Kafka } from "kafkajs";

const kafka = new Kafka({
  clientId: "hunter-service",
  brokers: ["kafka-1:9092", "kafka-2:9092"]
});

const producer = kafka.producer();

await producer.connect();
await producer.send({
  topic: "hunter-events",
  messages: [
    { key: "hunter-1", value: JSON.stringify({
      event: "level_up",
      hunterId: 1,
      newLevel: 99,
      timestamp: Date.now()
    })}
  ],
});

// Consumer
const consumer = kafka.consumer({ groupId: "analytics-service" });
await consumer.connect();
await consumer.subscribe({ topic: "hunter-events", fromBeginning: false });

await consumer.run({
  eachMessage: async ({ topic, partition, message }) => {
    const event = JSON.parse(message.value.toString());
    console.log(`Received: ${event.event} for hunter ${event.hunterId}`);

    // Process the event
    await processEvent(event);
  },
});''', 'javascript'),

        h2('5. RabbitMQ — The Versatile Broker'),
        body('<b>RabbitMQ</b> is a message broker that implements AMQP (Advanced Message Queuing '
             'Protocol). Created in 2007 by RabbitMQ Technologies (acquired by VMware in 2010), '
             'it\'s the most popular traditional message broker. RabbitMQ supports many '
             'messaging patterns: simple queues, pub/sub, routing, topics, RPC. It\'s more '
             'feature-rich than Kafka for traditional messaging but lower throughput.'),
        *code('''// RabbitMQ with amqplib (Node.js)
import amqp from "amqplib";

const connection = await amqp.connect("amqp://localhost");
const channel = await connection.createChannel();

// Declare a queue (idempotent)
const queue = "task_queue";
await channel.assertQueue(queue, { durable: true });

// Produce
channel.sendToQueue(queue, Buffer.from("Process hunter #1"), {
  persistent: true   // survives broker restart
});

// Consume
channel.prefetch(1);   // fair dispatch — only give 1 unacked message per worker
channel.consume(queue, async (msg) => {
  if (!msg) return;
  try {
    const task = msg.content.toString();
    console.log("Processing:", task);
    await processTask(task);
    channel.ack(msg);   // acknowledge on success
  } catch (err) {
    console.error("Failed:", err);
    channel.nack(msg, false, true);  // requeue on failure
  }
});''', 'javascript'),

        h2('6. AWS SQS &amp; SNS — Managed Options'),
        body('<b>AWS SQS</b> (Simple Queue Service) and <b>SNS</b> (Simple Notification Service) '
             'are fully managed messaging services. SQS is a queue (point-to-point); SNS is a '
             'pub/sub topic. They\'re serverless — no brokers to manage — and integrate '
             'seamlessly with Lambda, EC2, and other AWS services.'),
        *code('''// AWS SDK v3 — SQS producer
import { SQSClient, SendMessageCommand } from "@aws-sdk/client-sqs";

const sqs = new SQSClient({ region: "us-east-1" });

await sqs.send(new SendMessageCommand({
  QueueUrl: "https://sqs.us-east-1.amazonaws.com/123456789/hunter-queue",
  MessageBody: JSON.stringify({ event: "level_up", hunterId: 1 }),
  DelaySeconds: 0,
  MessageAttributes: {
    EventType: { DataType: "String", StringValue: "level_up" }
  }
}));

// SQS consumer (using @aws-sdk/client-sqs)
const { ReceiveMessageCommand, DeleteMessageCommand } = require("@aws-sdk/client-sqs");

async function poll() {
  const { Messages } = await sqs.send(new ReceiveMessageCommand({
    QueueUrl: QUEUE_URL,
    MaxNumberOfMessages: 10,
    WaitTimeSeconds: 20,    // long polling
    VisibilityTimeout: 30   // hide from other consumers for 30s
  }));

  if (!Messages) return poll();

  for (const msg of Messages) {
    try {
      const event = JSON.parse(msg.Body);
      await processEvent(event);
      await sqs.send(new DeleteMessageCommand({
        QueueUrl: QUEUE_URL,
        ReceiptHandle: msg.ReceiptHandle
      }));
    } catch (err) {
      // message will become visible again after VisibilityTimeout
    }
  }
  poll();  // continue polling
}''', 'javascript'),

        h2('7. Delivery Semantics'),
        *data_table(
            ['Semantic', 'Meaning', 'Trade-off'],
            [
                ['At-most-once', 'Message delivered 0 or 1 times (may be lost)', 'Fast, no ack required, can lose data'],
                ['At-least-once', 'Message delivered 1+ times (may be duplicated)', 'Safe, requires ack + retry, consumers must be idempotent'],
                ['Exactly-once', 'Message delivered exactly 1 time', 'Hardest to achieve; usually emulated via idempotent consumers'],
            ],
            col_ratios=[0.20, 0.40, 0.40],
        ),
        callout('note', '<b>Exactly-once delivery</b> is theoretically impossible in asynchronous '
                'networks (FLP impossibility result). What systems like Kafka\'s "exactly-once" '
                'actually provide is <b>exactly-once processing</b> — combining at-least-once '
                'delivery with idempotent consumers and transactional writes. Always design your '
                'consumers to be idempotent (processing the same message twice has the same effect '
                'as processing it once).')[0],

        h2('8. Common Patterns'),
        h4('Dead Letter Queue (DLQ)'),
        body('Messages that fail processing repeatedly (after N retries) are moved to a DLQ — '
             'a special queue for inspection and manual handling. DLQs prevent poison messages '
             'from blocking the main queue forever.'),
        h4('Saga Pattern'),
        body('For distributed transactions across multiple services, the Saga pattern breaks '
             'the transaction into a sequence of local transactions, each emitting an event '
             'that triggers the next. If any step fails, compensating transactions roll back '
             'the previous steps.'),
        h4('Event Sourcing'),
        body('Instead of storing current state, store every state-changing event. Current state '
             'is computed by replaying events. Enables time travel, audit logs, and rebuild '
             'from scratch — but adds complexity.'),

        h2('9. Your Quest: Build an Event-Driven System'),
        callout('boss', 'Build an event-driven system: (1) choose a message broker (Kafka, '
                'RabbitMQ, SQS); (2) design event schemas (use a schema registry); '
                '(3) implement idempotent consumers; (4) set up a DLQ for failed messages; '
                '(5) add monitoring (queue depth, processing latency, error rate).')[0],
        callout('quest', '<b>QUEST COMPLETE: Message Queue Mastery</b><br/>'
                '+250 Developer XP  ·  Skill Unlocked: Asynchronous Messaging  ·  '
                'Rank: SSS → SSS+  ·  New Title: "Message Master"<br/>'
                'Your services now communicate without waiting. The next Gate awaits: gRPC &amp; Protocol Buffers.')[0],

        *references([
            ('Apache Kafka Documentation', 'https://kafka.apache.org/documentation/'),
            ('RabbitMQ Documentation', 'https://www.rabbitmq.com/documentation.html'),
            ('AWS SQS Documentation', 'https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html'),
            ('NATS Documentation', 'https://docs.nats.io/'),
            ('Kafka: The Definitive Guide (free)', 'https://www.confluent.io/resources/kafka-the-definitive-guide/'),
            ('Cloud Events Spec', 'https://cloudevents.io/'),
        ]),
        PageBreak(),
    ]
