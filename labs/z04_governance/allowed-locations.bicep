targetScope = 'subscription'
param allowed array = ['westeurope', 'northeurope']
resource pa 'Microsoft.Authorization/policyAssignments@2024-04-01' = {
  name: 'allowed-locations'
  properties: {
    policyDefinitionId: tenantResourceId('Microsoft.Authorization/policyDefinitions', 'e56962a6-4747-49cd-b67b-bf8b01975c4c')
    parameters: { listOfAllowedLocations: { value: allowed } }
    enforcementMode: 'DoNotEnforce'
  }
}
