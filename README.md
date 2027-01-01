# Docker Practice

I'm learning Docker step by step as part of my backend engineering journey. This repository holds the code I practice with and tracks what I've covered so far.

## What's in this repo

| Path | Purpose |
| --- | --- |
| `docker-config-practice/` | Small Flask web API and its Dockerfile, for practicing ports, environment variables and build arguments |
| `cache-practice/` | Small script that uses `requests`, for practicing layer caching, `.dockerignore` and multi-stage builds |
| `django-docker-practice/` | Small Django project with one JSON page, for practicing how to run a web framework in a container, connect it to PostgreSQL and add a background worker with Docker Compose |
| `volumes-practice/` | Small script that counts its visits, for practicing volumes and data persistence |
| `bind-mount-practice/` | Text files shared between my machine and a container, for practicing bind mounts |
| `compose-practice/` | Compose file that starts nginx and PostgreSQL together |
| `tag-practice/` | Small script with a version number, for practicing image tags and Docker Hub |
| `security-practice/` | Small script that prints its user ID, for practicing how to run a container without root |
| `secrets-practice/` | Small script that reads a password from a file, for practicing Compose secrets |
| `production-practice/` | Small Flask app set up with production best practices |
| `CI-Practice/` | Small Python function, its test and a Dockerfile, for practicing continuous integration (CI) |
| `deployment-practice/` | One web page served by nginx, for practicing how to update an app and roll it back |
| `.github/workflows/ci.yaml` | GitHub Actions workflow that runs the test, then builds the image and pushes it to Docker Hub |
| `app.py` | Python script that prints which mode it's running in |
| `Dockerfile` | Instructions for building the script's image |
| `config/settings.txt` | Sample file for practicing how to copy a folder into an image |
| `images/` | Screenshots used in this README |

The apps stay small on purpose, so the focus is on Docker. Code from earlier exercises is kept as comments in the files.

## Run it

You need [Docker](https://docs.docker.com/get-docker/) installed and running. Python isn't required, because it comes with the images.

```bash
git clone https://github.com/zarishnasir123/Docker-Practice.git
cd Docker-Practice
```

### Web API

```bash
docker build -t config-demo docker-config-practice
docker run -d --rm --name config-app -p 127.0.0.1:8080:8000 -e APP_ENV=testing config-demo
```

Open <http://localhost:8080> in a browser. The response is:

```json
{"environment":"testing","message":"Backend running"}
```

Stop it when you're done:

```bash
docker stop config-app
```

### Script

```bash
docker build -t entrypoint-demo .
docker run --rm entrypoint-demo
docker run --rm entrypoint-demo production
```

Expected output from the two runs:

```text
Application running in development mode
Application running in production mode
```

## How the Dockerfile works

This is the Dockerfile for the web API:

```dockerfile
ARG PYTHON_VERSION=3.12
FROM python:${PYTHON_VERSION}-slim
WORKDIR /app
RUN pip install flask
COPY app.py .
ENV APP_ENV=development
EXPOSE 8000
CMD ["python", "app.py"]
```

| Instruction | What it does |
| --- | --- |
| `ARG PYTHON_VERSION=3.12` | Sets the default Python version for the build, which `docker build --build-arg` can override |
| `FROM python:${PYTHON_VERSION}-slim` | Starts from the official slim Python image for that version, which is smaller than the full one |
| `WORKDIR /app` | Sets the working directory inside the image, creating it if needed |
| `RUN pip install flask` | Installs Flask while the image is being built |
| `COPY app.py .` | Copies the code from my machine into `/app` |
| `ENV APP_ENV=development` | Sets a default environment variable, which `docker run -e` can override |
| `EXPOSE 8000` | Documents the port the app listens on, without publishing it |
| `CMD ["python", "app.py"]` | Sets the default command that runs when a container starts |

The script's Dockerfile also uses `ENTRYPOINT`, which is covered in [exercise 4](#4-use-entrypoint-with-cmd).

## What I've learned

- **Images and containers:** an image is the packaged template, and a container is a running instance of it. One image can start many containers.
- **Rebuilding after changes:** the code is copied in at build time, so editing `app.py` has no effect until I run `docker build` again.
- **Layer caching:** when only `app.py` changes, Docker reuses the earlier layers and rebuilds from the `COPY` step onward. Installing packages before that step means a code change doesn't reinstall them.
- **Build time and start time:** `RUN` executes while the image is being built, and the result is saved in the image. `CMD` and `ENTRYPOINT` set what runs when a container starts.
- **Defaults and arguments:** anything after the image name in `docker run` replaces `CMD`, while `ENTRYPOINT` stays the same.
- **Ports:** `EXPOSE` documents the port an app uses, and `-p` is what publishes it to my machine.
- **Environment variables:** `ENV` sets a default inside the image, and `docker run -e` overrides it for one container without a rebuild.
- **Build arguments:** `ARG` sets a default for the build, and `docker build --build-arg` overrides it for one build.
- **Keeping files out of an image:** files listed in `.dockerignore` are left out of the build, so `COPY . .` can't add them to the image.
- **Multi-stage builds:** one stage installs what the app needs, and the final image copies only the result. Build tools stay out of the final image.
- **Data inside a container:** it survives stopping and starting the container, but it's lost when the container is deleted.
- **Named volumes:** Docker keeps them outside the container, so the data stays when the container is deleted. A new container can use the same volume.
- **Bind mounts:** they share a folder on my machine with the container, so changes on either side show up on the other.
- **Networks:** containers on the same custom network can reach each other by name. On the default network they need an IP address, which can change.
- **Docker Compose:** one `compose.yaml` file describes all the containers, ports, settings and volumes of a project, and `docker compose up` starts them together on their own network.
- **Health checks:** a container can be running before the program inside it is ready. A health check tests the program, and another service can wait until it passes.
- **Tags:** a tag is a name that points to an image, so several tags can point to the same one. `latest` is just the default tag, and it doesn't always mean the newest version.
- **Docker Hub:** to push an image there, its name has to start with my Docker Hub username.
- **Running without root:** containers run as root unless the image sets another user. With `USER` in the Dockerfile, the app gets fewer permissions inside the container.
- **Secrets:** Compose can give a container a password as a file in `/run/secrets`, so it isn't in the code, the image or the environment variables.
- **Running in production:** the app needs a production server, a health check, a restart policy and a memory limit, as well as a small image and a user that isn't root.
- **Continuous integration:** GitHub Actions can run my tests on a fresh Linux machine after every push, so I find out quickly when a change breaks something.
- **Publishing images automatically:** the same workflow can build an image and push it to Docker Hub after the tests pass. If a test fails, the later steps don't run, so a broken version isn't published.
- **GitHub secrets:** a workflow can use a password or token saved in the repository's settings, so it never has to be in the code.
- **Updates and rollbacks:** when every version has its own image tag, updating an app means starting the new tag, and rolling back means starting the old one again. Nothing has to be rebuilt.
- **Finding out why a container disappeared:** with `-d --rm`, a container that crashes is deleted along with its logs. Running it without `-d` shows the error in the terminal.
- **Container lifecycle:** a container runs for as long as its main process does. The script's container exits when the script finishes, while the web API keeps running until I stop it.
- **Image size:** on my machine, the `python:3.12` image takes 1.62 GB, while my script's image built on `python:3.12-slim` takes 178 MB. Installing `requests` or Flask brings that to about 200 MB.

## Exercises

Exercises 1 to 4 use the script in the main folder, which is currently set up for exercise 4. To try an earlier one, uncomment its code in `app.py` and the `Dockerfile`, comment out the current code, and rebuild the image. Exercises 5 to 7 use the web API in `docker-config-practice`, exercises 8 to 10 use `cache-practice`, and exercises 11, 16 and 18 use `django-docker-practice`. Exercises 12 and 13 use `volumes-practice` and `bind-mount-practice`. Exercises 14 and 15 only need official images. Exercises 17, 19 and 20 use `compose-practice`, `tag-practice` and `security-practice`. Exercises 21 and 22 use `secrets-practice` and `production-practice`. Exercises 23 and 24 use `CI-Practice` and run on GitHub. Exercise 25 uses `deployment-practice`.

### 1. Rebuild an image after changing the code

My first image, `my-python-app`, copied in `app.py` and ran it with `CMD ["python", "app.py"]`. I started three containers from it. Before the last one, I added a line to the script and rebuilt the image:

| Container | Started | Printed `Updated application version` |
| --- | --- | --- |
| `first-custom-app` | Before the rebuild | No |
| `awesome_burnell` | Before the rebuild | No |
| `determined_lederberg` | After the rebuild | Yes |

- Each `docker run` creates a new container, so I ended up with three.
- Rebuilding points the `my-python-app` tag at a new image. Existing containers keep the image they were created from, so the first two still had the old code.
- I named `first-custom-app` myself. Docker generated the other two names.

Here they are in Docker Desktop. The Image column shows `my-python-app` for all three, even though the first two use the older build:

![Docker Desktop listing three stopped containers created from my-python-app: first-custom-app, awesome_burnell and determined_lederberg](images/docker-desktop-containers.png)

### 2. Copy a folder into an image

I added one line to the Dockerfile to include my `config` folder:

```dockerfile
COPY config/ ./config/
```

`COPY` copies what's inside a folder, not the folder itself, so the destination has to include the folder name. Listing the files in the image shows the result:

```text
$ docker run --rm my-python-app ls -R .
.:
app.py
config

./config:
settings.txt
```

The file is only copied in for now. The script doesn't read it.

### 3. Install a package with `RUN`

```dockerfile
RUN pip install requests
COPY app.py .
CMD ["python", "app.py"]
```

`requests` is installed during the build, so every container from this image already has it. For this exercise, the script imported the package and printed a status code:

```text
$ docker run --rm run-cmd-demo
Application started
Status code: 200
```

The script sets the status code itself, so it doesn't send a real web request.

### 4. Use `ENTRYPOINT` with `CMD`

```dockerfile
ENTRYPOINT ["python", "app.py"]
CMD ["development"]
```

`ENTRYPOINT` sets the command that runs when a container starts, and `CMD` gives it a default argument. This changes what happens when I add a word after the image name:

| Dockerfile | `docker run <image>` | `docker run <image> production` |
| --- | --- | --- |
| `CMD ["python", "app.py"]` | Runs `python app.py` | Fails, because Docker looks for a program called `production` |
| `ENTRYPOINT ["python", "app.py"]` and `CMD ["development"]` | Runs `python app.py development` | Runs `python app.py production` |

### 5. Run a web API and publish its port

Here I moved from a script to a small Flask API with one route. It listens on port 8000 inside the container, and `-p` makes it available on my machine:

```bash
docker run -d --rm --name config-app -p 127.0.0.1:8080:8000 config-demo
```

- `-d` runs the container in the background, because a web API keeps running until it's stopped.
- `8080:8000` connects port 8080 on my machine to port 8000 in the container.
- `127.0.0.1` means only my own machine can reach it.
- `EXPOSE 8000` in the Dockerfile only documents the port. Without `-p`, Docker doesn't publish it.
- The app listens on `0.0.0.0`, so it accepts connections from outside its container.

Docker Desktop shows the difference from the earlier exercises. The web API is still running, while the script's container exited when it finished:

![Docker Desktop showing config-app running from the config-demo image with port 8080 connected to 8000, next to the stopped first-custom-app container](images/docker-desktop-config-app.png)

The API uses Flask's built-in development server, which is fine for practice but not for production.

### 6. Change settings with environment variables

The API includes the value of `APP_ENV` in its response. The Dockerfile sets a default, and `-e` overrides it when the container starts:

| How the container starts | `environment` in the response |
| --- | --- |
| Without `-e` | `development`, the default from the Dockerfile |
| With `-e APP_ENV=testing` | `testing` |

Both containers use the same image, so changing the setting doesn't need a rebuild.

### 7. Choose the Python version with a build argument

I replaced the fixed Python version in the Dockerfile with a build argument:

```dockerfile
ARG PYTHON_VERSION=3.12
FROM python:${PYTHON_VERSION}-slim
```

Then I built a second image with a newer version, without editing the Dockerfile again:

```bash
docker build --build-arg PYTHON_VERSION=3.13 -t config-demo-v2 docker-config-practice
```

Running `python --version` in each image shows the difference:

| How the image is built | Python version |
| --- | --- |
| Without `--build-arg` | `3.12.16`, from the default in the Dockerfile |
| With `--build-arg PYTHON_VERSION=3.13` | `3.13.18` |

- `ARG` is only used during the build, so a different Python version needs a new image. `APP_ENV` in exercise 6 is read when the container runs, so it didn't need one.
- An image has to be built before `docker run` can use it. If it isn't on my machine, Docker looks on Docker Hub, and if it isn't there either, the run fails with `pull access denied`.

### 8. Speed up builds with layer caching

The script in `cache-practice` needs the `requests` package, which is listed in `requirements.txt`. The Dockerfile installs it before copying the code:

```dockerfile
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app.py .
```

Docker reuses a step from its cache until something that step depends on changes. I built the image, edited `app.py`, and built it again:

| Build | Install step | Total time |
| --- | --- | --- |
| First build | Ran, taking 15.2 seconds | 24.5 seconds |
| After editing `app.py` | Reused from the cache | 3.8 seconds |

If the code were copied before the install step, every code change would install the packages again.

### 9. Keep files out of an image with `.dockerignore`

Next, I changed the last step to copy the whole folder:

```dockerfile
COPY . .
```

This would also copy `notes.txt`, a sample file that stands in for personal notes. Adding it to `.dockerignore` keeps it out:

| Build | Is `notes.txt` in the image? |
| --- | --- |
| Without `.dockerignore` | Yes |
| With `notes.txt` listed in `.dockerignore` | No |

I also listed `Dockerfile*` and `.dockerignore`, because the app doesn't need those files to run. Now only `app.py` and `requirements.txt` are copied into the image.

### 10. Compare single-stage and multi-stage builds

Two Dockerfiles run the same script but build the image differently:

- `Dockerfile.single` installs `requests` in the full `python:3.12-bookworm` image and keeps everything in it.
- `Dockerfile.multi` installs `requests` in the full image first, then starts a new image from `python:3.12-slim-bookworm` and copies in only the installed packages.

This line in `Dockerfile.multi` copies the packages from the first stage, which is named `builder`:

```dockerfile
COPY --from=builder /opt/venv /opt/venv
```

To build both, `-f` chooses which Dockerfile to use:

```bash
docker build -f cache-practice/Dockerfile.single -t single-stage-demo cache-practice
docker build -f cache-practice/Dockerfile.multi -t multi-stage-demo cache-practice
```

| Measure | Single-stage | Multi-stage |
| --- | --- | --- |
| Space on my machine | 1.49 GB | 208 MB |
| Compressed size | 385 MB | 50.3 MB |
| System packages | 429 | 105 |
| Includes `gcc`, `make`, `git` and `curl` | Yes | No |

The multi-stage image is about 86% smaller, because it starts from the slim image and leaves the first stage behind.

`requests` doesn't need a compiler, so a single stage on `python:3.12-slim` is just as small here: the image from exercise 8 is 198 MB. Multi-stage builds help most when a package needs tools like `gcc` to install.

### 11. Run a Django app in a container

This exercise puts a Django project in a container. Its home page returns a message and the value of `APP_ENV`.

The project has since moved to PostgreSQL, so the current code needs the setup in [exercise 16](#16-connect-django-to-postgresql-over-a-network). The commands below work with [the first version of the project](https://github.com/zarishnasir123/Docker-Practice/tree/e49163b/django-docker-practice), which didn't need a database server:

```bash
docker build -t django-practice-image django-docker-practice
docker run -d --rm --name django-practice -p 127.0.0.1:8085:8000 django-practice-image
```

Open <http://localhost:8085> in a browser. The response is:

```json
{"message": "Django backend is running", "environment": "development"}
```

The Dockerfile starts the app with this command:

```dockerfile
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

By default, `runserver` only accepts connections from inside the container. `0.0.0.0` lets it accept connections from outside, so the published port works.

It took a few tries to get the page to load:

| What I saw | Cause | Fix |
| --- | --- | --- |
| The browser refused to connect, and `docker ps` didn't list the container | `requirements.txt` was empty, so Django wasn't installed and the container crashed on start | Added `Django==5.2.20` to the file and rebuilt the image |
| The same error after fixing the file | The rebuild had failed with a Docker connection error, so `docker run` used the old image | Built again and checked that the build finished before running it |

This setup uses Django's development server and default settings, which are fine for practice but not for production.

### 12. Keep data with a named volume

The script in `volumes-practice` adds a line to `data/visits.txt` each time it runs, then prints the total. First, without a volume:

```bash
docker build -t volume-demo volumes-practice
docker run --name no-volume volume-demo
docker start -a no-volume
docker rm no-volume
docker run --rm volume-demo
```

Then with a named volume, using a new container each time:

```bash
docker volume create visits-data
docker run --rm -v visits-data:/app/data volume-demo
docker run --rm -v visits-data:/app/data volume-demo
```

| What I did | Total visits |
| --- | --- |
| No volume, first run | 1 |
| No volume, same container started again | 2 |
| No volume, container deleted and a new one started | 1, because the data was lost |
| Named volume, first container | 1 |
| Named volume, second container | 2, because the data was kept |

### 13. Share files with a bind mount

A bind mount connects a folder on my machine to a folder in the container. This command opens a shell in a small Linux container with `bind-mount-practice` available at `/data`:

```bash
docker run --rm -it -v "${PWD}/bind-mount-practice:/data" alpine sh
```

Inside the container, I can read a file from my machine and create a new one:

```bash
cat /data/message.txt
echo "Created inside Docker" > /data/docker-file.txt
```

`docker-file.txt` then appears in the folder on my machine and stays there after the container is deleted. Edits to `message.txt` on my machine also show up in the container straight away.

| | Named volume | Bind mount |
| --- | --- | --- |
| Where the data is | Managed by Docker | A folder I choose |
| Example | `-v visits-data:/app/data` | `-v "${PWD}/bind-mount-practice:/data"` |
| Good for | Databases and app data | Editing code during development |

### 14. Keep a PostgreSQL database in a volume

This exercise uses a volume for a real database. I started PostgreSQL with its data folder in a named volume:

```bash
docker volume create postgres-practice-data
docker run -d --name postgres-practice -e POSTGRES_USER=student -e POSTGRES_PASSWORD=change-me -e POSTGRES_DB=school -v postgres-practice-data:/var/lib/postgresql/data postgres:17
docker exec -it postgres-practice psql -U student -d school
```

In `psql`, I created a table and added three students. For example:

```sql
CREATE TABLE students (id SERIAL PRIMARY KEY, name VARCHAR(100), course VARCHAR(100));
INSERT INTO students (name, course) VALUES ('Student 1', 'Docker'), ('Student 2', 'Python'), ('Student 3', 'Backend Engineering');
```

Then I deleted the container and started a new one with the same volume:

```bash
docker stop postgres-practice
docker rm postgres-practice
docker run -d --name postgres-practice-v2 -e POSTGRES_USER=student -e POSTGRES_PASSWORD=change-me -e POSTGRES_DB=school -v postgres-practice-data:/var/lib/postgresql/data postgres:17
docker exec postgres-practice-v2 psql -U student -d school -c "SELECT COUNT(*) FROM students;"
```

The new container still had all three rows. Its log shows why: PostgreSQL found the existing database in the volume and skipped its first-time setup.

The `POSTGRES_` settings are only used during that first setup, so changing the password in a later `docker run` doesn't change it in an existing volume.

### 15. Connect containers over a network

First, I started an nginx web server on Docker's default network and looked up its IP address:

```bash
docker run --rm -d --name network-web nginx:alpine
docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' network-web
```

Another container can open the page with that IP address, but not with the name `network-web`. Docker can also give the container a different IP address the next time it starts.

A custom network solves this. I created one and started both containers on it:

```bash
docker network create backend-network
docker run --rm -d --name web-server --network backend-network nginx:alpine
docker run --rm -it --name client --network backend-network alpine sh
```

Inside the `client` container, the web server's name works as its address:

```bash
wget -qO- http://web-server:80
nslookup web-server
```

| Where the other container runs | By IP address | By name |
| --- | --- | --- |
| Default network, same as the web server | Works | Fails with `bad address` |
| Custom network, same as the web server | Works | Works |

`nslookup` shows that the answer comes from `127.0.0.11`, Docker's built-in DNS server. It turns container names into IP addresses on custom networks.

### 16. Connect Django to PostgreSQL over a network

This exercise combines a custom network, a volume and environment variables. Django runs in one container and PostgreSQL in another. First, the network, the volume and the database:

```bash
docker network create django-db-network
docker volume create django-network-db-data
docker run -d --name practice-db --network django-db-network -e POSTGRES_DB=practice_db -e POSTGRES_USER=django -e POSTGRES_PASSWORD=change-me -v django-network-db-data:/var/lib/postgresql/data postgres:17
```

Once the database is ready, build and start Django, then create its tables:

```bash
docker build -t django-network-image django-docker-practice
docker run --rm -d --name practice-web --network django-db-network -p 127.0.0.1:8087:8000 -e DB_HOST=practice-db -e DB_NAME=practice_db -e DB_USER=django -e DB_PASSWORD=change-me django-network-image
docker exec practice-web python manage.py migrate
```

Open <http://localhost:8087> in a browser. The response is:

```json
{"message": "Live code changes are working", "environment": "local"}
```

- `DB_HOST=practice-db` is the database container's name. Django can use it because both containers are on `django-db-network`.
- `settings.py` reads the database settings from environment variables, so the password isn't in the code.
- `environment` is `local` because the Dockerfile no longer sets `APP_ENV`, so the code uses its own default.
- Only Django publishes a port. The database can't be reached from my machine's ports, only from containers on its network.

To see code changes without rebuilding, share the project folder with the container by adding this to the `docker run` command for Django:

```bash
-v "${PWD}/django-docker-practice:/app"
```

Django's development server then reloads each time a file is saved.

### 17. Start several containers with Docker Compose

Until now, each container needed its own long `docker run` command. Compose puts those settings in one file. [`compose-practice/compose.yaml`](compose-practice/compose.yaml) describes two services: an nginx web server and a PostgreSQL database.

| In `compose.yaml` | Same as |
| --- | --- |
| `image: postgres:17` | The image name in `docker run` |
| `ports:` | `-p` |
| `environment:` | `-e` |
| `volumes:` | `-v`, and `docker volume create` for the volumes listed at the end of the file |

Start both from the `compose-practice` folder:

```bash
cd compose-practice
docker compose up -d
docker compose ps
```

Open <http://localhost:8090> in a browser to see the nginx welcome page.

- Compose also creates a network for the project, so the containers can reach each other by service name.
- It names everything after the folder, such as `compose-practice-web-1` for a container and `compose-practice_db-data` for the volume.

Stop and remove the containers when you're done:

```bash
docker compose down
```

The volume stays, so the database keeps its data. `docker compose down -v` deletes the volume too.

### 18. Run Django, PostgreSQL and a worker with Docker Compose

Backend projects often run a second process next to the web app, for example to send emails. The [Compose file in `django-docker-practice`](django-docker-practice/compose.yaml) has three services: `web`, `worker` and `db`. The worker only prints a message every five seconds, so I can focus on how the services work together.

```bash
cd django-docker-practice
docker compose up -d --build
docker compose exec web python manage.py migrate
docker compose logs worker
```

Open <http://localhost:8088> in a browser. The response is:

```json
{"message": "Live code changes are working", "environment": "local"}
```

The log shows that the worker is running too:

```text
worker-1  | Background worker is processing...
worker-1  | Background worker is processing...
```

- `web` and `worker` are built from the same Dockerfile. `command` in the Compose file replaces the Dockerfile's `CMD`, so the worker runs `worker.py` instead of the Django server.
- The `db` service has a health check that runs `pg_isready` every five seconds.
- `depends_on` with `condition: service_healthy` makes `web` and `worker` wait until that check passes.

At first, only `worker` had the database settings, so Django couldn't connect to the database and its page didn't load. Settings under one service don't apply to the others, so `web` needs its own `environment` and `depends_on` sections.

The password in both Compose files is only for practice on my machine. In a real project it belongs in a file that isn't committed, as in [exercise 21](#21-keep-a-password-in-a-secret-file).

### 19. Tag image versions and push one to Docker Hub

The script in `tag-practice` prints its version. I built version 1.0, changed the number in `app.py` and built version 2.0. The file is at 2.0 now, so change it to 1.0 before the first build:

```bash
docker build -t tag-demo:1.0 tag-practice
```

Then change it back to 2.0 and build again:

```bash
docker build -t tag-demo:2.0 tag-practice
docker tag tag-demo:2.0 tag-demo:latest
```

| Command | Output |
| --- | --- |
| `docker run --rm tag-demo:1.0` | `Application Version 1.0` |
| `docker run --rm tag-demo:2.0` | `Application Version 2.0` |
| `docker run --rm tag-demo:latest` | `Application Version 2.0` |

- Version 1.0 still works after building 2.0, so I can go back to it at any time.
- `docker images` shows the same image ID for `2.0` and `latest`, because both tags point to one image.

To push version 2.0 to Docker Hub, I gave it a name that starts with my username. Use your own username here:

```bash
docker login
docker tag tag-demo:2.0 zarishnasir123/tag-demo:2.0
docker push zarishnasir123/tag-demo:2.0
```

Pulling it again with `docker pull zarishnasir123/tag-demo:2.0` showed that it had reached Docker Hub.

### 20. Run a container without root

`docker run --rm python:3.12-slim whoami` prints `root`, so an app in that image runs as root by default. The Dockerfile in `security-practice` creates a normal user and switches to it:

```dockerfile
RUN useradd --create-home appuser
COPY app.py .
USER appuser
```

The script prints the ID of the user it runs as:

```bash
docker build -t security-demo security-practice
docker run --rm security-demo
docker run --rm --user root security-demo
docker run --rm security-demo touch test.txt
```

| Command | Result |
| --- | --- |
| Default | `User ID: 1000`, which is `appuser` |
| With `--user root` | `User ID: 0`, which is root |
| `touch test.txt` as `appuser` | `Permission denied`, because `/app` belongs to root |

- If someone breaks into the app, they don't get root permissions inside the container.
- `RUN` and `useradd` don't work in PowerShell. `RUN` is a Dockerfile instruction, and `useradd` is a Linux command that runs inside the image during the build.

### 21. Keep a password in a secret file

The script in `secrets-practice` gets its normal settings from a `.env` file and its password from a Compose secret. Git ignores both files, so create them first:

| File in `secrets-practice` | Content |
| --- | --- |
| `.env` | `APP_ENV=development` on one line and `DB_HOST=postgres` on the next |
| `secrets/db_password.txt` | Any practice password |

Then run the script from that folder:

```bash
cd secrets-practice
docker compose run --rm --build app
```

Expected output:

```text
Environment: development
Database host: postgres
Password configured: True
```

- `env_file` turns the lines in `.env` into environment variables.
- `secrets` puts the password in the container as the file `/run/secrets/db_password`, and the script reads it from there.
- The Dockerfile only copies `app.py`, so the password isn't in the image.

My first run failed with `Is a directory: '/run/secrets/db_password'`. The password file wasn't in the `secrets` folder, so Docker created an empty folder with its name. I had to delete that folder before I could put the file in its place.

### 22. Prepare an app for production

`production-practice` is a small Flask app that brings together ten good habits. The comments in its files use the same numbers:

| # | Best practice | Why |
| --- | --- | --- |
| 1 | Small base image with a fixed version | Smaller downloads, and the Python version doesn't change by surprise |
| 2 | Install packages before copying the code | Code changes build faster |
| 3 | Run as a normal user | Fewer permissions if someone breaks into the app |
| 4 | Health check | Docker can tell whether the app still responds |
| 5 | `gunicorn` instead of Flask's development server | The development server isn't made for real traffic |
| 6 | `.dockerignore` | Keeps files the app doesn't need out of the build |
| 7 | A version tag on the image | I can tell releases apart and go back to an older one |
| 8 | Settings in environment variables | The same image works in every environment |
| 9 | `restart: unless-stopped` | The app starts again after a crash |
| 10 | `mem_limit: 256m` | One container can't use all the memory |

Start it from its folder:

```bash
cd production-practice
docker compose up -d --build
docker compose ps
```

After about 10 seconds, the status shows `(healthy)`. Open <http://localhost:8091> in a browser. The response is:

```json
{"environment":"production","message":"Production practice is running"}
```

To test the restart policy, stop the app's main process from inside the container:

```bash
docker compose exec app python -c "import os; os.kill(1, 15)"
docker compose ps
```

Docker starts the app again, so the page still opens and the "Up" time starts over.

- The restart policy reacts when the app stops. An app that still runs but fails its health check is only marked `unhealthy`, and Docker doesn't restart it.
- The container also starts again with Docker Desktop, until `docker compose down` removes it.

### 23. Run tests automatically with GitHub Actions

Continuous integration (CI) means that every change is tested automatically. `CI-Practice` has a small `add` function and a unit test for it. The workflow in [`.github/workflows/ci.yaml`](.github/workflows/ci.yaml) runs that test on every push to `main`. These are its first three steps:

| Step | What it does |
| --- | --- |
| `actions/checkout` | Downloads the code from the repository |
| `actions/setup-python` | Installs Python 3.12 |
| `python -m unittest -v` | Runs the tests in `CI-Practice` |

If a test fails, the command returns an error and GitHub marks the push with a red cross. A green tick means everything passed. The results are in the [Actions tab](https://github.com/zarishnasir123/Docker-Practice/actions).

To run the same test in a container, without installing Python:

```bash
docker run --rm -v "${PWD}/CI-Practice:/app" -w /app python:3.12-slim python -m unittest -v
```

The output includes:

```text
test_add (test_app.TestApplication.test_add) ... ok
```

My first version of the workflow had two mistakes:

- The file was in `CI-Practice/.github/workflows`. GitHub only reads workflows from `.github/workflows` in the main folder, so it would never have run.
- The test step would have started in the main folder, where there are no tests. `working-directory: CI-Practice` makes it run in the right place.

### 24. Build and push an image with GitHub Actions

In exercise 19, I built an image and pushed it to Docker Hub by hand. Now the workflow does it after the test passes. These are its last three steps:

| Step | What it does |
| --- | --- |
| Login to Docker Hub | Logs in with an access token stored as a GitHub secret |
| Build Docker image | Builds the image from `CI-Practice` with two tags |
| Push Docker image | Uploads both tags to Docker Hub |

The setup took three steps:

1. Create a repository named `ci-demo` on Docker Hub.
2. In the Docker Hub account settings, create a personal access token with **Read & Write** permission. The default permission can't push images.
3. In the GitHub repository, go to **Settings > Secrets and variables > Actions** and save the token as `DOCKERHUB_TOKEN`.

To use this workflow in another repository, change the Docker Hub username in `ci.yaml` as well.

After a push to `main`, the new image is on [Docker Hub](https://hub.docker.com/r/zarishnasir123/ci-demo):

```bash
docker pull zarishnasir123/ci-demo:latest
docker run --rm zarishnasir123/ci-demo:latest
```

It prints the result of `add(2, 3)`:

```text
5
```

- Each image gets the tag `latest` and the ID of its Git commit, so I can tell which code is in it and go back to an older version.
- The steps run in order, and a failed step stops the rest. If the test fails, no image is built or pushed.
- The workflow publishes the image, but it doesn't update a server that runs it.

### 25. Update an app and roll it back

This exercise simulates a deployment on my own machine. The Compose file in `deployment-practice` doesn't name a fixed version. It reads the tag from a variable:

```yaml
image: "deploy-demo:${APP_VERSION}"
```

Git ignores `.env` files, so first create one in `deployment-practice` with this line:

```text
APP_VERSION=1.0
```

Build version 1.0:

```bash
cd deployment-practice
docker build -t deploy-demo:1.0 .
```

Then change `index.html` to version 2.0:

```html
<h1>Application Version 2.0</h1>
<p>New application release</p>
```

Build it with a new tag, and start the app:

```bash
docker build -t deploy-demo:2.0 .
docker compose up -d
```

To change the version, edit `APP_VERSION` in `.env` and run `docker compose up -d` again. Refresh <http://localhost:8095> after each step:

| Step | `APP_VERSION` | Page shows |
| --- | --- | --- |
| Deploy the first version | `1.0` | `Application Version 1.0` |
| Update | `2.0` | `Application Version 2.0` |
| Roll back | `1.0` | `Application Version 1.0` |

- The first step shows version 1.0 even though `index.html` already says 2.0, because the container uses the file inside the image.
- Compose sees that the image has changed, removes the old container and creates a new one. The page can be unavailable for a moment while that happens.
- The same idea works with the images from exercise 24, because each one is tagged with its commit ID.
- This only rolls back the app. If the new version has changed the database structure, the old version might not work with it, so a real deployment also needs database backups.

## Useful commands

| Command | What it does |
| --- | --- |
| `docker pull <image>` | Download an image from Docker Hub |
| `docker build -t <image> <folder>` | Build an image from the Dockerfile in a folder and name it (`.` means the current folder) |
| `docker build --build-arg PYTHON_VERSION=3.13 -t <image> <folder>` | Build an image with a different value for an `ARG` |
| `docker build -f <Dockerfile> -t <image> <folder>` | Build an image from a Dockerfile with a different name |
| `docker images` | List local images |
| `docker run --name <name> <image>` | Create and start a container with a chosen name |
| `docker run --rm <image>` | Run a container and remove it when it exits |
| `docker run --rm <image> <argument>` | Run a container with an argument that replaces the default from `CMD` |
| `docker run -d <image>` | Run a container in the background |
| `docker run -p 8080:8000 <image>` | Connect port 8080 on my machine to port 8000 in the container |
| `docker run -e APP_ENV=testing <image>` | Set an environment variable in the container |
| `docker run -v <volume>:<container folder> <image>` | Store a container folder in a named volume |
| `docker run -v "${PWD}/<folder>:<container folder>" <image>` | Share a folder on my machine with the container |
| `docker run -w <container folder> <image>` | Start a container in a different working folder |
| `docker start -a <container>` | Start a stopped container again and show its output |
| `docker exec -it <container> <command>` | Run a command inside a running container |
| `docker volume create <volume>` | Create a named volume |
| `docker volume ls` | List volumes |
| `docker volume rm <volume>` | Delete a volume and all its data |
| `docker network create <network>` | Create a custom network |
| `docker network ls` | List networks |
| `docker network inspect <network>` | Show a network's details and the containers on it |
| `docker run --network <network> <image>` | Start a container on a network |
| `docker run --user root <image>` | Start a container as a different user |
| `docker compose up -d` | Create and start everything in `compose.yaml` |
| `docker compose up -d --build` | Same, but rebuild the images first |
| `docker compose ps` | List the project's containers |
| `docker compose logs <service>` | Show a service's output |
| `docker compose run --rm <service>` | Run a service once and remove its container when it exits |
| `docker compose exec <service> <command>` | Run a command inside a running service |
| `docker compose down` | Stop and remove the project's containers and network |
| `docker compose down -v` | Same, but also delete its volumes and their data |
| `docker tag <image> <new name>` | Give an image another name or tag |
| `docker login` | Log in to Docker Hub |
| `docker push <username>/<image>:<tag>` | Upload an image to Docker Hub |
| `docker ps` | List running containers |
| `docker ps -a` | List all containers, including stopped ones |
| `docker stats --no-stream` | Show how much CPU and memory containers use |
| `docker logs <container>` | Show a container's output |
| `docker stop <container>` | Stop a running container |
| `docker rm <container>` | Remove a stopped container |
| `docker rmi <image>` | Remove an image |

## Progress

- [x] Pull images from Docker Hub
- [x] Write a Dockerfile
- [x] Build and run a custom image
- [x] Change the code and rebuild the image
- [x] Copy a folder into an image
- [x] Install a package with `RUN`
- [x] Use `ENTRYPOINT` with a default argument from `CMD`
- [x] Run a web API in a container and publish its port
- [x] Pass configuration with environment variables
- [x] Choose the Python version with a build argument
- [x] Install dependencies from `requirements.txt` and speed up builds with layer caching
- [x] Keep files out of an image with `.dockerignore`
- [x] Compare single-stage and multi-stage builds
- [x] Run a Django app in a container
- [x] Persist data with volumes
- [x] Share files with a container using bind mounts
- [x] Keep a PostgreSQL database in a volume
- [x] Connect containers over a Docker network
- [x] Connect Django to PostgreSQL over a Docker network
- [x] Start several containers with Docker Compose
- [x] Run a background worker that waits for a healthy database
- [x] Tag image versions
- [x] Push an image to Docker Hub
- [x] Run a container without root
- [x] Keep a password in a Compose secret
- [x] Set up an app with production best practices
- [x] Run tests automatically with GitHub Actions
- [x] Build an image and push it to Docker Hub with GitHub Actions
- [x] Run an API and a database together with Docker Compose
- [ ] Update an app to a new version and roll it back
