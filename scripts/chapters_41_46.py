"""
Chapter content for THE DEVELOPER SYSTEM reference guide.
Chapters 41-46: Arc 7 (Shadow Throne) continued + Final.
"""

from dev_system_pdf import (
    h1, h2, h3, h4, body, body_tight, spacer, code, callout, data_table,
    references, bullet_list, chapter_header, cond_page_break, PageBreak,
    STYLE_BODY, STYLE_BODY_TIGHT,
)


def chapter_41_react_native():
    """41. React Native Mobile"""
    return [
        *chapter_header(41, 'React Native Mobile',
                        'Arc 7: Shadow Throne', 'Rank: SSS → SSS+  ·  +250 XP',
                        'Cross-Platform Mobile'),

        callout('system',
            '"Your web skills are now your mobile weapons. React Native lets you build iOS and '
            'Android apps with the same React knowledge. One codebase, two platforms. The '
            'throne expands to every device." — The Developer System')[0],
        spacer(10),

        h2('1. The Mobile Gate — React Native Unveiled'),
        body('<b>React Native</b> is a framework for building native iOS and Android apps using '
             'React and JavaScript. Created by Meta (Facebook) in 2015 and open-sourced, it '
             'lets web developers build mobile apps without learning Swift/Kotlin. React Native '
             'powers apps from Meta (Facebook, Instagram), Shopify, Discord, Tesla, Walmart, '
             'and many others.'),
        body('React Native renders to <b>native UI components</b> (not a webview), so apps '
             'look and feel native. JavaScript runs in a separate thread (JS engine like '
             'Hermes), communicating with native via a "bridge." React Native 0.74+ (2024) '
             'uses the <b>New Architecture</b> (Fabric renderer + TurboModules) which eliminates '
             'the bridge for faster, synchronous native calls.'),

        h2('2. React Web vs React Native'),
        *data_table(
            ['Aspect', 'React Web', 'React Native'],
            [
                ['Rendering target', 'DOM elements', 'Native iOS/Android components'],
                ['Styling', 'CSS', 'StyleSheet (CSS-like, subset)'],
                ['Layout', 'CSS Flexbox/Grid', 'Yoga Flexbox (subset)'],
                ['Navigation', 'React Router, browser history', 'React Navigation (stack/tab/drawer)'],
                ['Platform', 'Browser', 'iOS + Android (also web via React Native Web)'],
                ['Performance', 'Good', 'Near-native (with New Architecture)'],
                ['Bundle', 'JS bundle downloaded', 'JS bundle packaged in app'],
                ['Hot reload', 'Fast Refresh (~200ms)', 'Fast Refresh (~200ms)'],
            ],
            col_ratios=[0.20, 0.40, 0.40],
        ),

        h2('3. Core Components'),
        body('React Native provides a set of primitive components that map to native UI '
             'elements. These are the building blocks of every React Native app.'),
        *data_table(
            ['Component', 'Native Equivalent', 'Use Case'],
            [
                ['<code>&lt;View&gt;</code>', '<code>UIView</code> / <code>android.view.View</code>', 'Container (like <code>&lt;div&gt;</code>)'],
                ['<code>&lt;Text&gt;</code>', '<code>UILabel</code> / <code>TextView</code>', 'Display text (cannot nest in View)'],
                ['<code>&lt;Image&gt;</code>', '<code>UIImageView</code> / <code>ImageView</code>', 'Display images'],
                ['<code>&lt;TextInput&gt;</code>', '<code>UITextField</code> / <code>EditText</code>', 'Text input'],
                ['<code>&lt;Button&gt;</code>', 'Native button', 'Simple button'],
                ['<code>&lt;TouchableOpacity&gt;</code>', 'Custom', 'Clickable area (fades on press)'],
                ['<code>&lt;FlatList&gt;</code>', '<code>UICollectionView</code> / <code>RecyclerView</code>', 'Efficient scrolling list'],
                ['<code>&lt;ScrollView&gt;</code>', '<code>UIScrollView</code>', 'Scrollable container'],
                ['<code>&lt;SafeAreaView&gt;</code>', 'Safe area insets', 'Avoid notches/status bar'],
                ['<code>&lt;Pressable&gt;</code>', 'New core component', 'Better hover/press states'],
            ],
            col_ratios=[0.28, 0.32, 0.40],
        ),
        *code('''import { View, Text, FlatList, TouchableOpacity, StyleSheet } from "react-native";

function HunterList({ hunters }) {
  const renderHunter = ({ item }) => (
    <TouchableOpacity
      style={styles.card}
      onPress={() => console.log("Selected:", item.name)}
    >
      <Text style={styles.name}>{item.name}</Text>
      <Text style={styles.level}>Level {item.level}</Text>
      <Text style={styles.rank}>{item.rank}-Rank</Text>
    </TouchableOpacity>
  );

  return (
    <FlatList
      data={hunters}
      keyExtractor={(item) => item.id.toString()}
      renderItem={renderHunter}
      contentContainerStyle={styles.list}
    />
  );
}

const styles = StyleSheet.create({
  list: {
    padding: 16
  },
  card: {
    backgroundColor: "#fff",
    padding: 16,
    marginBottom: 8,
    borderRadius: 8,
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.1,
    shadowRadius: 4,
    elevation: 3   // Android shadow
  },
  name: {
    fontSize: 18,
    fontWeight: "bold",
    color: "#0f172a"
  },
  level: {
    fontSize: 14,
    color: "#64748b",
    marginTop: 4
  },
  rank: {
    fontSize: 12,
    color: "#6366f1",
    fontWeight: "600",
    marginTop: 4
  }
});''', 'jsx'),

        h2('4. Expo — The Easiest Way to Start'),
        body('<b>Expo</b> is a framework and platform for React Native development. Created in '
             '2017, Expo provides a managed workflow that handles the native iOS/Android '
             'complexity — you write JavaScript, Expo handles the rest. For most apps, Expo '
             'is the recommended starting point. Only fall back to "React Native CLI" (bare '
             'workflow) when you need custom native code Expo can\'t handle.'),
        *code('''# Create new Expo project
npx create-expo-app hunter-app
cd hunter-app

# Start development server
npx expo start

# Open in Expo Go app (scan QR code from terminal)
# iOS: Camera app
# Android: Expo Go app

# Or run on simulator/emulator
npx expo run:ios
npx expo run:android

# Install libraries (Expo-compatible)
npx expo install expo-camera expo-location expo-secure-store

# Build for production
# Option 1: EAS Build (cloud, no Mac needed for Android)
npm install -g eas-cli
eas login
eas build --platform ios
eas build --platform android

# Option 2: Local build (requires Mac for iOS)
npx expo prebuild   # generates native iOS/Android folders
npx expo run:ios --configuration release''', 'bash'),

        h2('5. React Navigation'),
        body('<b>React Navigation</b> is the standard navigation library for React Native. It '
             'provides stack, tab, and drawer navigators, plus deep linking and state '
             'management. Every non-trivial React Native app uses React Navigation.'),
        *code('''import { NavigationContainer } from "@react-navigation/native";
import { createNativeStackNavigator } from "@react-navigation/native-stack";

const Stack = createNativeStackNavigator();

function App() {
  return (
    <NavigationContainer>
      <Stack.Navigator initialRouteName="Home">
        <Stack.Screen
          name="Home"
          component={HomeScreen}
          options={{ title: "Hunter Dashboard" }}
        />
        <Stack.Screen
          name="HunterDetail"
          component={HunterDetailScreen}
          options={({ route }) => ({ title: route.params.name })}
        />
        <Stack.Screen
          name="Settings"
          component={SettingsScreen}
          options={{ presentation: "modal" }}   // opens as modal on iOS
        />
      </Stack.Navigator>
    </NavigationContainer>
  );
}

// Navigate from one screen to another
function HomeScreen({ navigation }) {
  return (
    <View>
      <Button
        title="View Jin-Woo"
        onPress={() => navigation.navigate("HunterDetail", { id: 1, name: "Jin-Woo" })}
      />
      <Button
        title="Settings"
        onPress={() => navigation.navigate("Settings")}
      />
    </View>
  );
}''', 'jsx'),

        h2('6. State Management'),
        body('State management in React Native mirrors React web — the same libraries work. '
             'For most apps: <code>useState</code> + <code>useReducer</code> for local state, '
             '<code>Context</code> for app-wide themes, <code>Zustand</code> or <code>Redux '
             'Toolkit</code> for complex app state, <code>TanStack Query</code> for server '
             'state.'),
        *code('''// Zustand — simple state management
import { create } from "zustand";

const useHunterStore = create((set) => ({
  hunters: [],
  selectedId: null,

  addHunter: (hunter) => set((state) => ({
    hunters: [...state.hunters, hunter]
  })),

  selectHunter: (id) => set({ selectedId: id }),

  removeHunter: (id) => set((state) => ({
    hunters: state.hunters.filter(h => h.id !== id)
  }))
}));

// Use in a component
function HunterList() {
  const hunters = useHunterStore(state => state.hunters);
  const selectHunter = useHunterStore(state => state.selectHunter);

  return (
    <FlatList
      data={hunters}
      keyExtractor={h => h.id.toString()}
      renderItem={({ item }) => (
        <TouchableOpacity onPress={() => selectHunter(item.id)}>
          <Text>{item.name}</Text>
        </TouchableOpacity>
      )}
    />
  );
}''', 'javascript'),

        h2('7. Native Device APIs'),
        body('React Native provides access to native device capabilities: camera, location, '
             'notifications, secure storage, biometric auth, and more. These are typically '
             'accessed via libraries in the Expo SDK or community packages.'),
        *code('''// Camera
import { CameraView, useCameraPermissions } from "expo-camera";

const [permission, requestPermission] = useCameraPermissions();

if (!permission?.granted) {
  return <Button title="Grant Camera" onPress={requestPermission} />;
}

return <CameraView style={{ flex: 1 }} facing="back" />;

// Location
import * as Location from "expo-location";

const { status } = await Location.requestForegroundPermissionsAsync();
if (status !== "granted") return;

const location = await Location.getCurrentPositionAsync({});
console.log(location.coords.latitude, location.coords.longitude);

// Secure storage (for tokens, secrets)
import * as SecureStore from "expo-secure-store";

await SecureStore.setItemAsync("auth_token", jwt);
const token = await SecureStore.getItemAsync("auth_token");

// Push notifications
import * as Notifications from "expo-notifications";

const { status } = await Notifications.requestPermissionsAsync();
if (status !== "granted") return;

const token = (await Notifications.getExpoPushTokenAsync()).data;
// Send token to your server to send push notifications''', 'javascript'),

        h2('8. Building &amp; Deploying to App Stores'),
        *code('''# EAS Build (Expo Application Services)
# Configure
eas build:configure

# Build for iOS (App Store)
eas build --platform ios --profile production

# Build for Android (Play Store)
eas build --platform android --profile production

# Submit to stores (requires developer accounts)
# Apple Developer Program: $99/year
# Google Play Console: $25 one-time
eas submit --platform ios --latest
eas submit --platform android --latest

# Over-The-Air (OTA) updates — push JS changes without app store review
eas update --branch production --message "Fix login bug"''', 'bash'),

        h2('9. Your Quest: Build a Mobile App'),
        callout('boss', 'Build a mobile app: (1) scaffold with Expo; (2) build a list view with '
                'FlatList; (3) implement navigation between screens; (4) use native APIs '
                '(camera, location, or notifications); (5) integrate with a backend API; '
                '(6) build and submit to a store (or TestFlight/internal test).')[0],
        callout('quest', '<b>QUEST COMPLETE: Mobile Development Mastery</b><br/>'
                '+250 Developer XP  ·  Skill Unlocked: Cross-Platform Mobile  ·  '
                'Rank: SSS → SSS+  ·  New Title: "Mobile Commander"<br/>'
                'You now build for mobile. The next Gate awaits: n8n Automation.')[0],

        *references([
            ('React Native Documentation', 'https://reactnative.dev/'),
            ('Expo Documentation', 'https://docs.expo.dev/'),
            ('React Navigation', 'https://reactnavigation.org/'),
            ('EAS Build', 'https://docs.expo.dev/build/introduction/'),
            ('React Native Directory (libraries)', 'https://reactnative.directory/'),
            ('React Native Express (free book)', 'https://www.reactnativeexpress.com/'),
        ]),
        PageBreak(),
    ]


def chapter_42_n8n():
    """42. n8n Automation"""
    return [
        *chapter_header(42, 'n8n Automation',
                        'Arc 7: Shadow Throne', 'Rank: SSS → SSS+  ·  +200 XP',
                        'Visual Automation'),

        callout('system',
            '"n8n is the Automation Mage\'s spellbook. Visual workflows that connect any API, '
            'any service, any data source. No code required, but code is welcome. The throne '
            'automates itself." — The Developer System')[0],
        spacer(10),

        h2('1. The Automation Mage — n8n Unveiled'),
        body('<b>n8n</b> (pronounced "n-eight-n") is an open-source workflow automation tool, '
             'created by Jan Oberhauser in 2019. It\'s a node-based visual editor where you '
             'connect <b>nodes</b> (operations) into <b>workflows</b> that automate tasks '
             'across 400+ integrations. n8n is a fair-code alternative to Zapier, Make '
             '(formerly Integromat), and Workato — self-hostable, with a free tier for '
             'individuals.'),
        body('n8n fills the gap between no-code tools (Zapier, easy but limited) and full-code '
             'solutions (custom scripts, powerful but slow to build). The visual editor lets '
             'non-developers build simple workflows; the Code node lets developers drop in '
             'JavaScript/Python for complex logic. Common use cases: lead capture → CRM sync, '
             'daily report generation, alerting on events, ETL pipelines, AI-powered workflows.'),

        h2('2. Core Concepts'),
        *data_table(
            ['Concept', 'Description'],
            [
                ['Workflow', 'A sequence of nodes connected to automate a task'],
                ['Node', 'A single operation (HTTP call, transform, filter, condition)'],
                ['Trigger', 'What starts the workflow (webhook, cron, manual, app event)'],
                ['Connection', 'Data flow between nodes (passes JSON items)'],
                ['Item', 'A single data unit flowing through nodes (often an object)'],
                ['Expression', 'Dynamic values using <code>{{ $json.field }}</code> syntax'],
                ['Credential', 'Encrypted API keys/tokens stored securely'],
                ['Execution', 'One run of a workflow (with full input/output history)'],
            ],
            col_ratios=[0.20, 0.80],
        ),

        h2('3. Common Workflow Patterns'),
        h4('Lead Capture Notification'),
        *code('''# Workflow: New lead → notify team → add to CRM → send welcome email

1. Trigger: Webhook (POST from website form)
2. Node: Format data (extract name, email, phone)
3. Node: Slack — send message to #sales channel
4. Node: HubSpot — create contact
5. Node: SendGrid — send welcome email
6. Node: Google Sheets — log entry

# Workflow: Daily sales report

1. Trigger: Cron (every day at 9 AM)
2. Node: PostgreSQL — query yesterday's sales
3. Node: Code (JavaScript) — format as table
4. Node: OpenAI — generate natural language summary
5. Node: Email — send to team

# Workflow: GitHub issue → Slack

1. Trigger: GitHub webhook (issue opened)
2. Node: Filter (only "bug" labels)
3. Node: Slack — post to #engineering
4. Node: Linear — create corresponding issue''', 'bash'),

        h2('4. Self-Hosting n8n'),
        body('n8n can be self-hosted via Docker, npm, or n8n Cloud (managed). For production, '
             'Docker with PostgreSQL and proper environment variables is the recommended '
             'setup. Self-hosting gives you full data control (no third-party sees your '
             'workflow data) and removes execution limits.'),
        *code('''# docker-compose.yml for n8n
services:
  n8n:
    image: n8nio/n8n:latest
    ports:
      - "5678:5678"
    environment:
      - N8N_HOST=n8n.example.com
      - N8N_PORT=5678
      - N8N_PROTOCOL=https
      - WEBHOOK_URL=https://n8n.example.com/
      - N8N_BASIC_AUTH_ACTIVE=true
      - N8N_BASIC_AUTH_USER=admin
      - N8N_BASIC_AUTH_PASSWORD=secure-password-here
      - DB_TYPE=postgresdb
      - DB_POSTGRESDB_HOST=postgres
      - DB_POSTGRESDB_PORT=5432
      - DB_POSTGRESDB_DATABASE=n8n
      - DB_POSTGRESDB_USER=n8n
      - DB_POSTGRESDB_PASSWORD=n8n_password
      - N8N_ENCRYPTION_KEY=your-32-char-encryption-key-here
    volumes:
      - n8n_data:/home/node/.n8n
    depends_on:
      - postgres

  postgres:
    image: postgres:16-alpine
    environment:
      - POSTGRES_DB=n8n
      - POSTGRES_USER=n8n
      - POSTGRES_PASSWORD=n8n_password
    volumes:
      - pgdata:/var/lib/postgresql/data

volumes:
  n8n_data:
  pgdata:''', 'yaml'),

        h2('5. Using the Code Node'),
        body('When built-in nodes can\'t express your logic, the <b>Code node</b> lets you '
             'write JavaScript or Python directly in the workflow. This is n8n\'s killer '
             'feature — the power of code, the convenience of visual workflow.'),
        *code('''// Code node — JavaScript
// Input: items (array of objects from previous node)
// Output: must return array of objects

// Transform each item
return items.map(item => {
  return {
    json: {
      ...item.json,
      fullName: `${item.json.firstName} ${item.json.lastName}`,
      processedAt: new Date().toISOString()
    }
  };
});

// Filter items
return items.filter(item => item.json.score > 0.5);

// Call an external API
const response = await fetch('https://api.example.com/data');
const data = await response.json();
return data.map(d => ({ json: d }));

// Python code node
# items is a list of dicts
results = []
for item in items:
    if item['score'] > 0.5:
        results.append({
            'name': item['name'].upper(),
            'category': 'high'
        })
return results''', 'javascript'),

        h2('6. n8n vs Alternatives'),
        *data_table(
            ['Tool', 'Type', 'Best For', 'Pricing'],
            [
                ['n8n', 'Open source + Cloud', 'Tech-savvy users, self-hosting', 'Free self-host, Cloud from $20/mo'],
                ['Zapier', 'SaaS', 'Non-technical users, simple workflows', 'From $20/mo, expensive at scale'],
                ['Make (Integromat)', 'SaaS', 'Visual complexity, mid-tech users', 'From $9/mo'],
                ['Workato', 'Enterprise SaaS', 'Enterprise integration', 'Custom pricing ($$$)'],
                ['Pipedream', 'SaaS', 'Developers, code-first workflows', 'Free tier, then pay-per-execution'],
                ['IFTTT', 'SaaS', 'Personal use, simple if-this-then-that', 'Free limited, Pro $3/mo'],
            ],
            col_ratios=[0.18, 0.18, 0.34, 0.30],
        ),

        h2('7. AI-Powered Workflows'),
        body('n8n has deep AI integration (via LangChain nodes built in). You can build AI '
             'agents, RAG pipelines, and LLM-powered workflows visually. This makes n8n a '
             'powerful tool for prototyping AI applications without writing boilerplate code.'),
        *code('''# AI workflow: Customer support email → AI response

1. Trigger: IMAP email received
2. Node: Filter (only support@ inbox)
3. Node: Embed email text (OpenAI embeddings)
4. Node: Vector search (Pinecone) — find similar past tickets
5. Node: AI Agent (LangChain)
   - Tools: knowledge base, ticket database
   - LLM: GPT-4o-mini
6. Node: Gmail — send draft response
7. Node: Slack — notify human reviewer

# AI workflow: Document processing

1. Trigger: File uploaded to S3
2. Node: Extract text (OCR via Textract or unstructured.io)
3. Node: Classify document type (LLM)
4. Node: Extract entities (LLM with structured output)
5. Node: Save to database
6. Node: Send confirmation email''', 'bash'),

        h2('8. Your Quest: Build Workflows'),
        callout('boss', 'Build n8n workflows: (1) self-host n8n via Docker; (2) create a lead '
                'capture workflow (webhook → CRM → notification); (3) create a daily report '
                'workflow (cron → database → email); (4) integrate with at least 5 services; '
                '(5) build an AI-powered workflow with the LangChain nodes.')[0],
        callout('quest', '<b>QUEST COMPLETE: n8n Automation Mastery</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Visual Automation  ·  '
                'Rank: SSS → SSS+  ·  New Title: "Automation Mage"<br/>'
                'Your workflows are now visual. The next Gate awaits: Agile &amp; Scrum.')[0],

        *references([
            ('n8n Documentation', 'https://docs.n8n.io/'),
            ('n8n Community Forum', 'https://community.n8n.io/'),
            ('n8n Workflow Templates', 'https://n8n.io/workflows/'),
            ('n8n GitHub', 'https://github.com/n8n-io/n8n'),
            ('n8n YouTube Tutorials', 'https://www.youtube.com/c/n8n-io'),
            ('n8n Integrations', 'https://n8n.io/integrations/'),
        ]),
        PageBreak(),
    ]


def chapter_43_agile():
    """43. Agile & Scrum"""
    return [
        *chapter_header(43, 'Agile &amp; Scrum',
                        'Arc 7: Shadow Throne', 'Rank: SSS → SSS+  ·  +150 XP',
                        'Team Leadership'),

        callout('system',
            '"Agile is the battle formation of modern development. Adapt, iterate, deliver. '
            'Scrum is the specific formation — sprints, ceremonies, roles. Master both, and '
            'your team moves as one." — The Developer System')[0],
        spacer(10),

        h2('1. The Battle Formation — Agile Unveiled'),
        body('<b>Agile</b> is a set of values and principles for software development, codified '
             'in the <b>Agile Manifesto</b> in February 2001 by 17 software developers at a '
             'ski lodge in Utah. Agile was a reaction against heavyweight, plan-driven '
             'methodologies (Waterfall) that delivered software months late and disconnected '
             'from user needs. Agile prioritizes working software over comprehensive '
             'documentation, customer collaboration over contract negotiation, and responding '
             'to change over following a plan.'),
        body('<b>Scrum</b> is the most popular Agile framework, created by Ken Schwaber and '
             'Jeff Sutherland in the early 1990s. The <b>Scrum Guide</b> (the official spec, '
             'updated periodically) defines Scrum\'s roles, events, and artifacts. Other '
             'Agile frameworks include <b>Kanban</b> (continuous flow), <b>XP</b> (Extreme '
             'Programming, engineering practices), <b>SAFe</b> (Scaled Agile Framework, for '
             'large organizations).'),

        h2('2. Agile Manifesto Values'),
        *data_table(
            ['Value', 'Prioritize', 'Over (but still valuable)'],
            [
                ['1', 'Individuals and interactions', 'Processes and tools'],
                ['2', 'Working software', 'Comprehensive documentation'],
                ['3', 'Customer collaboration', 'Contract negotiation'],
                ['4', 'Responding to change', 'Following a plan'],
            ],
            col_ratios=[0.08, 0.46, 0.46],
        ),
        callout('note', 'The Manifesto emphasizes: the right-side items still have value, but '
                'the left-side items matter MORE. Agile doesn\'t reject documentation — it '
                'rejects documentation that doesn\'t serve working software.')[0],

        h2('3. Scrum Framework'),
        body('Scrum organizes work into fixed-length iterations called <b>sprints</b> (usually '
             '1-4 weeks, 2 weeks is common). Each sprint produces a potentially shippable '
             'increment of working software. Three roles, four events, three artifacts.'),
        *data_table(
            ['Role', 'Responsibility'],
            [
                ['Product Owner', 'Maximizes value; manages and prioritizes the Product Backlog'],
                ['Scrum Master', 'Facilitates Scrum; removes impediments; coaches team'],
                ['Developers (3-9)', 'Build the product; self-organize to deliver sprint goal'],
            ],
            col_ratios=[0.25, 0.75],
        ),
        *data_table(
            ['Event', 'Duration (2-week sprint)', 'Purpose'],
            [
                ['Sprint Planning', '2-4 hours', 'Decide what to do this sprint'],
                ['Daily Scrum', '15 minutes', 'Sync progress, identify blockers'],
                ['Sprint Review', '1-2 hours', 'Demo working software to stakeholders'],
                ['Sprint Retrospective', '1 hour', 'Improve process for next sprint'],
            ],
            col_ratios=[0.25, 0.25, 0.50],
        ),
        *data_table(
            ['Artifact', 'Purpose'],
            [
                ['Product Backlog', 'Ordered list of all desired work (owned by Product Owner)'],
                ['Sprint Backlog', 'Subset of Product Backlog committed for this sprint'],
                ['Increment', 'The working software produced this sprint (must meet Definition of Done)'],
            ],
            col_ratios=[0.25, 0.75],
        ),

        h2('4. User Stories &amp; Backlog'),
        body('A <b>user story</b> is a short, simple description of a feature told from the '
             'perspective of the user. The standard format: <i>"As a [role], I want [feature] '
             'so that [benefit]."</i> Stories are intentionally small and focused — they fit '
             'in a single sprint and can be completed by 1-2 developers in a few days.'),
        *code('''# User Story Format
As a [type of user]
I want [some feature]
So that [some benefit / value]

# Examples
As a hunter,
I want to view my stats
so that I can track my progress.

As a guild master,
I want to assign missions to members
so that I can distribute workload.

As an admin,
I want to see all active sessions
so that I can detect suspicious activity.

# Acceptance Criteria (Given/When/Then)
Given I am on the dashboard
When I click "My Stats"
Then I should see my level, rank, and completed missions
And the data should be no older than 5 minutes

# Story Points (estimation)
# Use Fibonacci: 1, 2, 3, 5, 8, 13, 21
# 1 = trivial, 13 = "we don't really know, may need spike"
# Estimate RELATIVE complexity, not hours''', 'bash'),

        h2('5. Sprint Planning &amp; Execution'),
        body('At sprint planning, the team selects items from the Product Backlog that they '
             'believe they can complete in the sprint. The Product Owner clarifies requirements; '
             'the Developers estimate effort and commit to the work. The output is the Sprint '
             'Backlog and a Sprint Goal (one-sentence summary of what the sprint will achieve).'),
        body('During the sprint, the team meets daily for the <b>Daily Scrum</b> (15-min standup). '
             'Each developer answers three questions: What did I do yesterday? What will I do '
             'today? Are there any blockers? The Scrum Master helps remove blockers but doesn\'t '
             'assign tasks — the team self-organizes.'),

        h2('6. Sprint Review &amp; Retrospective'),
        body('At the end of the sprint, the team holds two events:'),
        *bullet_list([
            '<b>Sprint Review</b> (1-2 hours): Demo the working software to stakeholders. Gather feedback. Update the Product Backlog based on what was learned. Not a presentation — a conversation.',
            '<b>Sprint Retrospective</b> (1 hour): The team reflects on their process. What went well? What didn\'t? What will we change next sprint? The output is actionable improvement items, not complaints.',
        ]),
        callout('tip', 'Retrospectives only work if the team feels safe being honest. The '
                'Scrum Master\'s job is to create psychological safety — no blame for failures, '
                'focus on systemic improvements. "What did we learn?" beats "Whose fault was '
                'it?" every time.')[0],

        h2('7. Kanban — The Alternative'),
        body('<b>Kanban</b> is another Agile framework, focused on continuous flow rather than '
             'fixed sprints. Work items are visualized on a board (To Do → In Progress → Done), '
             'with work-in-progress (WIP) limits preventing overload. Kanban suits support '
             'teams, ops, and any team where work arrives unpredictably.'),
        *data_table(
            ['Aspect', 'Scrum', 'Kanban'],
            [
                ['Cadence', 'Fixed-length sprints (1-4 weeks)', 'Continuous flow'],
                ['Planning', 'Per sprint', 'Just-in-time'],
                ['Commitment', 'Sprint goal', 'WIP limits'],
                ['Roles', 'Product Owner, Scrum Master, Developers', 'No prescribed roles'],
                ['Best for', 'Product development', 'Support, ops, maintenance'],
                ['Changes', 'Mid-sprint changes discouraged', 'Can reprioritize any time'],
            ],
            col_ratios=[0.18, 0.41, 0.41],
        ),

        h2('8. Agile at Scale'),
        body('Agile works well for single teams of 3-9 people. For organizations with hundreds '
             'of developers, multiple teams must coordinate. Frameworks for scaled agile:'),
        *data_table(
            ['Framework', 'Description'],
            [
                ['SAFe (Scaled Agile Framework)', 'Most popular enterprise scaling framework; prescriptive'],
                ['LeSS (Large-Scale Scrum)', 'Minimal extensions to Scrum; less prescriptive'],
                ['Spotify Model', 'Squads, Tribes, Chapters, Guilds (not actually how Spotify works anymore)'],
                ['Disciplined Agile', 'PMI\'s toolkit approach; choose what fits'],
                ['Nexus', 'Scrum.org\'s scaling framework'],
            ],
            col_ratios=[0.32, 0.68],
        ),

        h2('9. Your Quest: Implement Scrum'),
        callout('boss', 'Implement Scrum in a real project: (1) create a Product Backlog with '
                'user stories; (2) run Sprint Planning; (3) hold daily standups for 2 weeks; '
                '(4) demo at Sprint Review; (5) reflect at Sprint Retrospective; '
                '(6) track velocity across multiple sprints.')[0],
        callout('quest', '<b>QUEST COMPLETE: Agile Mastery</b><br/>'
                '+150 Developer XP  ·  Skill Unlocked: Team Leadership  ·  '
                'Rank: SSS → SSS+  ·  New Title: "Formation Master"<br/>'
                'Your team now moves as one. The next Gate awaits: DevOps Culture.')[0],

        *references([
            ('Agile Manifesto', 'https://agilemanifesto.org/'),
            ('Scrum Guide', 'https://scrumguides.org/scrum-guide.html'),
            ('Atlassian Agile Guide', 'https://www.atlassian.com/agile'),
            ('Mountain Goat Software (Mike Cohn)', 'https://www.mountaingoatsoftware.com/agile'),
            ('Scrum.org', 'https://www.scrum.org/'),
            ('The Kanban Guide', 'https://kanban.guides/'),
        ]),
        PageBreak(),
    ]


def chapter_44_devops_culture():
    """44. DevOps Culture"""
    return [
        *chapter_header(44, 'DevOps Culture',
                        'Arc 7: Shadow Throne', 'Rank: SSS → SSS+  ·  +200 XP',
                        'Cultural Transformation'),

        callout('system',
            '"DevOps is not a tool. It is a culture. It breaks the wall between development and '
            'operations. When both sides fight as one, the kingdom thrives." — The Developer System')[0],
        spacer(10),

        h2('1. The Culture — DevOps Unveiled'),
        body('<b>DevOps</b> is a cultural and professional movement that emphasizes '
             'collaboration, automation, and shared responsibility between development (Dev) '
             'and operations (Ops) teams. The term was coined in 2009 by Patrick Debois, '
             'popularized by Gene Kim\'s book <i>The Phoenix Project</i> (2013) and '
             '<i>The DevOps Handbook</i> (2016). DevOps is the cultural foundation that makes '
             'practices like CI/CD, IaC, and observability effective.'),
        body('The problem DevOps solves: traditional organizations separate Dev (writes code) '
             'and Ops (runs code) into silos. Dev throws code "over the wall" to Ops, who '
             'must deploy and operate it without understanding it. Ops becomes a bottleneck; '
             'Dev doesn\'t know how their code runs in prod. Conflicts erupt, deployments are '
             'painful, incidents are blamed. DevOps dissolves this wall — shared responsibility, '
             'shared tools, shared goals.'),

        h2('2. Traditional vs DevOps'),
        *data_table(
            ['Aspect', 'Traditional', 'DevOps'],
            [
                ['Mindset', 'Silos — Dev vs Ops', 'Shared responsibility'],
                ['Deployment', 'Manual, infrequent, painful', 'Automated, frequent, routine'],
                ['Testing', 'End of cycle, by QA team', 'Continuous, by everyone'],
                ['Monitoring', 'After deployment, by Ops', 'Throughout, by Dev + Ops'],
                ['Incident response', 'Blame individuals', 'Blameless post-mortems, learn'],
                ['Tooling', 'Different tools per team', 'Shared toolchain, version-controlled'],
                ['Release cadence', 'Monthly / quarterly', 'Daily / weekly'],
                ['Failure handling', 'Hide failures, fear', 'Embrace failure, learn'],
            ],
            col_ratios=[0.18, 0.41, 0.41],
        ),

        h2('3. CALMS — The DevOps Principles'),
        body('<b>CALMS</b> is a framework for assessing DevOps maturity. The acronym captures '
             'the five cultural and technical pillars:'),
        *data_table(
            ['Letter', 'Principle', 'Description'],
            [
                ['C', 'Culture', 'Shared responsibility, blameless learning, psychological safety'],
                ['A', 'Automation', 'Automate everything possible — build, test, deploy, monitor'],
                ['L', 'Lean', 'Minimize waste, maximize value, small batches'],
                ['M', 'Measurement', 'Measure everything — DORA metrics, business KPIs'],
                ['S', 'Sharing', 'Share knowledge, tools, feedback across teams'],
            ],
            col_ratios=[0.08, 0.20, 0.72],
        ),

        h2('4. DORA Metrics'),
        body('The <b>DORA metrics</b> (from the DevOps Research and Assessment team, founded '
             'by Nicole Forsgren, Jez Humble, Gene Kim) are four key metrics that distinguish '
             'high-performing engineering organizations from low-performing ones. These metrics '
             'are widely cited and used to measure DevOps maturity.'),
        *data_table(
            ['Metric', 'What It Measures', 'Elite (2024)', 'Low'],
            [
                ['Deployment Frequency', 'How often code deploys to prod', 'On demand (multiple/day)', 'Between once per month and once every 6 months'],
                ['Lead Time for Changes', 'Time from commit to deploy', 'Less than one hour', 'Between one month and six months'],
                ['Change Failure Rate', '% of deployments causing failures', '0-15%', '46-60%'],
                ['Time to Restore Service', 'Time to recover from failure', 'Less than one hour', 'More than six months'],
            ],
            col_ratios=[0.25, 0.30, 0.25, 0.20],
        ),

        h2('5. The DevOps Toolchain'),
        body('DevOps practices are supported by a <b>toolchain</b> — a set of integrated tools '
             'covering the entire software lifecycle. The specific tools vary by team, but the '
             'stages are universal:'),
        *data_table(
            ['Stage', 'Purpose', 'Popular Tools'],
            [
                ['Plan', 'Track work, prioritize', 'Jira, Linear, GitHub Projects, Asana'],
                ['Code', 'Version control, review', 'GitHub, GitLab, Bitbucket'],
                ['Build', 'Compile, package', 'npm, Vite, Webpack, Turbopack, Bazel'],
                ['Test', 'Verify correctness', 'Jest, Vitest, Playwright, Cypress, pytest'],
                ['Release', 'Pipeline orchestration', 'GitHub Actions, GitLab CI, Jenkins, CircleCI'],
                ['Deploy', 'Push to environments', 'Vercel, Railway, Argo CD, Spinnaker'],
                ['Operate', 'Run infrastructure', 'Kubernetes, ECS, Cloud Run, serverless'],
                ['Monitor', 'Observe health', 'Prometheus, Grafana, Sentry, Datadog, New Relic'],
                ['Communicate', 'Collaborate', 'Slack, Microsoft Teams, Discord'],
            ],
            col_ratios=[0.12, 0.28, 0.60],
        ),

        h2('6. DevOps vs SRE'),
        body('<b>Site Reliability Engineering</b> (SRE) is Google\'s approach to operations, '
             'originated by Ben Treynor Sloss around 2003. SRE is what happens when you ask a '
             'software engineer to design an operations team. SREs use software to solve '
             'operations problems — automation, error budgets, toil reduction, SLOs.'),
        body('The relationship: <b>SRE is a specific implementation of DevOps principles</b>. '
             'DevOps is the culture; SRE is one (Google\'s) way to operationalize it. Other '
             'companies implement DevOps via Platform Engineering, DevEx teams, or embedded '
             'engineers.'),
        *data_table(
            ['Aspect', 'DevOps', 'SRE'],
            [
                ['What it is', 'Cultural philosophy', 'Engineering discipline (specific role)'],
                ['Origin', 'Industry-wide (2009)', 'Google (2003)'],
                ['Focus', 'Dev + Ops collaboration', 'Reliability via engineering'],
                ['Key concepts', 'CALMS, CI/CD, automation', 'SLOs, error budgets, toil reduction'],
                ['Who does it', 'Everyone', 'Dedicated SRE role'],
                ['Relationship', 'The "what" and "why"', 'One specific "how"'],
            ],
            col_ratios=[0.18, 0.41, 0.41],
        ),

        h2('7. Blameless Post-Mortems'),
        body('A <b>post-mortem</b> (incident review) is a document written after a production '
             'incident, analyzing what happened, why, and how to prevent recurrence. The '
             '<b>blameless</b> principle is essential: post-mortems focus on systems and '
             'processes, not individuals. The assumption is that everyone did their best with '
             'the information they had; the system failed them, not vice versa.'),
        *code('''# Post-Mortem Template

## Incident Summary
- **Date**: 2024-03-15
- **Duration**: 2 hours 14 minutes (14:32 - 16:46 UTC)
- **Impact**: API returned 500 errors for 12% of users for ~2 hours
- **Severity**: SEV-2 (significant degradation)

## Timeline (all times UTC)
- 14:32 — PagerDuty alert: error rate spike on hunter-api
- 14:35 — On-call engineer acknowledges, starts investigation
- 14:42 — Identified: database connection pool exhausted
- 14:50 — Hypothesis: new migration created runaway query
- 15:05 — Rolled back migration (deployed previous version)
- 15:15 — Error rate returned to baseline
- 15:30 — Began root cause analysis
- 16:46 — Post-mortem published

## Root Cause
A new database migration added an index on the `hunters.level` column.
The migration ran successfully but the new index caused the query planner
to choose a worse execution plan for a common query, increasing average
query time from 5ms to 800ms. Connection pool filled up, requests queued,
eventually returning 500s.

## Contributing Factors
- Migration was tested in staging, but staging has 1/100 the data volume
- Query plan analysis was not part of our migration review process
- Alerting on query latency wasn't configured (only on error rate)

## What Went Well
- PagerDuty alert fired within 30 seconds of impact
- On-call engineer identified issue quickly
- Rollback was automated and completed in <5 minutes

## What Went Wrong
- Staging data volume doesn't represent production
- No query plan regression testing
- Latency alerting gap

## Action Items
- [ ] P1: Add latency alerting on all database queries (owner: Alice, due: 2024-03-22)
- [ ] P1: Create production-representative dataset for staging (owner: Bob, due: 2024-04-05)
- [ ] P2: Add EXPLAIN ANALYZE step to migration review (owner: Carol, due: 2024-03-29)
- [ ] P3: Document rollback procedure in runbook (owner: Dan, due: 2024-03-20)''', 'markdown'),

        h2('8. Your Quest: Adopt DevOps Culture'),
        callout('boss', 'Adopt DevOps culture in your team: (1) measure DORA metrics (deployment '
                'frequency, lead time, change failure rate, MTTR); (2) break down silos '
                'between dev and ops; (3) implement CI/CD if not already; (4) start '
                'blameless post-mortems after every incident; (5) share knowledge via lunch '
                'and learns or internal blog posts; (6) automate one manual process per sprint.')[0],
        callout('quest', '<b>QUEST COMPLETE: DevOps Culture Mastery</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Cultural Transformation  ·  '
                'Rank: SSS → SSS+  ·  New Title: "Culture Builder"<br/>'
                'Your teams now move as one. The next Gate awaits: Portfolio Building.')[0],

        *references([
            ('The DevOps Handbook', 'https://itrevolution.com/the-devops-handbook/'),
            ('The Phoenix Project (novel)', 'https://itrevolution.com/the-phoenix-project/'),
            ('Google SRE Book (free)', 'https://sre.google/sre-book/table-of-contents/'),
            ('Google SRE Workbook (free)', 'https://sre.google/workbook/table-of-contents/'),
            ('DORA — State of DevOps Report', 'https://cloud.google.com/devops/state-of-devops/'),
            ('Awesome DevOps', 'https://github.com/bregman-arie/devops-exercises'),
            ('Postmortem Guide (GitHub)', 'https://github.com/danluu/post-mortems'),
        ]),
        PageBreak(),
    ]


def chapter_45_portfolio():
    """45. Portfolio Building"""
    return [
        *chapter_header(45, 'Portfolio Building',
                        'Arc 7: Shadow Throne', 'Rank: SSS → SSS+  ·  +200 XP',
                        'Personal Branding'),

        callout('system',
            '"Your portfolio is your trophy room. Every project, every blog post, every '
            'contribution — they showcase your power to the world. Build it well, and '
            'opportunities will find you." — The Developer System')[0],
        spacer(10),

        h2('1. The Showcase — Portfolio Unveiled'),
        body('A developer portfolio is the public face of your professional identity. It\'s '
             'how recruiters find you, how hiring managers evaluate you, and how other '
             'developers discover your work. In a world where every developer has a resume, '
             'the portfolio is the differentiator — it shows what you can actually build, not '
             'just what you claim to know.'),
        body('The portfolio is more important than ever because of how hiring has changed. '
             'Recruiters spend an average of 6 seconds on a resume; they spend minutes on a '
             'good portfolio. LinkedIn, GitHub, and personal websites are the new resume. '
             'Open-source contributions, blog posts, and conference talks are the new credentials. '
             'A senior engineer with a strong portfolio can write their own ticket; one '
             'without is invisible.'),

        h2('2. Why a Portfolio Matters'),
        *data_table(
            ['Reason', 'Description'],
            [
                ['First impression', 'Recruiters spend ~6 seconds on resumes; portfolios get minutes'],
                ['Proof of skills', 'Show, don\'t tell — working code beats claims'],
                ['Differentiation', 'Stand out from candidates with similar credentials'],
                ['Networking', 'Other developers discover you and reach out'],
                ['Learning reinforcement', 'Teaching/writing about topics deepens your own understanding'],
                ['SEO for your career', 'A blog post you wrote in 2022 still works for you in 2026'],
                ['Negotiation leverage', 'Strong portfolio = "we really want you" = higher offer'],
            ],
            col_ratios=[0.25, 0.75],
        ),

        h2('3. Portfolio Components'),
        *data_table(
            ['Component', 'Purpose', 'Tools'],
            [
                ['Personal website', 'Central hub, your "home base"', 'Next.js, Astro, Vercel'],
                ['GitHub profile', 'Code showcase, contribution graph', 'GitHub (free)'],
                ['GitHub README', 'Pinned repos, intro, contact', 'Markdown'],
                ['Blog', 'Thought leadership, depth', 'Dev.to, Hashnode, personal blog'],
                ['LinkedIn', 'Professional network, job applications', 'LinkedIn'],
                ['Twitter/X', 'Tech community, real-time', 'Twitter'],
                ['Resume (PDF)', 'Formal summary for ATS', 'Google Docs, LaTeX, reactive-resume'],
                ['Talks/demos', 'Conference talks, screen recordings', 'YouTube, Vimeo'],
                ['Open source', 'Visible contributions to OSS', 'GitHub'],
            ],
            col_ratios=[0.20, 0.45, 0.35],
        ),

        h2('4. Personal Website'),
        body('Your personal website is the centerpiece of your portfolio. It doesn\'t need to '
             'be elaborate — a single page with your name, bio, projects, and contact info is '
             'enough. But it should be polished: fast (sub-2s load), mobile-responsive, '
             'accessible, and have a custom domain (not <code>username.github.io</code>).'),
        *code('''// Recommended stack for personal site
// Next.js + TypeScript + Tailwind + deployed on Vercel
// Total cost: $0 (Vercel free) + $10/year (domain)

// Key pages:
// /              — Hero, brief intro, featured projects, social links
// /projects      — All projects with filter by tech
// /projects/[id] — Project detail (problem, approach, code, demo)
// /blog          — Blog post list
// /blog/[slug]   — Individual posts (MDX)
// /about         — Longer bio, CV/timeline, contact

// Key components:
<Hero
  name="Sung Jin-Woo"
  title="Full-Stack Developer"
  tagline="Building AI-powered web applications"
  ctaPrimary={{ label: "View Work", href: "/projects" }}
  ctaSecondary={{ label: "Get in Touch", href: "/contact" }}
/>

<FeaturedProjects
  projects={[
    {
      title: "Hunter Registry",
      description: "Full-stack hunter management with Next.js, Prisma, PostgreSQL",
      tech: ["Next.js", "TypeScript", "PostgreSQL", "Tailwind"],
      liveUrl: "https://hunter-registry.vercel.app",
      repoUrl: "https://github.com/jinwoo/hunter-registry"
    },
    // ... 2 more
  ]}
/>''', 'tsx'),

        h2('5. GitHub Profile'),
        body('Your GitHub profile is the second-most-visited portfolio page (after LinkedIn for '
             'recruiters who don\'t code, or first for those who do). Pin your 6 best repos, '
             'write a profile README (the special repo named after your username), keep your '
             'contribution graph active.'),
        *code('''# Profile README (create a repo named after your username)
# github.com/yourusername/yourusername

## Hi there 👋

I'm **Sung Jin-Woo**, a full-stack developer specializing in
**TypeScript, React, and AI integration**.

### 🔭 Currently working on
- [Hunter Registry](https://github.com/jinwoo/hunter-registry) — Full-stack
  hunter management platform
- [Shadow AI](https://github.com/jinwoo/shadow-ai) — LLM-powered code review

### 🌱 Currently learning
- Rust (for systems programming)
- LangGraph (for multi-agent LLM systems)

### 💬 Ask me about
- Next.js App Router and Server Components
- PostgreSQL optimization
- Building LLM-powered apps

### 📫 How to reach me
- Twitter: [@jinwoo_dev](https://twitter.com/jinwoo_dev)
- LinkedIn: [sung-jin-woo](https://linkedin.com/in/sung-jin-woo)
- Email: jinwoo@example.com

### ⚡ Fun fact
I've contributed to 50+ open source projects and shipped 12 production apps.
''', 'markdown'),

        h2('6. Project Showcase'),
        callout('boss', '<b>Portfolio Project Checklist:</b><br/>'
                '(1) Live demo URL — recruiters won\'t read code, they\'ll click.<br/>'
                '(2) GitHub repository — clean, with comprehensive README.<br/>'
                '(3) Architecture diagram — shows you think about systems.<br/>'
                '(4) Key features and technical decisions — what\'s interesting?<br/>'
                '(5) Challenges and solutions — what did you learn?<br/>'
                '(6) Screenshots or video demo — for those who won\'t click.<br/>'
                '(7) Tech stack listed — for keyword matching (and honesty).')[0],
        *code('''# Project README template (what every project README should have)

# Hunter Registry

> Full-stack platform for managing hunters and their shadow armies.
> Built with Next.js 14, Prisma, PostgreSQL, and Redis.

## Live Demo

**URL:** https://hunter-registry.vercel.app
**Demo Account:** demo@example.com / demo1234

## Screenshots

[Insert 3-5 screenshots showing key features]

## Features

- 🎯 **Hunter Management** — CRUD operations, search, filtering, pagination
- 🔐 **JWT Auth** — Login, register, refresh tokens, role-based access
- 📊 **Analytics Dashboard** — Real-time stats with charts
- 🌐 **Real-time Updates** — WebSocket-powered live data
- 📱 **Responsive** — Mobile-first design, works on all devices

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Next.js 14, React 18, TypeScript, Tailwind CSS |
| Backend | Next.js API Routes, Prisma ORM |
| Database | PostgreSQL (Supabase) |
| Cache | Redis (Upstash) |
| Auth | NextAuth.js with JWT + OAuth |
| Deployment | Vercel (frontend + API), Supabase (DB), Upstash (Redis) |

## Architecture

[Insert architecture diagram — Mermaid or image]

## Challenges &amp; Solutions

### Challenge 1: Real-time hunter count updates
**Problem:** Counting active hunters across millions of records was slow.
**Solution:** Used Redis sorted sets with TTL-based expiration.
**Result:** Reduced query time from 800ms to 5ms.

### Challenge 2: Preventing duplicate shadow extractions
**Problem:** Race conditions allowed users to extract the same shadow twice.
**Solution:** Added PostgreSQL advisory locks around the extraction transaction.
**Result:** Zero duplicates in 3 months of production.

## Getting Started

\`\`\`bash
git clone https://github.com/yourusername/hunter-registry.git
cd hunter-registry
cp .env.example .env  # fill in your values
npm install
npm run db:push
npm run dev
\`\`\`

## License

MIT — see [LICENSE](LICENSE)
''', 'markdown'),

        h2('7. Blog &amp; Technical Writing'),
        body('A blog is the highest-leverage portfolio asset. Every post you write compounds: '
             'a good post from 2022 still drives traffic and demonstrates expertise in 2026. '
             'Write about problems you solved, technologies you learned, deep dives into '
             'topics you researched. Quality beats quantity — one excellent post per month '
             'beats ten mediocre ones.'),
        *data_table(
            ['Platform', 'Audience', 'Best For'],
            [
                ['Dev.to', 'Developers', 'Quick posts, community engagement'],
                ['Hashnode', 'Developers, custom domain', 'Personal brand with own domain'],
                ['Medium', 'General tech', 'Broad audience, paywall option'],
                ['Personal blog', 'Your audience', 'Full control, SEO benefits accrue to you'],
                ['Substack', 'Newsletter subscribers', 'Email list building'],
                ['LinkedIn Articles', 'Professional network', 'B2B, recruiter visibility'],
            ],
            col_ratios=[0.20, 0.30, 0.50],
        ),

        h2('8. Resume (ATS-Friendly)'),
        body('Even with a great portfolio, you need a resume. Most companies use Applicant '
             'Tracking Systems (ATS) that parse PDFs for keywords. Optimize for ATS: simple '
             'formatting (no columns, no images), clear section headers, keyword-rich bullets, '
             'PDF format. Tools: <code>reactive-resume</code>, Google Docs, LaTeX.'),
        *code('''# Resume section structure (in order):

1. HEADER
   - Name (large)
   - Title (e.g., "Senior Full-Stack Engineer")
   - Location, email, LinkedIn, GitHub, portfolio URL

2. SUMMARY (2-3 lines)
   - Years of experience
   - Specialty (e.g., "Specializing in React/Next.js and Node.js")
   - Notable achievement (e.g., "Shipped 12 production apps reaching 1M+ users")

3. EXPERIENCE (reverse chronological)
   - Company, title, dates
   - 3-5 bullet points per role, each: action verb + what + impact + tech
   - Example: "Architected and shipped real-time chat feature used by 50K+ daily
     active users, using WebSockets and Redis pub/sub"

4. PROJECTS (2-3 featured)
   - Title, 1-line description, tech stack, link to live demo

5. SKILLS
   - Grouped: Languages, Frameworks, Databases, Tools
   - Be honest — only list things you can answer questions about

6. EDUCATION (brief)
   - Degree, school, year (or omit if you have 5+ years experience)

7. CERTIFICATIONS (optional)
   - AWS Certified Developer, etc. — only if recent and relevant''', 'markdown'),

        h2('9. Your Quest: Build Your Portfolio'),
        callout('boss', 'Build your developer portfolio: (1) deploy a personal website with '
                '3+ featured projects; (2) write a profile README on GitHub; (3) pin your '
                '6 best repos; (4) publish 3 technical blog posts; (5) update LinkedIn with '
                'rich descriptions and 2-3 project showcases; (6) create an ATS-friendly '
                'resume PDF.')[0],
        callout('quest', '<b>QUEST COMPLETE: Portfolio Building Mastery</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Personal Branding  ·  '
                'Rank: SSS → SSS+  ·  New Title: "Showcase Master"<br/>'
                'Your power is now visible. The final Gate awaits: Capstone Project.')[0],

        *references([
            ('GitHub Profile README Guide', 'https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-github-profile/customizing-your-profile/managing-your-profile-readme'),
            ('Dev.to', 'https://dev.to/'),
            ('Hashnode', 'https://hashnode.com/'),
            ('Reactive Resume (free builder)', 'https://rxresu.me/'),
            ('LinkedIn for Developers', 'https://www.linkedin.com/developers/'),
            ('Awesome Developer Portfolios', 'https://github.com/emmabostian/developer-portfolios'),
            ('Bytes.dev (newsletter example)', 'https://bytes.dev/'),
        ]),
        PageBreak(),
    ]


def chapter_46_capstone():
    """46. Capstone Project (Final)"""
    return [
        *chapter_header(46, 'Capstone Project — The Final Battle',
                        'Arc 7: Shadow Throne', 'Rank: SSS+ (MAX)  ·  +1000 XP',
                        'Full-Stack Mastery'),

        callout('system',
            '"This is the final battle. Everything you have learned — HTML, CSS, JavaScript, '
            'React, Node.js, databases, DevOps, AI — all of it comes together in one epic '
            'project. This is your capstone. This is your legacy." — The Developer System')[0],
        spacer(10),

        h2('1. The Final Battle — Capstone Unveiled'),
        body('The capstone is the culminating project of your journey through The Developer '
             'System. It\'s not a tutorial, not a clone of someone else\'s app, not a '
             'half-finished demo. It\'s a complete, production-quality application that '
             'demonstrates everything you\'ve learned — frontend, backend, database, '
             'deployment, monitoring, and ideally a touch of AI.'),
        body('Why does the capstone matter? Because it\'s the project you\'ll show employers, '
             'the project you\'ll write about on your blog, the project that proves you can '
             'go from idea to production. A great capstone can be the difference between a '
             'junior role and a mid-level role, between rejection and an offer. Take your '
             'time. Do it right. The 4-week timeline below is a guide, not a deadline.'),

        h2('2. Planning Your Capstone'),
        body('Before writing any code, plan. A week of planning saves a month of rework. '
             'Define the problem, the users, the MVP scope, and the timeline. Resist the urge '
             'to build everything — ship a tight MVP first, then iterate.'),
        *data_table(
            ['Step', 'Action', 'Output'],
            [
                ['1', 'Choose a domain you care about', '1-sentence problem statement'],
                ['2', 'Define users and their needs', '2-3 user personas'],
                ['3', 'List features (MVP first, then nice-to-haves)', 'Prioritized feature list'],
                ['4', 'Set timeline (2-4 weeks for MVP)', 'Calendar with weekly milestones'],
                ['5', 'Choose tech stack', 'Stack document with rationale'],
                ['6', 'Sketch UI and architecture', 'Wireframes + system diagram'],
                ['7', 'Set up project tracking', 'GitHub Project, Linear, or Trello board'],
            ],
            col_ratios=[0.06, 0.50, 0.44],
        ),

        h2('3. Tech Stack Selection'),
        body('For a capstone that demonstrates full-stack mastery, this stack hits the sweet '
             'spot of modern, employable, and achievable in 4 weeks:'),
        *data_table(
            ['Layer', 'Recommended', 'Alternatives'],
            [
                ['Frontend', 'Next.js + TypeScript + Tailwind', 'React + Vite, SvelteKit, Astro'],
                ['Backend', 'Next.js API Routes (or separate FastAPI)', 'Express, NestJS, Hono'],
                ['Database', 'PostgreSQL (Supabase or Neon)', 'PlanetScale, MongoDB Atlas, Turso'],
                ['Cache', 'Redis (Upstash)', 'Memcached, in-memory'],
                ['Auth', 'NextAuth.js (Auth.js) or Supabase Auth', 'Clerk, Auth0, Lucia'],
                ['AI (optional)', 'OpenAI or Anthropic API + Vercel AI SDK', 'LangChain, LlamaIndex'],
                ['Deployment', 'Vercel (FE+API) + Supabase (DB)', 'Railway, Fly.io, Render'],
                ['Monitoring', 'Sentry + Vercel Analytics', 'Datadog, PostHog, LogRocket'],
                ['CI/CD', 'GitHub Actions', 'GitLab CI, CircleCI'],
                ['Testing', 'Vitest + Playwright', 'Jest, Cypress'],
            ],
            col_ratios=[0.20, 0.40, 0.40],
        ),

        h2('4. Architecture Design'),
        body('A simple architecture for a full-stack Next.js app with AI features:'),
        *code('''┌─────────────────────────────────────────────────────────────┐
│                       USER (browser)                         │
└───────────────────────────────┬─────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────┐
│                   Vercel Edge Network                       │
│  (CDN + Edge Functions + TLS + DDoS Protection)             │
└───────────────────────────────┬─────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────┐
│                 Next.js App (Vercel)                         │
│  ┌─────────────┐  ┌──────────────┐  ┌──────────────────┐  │
│  │  App Router  │  │  API Routes  │  │  Server Actions   │  │
│  │  (RSC + CSR)│  │  (REST)      │  │  (form mutations) │  │
│  └─────────────┘  └──────────────┘  └──────────────────┘  │
└───────────────────────────────┬─────────────────────────────┘
                                │
              ┌─────────────────┼─────────────────┐
              ▼                 ▼                 ▼
       ┌──────────┐      ┌──────────┐      ┌──────────┐
       │ Supabase │      │ Upstash  │      │  OpenAI  │
       │ Postgres │      │  Redis   │      │   API    │
       │  (SQL)   │      │ (cache)  │      │  (LLM)   │
       └──────────┘      └──────────┘      └──────────┘
              │
              ▼
       ┌──────────┐
       │ Supabase │
       │ Storage  │
       │ (images) │
       └──────────┘

External Services:
- Sentry (error tracking)
- Vercel Analytics (web vitals)
- GitHub Actions (CI/CD)
- Resend (transactional email)''', 'bash'),

        h2('5. Implementation Plan — 4 Weeks'),
        h4('Week 1: Foundation'),
        *bullet_list([
            'Day 1: Project setup (Next.js, TypeScript, Tailwind, ESLint, Prettier)',
            'Day 1: Initialize Git repo, set up GitHub Project board',
            'Day 2-3: Database schema (Prisma), run first migration, seed test data',
            'Day 3-4: Authentication (NextAuth.js: email/password + GitHub OAuth)',
            'Day 5-7: Basic layout, navigation, protected routes, user profile page',
        ]),
        h4('Week 2: Core Features'),
        *bullet_list([
            'Day 8-10: Main CRUD operations (create, read, update, delete your main entity)',
            'Day 10-11: API routes with input validation (Zod)',
            'Day 12-13: Frontend forms (React Hook Form + Zod), lists with pagination',
            'Day 14: Error handling, loading states, optimistic UI updates',
        ]),
        h4('Week 3: Polish &amp; AI Integration'),
        *bullet_list([
            'Day 15-16: Responsive design pass (mobile, tablet, desktop)',
            'Day 17-18: Add AI feature (chatbot, content generation, semantic search)',
            'Day 19: Search and filtering (with debouncing)',
            'Day 20: Image uploads (Supabase Storage or Cloudinary)',
            'Day 21: Unit tests for critical paths, integration tests for API',
        ]),
        h4('Week 4: Deploy &amp; Document'),
        *bullet_list([
            'Day 22: Production deployment (Vercel + Supabase prod database)',
            'Day 23: Set up environment variables, secrets, monitoring (Sentry)',
            'Day 24: Write comprehensive README with screenshots',
            'Day 25: Record 2-3 minute demo video',
            'Day 26: Write blog post about the project',
            'Day 27: Add to portfolio website, LinkedIn, GitHub profile',
            'Day 28: Celebrate. You did it.',
        ]),

        h2('6. Testing &amp; Deployment Checklist'),
        callout('boss', '<b>Pre-Deployment Checklist:</b><br/>'
                '☐ All features working in development<br/>'
                '☐ Unit tests passing (target: 70%+ coverage on critical paths)<br/>'
                '☐ Integration tests passing for API endpoints<br/>'
                '☐ E2E tests passing for critical user flows<br/>'
                '☐ Environment variables configured in production<br/>'
                '☐ Error handling implemented (no white screens)<br/>'
                '☐ Loading states for all async operations<br/>'
                '☐ Empty states for all lists<br/>'
                '☐ Form validation (client + server)<br/>'
                '☐ Authentication works (login, logout, protected routes)<br/>'
                '☐ Authorization works (users can\'t access others\' data)<br/>'
                '☐ Rate limiting on auth endpoints<br/>'
                '☐ Security headers (HSTS, CSP, X-Frame-Options)<br/>'
                '☐ Performance: Lighthouse 90+ on all metrics<br/>'
                '☐ Responsive on mobile (375px), tablet (768px), desktop (1280px+)<br/>'
                '☐ Accessibility: keyboard navigation, screen reader tested<br/>'
                '☐ SEO: meta tags, OpenGraph, sitemap.xml, robots.txt<br/>'
                '☐ CI/CD pipeline green on main<br/>'
                '☐ Sentry integrated and receiving events<br/>'
                '☐ Database backups configured')[0],

        h2('7. Presentation &amp; Documentation'),
        body('A capstone isn\'t done when the code works — it\'s done when others can '
             'understand and appreciate what you built. These deliverables multiply the '
             'project\'s impact:'),
        *data_table(
            ['Deliverable', 'Description', 'Audience'],
            [
                ['Live Demo', 'Working application URL', 'Recruiters, hiring managers'],
                ['GitHub Repo', 'Clean code, comprehensive README', 'Engineers reviewing your work'],
                ['Video Demo', '2-3 minute walkthrough of key features', 'Recruiters, social media'],
                ['Blog Post', 'Technical write-up: architecture, challenges, learnings', 'Other developers'],
                ['Slide Deck', 'Architecture diagram + key decisions', 'Interview presentations'],
                ['LinkedIn Post', 'Announce the project, link to demo', 'Professional network'],
            ],
            col_ratios=[0.20, 0.50, 0.30],
        ),

        h2('8. Capstone Project Ideas'),
        body('Stuck for ideas? Here are 5 project scopes that demonstrate full-stack mastery:'),
        *bullet_list([
            '<b>AI-powered study app</b> — Upload PDFs, ask questions, generate flashcards. Uses RAG, embeddings, LLM.',
            '<b>Real-time collaboration tool</b> — Multi-user whiteboard or doc editor with WebSockets, CRDTs.',
            '<b>Personal finance tracker</b> — Bank API integration, categorization ML, dashboards, alerts.',
            '<b>Developer portfolio platform</b> — Multi-tenant SaaS where developers host their portfolios. Auth, payments, custom domains.',
            '<b>Niche marketplace</b> — Two-sided market (buyers + sellers) with search, messaging, payments via Stripe.',
        ]),

        h2('9. The System\'s Final Message'),
        callout('system',
            '"You started as nobody. A regular person with no special abilities. Then the System '
            'appeared. You learned HTML, CSS, JavaScript. You summoned React, commanded Next.js, '
            'mastered databases, conquered DevOps, and tamed AI." — The Developer System')[0],
        spacer(6),
        callout('system',
            '"You are no longer a learner. You are a developer. A full-stack developer. The '
            'Shadow Monarch. The journey was long, but you never gave up. And now, the entire '
            'digital world is yours to command." — The Developer System')[0],
        spacer(10),
        callout('quest',
            '<b>ALL QUESTS COMPLETE</b><br/>'
            '<b>+1000 Developer XP</b><br/>'
            '<b>Skill Unlocked: Full-Stack Mastery</b><br/>'
            '<b>Final Rank: SSS+ (MAX)</b><br/>'
            '<b>Final Title: "Shadow Monarch"</b><br/><br/>'
            'The Developer System has been completed.<br/>'
            'Go forth and build something amazing.<br/>'
            'The System will be watching.')[0],

        h2('10. Continuing the Journey'),
        body('This capstone is the end of The Developer System, but it\'s the beginning of '
             'your career. The technologies will change, the frameworks will evolve, but the '
             'principles you\'ve learned — problem-first thinking, clean code, system design, '
             'continuous learning — those remain forever.'),
        body('Keep building. Keep shipping. Keep learning. Contribute to open source. Mentor '
             'someone just starting. Write about what you learn. The shadow army you\'ve '
             'assembled — HTML, CSS, JS, React, Next.js, Node, DBs, Auth, Docker, K8s, AI — '
             'these are your weapons. Wield them well. The digital world is yours to command.'),

        *references([
            ('roadmap.sh — Developer Roadmaps', 'https://roadmap.sh/'),
            ('Full Stack Open (University of Helsinki, free)', 'https://fullstackopen.com/'),
            ('The Odin Project (free)', 'https://www.theodinproject.com/'),
            ('freeCodeCamp', 'https://www.freecodecamp.org/'),
            ('MDN Web Docs', 'https://developer.mozilla.org/'),
            ('GitHub Student Developer Pack', 'https://education.github.com/pack'),
            ('Awesome Lists (curated resources)', 'https://github.com/sindresorhus/awesome'),
        ]),
        # No PageBreak on final chapter — let it end naturally
    ]
