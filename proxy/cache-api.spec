Name:           cache-api
Version:        1.0
Release:        1%{?dist}
Summary:        Python Flask Proxy with Caching (Valkey)

License:        MIT
Source0:        cache-api.py
Source1:        config-api.yaml

BuildArch:      noarch
Requires:       python3, python3-flask, python3-redis, python3-pyyaml, python3-requests

%description
Proxy server that caches Backend API responses in Valkey.

%install
mkdir -p %{buildroot}/usr/bin
mkdir -p %{buildroot}/etc/cache-api
mkdir -p %{buildroot}/lib/systemd/system

install -m 755 %{SOURCE0} %{buildroot}/usr/bin/cache-api.py
install -m 644 %{SOURCE1} %{buildroot}/etc/cache-api/config.yaml

cat <<EOF > %{buildroot}/lib/systemd/system/cache-api.service
[Unit]
Description=Cache API Proxy Service
After=network.target valkey.service

[Service]
Type=simple
ExecStart=/usr/bin/python3 /usr/bin/cache-api.py
Restart=always
Environment="CONFIG_PATH=/etc/cache-api/config.yaml"

[Install]
WantedBy=multi-user.target
EOF

%files
/usr/bin/cache-api.py
/etc/cache-api/config.yaml
/lib/systemd/system/cache-api.service
