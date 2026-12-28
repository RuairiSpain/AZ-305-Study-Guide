#!/usr/bin/env bash
# Creates billable resources. Usage: ./storage.sh <rg> <account>
set -euo pipefail
az storage account create -g "$1" -n "$2" --sku Standard_ZRS --kind StorageV2 \
  --allow-blob-public-access false --allow-shared-key-access false
az storage account blob-service-properties update -g "$1" -n "$2" \
  --enable-delete-retention true --delete-retention-days 14 --enable-versioning true
az storage account management-policy create -g "$1" --account-name "$2" --policy @lifecycle.json
