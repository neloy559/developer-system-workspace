"""
Chapter content for THE DEVELOPER SYSTEM reference guide.
Chapters 11-20: Arc 3 (Demon Slayer Corps) continued + Arc 4 (Monarchs) start.
"""

from dev_system_pdf import (
    h1, h2, h3, h4, body, body_tight, spacer, code, callout, data_table,
    references, bullet_list, chapter_header, cond_page_break, PageBreak,
    STYLE_BODY, STYLE_BODY_TIGHT,
)


def chapter_11_docker():
    """11. Docker Containerization"""
    return [
        *chapter_header(11, 'Docker Containerization',
                        'Arc 3: Demon Slayer Corps', 'Rank: A → A+  ·  +200 XP',
                        'Environment Mastery'),

        callout('system',
            '"A demon slayer adapts to any breathing technique. Docker lets your application run '
            'anywhere — the same container on your laptop, a server, or the cloud. No more \'it '
            'works on my machine\'." — The System')[0],
        spacer(10),

        h2('1. The Breathing Technique — Docker Unveiled'),
        body('Docker is a platform for building, shipping, and running applications in '
             '<b>containers</b>. It was created by <b>Solomon Hykes</b> at dotCloud and released '
             'as open source in March 2013. Docker popularized container technology (which existed '
             'before in Linux cgroups and LXC) by making it accessible to developers. Today, '
             'containers are the standard unit of deployment for cloud-native applications.'),
        body('A container is a lightweight, standalone, executable package that includes everything '
             'needed to run a piece of software: code, runtime, system tools, system libraries, '
             'and settings. Containers share the host OS kernel (unlike VMs which run a full guest '
             'OS), making them much smaller and faster to start. The same container image runs '
             'identically on a developer\'s laptop, a CI server, and a production Kubernetes '
             'cluster — eliminating the "works on my machine" problem.'),

        h2('2. What is Containerization?'),
        *data_table(
            ['Aspect', 'Containers', 'Virtual Machines'],
            [
                ['Size', 'MBs (typically 10-500MB)', 'GBs (typically 2-20GB)'],
                ['Startup', 'Seconds (often <1s)', 'Minutes (boot full OS)'],
                ['Isolation', 'Process-level (share kernel)', 'Full OS isolation'],
                ['Performance', 'Near-native (no hypervisor overhead)', 'Hypervisor overhead'],
                ['OS', 'Shares host kernel', 'Full guest OS per VM'],
                ['Use Case', 'App packaging, microservices', 'Strong isolation, legacy apps'],
            ],
            col_ratios=[0.18, 0.41, 0.41],
        ),

        h2('3. Docker Images &amp; Containers'),
        body('A Docker <b>image</b> is a read-only template with instructions for creating a '
             'container (think: blueprint). A Docker <b>container</b> is a running instance of an '
             'image (think: the actual running app). You can run many containers from the same '
             'image, each with its own state and configuration.'),
        *code('''# Pull an image from Docker Hub
docker pull node:20-alpine

# Run a container (detached, port mapping, named)
docker run -d -p 3000:3000 --name my-app node:20-alpine

# List running containers
docker ps

# List all containers (including stopped)
docker ps -a

# Stop a running container
docker stop my-app

# Remove a container
docker rm my-app

# Remove an image
docker rmi node:20-alpine

# View container logs
docker logs my-app
docker logs -f my-app  # follow (like tail -f)''', 'bash'),

        h2('4. Dockerfile — Building Images'),
        body('A <b>Dockerfile</b> is a text file with instructions for building a Docker image. '
             'Each instruction creates a new <b>layer</b> in the image. Layers are cached, so '
             'rebuilding after a small change is fast — only the changed layers and subsequent '
             'ones are rebuilt.'),
        *code('''# Dockerfile
FROM node:20-alpine

WORKDIR /app

# Copy package files and install deps first (cache-friendly)
COPY package*.json ./
RUN npm ci --only=production

# Copy source code
COPY . .

# Expose port (documentation only — does NOT publish)
EXPOSE 3000

# Run as non-root user (security best practice)
USER node

# Command to run when container starts
CMD ["node", "server.js"]''', 'dockerfile'),
        *code('''# Build image (-t tags it, . is the build context)
docker build -t my-app:1.0 .

# Run with environment variables
docker run -d \\
  -p 3000:3000 \\
  -e DATABASE_URL=postgres://... \\
  -e NODE_ENV=production \\
  --name my-app \\
  my-app:1.0

# Multi-stage build (smaller final image)
# Build stage
FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

# Production stage (much smaller — no dev deps)
FROM node:20-alpine
WORKDIR /app
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/dist ./dist
USER node
CMD ["node", "dist/server.js"]''', 'bash'),

        h2('5. Docker Compose — Multi-Container Apps'),
        body('Docker Compose is a tool for defining and running multi-container applications. '
             'You describe your services in a single YAML file, then start everything with one '
             'command. Compose V2 (written in Go, integrated into the Docker CLI) is the current '
             'version — the legacy <code>version</code> field at the top of compose files is now '
             'optional and ignored.'),
        *code('''# docker-compose.yml
# Docker Compose V2: version field is optional and ignored
services:
  app:
    build: .
    ports:
      - "3000:3000"
    environment:
      - DATABASE_URL=postgres://postgres:password@db:5432/mydb
      - REDIS_URL=redis://redis:6379
    depends_on:
      - db
      - redis
    restart: unless-stopped

  db:
    image: postgres:16-alpine
    environment:
      - POSTGRES_PASSWORD=password
      - POSTGRES_DB=mydb
    volumes:
      - pgdata:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

volumes:
  pgdata:''', 'yaml'),
        *code('''# Start all services (in detached mode)
docker compose up -d

# View logs (all services)
docker compose logs -f

# Stop and remove containers (preserves volumes)
docker compose down

# Stop and remove containers AND volumes (data loss!)
docker compose down -v

# Rebuild after Dockerfile changes
docker compose up -d --build''', 'bash'),

        h2('6. Docker Networking &amp; Volumes'),
        body('Containers need to talk to each other (networking) and persist data beyond their '
             'lifecycle (volumes). Docker provides several network types (bridge, host, overlay) '
             'and volume types (named, anonymous, bind mounts).'),
        *code('''# Create a custom network (containers on same network can resolve by name)
docker network create my-network

# Connect container to network
docker run --network my-network --name app my-app

# Create a named volume (managed by Docker)
docker volume create pgdata

# Use volume (data persists across container restarts/deletes)
docker run -v pgdata:/var/lib/postgresql/data postgres:16

# Bind mount (mount host directory into container — great for dev)
docker run -v $(pwd)/src:/app/src node:20-alpine''', 'bash'),

        h2('7. Docker Hub &amp; Registries'),
        body('Docker Hub is the default public registry for Docker images. Alternatives include '
             'GitHub Container Registry (ghcr.io), GitLab Container Registry, Amazon ECR, Google '
             'Artifact Registry, and self-hosted options like Harbor. For production, always use a '
             'private registry with authentication.'),
        *code('''# Log in to Docker Hub
docker login

# Tag image for registry
docker tag my-app:1.0 username/my-app:1.0
docker tag my-app:1.0 username/my-app:latest

# Push to Docker Hub
docker push username/my-app:1.0
docker push username/my-app:latest

# Pull from a private registry (e.g., ghcr.io)
docker pull ghcr.io/owner/repo:tag''', 'bash'),

        h2('8. Best Practices for Production'),
        callout('boss', '<b>Docker Production Checklist:</b><br/>'
                '(1) Use multi-stage builds to reduce image size (often 10x smaller).<br/>'
                '(2) Don\'t run as root — use <code>USER node</code> or another non-root user.<br/>'
                '(3) Use <code>.dockerignore</code> to exclude <code>node_modules</code>, '
                '<code>.git</code>, <code>.env</code>, build artifacts.<br/>'
                '(4) Pin specific versions (<code>node:20.11-alpine</code>, not '
                '<code>node:latest</code>).<br/>'
                '(5) Use health checks (<code>HEALTHCHECK</code> instruction).<br/>'
                '(6) Limit container resources (<code>--memory</code>, <code>--cpus</code>).<br/>'
                '(7) Don\'t store secrets in images — use runtime env vars or secret managers.<br/>'
                '(8) Scan images for vulnerabilities (<code>docker scout</code>, Trivy, Snyk).')[0],

        h2('9. Your Quest: Containerize an App'),
        callout('boss', 'Containerize a Node.js application: (1) write a multi-stage Dockerfile; '
                '(2) create a <code>docker-compose.yml</code> with app + PostgreSQL + Redis; '
                '(3) use <code>.dockerignore</code>; (4) run as non-root user; (5) use health '
                'checks.')[0],
        callout('quest', '<b>QUEST COMPLETE: Containerization Mastery</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Environment Mastery  ·  '
                'Rank: A → A+  ·  New Title: "Container Master"<br/>'
                'Your apps now run anywhere. The next Gate awaits: Linux.')[0],

        *references([
            ('Docker Official Documentation', 'https://docs.docker.com/'),
            ('Dockerfile Reference', 'https://docs.docker.com/engine/reference/builder/'),
            ('Docker Compose Docs', 'https://docs.docker.com/compose/'),
            ('Docker Hub', 'https://hub.docker.com/'),
            ('Docker Best Practices', 'https://docs.docker.com/develop/dev-best-practices/'),
            ('Open Container Initiative (OCI)', 'https://opencontainers.org/'),
        ]),
        PageBreak(),
    ]


def chapter_12_linux():
    """12. Linux Fundamentals"""
    return [
        *chapter_header(12, 'Linux Fundamentals',
                        'Arc 3: Demon Slayer Corps', 'Rank: A → A+  ·  +150 XP',
                        'Terminal Mastery'),

        callout('system',
            '"Every great slayer masters the basics. Linux is the foundation of nearly every '
            'server, every cloud platform, every container. Master Linux, and you master the '
            'battlefield." — The System')[0],
        spacer(10),

        h2('1. The Foundation — Linux Unveiled'),
        body('Linux is an open-source kernel created by <b>Linus Torvalds</b> in 1991, when he '
             'was a 21-year-old student in Finland. Combined with GNU userspace tools (bash, gcc, '
             'coreutils), it forms the GNU/Linux operating system that powers most of the internet: '
             'AWS, Google, Azure, Android phones, embedded devices, and 96% of the top 1M public '
             'web servers. For developers, Linux fluency is non-negotiable.'),
        body('For developers who use macOS or Windows, the good news is that Linux is increasingly '
             'accessible without dual-booting. macOS shares a Unix heritage (Darwin/BSD), so most '
             'commands work natively. Windows offers WSL2 (Windows Subsystem for Linux), which '
             'runs a real Linux kernel alongside Windows. Docker Desktop on Mac/Windows uses a '
             'Linux VM internally. So even if your daily driver isn\'t Linux, learning Linux '
             'commands pays off every day.'),
        *data_table(
            ['Distribution', 'Best For', 'Package Manager'],
            [
                ['Ubuntu', 'Beginners, general use, most popular', 'apt'],
                ['Debian', 'Stability, servers', 'apt'],
                ['CentOS / RHEL / Rocky', 'Enterprise servers', 'yum / dnf'],
                ['Alpine', 'Docker containers (tiny: ~5MB)', 'apk'],
                ['Arch', 'Advanced users, customization', 'pacman'],
                ['Fedora', 'Cutting-edge features, Red Hat testing ground', 'dnf'],
            ],
            col_ratios=[0.30, 0.45, 0.25],
        ),

        h2('2. File System Navigation'),
        *code('''# Print working directory (where am I?)
pwd

# List files
ls                  # basic listing
ls -la              # detailed, including hidden files (-a) and long format (-l)
ls -lah             # human-readable file sizes
ls -lt              # sort by modification time

# Change directory
cd /home/user       # absolute path
cd ../..            # go up two levels
cd ~                # go to home directory
cd -                # go back to previous directory

# Find files
find / -name "*.conf" -type f         # all .conf files anywhere
find . -mtime -7                      # modified in last 7 days
find . -size +100M                    # larger than 100MB
find . -name "*.log" -delete          # delete matching files

# Locate files (faster than find, uses indexed database)
locate nginx.conf
updatedb    # rebuild the database''', 'bash'),

        h2('3. File Operations'),
        *code('''# Create
touch file.txt              # create empty file (or update timestamp)
mkdir -p path/to/dir        # create directories (with parents)

# Copy &amp; move
cp file.txt backup.txt
cp -r dir/ backup/          # recursive copy
mv file.txt newname.txt     # rename
mv file.txt /other/path/    # move

# Delete (USE WITH CAUTION — no trash can!)
rm file.txt
rm -rf directory/           # force-recursive delete (DANGER!)
rm -i file.txt              # interactive (prompts before delete)

# View content
cat file.txt                # full file
head -n 20 file.txt         # first 20 lines
tail -n 20 file.txt         # last 20 lines
tail -f /var/log/syslog     # follow (real-time updates)
less file.txt               # paginated view (q to quit, / to search)
wc -l file.txt              # count lines

# Search inside files
grep "error" /var/log/syslog
grep -r "TODO" .            # recursive
grep -i "error" file.txt    # case-insensitive
grep -n "function" file.js  # show line numbers''', 'bash'),

        h2('4. Permissions &amp; Ownership'),
        body('Linux file permissions are a tripartite system: read (r), write (w), execute (x), '
             'assigned to three categories: owner, group, others. Permissions are displayed as '
             '<code>-rwxr-xr-x</code> in <code>ls -l</code> output, and can be set numerically '
             '(e.g., <code>755</code>) or symbolically (e.g., <code>u+x</code>).'),
        *code('''# View permissions
ls -la
# -rw-r--r-- 1 user group 1024 Jan 1 file.txt
#  |rwx|rwx|rwx|
#   user group other

# Change permissions
chmod 755 script.sh          # rwxr-xr-x (user: rwx, group/other: r-x)
chmod +x script.sh           # add execute for everyone
chmod -R 644 ./uploads       # recursive (files rw-r--r--)
chmod u+x,g-w file.txt       # symbolic (user add execute, group remove write)

# Change ownership (requires sudo)
chown user:group file.txt
chown -R www-data:www-data /var/www

# Numerical permission values
# r = 4, w = 2, x = 1  (sum to set)
# 7 = rwx, 6 = rw-, 5 = r-x, 4 = r--, 0 = ---''', 'bash'),
        *data_table(
            ['Permission', 'Value', 'Meaning'],
            [
                ['r (read)', '4', 'View file contents / list directory'],
                ['w (write)', '2', 'Modify file / create-delete in directory'],
                ['x (execute)', '1', 'Run as program / enter directory'],
            ],
            col_ratios=[0.25, 0.15, 0.60],
        ),

        h2('5. Process Management'),
        *code('''# List processes
ps aux                       # all processes, full format
ps aux | grep node           # find specific process
pgrep -f "node server.js"    # get PID by name

# Monitor in real-time
top                          # built-in process monitor
htop                         # better version (install: apt install htop)

# Kill processes
kill PID                     # graceful (SIGTERM)
kill -9 PID                  # force kill (SIGKILL — no cleanup)
pkill node                   # kill by name
killall node                 # kill all processes named "node"

# Background processes
npm start &                  # run in background
jobs                         # list background jobs
fg %1                        # bring job 1 to foreground
bg %1                        # resume job 1 in background
nohup node server.js &       # keep running after logout
disown -h %1                 # detach from shell''', 'bash'),

        h2('6. Package Management'),
        *code('''# Ubuntu/Debian (apt)
sudo apt update             # refresh package list
sudo apt install nginx      # install
sudo apt remove nginx       # remove (keeps config)
sudo apt purge nginx        # remove + config
sudo apt upgrade            # upgrade all packages

# CentOS/RHEL/Rocky (dnf)
sudo dnf install nginx
sudo dnf remove nginx
sudo dnf upgrade

# Alpine (apk — used in Docker images)
apk add --no-cache nodejs npm
apk del nodejs

# Arch (pacman)
sudo pacman -S nginx
sudo pacman -R nginx

# Node.js packages (npm) — cross-platform
npm install -g typescript
npx create-vite my-app''', 'bash'),

        h2('7. Environment Variables &amp; Shell Config'),
        *code('''# View environment variables
env                          # all variables
echo $PATH                   # print specific variable
echo $HOME

# Set temporary variable (current shell only)
export NODE_ENV=production
export DATABASE_URL=postgres://localhost/mydb

# Set permanent (add to ~/.bashrc or ~/.zshrc)
echo 'export NODE_ENV=production' >> ~/.bashrc
source ~/.bashrc             # reload config in current shell

# Use in scripts
echo "Running in $NODE_ENV mode"
node -e "console.log(process.env.DATABASE_URL)"''', 'bash'),

        h2('8. Your Quest: Master the Terminal'),
        callout('boss', 'Master the terminal: (1) navigate the file system without a file manager; '
                '(2) create, copy, move, delete files from CLI; (3) set permissions correctly on '
                'a script; (4) find and kill a runaway process; (5) install software via package '
                'manager; (6) set environment variables permanently.')[0],
        callout('quest', '<b>QUEST COMPLETE: Linux Fundamentals</b><br/>'
                '+150 Developer XP  ·  Skill Unlocked: Terminal Mastery  ·  '
                'Rank: A → A+  ·  New Title: "Terminal Master"<br/>'
                'You now command the battlefield. The next Gate awaits: Networking.')[0],

        *references([
            ('Linux Journey (free course)', 'https://linuxjourney.com/'),
            ('The Linux Documentation Project', 'https://www.tldp.org/'),
            ('GNU Bash Manual', 'https://www.gnu.org/software/bash/manual/'),
            ('Ubuntu Documentation', 'https://help.ubuntu.com/'),
            ('Arch Wiki (excellent even for non-Arch users)', 'https://wiki.archlinux.org/'),
            ('Linux Command', 'https://linuxcommand.org/'),
        ]),
        PageBreak(),
    ]


def chapter_13_networking():
    """13. Networking"""
    return [
        *chapter_header(13, 'Networking',
                        'Arc 3: Demon Slayer Corps', 'Rank: A → A+  ·  +200 XP',
                        'Network Mastery'),

        callout('system',
            '"A slayer must understand the terrain. Networks are the terrain of the digital world. '
            'Master the protocols, and you command the flow of information." — The System')[0],
        spacer(10),

        h2('1. The Terrain — Networking Unveiled'),
        body('Computer networking is the practice of connecting computers to exchange data. The '
             'internet is the largest network in human history — a global mesh of interconnected '
             'networks running on the Internet Protocol Suite (TCP/IP). For web developers, '
             'understanding networking is essential: every API call, every DNS lookup, every TLS '
             'handshake, every WebSocket connection sits on top of these foundations.'),
        body('Modern web development hides most networking complexity behind abstractions — '
             '<code>fetch()</code>, <code>axios</code>, HTTP libraries. But when things break '
             '(slow page loads, CORS errors, certificate problems, dropped WebSocket connections), '
             'you need to understand the layers underneath to debug effectively. This chapter '
             'covers the essentials every full-stack developer should know.'),

        h2('2. OSI Model vs TCP/IP Model'),
        body('The <b>OSI Model</b> (Open Systems Interconnection) is a 7-layer theoretical '
             'framework for understanding networking. The <b>TCP/IP Model</b> is the practical '
             '4-layer model that the actual internet uses. Most networking discussions reference '
             'OSI layer numbers, so knowing both is useful.'),
        *data_table(
            ['OSI Layer', 'Name', 'TCP/IP Layer', 'Examples'],
            [
                ['7', 'Application', 'Application', 'HTTP, HTTPS, DNS, SMTP, FTP, SSH'],
                ['6', 'Presentation', 'Application', 'TLS/SSL, JPEG, JSON encoding'],
                ['5', 'Session', 'Application', 'Sockets, RPC, NetBIOS'],
                ['4', 'Transport', 'Transport', 'TCP, UDP, QUIC'],
                ['3', 'Network', 'Internet', 'IP (IPv4/IPv6), ICMP, routing'],
                ['2', 'Data Link', 'Link', 'Ethernet, Wi-Fi, MAC addresses, ARP'],
                ['1', 'Physical', 'Link', 'Cables, radio, fiber, bits on wire'],
            ],
            col_ratios=[0.10, 0.18, 0.18, 0.54],
        ),

        h2('3. HTTP/HTTPS'),
        body('HTTP (HyperText Transfer Protocol) is the protocol of the web. Every web page load, '
             'every API call, every video stream starts with HTTP. The current version is HTTP/3 '
             '(over QUIC, since 2021); HTTP/2 (since 2015) is widely deployed; HTTP/1.1 (1999) '
             'is still the baseline that everything falls back to.'),
        body('HTTPS is HTTP encrypted with TLS (Transport Layer Security, the successor to SSL). '
             'TLS provides confidentiality (eavesdroppers can\'t read the traffic), integrity '
             '(tampering is detected), and authentication (the server is who it claims to be, via '
             'certificates). Without HTTPS, your traffic is visible to anyone on the network path '
             '— ISPs, coffee shop Wi-Fi operators, governments. HTTPS is now mandatory for '
             'basically every website.'),
        *data_table(
            ['HTTP Method', 'Purpose', 'Safe', 'Idempotent'],
            [
                ['GET', 'Retrieve resource', 'Yes', 'Yes'],
                ['POST', 'Create resource / submit data', 'No', 'No'],
                ['PUT', 'Replace resource (full)', 'No', 'Yes'],
                ['PATCH', 'Partial update', 'No', 'No'],
                ['DELETE', 'Remove resource', 'No', 'Yes'],
                ['HEAD', 'Like GET but headers only', 'Yes', 'Yes'],
                ['OPTIONS', 'Describe communication options (CORS preflight)', 'Yes', 'Yes'],
            ],
            col_ratios=[0.18, 0.42, 0.15, 0.25],
        ),

        h2('4. TCP vs UDP'),
        body('<b>TCP</b> (Transmission Control Protocol) is reliable, ordered, connection-oriented. '
             'It guarantees data arrives in order, with retransmission of lost packets. Used for '
             'web (HTTP), email (SMTP), file transfer (FTP), database connections.'),
        body('<b>UDP</b> (User Datagram Protocol) is unreliable, unordered, connectionless. No '
             'guarantees — packets may be lost, duplicated, or arrive out of order. Used for DNS, '
             'video streaming, gaming, VoIP, where speed matters more than perfect reliability.'),
        *data_table(
            ['Aspect', 'TCP', 'UDP'],
            [
                ['Reliability', 'Reliable (retransmits lost packets)', 'Unreliable (best-effort)'],
                ['Ordering', 'Ordered delivery', 'No ordering guarantees'],
                ['Connection', 'Connection-oriented (handshake)', 'Connectionless'],
                ['Overhead', 'Higher (headers, ACKs, state)', 'Lower (8-byte header)'],
                ['Use cases', 'Web, email, file transfer, DB', 'DNS, video, gaming, VoIP'],
            ],
            col_ratios=[0.18, 0.41, 0.41],
        ),
        body('<b>QUIC</b> (Quick UDP Internet Connections, RFC 9000) is a modern transport '
             'protocol built on UDP, developed at Google and now the basis of HTTP/3. It combines '
             'TCP\'s reliability with TLS 1.3 encryption and eliminates head-of-line blocking. '
             'Major browsers and services (Google, Cloudflare, Facebook) support QUIC.'),

        h2('5. Ports'),
        body('A port is a 16-bit number (0-65535) that identifies a specific process or service '
             'on a host. When data arrives at an IP address, the port number tells the OS which '
             'process should receive it. Ports below 1024 are "well-known" and require root '
             'privileges to bind on Unix systems.'),
        *data_table(
            ['Port', 'Protocol', 'Service'],
            [
                ['20, 21', 'TCP', 'FTP (File Transfer Protocol)'],
                ['22', 'TCP', 'SSH (Secure Shell)'],
                ['25', 'TCP', 'SMTP (email submission)'],
                ['53', 'TCP/UDP', 'DNS (Domain Name System)'],
                ['80', 'TCP', 'HTTP (unencrypted web)'],
                ['123', 'UDP', 'NTP (Network Time Protocol)'],
                ['143, 993', 'TCP', 'IMAP (email retrieval, 993 = IMAPS)'],
                ['443', 'TCP', 'HTTPS (encrypted web)'],
                ['3306', 'TCP', 'MySQL / MariaDB'],
                ['5432', 'TCP', 'PostgreSQL'],
                ['6379', 'TCP', 'Redis'],
                ['8080', 'TCP', 'HTTP alternate (dev servers)'],
                ['27017', 'TCP', 'MongoDB'],
            ],
            col_ratios=[0.15, 0.20, 0.65],
        ),

        h2('6. SSH — Secure Shell'),
        body('SSH is a protocol for securely accessing remote machines over an untrusted network. '
             'It replaces older protocols like Telnet (which sent passwords in plain text). SSH '
             'uses public-key cryptography for authentication and symmetric cryptography for the '
             'session. Every developer should know how to SSH into a server and configure key-based '
             'auth (which is more secure and convenient than passwords).'),
        *code('''# Generate an SSH key pair (ED25519 is recommended in 2024)
ssh-keygen -t ed25519 -C "your_email@example.com"

# Copy your public key to a remote server (one-time setup)
ssh-copy-id user@remote-server.com

# Connect to a remote server
ssh user@remote-server.com
ssh -p 2222 user@remote-server.com   # non-default port

# Securely copy files
scp file.txt user@server:/path/to/destination
scp user@server:/var/log/syslog ./local.log

# Port forwarding (tunnel local port through SSH)
ssh -L 5432:localhost:5432 user@server
# Now localhost:5432 on your machine connects to server:5432

# SSH config file (~/.ssh/config) for shortcuts
Host myserver
  HostName server.example.com
  User deploy
  Port 2222
  IdentityFile ~/.ssh/id_ed25519''', 'bash'),

        h2('7. TLS/SSL'),
        body('TLS (Transport Layer Security) is the protocol that secures HTTPS, SMTPS, and many '
             'other protocols. SSL (Secure Sockets Layer) is the deprecated predecessor — the '
             'terms are still used interchangeably but TLS is correct. The current version is '
             'TLS 1.3 (RFC 8446, 2018), which simplified the handshake and removed weak crypto.'),
        body('TLS provides three guarantees: <b>confidentiality</b> (encryption prevents '
             'eavesdropping), <b>integrity</b> (MAC detects tampering), and <b>authentication</b> '
             '(certificates prove server identity). <b>Let\'s Encrypt</b> (launched 2015) provides '
             'free TLS certificates, removing the cost excuse for not having HTTPS. Tools like '
             '<code>certbot</code> automate issuance and renewal.'),

        h2('8. WebSockets'),
        body('HTTP is request-response: the client asks, the server answers, the connection '
             'closes. <b>WebSockets</b> (RFC 6455, 2011) provide a persistent, bidirectional '
             'connection — either side can send messages at any time. This enables real-time '
             'applications: chat, multiplayer games, live dashboards, collaborative editing, push '
             'notifications.'),
        *code('''// Browser: create WebSocket connection
const ws = new WebSocket("wss://example.com/chat");

ws.onopen = () => {
  console.log("Connected!");
  ws.send("Hello, server!");
};

ws.onmessage = (event) => {
  console.log("Received:", event.data);
};

ws.onerror = (err) => {
  console.error("WebSocket error:", err);
};

ws.onclose = () => {
  console.log("Disconnected");
};''', 'javascript'),

        h2('9. Your Quest: Network Mastery'),
        callout('boss', 'Verify your network understanding: (1) explain the OSI model layers; '
                '(2) trace an HTTP request through the layers; (3) configure SSH key-based auth; '
                '(4) set up a TLS certificate with Let\'s Encrypt; (5) build a real-time chat app '
                'with WebSockets.')[0],
        callout('quest', '<b>QUEST COMPLETE: Networking Mastery</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Network Mastery  ·  '
                'Rank: A → A+  ·  New Title: "Network Master"<br/>'
                'You now command the flow of information. The next Gate awaits: DNS &amp; CDN.')[0],

        *references([
            ('MDN HTTP Guide', 'https://developer.mozilla.org/en-US/docs/Web/HTTP'),
            ('RFC 9000 — QUIC', 'https://www.rfc-editor.org/rfc/rfc9000'),
            ('RFC 8446 — TLS 1.3', 'https://www.rfc-editor.org/rfc/rfc8446'),
            ('Let\'s Encrypt', 'https://letsencrypt.org/'),
            ('SSH Academy', 'https://www.ssh.com/academy/ssh'),
            ('Cloudflare Learning — Networking', 'https://www.cloudflare.com/learning/network-layer/'),
        ]),
        PageBreak(),
    ]


def chapter_14_dns_cdn():
    """14. DNS & CDN"""
    return [
        *chapter_header(14, 'DNS &amp; CDN',
                        'Arc 3: Demon Slayer Corps', 'Rank: A → A+  ·  +150 XP',
                        'Domain Mastery'),

        callout('system',
            '"Before a battle begins, you must know where the enemy is. DNS tells your browser '
            'where to find the server. CDN brings the battle closer to the user. Master both, and '
            'your site loads instantly anywhere on Earth." — The System')[0],
        spacer(10),

        h2('1. The Map — DNS &amp; CDN Unveiled'),
        body('<b>DNS</b> (Domain Name System) is the phonebook of the internet. It translates '
             'human-readable domain names (example.com) into IP addresses (93.184.216.34 or '
             '2606:2800:220:1:248:1893:25c8:1946). Without DNS, you\'d need to memorize IP '
             'addresses for every website. The system was invented in 1983 by Paul Mockapetris '
             'and is one of the oldest protocols still in daily use.'),
        body('A <b>CDN</b> (Content Delivery Network) is a geographically distributed network of '
             'servers that caches and serves web content close to end users. When a user in Tokyo '
             'requests your site hosted in Virginia, the CDN serves cached content from a Tokyo '
             'edge server, reducing latency from ~200ms to ~10ms. Major CDNs include Cloudflare, '
             'Fastly, AWS CloudFront, Google Cloud CDN, and Akamai.'),

        h2('2. DNS Resolution'),
        body('When you type <code>example.com</code> into your browser, a complex multi-step '
             'lookup happens behind the scenes. Understanding this flow helps debug DNS issues '
             'and design performant DNS configurations.'),
        *data_table(
            ['Step', 'What Happens', 'Typical Time'],
            [
                ['1', 'Browser checks its DNS cache', '<1ms (cache hit) or 0 (miss)'],
                ['2', 'OS resolver cache checked', '<1ms'],
                ['3', 'Recursive resolver (ISP or 8.8.8.8) queried', '5-50ms'],
                ['4', 'Root nameserver queried', '10-100ms'],
                ['5', 'TLD nameserver (.com) queried', '10-100ms'],
                ['6', 'Authoritative nameserver queried', '10-100ms'],
                ['7', 'IP address returned to browser', '—'],
                ['8', 'Browser connects to web server', '10-200ms RTT'],
            ],
            col_ratios=[0.08, 0.62, 0.30],
        ),

        h2('3. DNS Record Types'),
        *data_table(
            ['Record', 'Purpose', 'Example'],
            [
                ['A', 'Maps domain to IPv4 address', '<code>example.com. A 93.184.216.34</code>'],
                ['AAAA', 'Maps domain to IPv6 address', '<code>example.com. AAAA 2606:2800:220:1:248:1893:25c8:1946</code>'],
                ['CNAME', 'Alias from one domain to another', '<code>www CNAME example.com.</code>'],
                ['MX', 'Mail exchange (email servers)', '<code>example.com. MX 10 mail.example.com.</code>'],
                ['TXT', 'Arbitrary text (SPF, DKIM, verification)', '<code>example.com. TXT "v=spf1 include:_spf.google.com ~all"</code>'],
                ['NS', 'Nameservers authoritative for domain', '<code>example.com. NS ns1.cloudflare.com.</code>'],
                ['SOA', 'Start of Authority (admin info)', '<code>example.com. IN SOA ns1... admin... (</code>'],
                ['SRV', 'Service records (specific ports)', '<code>_xmpp-server._tcp SRV 5 0 5269 jabber.example.com.</code>'],
                ['CAA', 'Certificate Authority Authorization', '<code>example.com. CAA 0 issue "letsencrypt.org"</code>'],
            ],
            col_ratios=[0.10, 0.40, 0.50],
        ),
        *code('''# Query DNS records from the command line
dig example.com                # A record
dig example.com AAAA           # IPv6
dig @8.8.8.8 example.com       # use Google's DNS
dig example.com MX             # mail servers
dig example.com TXT            # TXT records
dig example.com ANY            # all records (often blocked)

# Simpler tool
nslookup example.com
host example.com

# Check propagation across the world
# Use online tools: whatsmydns.net, dnschecker.org''', 'bash'),

        h2('4. TTL (Time To Live)'),
        body('Every DNS record has a <b>TTL</b> — the number of seconds the record should be '
             'cached by resolvers before re-querying. Long TTLs (1 hour to 1 day) reduce DNS '
             'load and speed up lookups but make changes slow to propagate. Short TTLs (60-300 '
             'seconds) enable fast DNS changes (useful for failover) but increase query volume. '
             'For most production records, 3600 seconds (1 hour) is a good default.'),

        h2('5. CDN — How It Works'),
        body('A CDN works by caching your content at edge servers around the world. When a user '
             'requests content, the CDN routes them to the nearest edge server (using anycast '
             'routing and GeoDNS). If the content is cached, it\'s served directly from the edge. '
             'If not, the edge server fetches it from the origin server, caches it, and serves '
             'future requests from cache.'),
        *data_table(
            ['CDN Feature', 'Benefit'],
            [
                ['Edge locations worldwide', 'Lower latency for global users'],
                ['Caching static assets', 'Reduced origin load, faster page loads'],
                ['DDoS protection', 'Absorbs volumetric attacks at edge'],
                ['WAF (Web Application Firewall)', 'Blocks SQL injection, XSS, common attacks'],
                ['TLS termination at edge', 'Faster TLS handshake, simpler origin config'],
                ['Image optimization', 'Resize, compress, convert to WebP/AVIF on the fly'],
                ['Video streaming', 'HLS/DASH delivery, adaptive bitrate'],
                ['Edge compute (Workers/Lambda@Edge)', 'Run code close to users'],
            ],
            col_ratios=[0.40, 0.60],
        ),

        h2('6. CDN Caching Strategies'),
        body('Different content types need different caching strategies. Static assets (CSS, JS, '
             'images with hashed filenames) can be cached aggressively; dynamic content (API '
             'responses, user dashboards) needs no caching or short TTLs.'),
        *data_table(
            ['Content Type', 'Cache TTL', 'Strategy'],
            [
                ['Static assets (with hash)', '1 year', 'Immutable, cache forever'],
                ['HTML pages (SSG)', '5 min - 1 hour', 'Revalidate periodically'],
                ['HTML pages (SSR)', 'No cache or 60s', 'Always fresh'],
                ['API responses (read)', 'Varies by data', 'Cache public data, never private'],
                ['API responses (write)', 'No cache', 'POST/PUT/DELETE never cached'],
                ['Images / videos', '1 year', 'Long-lived, content-addressable'],
            ],
            col_ratios=[0.30, 0.25, 0.45],
        ),

        h2('7. CDN Providers'),
        *data_table(
            ['Provider', 'Best For', 'Notable Feature'],
            [
                ['Cloudflare', 'General purpose, free tier', 'Free tier with unlimited bandwidth'],
                ['Fastly', 'Real-time purging, dev-friendly', 'Instant cache purge (<150ms)'],
                ['AWS CloudFront', 'AWS-native apps', 'Tight integration with S3, Lambda@Edge'],
                ['Google Cloud CDN', 'GCP-native apps', 'Integration with GCP load balancers'],
                ['Akamai', 'Enterprise, very large scale', 'Massive global footprint, enterprise SLAs'],
                ['Vercel Edge Network', 'Next.js apps', 'Built into Vercel deployment'],
                ['Bunny.net', 'Cost-effective, easy to use', 'Pay-as-you-go, simple pricing'],
            ],
            col_ratios=[0.22, 0.30, 0.48],
        ),

        h2('8. DNS Providers'),
        body('DNS hosting is often bundled with CDN (Cloudflare provides both) but can be '
             'separate. Consider latency, uptime SLA, API access for automation, and pricing '
             'when choosing.'),
        *data_table(
            ['Provider', 'Type', 'Notable Feature'],
            [
                ['Cloudflare DNS', 'Free + Paid', 'Fastest public DNS resolver, free tier'],
                ['AWS Route 53', 'Paid', 'Health checks, routing policies, AWS integration'],
                ['Google Cloud DNS', 'Paid', 'GCP integration, anycast'],
                ['DNSimple', 'Paid', 'Developer-friendly API, simple pricing'],
                ['Namecheap', 'Paid (with domains)', 'Cheap domain registration + DNS'],
                ['NS1 (IBM)', 'Paid', 'Advanced routing, filtering, geo-steering'],
            ],
            col_ratios=[0.25, 0.20, 0.55],
        ),

        h2('9. Your Quest: Configure DNS &amp; CDN'),
        callout('boss', 'Configure DNS and CDN for a real domain: (1) register a domain; '
                '(2) point NS records to Cloudflare; (3) configure A/AAAA/CNAME records; '
                '(4) enable Cloudflare CDN with appropriate cache rules; (5) set up TLS via '
                'Let\'s Encrypt or Cloudflare edge certificates; (6) verify with <code>dig</code> '
                'and online tools.')[0],
        callout('quest', '<b>QUEST COMPLETE: DNS &amp; CDN Mastery</b><br/>'
                '+150 Developer XP  ·  Skill Unlocked: Domain Mastery  ·  '
                'Rank: A → A+  ·  New Title: "Domain Master"<br/>'
                'Your site now loads fast everywhere. The next Gate awaits: Hosting &amp; Deployment.')[0],

        *references([
            ('Cloudflare Learning — DNS', 'https://www.cloudflare.com/learning/dns/what-is-dns/'),
            ('MDN HTTP Caching', 'https://developer.mozilla.org/en-US/docs/Web/HTTP/Caching'),
            ('AWS Route 53 Docs', 'https://docs.aws.amazon.com/Route53/'),
            ('Cloudflare DNS Docs', 'https://developers.cloudflare.com/dns/'),
            ('DNS Records Reference', 'https://en.wikipedia.org/wiki/List_of_DNS_record_types'),
            ('whatsmydns.net (propagation checker)', 'https://whatsmydns.net/'),
        ]),
        PageBreak(),
    ]


def chapter_15_hosting():
    """15. Hosting & Deployment"""
    return [
        *chapter_header(15, 'Hosting &amp; Deployment',
                        'Arc 3: Demon Slayer Corps', 'Rank: A → A+  ·  +150 XP',
                        'Deployment Mastery'),

        callout('system',
            '"A weapon unused is no weapon at all. Code undeployed is no code at all. Deployment '
            'is the act that makes your work real — visible, useful, alive." — The System')[0],
        spacer(10),

        h2('1. The Battlefield — Hosting Unveiled'),
        body('Hosting is where your application lives. Deployment is the process of getting it '
             'there. The landscape of hosting options has exploded in the past decade — from raw '
             'VPS providers to managed PaaS platforms to edge networks to serverless functions. '
             'Choosing the right hosting depends on your app\'s needs: traffic, latency '
             'sensitivity, cost, team size, and operational expertise.'),
        body('For most modern web applications, the sweet spot is a <b>PaaS</b> (Platform as a '
             'Service) like Vercel, Railway, or Render. These platforms handle deployment, TLS, '
             'CDN, scaling, and observability for you, letting you focus on application code. For '
             'apps with unusual requirements (high compliance, specific networking, extreme '
             'cost optimization), self-hosting on AWS/GCP/Azure with Kubernetes gives more '
             'control at the cost of significant operational burden.'),

        h2('2. Hosting Tiers'),
        *data_table(
            ['Tier', 'Examples', 'Best For', 'Ops Burden'],
            [
                ['Static hosting', 'GitHub Pages, Cloudflare Pages, Netlify', 'Blogs, docs, SPAs', 'Minimal'],
                ['PaaS (managed)', 'Vercel, Railway, Render, Heroku', 'Web apps, APIs, full-stack', 'Low'],
                ['Container PaaS', 'Fly.io, Railway (Docker), Google Cloud Run', 'Dockerized apps', 'Low'],
                ['VPS / IaaS', 'DigitalOcean, AWS EC2, Linode, Hetzner', 'Custom setups, control', 'Medium-High'],
                ['Kubernetes', 'EKS, GKE, AKS, self-hosted', 'Microservices at scale', 'High'],
                ['Serverless', 'AWS Lambda, Cloudflare Workers, Vercel Functions', 'Event-driven, sporadic traffic', 'Very low'],
            ],
            col_ratios=[0.18, 0.32, 0.32, 0.18],
        ),

        h2('3. Vercel — The Next.js Home'),
        body('Vercel is the company behind Next.js and the leading deployment platform for '
             'frontend/full-stack JavaScript apps. Connect your GitHub repo, push to main, and '
             'Vercel auto-deploys with preview URLs for each PR. Vercel handles TLS, CDN, image '
             'optimization, edge functions, and analytics out of the box.'),
        *code('''# Install Vercel CLI
npm i -g vercel

# Deploy (interactive — links to Vercel project)
vercel

# Deploy to production
vercel --prod

# Or just connect your GitHub repo in the Vercel dashboard
# and every push to main auto-deploys. Pull requests get
# preview URLs automatically.''', 'bash'),

        h2('4. Railway &amp; Render — General-Purpose PaaS'),
        body('Railway and Render are PaaS platforms that support any language and any Docker '
             'image. They\'re great for backends, databases, workers, and full-stack apps that '
             'don\'t fit Vercel\'s Next.js-centric model. Both offer generous free tiers and '
             'simple deployment from GitHub.'),
        *code('''# Railway — deploy from GitHub or CLI
npm i -g @railway/cli
railway login
railway init       # link to a Railway project
railway up         # deploy

# Render — connect GitHub repo via dashboard
# Define services in render.yaml:
services:
  - type: web
    name: my-api
    env: node
    buildCommand: npm install
    startCommand: npm start
    envVars:
      - key: NODE_ENV
        value: production
      - key: DATABASE_URL
        sync: false  # set manually''', 'yaml'),

        h2('5. Fly.io — Containers at the Edge'),
        body('Fly.io is a container platform that runs Dockerized apps in multiple regions '
             'worldwide, close to users. It\'s excellent for full-stack apps that need a backend '
             'in specific regions, or for databases that need to be near the application servers. '
             'Pricing is per-second with generous free allowances.'),
        *code('''# Install flyctl CLI
curl -L https://fly.io/install.sh | sh

# Launch a new app (interactive — picks region, deploys)
fly launch

# Deploy updates
fly deploy

# Open the app in your browser
fly open

# SSH into the running machine
fly ssh console

# Scale to multiple regions
fly scale count 3 --region iad,sea,syd''', 'bash'),

        h2('6. AWS / GCP / Azure — The Hyperscalers'),
        body('The big three cloud providers offer every service imaginable but come with '
             'significant complexity. For most small-to-medium apps, they\'re overkill. For '
             'enterprise apps with strict compliance, complex networking, or massive scale, '
             'they\'re the right choice. The learning curve is steep but the flexibility is '
             'unmatched.'),
        *data_table(
            ['Service', 'AWS', 'GCP', 'Azure'],
            [
                ['Compute (VM)', 'EC2', 'Compute Engine', 'Virtual Machines'],
                ['Containers', 'ECS / EKS / Fargate', 'Cloud Run / GKE', 'Container Apps / AKS'],
                ['Serverless', 'Lambda', 'Cloud Functions', 'Azure Functions'],
                ['Object storage', 'S3', 'Cloud Storage', 'Blob Storage'],
                ['SQL DB', 'RDS', 'Cloud SQL', 'Azure SQL'],
                ['NoSQL DB', 'DynamoDB', 'Firestore', 'Cosmos DB'],
                ['CDN', 'CloudFront', 'Cloud CDN', 'Azure CDN'],
                ['DNS', 'Route 53', 'Cloud DNS', 'Azure DNS'],
                ['TLS certs', 'ACM', 'Certificate Manager', 'App Service Certificates'],
            ],
            col_ratios=[0.25, 0.25, 0.25, 0.25],
        ),

        h2('7. Environment Variables &amp; Secrets'),
        body('Configuration that varies between environments (development, staging, production) '
             'should live in <b>environment variables</b>, never in source code. Use '
             '<code>.env</code> files for local development (added to <code>.gitignore</code>!), '
             'and platform-specific secret management for production (Vercel env vars, AWS '
             'Secrets Manager, Doppler, Infisical).'),
        *code('''# .env file (LOCAL ONLY — never commit!)
NODE_ENV=development
PORT=3000
DATABASE_URL=postgres://user:pass@localhost:5432/mydb
JWT_SECRET=local-dev-secret-not-for-prod

# .env.example (committed to repo as documentation)
NODE_ENV=
PORT=
DATABASE_URL=
JWT_SECRET=

# .gitignore MUST include:
.env
.env.local
.env.production

# Load env vars in Node.js (using dotenv)
import "dotenv/config";
console.log(process.env.DATABASE_URL);''', 'bash'),
        callout('boss', '<b>SECRETS RULES:</b> (1) Never commit <code>.env</code> files. '
                '(2) Use different secrets for dev/staging/production. (3) Rotate secrets '
                'periodically. (4) Use a secret manager (Doppler, AWS Secrets Manager, '
                'HashiCorp Vault) for production. (5) Audit for leaked secrets with '
                '<code>git-secrets</code> or GitHub Secret Scanning.')[0],

        h2('8. CI/CD Deployment Pipelines'),
        body('Modern deployment is automated through CI/CD pipelines (GitHub Actions, GitLab CI, '
             'CircleCI). When you push to main, the pipeline runs tests, builds the artifact, and '
             'deploys to staging or production. Manual deployments are a smell — every deploy '
             'should be reproducible from a commit hash.'),
        *code('''# .github/workflows/deploy.yml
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
        run: npx vercel --prod --token=${{ secrets.VERCEL_TOKEN }}
        env:
          VERCEL_PROJECT_ID: ${{ secrets.VERCEL_PROJECT_ID }}
          VERCEL_ORG_ID: ${{ secrets.VERCEL_ORG_ID }}''', 'yaml'),

        h2('9. Your Quest: Deploy a Full-Stack App'),
        callout('boss', 'Deploy a full-stack app: (1) choose a hosting platform appropriate to '
                'your app; (2) configure environment variables via the platform\'s dashboard or '
                'CLI; (3) set up a CI/CD pipeline to auto-deploy on push to main; (4) configure '
                'a custom domain with TLS; (5) verify deployment with monitoring.')[0],
        callout('quest', '<b>QUEST COMPLETE: Hosting &amp; Deployment Mastery</b><br/>'
                '+150 Developer XP  ·  Skill Unlocked: Deployment Mastery  ·  '
                'Rank: A → A+  ·  New Title: "Deployment Master"<br/>'
                'Your apps are now live. The next Gate awaits: Shell Scripting.')[0],

        *references([
            ('Vercel Documentation', 'https://vercel.com/docs'),
            ('Railway Documentation', 'https://docs.railway.app/'),
            ('Render Documentation', 'https://render.com/docs'),
            ('Fly.io Documentation', 'https://fly.io/docs/'),
            ('AWS Documentation', 'https://docs.aws.amazon.com/'),
            ('Google Cloud Documentation', 'https://cloud.google.com/docs'),
            ('Microsoft Azure Documentation', 'https://learn.microsoft.com/azure/'),
        ]),
        PageBreak(),
    ]


def chapter_16_shell():
    """16. Shell Scripting"""
    return [
        *chapter_header(16, 'Shell Scripting',
                        'Arc 3: Demon Slayer Corps', 'Rank: A → A+  ·  +150 XP',
                        'Automation Mastery'),

        callout('system',
            '"Repetition is the enemy of progress. Shell scripts turn hours of manual work into '
            'seconds of automation. The slayer who automates wins a thousand battles while others '
            'fight one." — The System')[0],
        spacer(10),

        h2('1. The Spellbook — Shell Scripting Unveiled'),
        body('A shell script is a text file containing a sequence of shell commands that execute '
             'as if typed at the terminal. Shell scripting is the original automation tool — '
             'predating Python, JavaScript, and every modern scripting language. Despite its age '
             'and quirks, it remains essential for system administration, CI/CD pipelines, dev '
             'tooling, and quick automation tasks.'),
        body('The most common shell is <b>bash</b> (Bourne Again Shell), the default on most '
             'Linux distros and macOS (until Catalina, which switched to zsh). Other popular '
             'shells include <b>zsh</b> (default on macOS since 2019), <b>fish</b> (friendly, '
             'interactive), and <b>PowerShell</b> (Windows). For portable scripts, target POSIX '
             '<code>sh</code>; for richer features, target bash explicitly.'),

        h2('2. Shebang &amp; Basic Structure'),
        *code('''#!/usr/bin/env bash
# Shebang line — must be the FIRST line
# Tells the OS which interpreter to use
# /usr/bin/env bash is more portable than /bin/bash

set -euo pipefail
# set -e: exit on any error
# set -u: error on undefined variable
# set -o pipefail: pipeline fails if any command fails
# (These three together are called "bash strict mode")

# Variables (no spaces around =)
NAME="Sung Jin-Woo"
LEVEL=99
RANK="S"

# Use variables with $ prefix
echo "Hunter: $NAME"
echo "Level: $LEVEL, Rank: $RANK"

# Make script executable
# chmod +x script.sh
# ./script.sh
# Or run with bash directly:
# bash script.sh''', 'bash'),

        h2('3. Variables &amp; User Input'),
        *code('''# Variable assignment (NO spaces around =)
name="Jin-Woo"
age=25
is_hunter=true

# Read user input
echo "What is your name?"
read username
echo "Hello, $username!"

# Read with prompt and timeout
read -p "Enter password: " -t 30 -s password
echo ""
echo "Password received (length: ${#password})"

# Command substitution
current_date=$(date +%Y-%m-%d)
file_count=$(ls | wc -l)
echo "Today is $current_date, you have $file_count files"

# Default values
DATABASE_URL=${DATABASE_URL:-"postgres://localhost/dev"}
echo "Using DB: $DATABASE_URL"''', 'bash'),

        h2('4. Conditionals'),
        *code('''# If-elif-else
if [ "$RANK" = "S" ]; then
  echo "Elite hunter!"
elif [ "$RANK" = "A" ]; then
  echo "Strong hunter."
elif [ "$RANK" = "B" ]; then
  echo "Capable hunter."
else
  echo "Keep training."
fi

# Modern bash uses [[ ]] instead of [ ]
# It supports regex matching and is safer with empty vars
if [[ $level -ge 90 ]]; then
  echo "Elite"
elif [[ $level -ge 50 ]]; then
  echo "Veteran"
else
  echo "Rookie"
fi

# File tests
if [[ -f "/etc/nginx/nginx.conf" ]]; then
  echo "Nginx config exists"
fi
if [[ -d "/var/log" ]]; then
  echo "Log directory exists"
fi

# String tests
if [[ "$name" == "Jin-Woo" ]]; then
  echo "Welcome, Shadow Monarch"
fi

# Case statement (cleaner than many elif)
case "$RANK" in
  S|A) echo "Top hunter" ;;
  B|C) echo "Mid hunter" ;;
  D|E|F) echo "Rookie" ;;
  *) echo "Unknown rank" ;;
esac''', 'bash'),

        h2('5. Loops'),
        *code('''# For loop — iterate over list
for hunter in "Jin-Woo" "Cha-Hae-In" "Thomas-Andre"; do
  echo "Hunter: $hunter"
done

# For loop — iterate over range
for i in {1..5}; do
  echo "Iteration $i"
done

# For loop — C-style
for ((i=0; i<10; i++)); do
  echo "Number: $i"
done

# For loop — iterate over files
for file in *.txt; do
  echo "Processing $file"
  # wc -l "$file"
done

# While loop
count=0
while [[ $count -lt 5 ]]; do
  echo "Count: $count"
  ((count++))
done

# Until loop (opposite of while)
until [[ -f /tmp/ready ]]; do
  echo "Waiting for /tmp/ready..."
  sleep 1
done

# Read file line by line
while IFS= read -r line; do
  echo "Line: $line"
done < input.txt''', 'bash'),

        h2('6. Functions'),
        *code('''# Define a function
greet() {
  local name=$1      # local scope
  echo "Hello, $name!"
}

# Call it
greet "Jin-Woo"
greet "Shadow Monarch"

# Function with return value (via stdout)
calculate_xp() {
  local level=$1
  echo $((level * 100))
}

xp=$(calculate_xp 99)
echo "XP: $xp"   # 9900

# Function with exit code (for error handling)
check_rank() {
  local rank=$1
  if [[ "$rank" =~ ^[A-F]$ ]]; then
    return 0  # success
  else
    return 1  # failure
  fi
}

if check_rank "S"; then
  echo "Valid rank"
else
  echo "Invalid rank"
fi''', 'bash'),

        h2('7. Pipes &amp; Redirection'),
        *code('''# Redirection — output to file
echo "log entry" > log.txt          # overwrite
echo "another entry" >> log.txt     # append

# Redirection — input from file
while read line; do
  echo "Read: $line"
done < input.txt

# Standard error to file
command 2> error.log
# Both stdout and stderr to same file
command > all.log 2>&1
command &> all.log   # bash shortcut

# Pipes — chain commands
ls -la | grep ".txt"
cat log.txt | grep "ERROR" | wc -l
ps aux | sort -k 4 -r | head -n 10

# Process substitution (compare outputs)
diff <(ls dir1) <(ls dir2)

# Tee — write to file AND stdout
echo "important" | tee log.txt
echo "more" | tee -a log.txt   # append''', 'bash'),

        h2('8. Cron Jobs — Scheduled Tasks'),
        body('<b>cron</b> is the Linux scheduler — it runs commands at specified times. Each '
             'user has a crontab (cron table) listing their scheduled jobs. Cron is essential '
             'for backups, log rotation, periodic sync, monitoring checks, and any task that '
             'must run on a schedule.'),
        *code('''# Edit your crontab
crontab -e

# View your crontab
crontab -l

# Cron format:
# minute hour day-of-month month day-of-week command
# * means "every"
#
# Examples:
# Run every day at 2 AM
0 2 * * * /home/user/backup.sh

# Run every 15 minutes
*/15 * * * * /home/user/health-check.sh

# Run every Monday at 9 AM
0 9 * * 1 /home/user/weekly-report.sh

# Run on the 1st of every month at midnight
0 0 1 * * /home/user/monthly-task.sh

# Useful online tool: https://crontab.guru/
# (translates cron expressions to human-readable descriptions)''', 'bash'),
        callout('tip', 'Use <code>crontab.guru</code> to build and verify cron expressions. '
                'Common gotchas: cron uses the system timezone (usually UTC on servers), paths '
                'are minimal (use absolute paths), and environment is sparse (set PATH '
                'explicitly if needed).')[0],

        h2('9. Exit Codes'),
        body('Every command returns an exit code: 0 for success, 1-255 for various failures. '
             'Scripts should propagate exit codes correctly so calling processes (like CI '
             'pipelines) can detect failures.'),
        *code('''# Check exit code of last command
ls /nonexistent
echo "Exit code: $?"   # non-zero (failure)

# Use exit codes in conditions
if grep -q "error" /var/log/syslog; then
  echo "Error found"
fi

# Combine commands with && and ||
mkdir -p /tmp/test && cd /tmp/test     # run second only if first succeeds
cd /nonexistent || echo "Directory doesn't exist"  # run second only if first fails

# Exit script with specific code
if [[ -z "$API_KEY" ]]; then
  echo "ERROR: API_KEY not set" >&2
  exit 1
fi
echo "All good"
exit 0''', 'bash'),

        h2('10. Your Quest: Automate a Task'),
        callout('boss', 'Write a shell script that: (1) backs up a directory to a timestamped '
                'archive; (2) rotates old backups (keep last 7); (3) logs results; (4) sends '
                'an alert email on failure; (5) is scheduled via cron to run daily.')[0],
        callout('quest', '<b>QUEST COMPLETE: Shell Scripting Mastery</b><br/>'
                '+150 Developer XP  ·  Skill Unlocked: Automation Mastery  ·  '
                'Rank: A → A+  ·  New Title: "Automation Master"<br/>'
                'Your scripts now do the work of ten developers. The next Gate awaits: Cloudflare.')[0],

        *references([
            ('GNU Bash Manual', 'https://www.gnu.org/software/bash/manual/'),
            ('ShellCheck (linter)', 'https://www.shellcheck.net/'),
            ('Bash Hackers Wiki', 'https://wiki.bash-hackers.org/'),
            ('Crontab Guru', 'https://crontab.guru/'),
            ('Learn Shell (interactive)', 'https://www.learnshell.org/'),
            ('Awesome Shell (curated list)', 'https://github.com/alebcay/awesome-shell'),
        ]),
        PageBreak(),
    ]


def chapter_17_cloudflare():
    """17. Cloudflare"""
    return [
        *chapter_header(17, 'Cloudflare',
                        'Arc 3: Demon Slayer Corps', 'Rank: A → A+  ·  +150 XP',
                        'Edge Mastery'),

        callout('system',
            '"The edge of the network is the new battlefield. Cloudflare gives you power at the '
            'edge — DNS, CDN, compute, storage, security — all closer to your users than ever." '
            '— The System')[0],
        spacer(10),

        h2('1. The Edge — Cloudflare Unveiled'),
        body('Cloudflare is one of the largest networks in the world, operating in 320+ cities '
             'across 100+ countries. Founded in 2009 by Matthew Prince, Michelle Zatlyn, and '
             'Lee Holloway, Cloudflare started as a CDN/DDoS protection service and has evolved '
             'into a full edge computing platform. They route ~20% of all internet traffic through '
             'their network.'),
        body('What makes Cloudflare unique is the breadth of services offered at the network edge: '
             'DNS, CDN, WAF, DDoS protection, Workers (serverless compute), R2 (S3-compatible '
             'storage with no egress fees), D1 (SQLite at the edge), KV (key-value store), '
             'Turnstile (CAPTCHA alternative), Stream (video), Pages (static hosting), and more. '
             'For many small-to-medium apps, Cloudflare can replace AWS entirely at a fraction of '
             'the cost.'),

        h2('2. Cloudflare Services Overview'),
        *data_table(
            ['Service', 'Purpose', 'Pricing Model'],
            [
                ['DNS', 'Authoritative DNS resolution', 'Free (unlimited)'],
                ['CDN', 'Cache static content at edge', 'Free (unlimited bandwidth)'],
                ['WAF', 'Web Application Firewall', 'Pro plan ($20/mo)'],
                ['DDoS Protection', 'Mitigate volumetric attacks', 'Free (all plans)'],
                ['Workers', 'Serverless compute at edge', 'Free 100k req/day, then $5/mo for 10M'],
                ['Pages', 'Static site hosting + CI/CD', 'Free (500 builds/mo)'],
                ['R2', 'S3-compatible object storage', '$0.015/GB/mo, NO egress fees'],
                ['D1', 'SQLite database at edge', 'Free 5GB, then $0.75/GB'],
                ['KV', 'Key-value store, eventually consistent', 'Free 100k reads/day'],
                ['Queues', 'Message queues for Workers', 'Free 100k ops/day'],
                ['Turnstile', 'CAPTCHA alternative (invisible)', 'Free'],
                ['Stream', 'Video hosting + transcoding', '$5/1000 min stored, $1/1000 min delivered'],
                ['Zero Trust', 'VPN replacement, app access', 'Free for 50 users'],
            ],
            col_ratios=[0.18, 0.50, 0.32],
        ),

        h2('3. Cloudflare DNS'),
        body('Cloudflare DNS is one of the fastest public DNS resolvers in the world (1.1.1.1) and '
             'a leading authoritative DNS provider. The free tier includes unlimited DNS records, '
             'API access, and DNSSEC. To use Cloudflare DNS, point your domain\'s nameservers to '
             'Cloudflare (e.g., <code>ns1.cloudflare.com</code>).'),
        *code('''# Manage DNS via Wrangler CLI
npm i -g wrangler
wrangler login

# List DNS records
wrangler dns list example.com

# Create A record
wrangler dns create example.com --type A --name api --content 1.2.3.4

# Create CNAME
wrangler dns create example.com --type CNAME --name www \\
  --content example.net

# Or via the Cloudflare API directly
curl -X POST "https://api.cloudflare.com/client/v4/zones/$ZONE_ID/dns_records" \\
  -H "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \\
  -H "Content-Type: application/json" \\
  --data '{
    "type": "A",
    "name": "api.example.com",
    "content": "1.2.3.4",
    "ttl": 3600,
    "proxied": true
  }' ''', 'bash'),

        h2('4. Cloudflare Workers — Edge Compute'),
        body('Cloudflare Workers run JavaScript/TypeScript (and WASM) at the edge — your code '
             'executes in 300+ locations worldwide, milliseconds from users. Workers use the '
             'V8 isolates runtime (same as Chrome and Node.js), so they start in &lt;5ms and '
             'scale infinitely. Use cases: A/B testing, auth gates, image transformation, API '
             'aggregation, edge AI inference.'),
        *code('''// worker.js — a Cloudflare Worker
export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);

    // Route based on path
    if (url.pathname === "/api/hunters") {
      const hunters = await env.HUNTERS_KV.get("all_hunters", "json");
      return new Response(JSON.stringify(hunters), {
        headers: { "Content-Type": "application/json" }
      });
    }

    if (url.pathname === "/api/health") {
      return new Response(JSON.stringify({ status: "ok" }), {
        headers: { "Content-Type": "application/json" }
      });
    }

    return new Response("Not found", { status: 404 });
  }
};''', 'javascript'),
        *code('''# wrangler.toml — Worker configuration
name = "hunter-api"
main = "worker.js"
compatibility_date = "2024-09-01"

# Bind to a KV namespace
[[kv_namespaces]]
binding = "HUNTERS_KV"
id = "your-kv-namespace-id"

# Bind to a D1 database
[[d1_databases]]
binding = "DB"
database_name = "hunter-db"
database_id = "your-db-id"

# Environment variables
[vars]
ENVIRONMENT = "production"

# Secrets (set via: wrangler secret put JWT_SECRET)
# JWT_SECRET = "..."''', 'toml'),
        *code('''# Deploy the Worker
wrangler deploy

# Tail logs in real-time
wrangler tail

# Test locally
wrangler dev''', 'bash'),

        h2('5. Cloudflare Pages — Static Hosting'),
        body('Cloudflare Pages is a JAMstack platform for static sites and SPAs. Connect a '
             'GitHub repo, and Pages auto-builds and deploys on every push. It supports Next.js, '
             'Astro, Hugo, Gatsby, Nuxt, and any framework that outputs static files. Free tier '
             'includes 500 builds/month and unlimited bandwidth.'),
        *code('''# Deploy via Wrangler
wrangler pages deploy ./dist --project-name=my-site

# Or connect your GitHub repo via the Cloudflare dashboard
# Pages will auto-build on every push with:
# Framework preset: Next.js / Astro / etc.
# Build command: npm run build
# Build output directory: dist / out / .next''', 'bash'),

        h2('6. Cloudflare R2 — Storage Without Egress Fees'),
        body('Cloudflare R2 is S3-compatible object storage with <b>zero egress fees</b>. On AWS '
             'S3, egress (data leaving S3 to the internet) costs $0.09/GB — for a 1TB/month '
             'egress app, that\'s $90/month on S3 vs $0/month on R2. R2 is a game-changer for '
             'image-heavy apps, video platforms, and large file distribution.'),
        *code('''// Use R2 from a Worker (or via S3 SDK from anywhere)
export default {
  async fetch(request, env) {
    // Upload a file
    await env.MY_BUCKET.put("images/cat.jpg", request.body, {
      httpMetadata: { contentType: "image/jpeg" }
    });

    // Read a file
    const object = await env.MY_BUCKET.get("images/cat.jpg");
    if (!object) return new Response("Not found", { status: 404 });

    return new Response(object.body, {
      headers: { "Content-Type": object.httpMetadata.contentType }
    });
  }
};''', 'javascript'),

        h2('7. Cloudflare D1 — SQLite at the Edge'),
        body('Cloudflare D1 is a serverless SQLite database that runs at the edge. Reads happen '
             'from the nearest location (fast), writes are replicated globally. D1 is excellent '
             'for read-heavy apps, blogs, simple SaaS apps, and edge admin panels. For apps with '
             'heavy write loads or complex transactions, use a traditional Postgres (Supabase, '
             'Neon, etc.) instead.'),
        *code('''# Create a D1 database
wrangler d1 create hunter-db

# Run SQL queries
wrangler d1 execute hunter-db --command "SELECT * FROM hunters"

# Run a SQL file
wrangler d1 execute hunter-db --file=./schema.sql

# Use from a Worker
export default {
  async fetch(request, env) {
    const { results } = await env.DB.prepare(
      "SELECT * FROM hunters WHERE rank = ?"
    ).bind("S").all();
    return Response.json(results);
  }
};''', 'bash'),

        h2('8. Cloudflare WAF &amp; DDoS Protection'),
        body('Cloudflare\'s Web Application Firewall (WAF) blocks malicious traffic at the edge: '
             'SQL injection, XSS, common attack patterns. DDoS protection is included free on '
             'all plans and mitigates volumetric attacks automatically. The Cloudflare Turnstile '
             'product replaces CAPTCHAs with an invisible challenge — better UX, fewer bot '
             'signups, no Google tracking.'),

        h2('9. Your Quest: Build an Edge App'),
        callout('boss', 'Build an app on Cloudflare: (1) deploy a static site to Cloudflare Pages; '
                '(2) create a Worker that returns JSON from a D1 database; (3) store images in '
                'R2; (4) configure WAF rules; (5) set up a custom domain with edge TLS.')[0],
        callout('quest', '<b>QUEST COMPLETE: Cloudflare Mastery</b><br/>'
                '+150 Developer XP  ·  Skill Unlocked: Edge Mastery  ·  '
                'Rank: A → A+  ·  New Title: "Edge Master"<br/>'
                'You now command the edge. The next Arc awaits: The Monarchs.')[0],

        *references([
            ('Cloudflare Documentation', 'https://developers.cloudflare.com/'),
            ('Cloudflare Workers Docs', 'https://developers.cloudflare.com/workers/'),
            ('Cloudflare Pages Docs', 'https://developers.cloudflare.com/pages/'),
            ('Cloudflare R2 Docs', 'https://developers.cloudflare.com/r2/'),
            ('Cloudflare D1 Docs', 'https://developers.cloudflare.com/d1/'),
            ('Wrangler CLI', 'https://developers.cloudflare.com/workers/wrangler/'),
            ('Cloudflare Blog', 'https://blog.cloudflare.com/'),
        ]),
        PageBreak(),
    ]


def chapter_18_python():
    """18. Python Fundamentals"""
    return [
        *chapter_header(18, 'Python Fundamentals',
                        'Arc 4: The Monarchs', 'Rank: A+ → S  ·  +200 XP',
                        'Python Mastery'),

        callout('system',
            '"Beyond the world of JavaScript lies another kingdom — Python. The Monarch\'s '
            'language. Powerful in data, AI, scripting, science. Add it to your arsenal." — '
            'The Developer System')[0],
        spacer(10),

        h2('1. The Monarch\'s Language — Python Unveiled'),
        body('Python was created by <b>Guido van Rossum</b> and released in February 1991. He '
             'named it after Monty Python\'s Flying Circus (not the snake). Python\'s design '
             'philosophy emphasizes code readability and simplicity — its famous principles are '
             'codified in <code>PEP 20 (The Zen of Python)</code>: "Beautiful is better than ugly. '
             'Explicit is better than implicit. Simple is better than complex."'),
        body('Today Python is the most popular programming language in the world (per TIOBE '
             'index and GitHub language stats), dominating data science, machine learning, '
             'scientific computing, DevOps scripting, and backend web development. The current '
             'major version is Python 3.12 (October 2023); Python 2 reached end-of-life in '
             'January 2020 and should never be used for new projects.'),
        *data_table(
            ['Domain', 'Popular Libraries'],
            [
                ['Web frameworks', 'Django, FastAPI, Flask, Starlette'],
                ['Data science', 'NumPy, Pandas, Matplotlib, Seaborn'],
                ['Machine learning', 'PyTorch, TensorFlow, scikit-learn, XGBoost'],
                ['LLM / AI', 'Transformers (Hugging Face), LangChain, LlamaIndex'],
                ['Computer vision', 'OpenCV, Pillow, Albumentations'],
                ['NLP', 'spaCy, NLTK, Transformers'],
                ['DevOps / scripting', 'Fabric, Invoke, Ansible (Python-based)'],
                ['Testing', 'pytest, unittest, tox, coverage.py'],
                ['Async', 'asyncio, aiohttp, httpx, uvloop'],
            ],
            col_ratios=[0.25, 0.75],
        ),

        h2('2. Variables &amp; Data Types'),
        *code('''# Variables — dynamically typed
name = "Sung Jin-Woo"        # str
level = 99                   # int
height = 1.85                # float
is_hunter = True             # bool
shadow_army = None           # NoneType (like null in JS)

# Type hints (optional, but recommended for clarity)
def greet(name: str, level: int) -> str:
    return f"Hello {name}, level {level}"

# Collections
hunters = ["Jin-Woo", "Cha-Hae-In"]   # list (mutable, ordered)
ranks = ("S", "A", "B", "C")          # tuple (immutable)
skills = {"extraction", "domination"} # set (unique, unordered)
hunter = {                             # dict (key-value)
    "name": "Jin-Woo",
    "level": 99,
    "rank": "S"
}

# String formatting (f-strings, Python 3.6+)
message = f"{name} is level {level}"   # preferred

# Multi-line strings
description = """
Multi-line
string here
"""''', 'python'),

        h2('3. Data Structures'),
        *code('''# Lists (like JS arrays)
hunters = ["Jin-Woo", "Cha-Hae-In", "Thomas"]
hunters.append("Goto")           # add to end
hunters.insert(0, "Bellion")     # insert at index
removed = hunters.pop()          # remove last
removed = hunters.pop(0)         # remove by index
hunters.remove("Cha-Hae-In")     # remove by value
length = len(hunters)            # length

# List comprehensions (Pythonic, fast)
levels = [10, 20, 30, 40, 50]
doubled = [x * 2 for x in levels]              # [20, 40, 60, 80, 100]
evens = [x for x in levels if x % 2 == 0]     # [10, 20, 30, 40, 50]

# Dictionaries (like JS objects)
hunter = {"name": "Jin-Woo", "level": 99}
hunter["rank"] = "S"             # add key
del hunter["level"]              # remove key
keys = hunter.keys()             # dict_keys(["name", "rank"])
values = hunter.values()
items = hunter.items()           # [("name", "Jin-Woo"), ("rank", "S")]

# Dict comprehension
squares = {x: x**2 for x in range(5)}  # {0:0, 1:1, 2:4, 3:9, 4:16}

# Sets (unique elements)
unique_ranks = {"S", "A", "B", "S"}  # {"S", "A", "B"}
unique_ranks.add("C")
unique_ranks.discard("A")
union = {"S", "A"} | {"A", "B"}      # {"S", "A", "B"}
intersection = {"S", "A"} & {"A", "B"}  # {"A"}

# Tuples (immutable, ordered)
point = (10, 20)
x, y = point                     # unpacking
 singleton = (42,)               # single-element tuple needs trailing comma''', 'python'),

        h2('4. Functions'),
        *code('''# Basic function
def greet(name):
    return f"Hello, {name}!"

# Default arguments
def create_hunter(name, level=1, rank="F"):
    return {"name": name, "level": level, "rank": rank}

create_hunter("Jin-Woo")                         # uses defaults
create_hunter("Cha-Hae-In", level=85)            # override one
create_hunter("Thomas", rank="A", level=90)      # keyword args

# *args (variadic positional) and **kwargs (variadic keyword)
def total(*args, **kwargs):
    print(args)       # tuple of positional args
    print(kwargs)     # dict of keyword args
    return sum(args)

total(1, 2, 3, name="Jin-Woo", rank="S")

# Lambda functions (anonymous, single-expression)
square = lambda x: x ** 2
print(square(5))     # 25

# Type hints (Python 3.5+, fully optional)
def calculate_xp(level: int, multiplier: float = 1.0) -> int:
    return int(level * 100 * multiplier)

# Async functions (Python 3.5+)
import asyncio

async def fetch_hunter(hunter_id: int) -> dict:
    await asyncio.sleep(1)  # simulate I/O
    return {"id": hunter_id, "name": "Jin-Woo"}''', 'python'),

        h2('5. Classes &amp; OOP'),
        *code('''class Hunter:
    """A hunter in the Solo Leveling universe."""

    # Class variable (shared by all instances)
    species = "human"

    def __init__(self, name: str, level: int, rank: str):
        # Instance variables (unique per instance)
        self.name = name
        self.level = level
        self.rank = rank
        self.skills = []

    # Instance method
    def add_skill(self, skill: str) -> None:
        self.skills.append(skill)

    # Magic method (dunder) — string representation
    def __str__(self) -> str:
        return f"{self.name} (Lv.{self.level}, {self.rank}-Rank)"

    # Magic method — equality comparison
    def __eq__(self, other) -> bool:
        return self.name == other.name

    @property
    def is_elite(self) -> bool:
        """Computed property."""
        return self.level >= 50

    @classmethod
    def from_dict(cls, data: dict) -> "Hunter":
        """Alternative constructor."""
        return cls(data["name"], data["level"], data["rank"])

    @staticmethod
    def rank_value(rank: str) -> int:
        """Utility function (doesn't need self/cls)."""
        return {"F": 1, "E": 2, "D": 3, "C": 4, "B": 5, "A": 6, "S": 7}.get(rank, 0)


# Inheritance
class ShadowMonarch(Hunter):
    def __init__(self, name, level, rank, shadows_count):
        super().__init__(name, level, rank)
        self.shadows_count = shadows_count

    def summon_shadows(self):
        return f"Summoned {self.shadows_count} shadows!"

# Usage
jin_woo = ShadowMonarch("Sung Jin-Woo", 99, "S", 1000000)
jin_woo.add_skill("Shadow Extraction")
print(jin_woo)              # "Sung Jin-Woo (Lv.99, S-Rank)"
print(jin_woo.is_elite)     # True
print(jin_woo.summon_shadows())''', 'python'),

        h2('6. Modules &amp; Virtual Environments'),
        body('Python projects should always use a <b>virtual environment</b> — an isolated '
             'Python installation that holds project-specific dependencies. Without one, all '
             'projects share the global <code>site-packages</code>, leading to version conflicts. '
             'Modern Python (3.3+) has <code>venv</code> built in.'),
        *code('''# Create a virtual environment
python3 -m venv .venv

# Activate it (Linux/macOS)
source .venv/bin/activate

# Activate it (Windows PowerShell)
.venv\\Scripts\\Activate.ps1

# Now pip installs go to .venv/, not globally
pip install fastapi uvicorn pydantic

# Save dependencies
pip freeze > requirements.txt

# Install from requirements file
pip install -r requirements.txt

# Deactivate when done
deactivate

# Modern alternative: use `uv` (Rust-based, much faster)
# pip install uv
# uv venv && uv pip install fastapi''', 'bash'),
        *code('''# my_module.py
def greet(name):
    return f"Hello, {name}!"

PI = 3.14159

# main.py
from my_module import greet, PI
import my_module

print(greet("Jin-Woo"))         # direct import
print(my_module.greet("Jin-Woo"))  # module namespace

# Standard library imports
import os
import sys
import json
from pathlib import Path
from datetime import datetime, timedelta
from collections import defaultdict, Counter
from dataclasses import dataclass''', 'python'),

        h2('7. FastAPI — Modern Python Web Framework'),
        body('FastAPI is a modern Python web framework created by Sebastián Ramírez, first '
             'released in 2018. It\'s built on Starlette (ASGI) and Pydantic (type validation), '
             'and it auto-generates OpenAPI documentation from your type hints. FastAPI is the '
             'leading choice for new Python APIs — async, fast, type-safe, with great docs.'),
        *code('''from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Hunter Registry API", version="1.0.0")

# Pydantic model — defines the shape of request/response
class Hunter(BaseModel):
    id: int
    name: str
    level: int = 1
    rank: str = "F"
    skills: list[str] = []

class HunterCreate(BaseModel):
    name: str
    level: Optional[int] = 1
    rank: Optional[str] = "F"

# Endpoints — type hints drive validation and OpenAPI docs
@app.get("/hunters", response_model=list[Hunter])
async def list_hunters():
    return hunters_db

@app.get("/hunters/{hunter_id}", response_model=Hunter)
async def get_hunter(hunter_id: int):
    for h in hunters_db:
        if h["id"] == hunter_id:
            return h
    raise HTTPException(status_code=404, detail="Hunter not found")

@app.post("/hunters", response_model=Hunter, status_code=201)
async def create_hunter(hunter: HunterCreate):
    new_hunter = Hunter(id=len(hunters_db) + 1, **hunter.dict())
    hunters_db.append(new_hunter.dict())
    return new_hunter

# Run with: uvicorn main:app --reload
# Docs at: http://localhost:8000/docs (Swagger UI)
# ReDoc at: http://localhost:8000/redoc''', 'python'),

        h2('8. Your Quest: Build a Python API'),
        callout('boss', 'Build a Python API: (1) set up a virtual environment; (2) install '
                'FastAPI, Uvicorn, Pydantic; (3) define Pydantic models with type hints; '
                '(4) implement CRUD endpoints; (5) add input validation; (6) auto-generate '
                'OpenAPI docs; (7) write pytest tests.')[0],
        callout('quest', '<b>QUEST COMPLETE: Python Fundamentals</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Python Mastery  ·  '
                'Rank: A+ → S  ·  New Title: "Python Master"<br/>'
                'The Monarch\'s language is yours. The next Gate awaits: Object-Oriented Programming.')[0],

        *references([
            ('Python Official Documentation', 'https://docs.python.org/3/'),
            ('FastAPI Documentation', 'https://fastapi.tiangolo.com/'),
            ('Real Python (tutorials)', 'https://realpython.com/'),
            ('PEP 8 (style guide)', 'https://peps.python.org/pep-0008/'),
            ('PEP 20 (Zen of Python)', 'https://peps.python.org/pep-0020/'),
            ('PyPI (package index)', 'https://pypi.org/'),
            ('uv (fast package manager)', 'https://github.com/astral-sh/uv'),
        ]),
        PageBreak(),
    ]


def chapter_19_oop():
    """19. Object-Oriented Programming"""
    return [
        *chapter_header(19, 'Object-Oriented Programming',
                        'Arc 4: The Monarchs', 'Rank: S → S+  ·  +200 XP',
                        'Software Design Mastery'),

        callout('system',
            '"Object-Oriented Programming is the martial art of software. Encapsulation is your '
            'armor. Inheritance is your lineage. Polymorphism is your adaptability. Master these, '
            'and you build systems that scale." — The Developer System')[0],
        spacer(10),

        h2('1. The Four Pillars'),
        body('Object-Oriented Programming (OOP) is a programming paradigm built around '
             '<b>objects</b> — data structures that combine state (fields/attributes) and '
             'behavior (methods). OOP was invented in the 1960s with Simula and popularized by '
             'Smalltalk in the 1970s. Its four pillars — encapsulation, inheritance, '
             'polymorphism, and abstraction — provide powerful tools for organizing complex '
             'software.'),
        *data_table(
            ['Pillar', 'What It Means', 'Real-World Analogy'],
            [
                ['Encapsulation', 'Hide internal state; expose only public API', 'A car hides its engine; you only see the steering wheel'],
                ['Inheritance', 'Subclasses reuse and extend parent class behavior', 'A car and motorcycle both inherit from "vehicle"'],
                ['Polymorphism', 'Same interface, different implementations', 'All "vehicles" can "move", but each does it differently'],
                ['Abstraction', 'Define essential interface; hide complexity', 'You know "drive" works; you don\'t know how the engine works'],
            ],
            col_ratios=[0.18, 0.42, 0.40],
        ),

        h2('2. Classes &amp; Objects'),
        body('A <b>class</b> is a blueprint. An <b>object</b> is an instance of a class. The '
             'class defines the structure (fields) and behavior (methods); each object has its '
             'own state (field values) but shares the behavior. This separation is the foundation '
             'of OOP.'),
        *code('''# Python example
class Hunter:
    # Class variable — shared by all instances
    species = "human"

    # Constructor — called when instance is created
    def __init__(self, name, level, rank):
        # Instance variables — unique per instance
        self.name = name
        self.level = level
        self.rank = rank
        self._health = 100   # "protected" by convention (single underscore)
        self.__secret = "private"  # "private" (double underscore, name-mangled)

    # Instance method
    def attack(self, target):
        damage = self.level * 2
        target._health -= damage
        return f"{self.name} attacked {target.name} for {damage} damage!"

    # Property — controlled access to a field
    @property
    def health(self):
        return self._health

    @health.setter
    def health(self, value):
        if value < 0:
            raise ValueError("Health cannot be negative")
        self._health = value

# Create instances (objects)
jin_woo = Hunter("Sung Jin-Woo", 99, "S")
cha_hae_in = Hunter("Cha Hae-In", 85, "A")

print(jin_woo.attack(cha_hae_in))
print(cha_hae_in.health)  # 100 - 198 = -98 (clamped or raised)''', 'python'),

        h2('3. Encapsulation'),
        body('Encapsulation hides internal state and exposes only a controlled public API. '
             'Benefits: prevents external code from putting an object in an invalid state, '
             'enables refactoring internals without breaking callers, and centralizes '
             'validation. Different languages enforce this differently: Java/C# have '
             '<code>private</code>/<code>protected</code>/<code>public</code> keywords; Python '
             'uses naming conventions (single underscore = protected by convention, double '
             'underscore = name-mangled "private").'),
        *code('''// TypeScript example with access modifiers
class BankAccount {
  private balance: number;        // only this class
  protected accountType: string;  // this class + subclasses
  public readonly id: string;     // readable from outside, not writable

  constructor(id: string, initialBalance: number = 0) {
    this.id = id;
    this.balance = initialBalance;
    this.accountType = "standard";
  }

  // Public method — part of the API
  deposit(amount: number): void {
    if (amount <= 0) throw new Error("Amount must be positive");
    this.balance += amount;
  }

  withdraw(amount: number): void {
    if (amount > this.balance) throw new Error("Insufficient funds");
    this.balance -= amount;
  }

  // Public getter — exposes balance without setter
  getBalance(): number {
    return this.balance;
  }
}

const account = new BankAccount("acc-001", 100);
account.deposit(50);
// account.balance = 1000000;  // ERROR: private
// account.balance;             // ERROR: private
console.log(account.getBalance());  // 150
console.log(account.id);            // "acc-001" (readonly)''', 'typescript'),

        h2('4. Inheritance'),
        body('Inheritance lets a subclass reuse and extend a parent class\'s behavior. The '
             'subclass inherits all fields and methods, can override them, and can add new ones. '
             'Inheritance models an <b>"is-a"</b> relationship: a <code>Dog</code> is an '
             '<code>Animal</code>, a <code>Car</code> is a <code>Vehicle</code>.'),
        *code('''# Python inheritance
class Hunter:
    def __init__(self, name, level, rank):
        self.name = name
        self.level = level
        self.rank = rank

    def attack(self):
        return f"{self.name} attacks for {self.level * 2} damage"

    def describe(self):
        return f"{self.name} — Level {self.level}, Rank {self.rank}"

# Single inheritance
class ShadowMonarch(Hunter):
    def __init__(self, name, level, rank, shadows_count):
        super().__init__(name, level, rank)  # call parent constructor
        self.shadows_count = shadows_count

    # New method (extension)
    def summon_shadows(self):
        return f"Summoned {self.shadows_count} shadow soldiers!"

    # Override parent method
    def attack(self):
        base_damage = self.level * 2
        shadow_damage = self.shadows_count * 0.5
        return f"{self.name} attacks for {base_damage + shadow_damage} total damage!"

jin_woo = ShadowMonarch("Sung Jin-Woo", 99, "S", 1_000_000)
print(jin_woo.describe())         # inherited method
print(jin_woo.attack())           # overridden method
print(jin_woo.summon_shadows())   # new method''', 'python'),
        callout('note', '<b>Composition over inheritance.</b> Inheritance creates tight coupling '
                'and brittle hierarchies. Modern OOP design prefers <b>composition</b> — building '
                'objects from smaller, focused components. "Favor object composition over class '
                'inheritance" — Gang of Four, Design Patterns (1994). A <code>Car</code> should '
                'HAVE an <code>Engine</code>, not BE an <code>Engine</code>.')[0],

        h2('5. Polymorphism'),
        body('Polymorphism ("many forms") means the same interface can have different '
             'implementations. A function that accepts <code>Animal</code> objects can work with '
             '<code>Dog</code>, <code>Cat</code>, or <code>Bird</code> objects — each responds '
             'to <code>make_sound()</code> in its own way. Polymorphism enables flexible, '
             'extensible code.'),
        *code('''from abc import ABC, abstractmethod

# Abstract base class — defines the interface
class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        pass

    @abstractmethod
    def perimeter(self) -> float:
        pass

# Concrete implementations
class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        return 3.14159 * self.radius ** 2

    def perimeter(self) -> float:
        return 2 * 3.14159 * self.radius

class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)

# Polymorphic function — works with any Shape
def print_shape_info(shape: Shape):
    print(f"Area: {shape.area():.2f}")
    print(f"Perimeter: {shape.perimeter():.2f}")

# Each shape responds differently, but the calling code is identical
shapes = [Circle(5), Rectangle(4, 6), Circle(3)]
for shape in shapes:
    print_shape_info(shape)''', 'python'),

        h2('6. SOLID Principles'),
        body('SOLID is an acronym for five OOP design principles, codified by Robert C. Martin '
             '(Uncle Bob) in the early 2000s. These principles guide the design of maintainable, '
             'extensible, testable object-oriented systems. Violating them leads to brittle, '
             'hard-to-change code.'),
        *data_table(
            ['Letter', 'Principle', 'Plain English'],
            [
                ['S', 'Single Responsibility', 'A class should have one reason to change'],
                ['O', 'Open/Closed', 'Open for extension, closed for modification'],
                ['L', 'Liskov Substitution', 'Subtypes must be substitutable for their base types'],
                ['I', 'Interface Segregation', 'Many small interfaces beat one large interface'],
                ['D', 'Dependency Inversion', 'Depend on abstractions, not concretions'],
            ],
            col_ratios=[0.08, 0.30, 0.62],
        ),
        h4('S — Single Responsibility Principle (SRP)'),
        body('A class should have one, and only one, reason to change. If a class does too many '
             'things (e.g., a <code>User</code> class that handles authentication, password '
             'hashing, email sending, AND database persistence), split it into focused classes.'),
        h4('O — Open/Closed Principle (OCP)'),
        body('Software entities should be open for extension (you can add new behavior) but '
             'closed for modification (you don\'t change existing code). Achieved via '
             'abstractions, interfaces, and strategy patterns. New feature = new class, not '
             'modifying old class.'),
        h4('L — Liskov Substitution Principle (LSP)'),
        body('Subtypes must be substitutable for their base types without altering the '
             'correctness of the program. If a <code>Square</code> class extends <code>Rectangle</code> '
             'but breaks the rectangle\'s invariant (width ≠ height allowed), it violates LSP. '
             'Classic test: can you replace a base class instance with a subclass instance '
             'without the program misbehaving?'),
        h4('I — Interface Segregation Principle (ISP)'),
        body('Clients should not be forced to depend on interfaces they do not use. Better '
             'many small, focused interfaces than one large "fat" interface. A '
             '<code>Printer</code> shouldn\'t be forced to implement <code>scan()</code> and '
             '<code>fax()</code> if it can only print. Split into <code>IPrinter</code>, '
             '<code>IScanner</code>, <code>IFax</code>.'),
        h4('D — Dependency Inversion Principle (DIP)'),
        body('High-level modules should not depend on low-level modules; both should depend on '
             'abstractions. Details should depend on abstractions, not the other way around. '
             'Practically: use interfaces/abstract classes for dependencies, inject them via '
             'constructor (dependency injection), enabling easy testing and swapping '
             'implementations.'),

        h2('7. Composition over Inheritance'),
        *code('''# BAD: deep inheritance hierarchy (fragile, hard to change)
class Animal:
    def eat(self): pass
    def sleep(self): pass

class Mammal(Animal):
    def nurse_young(self): pass

class Dog(Mammal):
    def bark(self): pass

class ServiceDog(Dog):
    def assist(self): pass

# BETTER: composition (flexible, modular)
class EatingBehavior:
    def eat(self): return "eating"

class SleepingBehavior:
    def sleep(self): return "sleeping"

class BarkingBehavior:
    def bark(self): return "woof!"

class ServiceBehavior:
    def assist(self): return "assisting"

class Dog:
    def __init__(self):
        self.eating = EatingBehavior()
        self.sleeping = SleepingBehavior()
        self.barking = BarkingBehavior()

class ServiceDog(Dog):
    def __init__(self):
        super().__init__()
        self.servicing = ServiceBehavior()

# Composition lets you swap behaviors at runtime
# Inheritance locks you in at class definition''', 'python'),

        h2('8. Your Quest: Design a System with SOLID'),
        callout('boss', 'Design a system using SOLID principles: (1) identify natural classes '
                'from the problem domain; (2) apply SRP — each class does one thing; (3) use '
                'interfaces for DIP; (4) prefer composition for code reuse; (5) demonstrate '
                'polymorphism with at least 3 implementations of one interface.')[0],
        callout('quest', '<b>QUEST COMPLETE: OOP Mastery</b><br/>'
                '+200 Developer XP  ·  Skill Unlocked: Software Design Mastery  ·  '
                'Rank: S → S+  ·  New Title: "Design Master"<br/>'
                'Your code now has structure. The next Gate awaits: Data Structures &amp; Algorithms.')[0],

        *references([
            ('MDN Object-Oriented Programming', 'https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Objects/Object-oriented_programming'),
            ('Real Python OOP Guide', 'https://realpython.com/python3-object-oriented-programming/'),
            ('SOLID Principles (Wikipedia)', 'https://en.wikipedia.org/wiki/SOLID'),
            ('Design Patterns (Gang of Four)', 'https://en.wikipedia.org/wiki/Design_Patterns'),
            ('Refactoring Guru — OOP', 'https://refactoring.guru/design-patterns'),
            ('Clean Code (Robert C. Martin)', 'https://www.oreilly.com/library/view/clean-code-a/9780136083238/'),
        ]),
        PageBreak(),
    ]


def chapter_20_dsa():
    """20. Data Structures & Algorithms"""
    return [
        *chapter_header(20, 'Data Structures &amp; Algorithms',
                        'Arc 4: The Monarchs', 'Rank: SS → SS+  ·  +300 XP',
                        'Problem Solving'),

        callout('system',
            '"Every battle has a strategy. Every problem has an algorithm. DSA is your battle '
            'strategy — it tells you which move to make and when. Master it, and no problem is '
            'too complex." — The System')[0],
        spacer(10),

        h2('1. The Algorithm — DSA Unveiled'),
        body('A <b>data structure</b> is a way of organizing data for efficient access and '
             'modification. An <b>algorithm</b> is a step-by-step procedure for solving a '
             'problem. Together, they form the foundation of computer science — the difference '
             'between a solution that runs in milliseconds and one that runs in hours often '
             'comes down to choosing the right data structure and algorithm.'),
        body('Why does DSA matter for web developers? Three reasons: (1) <b>Performance</b> — '
             'the difference between O(n) and O(n²) is the difference between a fast app and a '
             'slow one at scale; (2) <b>Interviews</b> — FAANG and most tech companies test DSA '
             'heavily in coding interviews; (3) <b>System design</b> — choosing the right data '
             'store (hash table vs tree vs graph) underlies every architectural decision.'),

        h2('2. Big O Notation'),
        body('<b>Big O notation</b> describes how an algorithm\'s runtime or space grows as '
             'input size grows. It\'s a worst-case upper bound, ignoring constants. Big O is the '
             'vocabulary for talking about algorithm efficiency.'),
        *data_table(
            ['Notation', 'Name', 'Example', 'Practical Implication'],
            [
                ['O(1)', 'Constant', 'Array index access', 'Same time regardless of input size'],
                ['O(log n)', 'Logarithmic', 'Binary search', 'Doubles input, adds 1 step'],
                ['O(n)', 'Linear', 'Loop through array', 'Time scales linearly with input'],
                ['O(n log n)', 'Linearithmic', 'Merge sort, quicksort', 'Best possible for comparison sorts'],
                ['O(n²)', 'Quadratic', 'Nested loops, bubble sort', '10x input = 100x time'],
                ['O(2ⁿ)', 'Exponential', 'Recursive Fibonacci (naive)', 'Becomes unusable past n=30'],
                ['O(n!)', 'Factorial', 'Permutations', 'Becomes unusable past n=10'],
            ],
            col_ratios=[0.13, 0.17, 0.30, 0.40],
        ),

        h2('3. Arrays &amp; Linked Lists'),
        *code('''# Array (Python list) — O(1) random access, O(n) insert/delete in middle
arr = [1, 2, 3, 4, 5]
arr.append(6)        # O(1) amortized
arr.pop()            # O(1)
arr[2]               # O(1) access
arr.insert(0, 0)     # O(n) — shifts all elements
arr.remove(3)        # O(n) — shifts elements after removal

# Linked List — O(1) insert/delete at known position, O(n) access
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")''', 'python'),
        *data_table(
            ['Operation', 'Array', 'Linked List'],
            [
                ['Access by index', 'O(1)', 'O(n)'],
                ['Insert at end', 'O(1) amortized', 'O(n) (or O(1) with tail pointer)'],
                ['Insert at front', 'O(n)', 'O(1)'],
                ['Insert in middle', 'O(n)', 'O(1) (if node known)'],
                ['Search', 'O(n)', 'O(n)'],
                ['Memory overhead', 'Low', 'Higher (each node stores next pointer)'],
            ],
            col_ratios=[0.30, 0.35, 0.35],
        ),

        h2('4. Stacks &amp; Queues'),
        body('A <b>stack</b> is LIFO (Last In, First Out) — like a stack of plates. A <b>queue</b> '
             'is FIFO (First In, First Out) — like a line at the store. Both are foundational '
             'data structures used in countless algorithms (BFS uses a queue, DFS uses a stack '
             'or recursion).'),
        *code('''# Stack — LIFO (Last In, First Out)
stack = []
stack.append("a")     # push
stack.append("b")
stack.append("c")
print(stack.pop())    # "c" (last in, first out)
print(stack.pop())    # "b"

# Queue — FIFO (First In, First Out)
from collections import deque
queue = deque()
queue.append("a")     # enqueue
queue.append("b")
queue.append("c")
print(queue.popleft())  # "a" (first in, first out)
print(queue.popleft())  # "b"

# Why deque? list.pop(0) is O(n), deque.popleft() is O(1)

# Use cases:
# Stack: undo/redo, function call stack, expression evaluation
# Queue: BFS, task scheduling, message processing''', 'python'),

        h2('5. Hash Tables'),
        body('A <b>hash table</b> (hash map, dict) stores key-value pairs with O(1) average '
             'insert/lookup/delete. It works by hashing the key to an array index. Hash tables '
             'are the most-used data structure in modern programming — every cache, every JSON '
             'object, every database index builds on hashing.'),
        *code('''# Python dict = hash table
hunter = {
    "name": "Jin-Woo",
    "level": 99,
    "rank": "S"
}

# O(1) average operations
hunter["guild"] = "Ahjin"     # insert
print(hunter["name"])         # lookup
del hunter["rank"]            # delete
print("name" in hunter)       # membership test

# Collisions: when two keys hash to same index
# Solutions: chaining (linked list at each slot) or open addressing (probe for next slot)

# Python Counter — hash table for counting
from collections import Counter
words = ["the", "cat", "sat", "the", "dog", "ran"]
word_counts = Counter(words)
print(word_counts.most_common(2))  # [("the", 2), ("cat", 1)]

# Use cases:
# - Caches (memoization, Redis)
# - Database indexes
# - Set operations (union, intersection)
# - Frequency counting''', 'python'),

        h2('6. Trees &amp; Graphs'),
        body('A <b>tree</b> is a hierarchical data structure with a root node and child nodes, '
             'no cycles. Common types: binary trees, binary search trees (BST), AVL trees, '
             'red-black trees, tries. A <b>graph</b> is a more general structure: nodes '
             '(vertices) connected by edges, possibly with cycles. Graphs model social networks, '
             'maps, dependency graphs, recommendation systems.'),
        *code('''# Binary Search Tree — left subtree < node < right subtree
class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if not self.root:
            self.root = TreeNode(value)
            return
        self._insert_recursive(self.root, value)

    def _insert_recursive(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value)
            else:
                self._insert_recursive(node.left, value)
        else:
            if node.right is None:
                node.right = TreeNode(value)
            else:
                self._insert_recursive(node.right, value)

    # In-order traversal: left -> node -> right (gives sorted output)
    def in_order(self):
        result = []
        self._in_order_recursive(self.root, result)
        return result

    def _in_order_recursive(self, node, result):
        if node:
            self._in_order_recursive(node.left, result)
            result.append(node.value)
            self._in_order_recursive(node.right, result)

# BST operations: O(log n) average, O(n) worst (unbalanced)
# Use cases: ordered data, range queries, priority queues

# Graph — adjacency list representation
graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"]
}

# BFS (Breadth-First Search) — uses queue, finds shortest path
from collections import deque
def bfs(graph, start):
    visited = set([start])
    queue = deque([start])
    while queue:
        node = queue.popleft()
        print(node, end=" ")
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

# DFS (Depth-First Search) — uses recursion (implicit stack)
def dfs(graph, node, visited=None):
    if visited is None:
        visited = set()
    visited.add(node)
    print(node, end=" ")
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)''', 'python'),

        h2('7. Sorting &amp; Searching'),
        *data_table(
            ['Algorithm', 'Average', 'Worst', 'Space', 'Stable'],
            [
                ['Quicksort', 'O(n log n)', 'O(n²)', 'O(log n)', 'No'],
                ['Mergesort', 'O(n log n)', 'O(n log n)', 'O(n)', 'Yes'],
                ['Heapsort', 'O(n log n)', 'O(n log n)', 'O(1)', 'No'],
                ['Timsort (Python built-in)', 'O(n log n)', 'O(n log n)', 'O(n)', 'Yes'],
                ['Bubble sort', 'O(n²)', 'O(n²)', 'O(1)', 'Yes'],
                ['Insertion sort', 'O(n²)', 'O(n²)', 'O(1)', 'Yes'],
            ],
            col_ratios=[0.30, 0.18, 0.18, 0.18, 0.16],
        ),
        *code('''# Python's built-in sort is Timsort (hybrid of merge + insertion sort)
# It's stable, O(n log n), and highly optimized — use it instead of writing your own

numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
sorted_numbers = sorted(numbers)         # returns new list
numbers.sort()                            # sorts in place

# Sort with key
hunters = [{"name": "Jin-Woo", "level": 99}, {"name": "Cha", "level": 85}]
hunters.sort(key=lambda h: h["level"], reverse=True)  # by level descending

# Binary search — O(log n) on sorted array
import bisect
arr = [1, 3, 5, 7, 9, 11, 13]
idx = bisect.bisect_left(arr, 7)  # 3 (index where 7 should go / is)

# Manual binary search
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1  # not found''', 'python'),

        h2('8. Your Quest: Solve Coding Challenges'),
        callout('boss', 'Solve 10 LeetCode-style problems: (1) two-sum (hash table); '
                '(2) reverse linked list; (3) valid parentheses (stack); (4) binary tree '
                'inorder traversal; (5) merge two sorted arrays; (6) BFS on a graph; '
                '(7) binary search; (8) longest substring without repeating characters; '
                '(9) climbing stairs (DP); (10) validate BST.')[0],
        callout('quest', '<b>QUEST COMPLETE: DSA Mastery</b><br/>'
                '+300 Developer XP  ·  Skill Unlocked: Problem Solving  ·  '
                'Rank: SS → SS+  ·  New Title: "Algorithm Master"<br/>'
                'No problem is too complex. The next Gate awaits: Design Patterns.')[0],

        *references([
            ('LeetCode', 'https://leetcode.com/'),
            ('HackerRank', 'https://www.hackerrank.com/'),
            ('Big-O Cheat Sheet', 'https://www.bigocheatsheet.com/'),
            ('VisuAlgo (visualizations)', 'https://visualgo.net/'),
            ('NeetCode (LeetCode solutions)', 'https://neetcode.io/'),
            ('Algorithm Visualizer', 'https://algorithm-visualizer.org/'),
            ('Cracking the Coding Interview (book)', 'https://www.crackingthecodinginterview.com/'),
        ]),
        PageBreak(),
    ]
