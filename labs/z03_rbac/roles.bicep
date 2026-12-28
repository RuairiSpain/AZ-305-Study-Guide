// Least privilege: blob read only, on one storage account
param principalId string
param storageName string
resource sa 'Microsoft.Storage/storageAccounts@2024-01-01' existing = { name: storageName }
resource ra 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(sa.id, principalId, 'reader')
  scope: sa
  properties: {
    principalId: principalId
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '2a2b9908-6ea1-4ae2-8e65-a410df84e7d1')
  }
}
