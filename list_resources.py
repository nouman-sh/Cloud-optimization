from azure.identity import AzureCliCredential
from azure.mgmt.resource import ResourceManagementClient

credential = AzureCliCredential()

# Step 3: Replace with your Subscription ID (you got it from 'az account show')
subscription_id = "c23c0b22-554e-496b-8bf7-34c37c91b62e"

# Step 4: Create a Resource client
resource_client = ResourceManagementClient(credential, subscription_id)

# Step 5: Loop through all resources in your subscription and print details
for resource in resource_client.resources.list():
    print("Name:", resource.name)
    print("Type:", resource.type)
    print("Location:", resource.location)
    print("-" * 40)  # just a separator line