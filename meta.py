D="Write your design, then compare with the model answer."
LABS={"z01_monitor":("Logging and monitoring design",D),"z02_identity":("Identity design",D),
"z03_rbac":("Least privilege and Key Vault","Bicep. Creates resources if deployed."),
"z04_governance":("Hierarchy and policy","The policy assignment is set to not enforce."),
"z05_data":("Relational choices and protection",D),"z06_nosql":("Partition key skew","python partition_skew.py"),
"z07_storage":("Storage lifecycle","storage.sh creates billable resources."),"z08_bcdr":("Recovery objectives",D),
"z09_sla":("Composite SLA calculator","python sla.py"),"z10_compute":("Compute choices",D),
"z11_app":("Application architecture",D),"z12_migrate":("Migration planning","python transfer.py, then the design exercise."),
"z13_network":("Network design","python subnets.py, then the design exercise.")}
REQUIREMENTS="# The Python labs use the standard library only.\n"
