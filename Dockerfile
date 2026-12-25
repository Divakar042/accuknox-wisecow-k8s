FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
       cowsay \
       fortune-mod \
       netcat-openbsd \
       ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/wisecow

COPY wisecow.sh /opt/wisecow/wisecow.sh

RUN chmod 0755 /opt/wisecow/wisecow.sh \
    && ln -s /usr/games/cowsay /usr/local/bin/cowsay \
    && ln -s /usr/games/fortune /usr/local/bin/fortune

EXPOSE 4499

USER 10001

CMD ["/opt/wisecow/wisecow.sh"]
