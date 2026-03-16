# codespace-html-template

Quick Docker practice project for:

- Running **Python 2.7** code inside a container while host uses **Python 3.12**
- Running a simple **Node.js server**

## Project files

- `Dockerfile` → Python 2.7 image (`py2`)
- `test.py` → Python script that uses Python 2 features (`print`, `raw_input`, `xrange`, `long`, `basestring`)
- `server.Dockerfile` + `server.js` → Node server image (`server`)

---

## Python 2 in Docker

Host is Python 3.12, so `python test.py` on host fails for Python 2 syntax.  
Run it in the `py2` container instead.

### Build image

```bash
docker build . -t py2
```

### Run script

Run the original command:

```bash
docker run py2
```

Override the Dockerfile's CMD and interactive input:

```bash
docker run -it py2 python test.py
```

### Open a shell in a Python 2 container

```bash
docker run -it py2 /bin/bash
```

---

## Node server in Docker

### Build image

```bash
docker build . -f server.Dockerfile -t server
```

### Run with port mapping

```bash
docker run --rm -p 3000:3000 server
```

Send a request from your host machine:

```bash
curl http://127.0.0.1:3000/
```

### Common issue: `EADDRINUSE`

If port 3000 is already used, stop/remove running containers:

```bash
docker ps
docker stop <container_id>
docker rm <container_id>
```

Avoid mixing `--network=host` with `-p`; published ports are ignored in host network mode.
