#!/usr/bin/env bash
# Yandex API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Yandex API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search coffee
#   bash examples/curl.sh reviews "<business url>" # places 结果里的 url / the url from a places result
#   bash examples/curl.sh market "iphone 15"
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|reviews|market> <value>"}
value=${2:?"value: a keyword or a business url"}

case "$action" in
  search | market) params="{\"keyword\":\"$value\"}" ;;
  reviews)         params="{\"url\":\"$value\"}" ;;
  *) echo "unknown action: $action (use search, reviews or market)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"yandex\",\"action\":\"$action\",\"params\":$params}"
echo
