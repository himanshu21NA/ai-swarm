pg_ctl -D /usr/local/var/postgres start

createdb ai_swarm_db
createuser -P 12345   # -P prompts for a password
psql -d ai_swarm_db -c "GRANT ALL PRIVILEGES ON DATABASE ai_swarm_db TO myuser;"

psql -h localhost -U 12345 -d ai_swarm_db