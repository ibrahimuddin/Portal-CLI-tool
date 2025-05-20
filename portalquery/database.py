import mysql.connector
import yaml

with open('/etc/mysql_ops_readonly.yaml', 'r') as file:
    credentials = yaml.safe_load(file)
    username, password = next(iter(credentials.items()))

db = mysql.connector.connect(
    host="ermysql1.er.kcl.ac.uk",
    user=username,
    password=password,
    database="er_portal"
)