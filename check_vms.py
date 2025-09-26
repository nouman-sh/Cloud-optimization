from azure.identity import AzureCliCredential
from azure.mgmt.resource import ResourceManagementClient
from azure.mgmt.compute import ComputeManagementClient
import csv

# Authenticate
credential = AzureCliCredential()
subscription_id = "c23c0b22-554e-496b-8bf7-34c37c91b62e"

# Clients
resource_client = ResourceManagementClient(credential, subscription_id)
compute_client = ComputeManagementClient(credential, subscription_id)


# Function 1: List all resources
def list_resources():
    print("\n--- All Resources ---")
    for resource in resource_client.resources.list():
        print(f"Name: {resource.name}, Type: {resource.type}, Location: {resource.location}")
    print("----------------------\n")


# Function 2: Check VMs and generate report
def check_vms():
    print("\nChecking all VMs...")
    with open("vm_report.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["VM Name", "State", "Recommendation"])

        for vm in compute_client.virtual_machines.list_all():
            resource_group = vm.id.split("/")[4]
            instance_view = compute_client.virtual_machines.instance_view(resource_group, vm.name)

            statuses = instance_view.statuses
            state = [s.display_status for s in statuses if s.code.startswith("PowerState")]

            if state:
                vm_state = state[0]
                if "stopped" in vm_state.lower():
                    rec = f"Deallocate {vm.name} to save cost"
                elif "running" in vm_state.lower():
                    rec = "VM running normally"
                else:
                    rec = f"Check VM status: {vm_state}"

                writer.writerow([vm.name, vm_state, rec])
                print(f"VM: {vm.name}, State: {vm_state}, Recommendation: {rec}")

    print("\n✅ Report saved as 'vm_report.csv'\n")


# Main Menu
def main():
    while True:
        print("=== Cloud Cost Optimizer ===")
        print("1. List all resources")
        print("2. Check VMs and generate report")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            list_resources()
        elif choice == "2":
            check_vms()
        elif choice == "3":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()
