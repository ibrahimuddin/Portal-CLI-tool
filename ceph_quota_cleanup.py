import mysql.connector
import yaml
import re
import pandas as pd
pd.set_option('display.max_columns', None)


with open('/etc/mysql_ops_readonly.yaml', 'r') as file:
    credentials = yaml.safe_load(file)
    username, password = next(iter(credentials.items()))

db = mysql.connector.connect(
    host="ermysql1.er.kcl.ac.uk",
    user=username,
    password=password,
    database="er_portal"
)
cursor = db.cursor()

def clean_name(name):
    name = re.sub(r"^er_", "", name)
    name = re.sub(r'^(prj|grp)_', '', name)
    return name

cursor.execute("SELECT * FROM `groups`")
rowz = cursor.fetchall()
colz = [desc[0] for desc in cursor.description]
df_portal = pd.DataFrame(rowz,columns=colz)
# print(df[['name', 'metadata']].head(50))
df_portal = df_portal.drop(columns=["id", "created_at", "updated_at", "deleted_at", "expires_at", "category", "description", "staff_only", "auto_accept", "requestable", "requestable_tpl", "visible", "readonly", "ad_ref", "ad_sync_at", "locked", "locked_at", "quota_ram", "quota_ram_used", "quota_cpu", "quota_cpu_used", "quota_disk_used", "quota_disk_rds", "quota_disk_rds_used", "quota_sites", "quota_sites_used", "sync_restricted_until", "tre", "title", "project", "metadata", "quota_nvme", "quota_nvme_used", "ad_gid", "pi_id"])

df_portal["clean_name"] = df_portal["name"].apply(clean_name)
df_portal = df_portal.drop(columns=["name"])
# print(df_portal.head(50))  




with open("quotas_output_2.txt", 'r') as file:
    lines = file.readlines()

cleaned_lines = []
for line in lines:
    if not line.startswith('-') and 'Path' not in line:
        cleaned_lines.append(line.strip())

quota_report = [line.split(maxsplit=6) for line in cleaned_lines]

quota_report = pd.DataFrame(quota_report, columns=[
    "Path",
    "Type",
    "Quota (GB)",
    "Usage (GB)",
    "Available (GB)",
    "Usage (%)",
    "Updated"
])

# quota_report["Path"] = quota_report["Path"].str.replace(r"^/cephfs/volumes/hpc_data_prj/", "", regex=True)
quota_report["Path"] = quota_report["Path"].str.extract(r"^/cephfs/volumes/hpc_data_(?:prj|grp)/([^/]+)/")
quota_report = quota_report.drop(columns=["Usage (%)","Updated", "Available (GB)", "Usage (GB)", "Type"])
quota_report.dropna(subset=["Path"], inplace=True)


merged_df = pd.merge(df_portal,quota_report, left_on="clean_name", right_on="Path", how="inner")
merged_df["Ceph Quota (GB)"] = merged_df["Quota (GB)"]
merged_df["Portal Quota (GB)"] = merged_df["quota_disk"]
merged_df = merged_df.drop(columns=["Quota (GB)", "quota_disk", "clean_name"])

merged_df.to_csv('merged_output.txt', sep='\t', index=False)


print(merged_df)