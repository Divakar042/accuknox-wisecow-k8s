FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
       cowsay \
       fortune-mod \
       fortunes-min \
       netcat-openbsd \
       python3-minimal \
       ca-certificates \
    && rm -rf /var/lib/apt/lists/* \
    && ln -s /usr/games/cowsay /usr/local/bin/cowsay \
    && ln -s /usr/games/fortune /usr/local/bin/fortune

WORKDIR /opt/wisecow

COPY wisecow.sh /opt/wisecow/wisecow.sh
COPY server.py /opt/wisecow/server.py

RUN chmod 0755 /opt/wisecow/wisecow.sh /opt/wisecow/server.py \
    && chown -R 10001:10001 /opt/wisecow

EXPOSE 4499

USER 10001:10001

CMD ["/opt/wisecow/wisecow.sh"]
