FROM jenkins/jenkins:lts

USER root

# Потрібен лише клієнт Docker: команди виконує Docker хостової машини через docker.sock.
# Клієнт береться з офіційного образу docker, тому його версія відповідає сучасному Docker Engine.
COPY --from=docker:cli /usr/local/bin/docker /usr/local/bin/docker
COPY --from=docker:cli /usr/local/libexec/docker/cli-plugins/docker-buildx /usr/local/libexec/docker/cli-plugins/docker-buildx

COPY plugins.txt /usr/share/jenkins/ref/plugins.txt
RUN jenkins-plugin-cli --plugin-file /usr/share/jenkins/ref/plugins.txt
