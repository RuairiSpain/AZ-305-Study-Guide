{
 compute:Q("Do you need control of the operating system?",["Yes",R("VMs or scale sets","Spread across zones.","t-4-1")],
  ["No",Q("Containers?",["Yes, with the Kubernetes API",R("AKS","More control, more to run.","t-4-2")],["Yes, without it",R("Container Apps","Serverless containers.","t-4-2")],
   ["No",Q("What shape is the work?",["Web app or API",R("App Service","Managed web hosting.","t-4-1")],["Events and short tasks",R("Functions or Logic Apps","Code or connectors.","t-4-3")],["Large parallel jobs",R("Azure Batch","Scheduler and Spot nodes.","t-4-3")])])]),
 data:Q("What shape is the data?",["Relational",Q("SQL Server features needed?",["OS level",R("SQL Server on VM","You operate it.","t-2-1")],["Instance level",R("SQL Managed Instance","Agent, cross-database.","t-2-1")],["Database level",R("SQL Database","Pick tier and compute.","t-2-1")],["Not SQL Server",R("PostgreSQL or MySQL flexible server","Managed open source.","t-2-1")])],
  ["Documents or key-value",R("Cosmos DB, or Table storage if simple","Partition key first.","t-2-3")],["Files and objects",R("Blob, Data Lake, Files or NetApp Files","Match protocol and performance.","t-2-4")]),
 balance:Q("HTTP or HTTPS?",["Yes",Q("Global?",["Yes",R("Front Door","Edge proxy with WAF.","t-4-12")],["No",R("Application Gateway","Regional layer 7.","t-4-12")])],
  ["No",Q("Global?",["Yes",R("Global Load Balancer or Traffic Manager","Layer 4 or DNS.","t-4-12")],["No",R("Load Balancer","Regional layer 4.","t-4-12")])]),
 message:Q("What are you sending?",["Work that must be done",Q("Need ordering, transactions or topics?",["Yes",R("Service Bus","Sessions and dead-lettering.","t-4-4")],["No, just a simple backlog",R("Storage Queue","Cheap and large.","t-4-4")])],
  ["Notice that something happened",R("Event Grid","Reactive routing.","t-4-4")],["A high-volume stream",R("Event Hubs","Partitions and replay.","t-4-4")])
}
