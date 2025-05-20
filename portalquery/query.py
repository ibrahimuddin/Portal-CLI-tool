import pandas as pd
from datetime import datetime
import json
from dateutil import parser
import numpy as np

import warnings
warnings.simplefilter(action='ignore', category=pd.errors.SettingWithCopyWarning)

import database

cursor = database.db.cursor()

# [('groups',), ('groups_emails',), ('groups_project_funders',), ('hpc_groups_view',), ('hpc_projects',), ('hpc_users_view',), ('inactive_users_view',), ('job_batches',), ('jobs',), ('migrations',), ('new_group_requests',), ('notifications',), ('os_projects',), ('personal_access_tokens',), ('project_funders',), ('rds_projects',), ('rechargeables',), ('site_deployments',), ('site_locations',), ('site_security_scans',), ('site_waf_exclusions',), ('sites',), ('ssh_pubkeys',), ('user_attributes',), ('user_groups',), ('user_sso_attributes',), ('users',), ('vdi_resources',)]
# cursor.execute("SELECT * FROM `groups`")
# rowz = cursor.fetchall()
# colz = [desc[0] for desc in cursor.description]
# print(pd.DataFrame(rowz,columns=colz).head(10))


class ProjectDataAnalyser:
    def __init__(self):
      pd.set_option('display.max_rows', None)
      pd.set_option('display.max_colwidth',None)

      cursor.execute("SELECT * FROM `groups`")
      rows = cursor.fetchall()
      columns = [description[0] for description in cursor.description]

      pd.set_option('display.max_columns', None)
      pd.set_option('display.max_rows', None)
      pd.set_option('display.width', 200)
      self.data = pd.DataFrame(rows,columns=columns)
      self.data = self.data.drop(columns=['description', 'updated_at', 'deleted_at' , 'staff_only', 'auto_accept', 'requestable', 'requestable_tpl', 'visible', 'readonly', 'ad_sync_at', 'locked', 'locked_at', 'quota_ram', 'quota_ram_used', 'quota_cpu', 'quota_cpu_used', 'quota_disk', 'quota_disk_used', 'quota_sites', 'quota_sites_used', 'sync_restricted_until', 'quota_nvme', 'quota_nvme_used', 'ad_gid', 'quota_disk_rds', 'quota_disk_rds_used', 'tre', 'project'])

      self.empty_meta_data = None
      self.projects_without_pi = None
      self.contains_end_date = None
      self.expired_projects = None
      self.invalid_or_no_end_date = None

      self.analyse()


    def analyse(self):
        self.extract_empty_meta_data()
        self.extract_projects_without_pi()
        self.extract_projects_with_end_date()
        self.extract_expired_projects()
        self.extract_projects_with_invalid_or_no_end_date()

    def extract_empty_meta_data(self):
        self.empty_meta_data = self.data[(self.data['metadata']=='[]') | (self.data['metadata'].isna())]
  
    def extract_projects_without_pi(self):
        self.projects_without_pi = self.data[self.data['pi_id'].isna()]

    def extract_projects_with_end_date(self):
        self.contains_end_date = self.data[
            self.data['metadata'].str.contains('end|end_date', case=False, na=False)
            ]
        
        self.contains_end_date['end-date'] = self.contains_end_date['metadata'].apply(self.extract_end_date)
        self.contains_end_date['parsed-date'] = self.contains_end_date['end-date'].apply(self.parse_end_date)

    def extract_expired_projects(self):
        timestamp = datetime.now()
        self.expired_projects = self.contains_end_date[self.contains_end_date['parsed-date']< timestamp]

    def extract_projects_with_invalid_or_no_end_date(self):
        self.invalid_or_no_end_date = self.contains_end_date[self.contains_end_date['parsed-date'].isna()]
        
    def parse_end_date(self,end_date):
      try:
          return parser.parse(end_date)
      except (ValueError, TypeError):
          return pd.NaT
    
    def extract_end_date(self,metadata):
          try:
              if isinstance(metadata, str):
                  metadata = json.loads(metadata)

              if isinstance(metadata, dict):
                  return metadata.get('end') or metadata.get('end_date')
              
          except Exception:
              pass
          return None
    
    def get_array(self, df, column):
        # to not truncate the output
        np.set_printoptions(threshold=np.inf)
        print(len(df))
        return df[column].to_numpy()
    
def main():

  analyser = ProjectDataAnalyser()

  """
  List of DataFrame's available : 
    - empty_meta_data 
    - projects_without_pi 
    - contains_end_date 
    - expired_projects 
    - invalid_or_no_end_date

  List of columns available : 
    - id
    - name
    - metadata
    - pi
    - end-date
    - parsed-date
  """

#   # e.g if you wanted to print the  names of the projects with empty meta data
#   print('projects with empty meta data: ', analyser.get_array(analyser.empty_meta_data,'name'))

#   # e.g if you wanted to print the pi's of the projects with invalid/ no end dates
#   print('projects with invalid/ no end date: ' , analyser.get_array(analyser.invalid_or_no_end_date,'pi'))

  # e.g if you wanted to print the complete expired projects DataFrame
#   pd.set_option('display.max_rows', None)
#   print('expired_projects: ', len(analyser.expired_projects))


if __name__ == '__main__':
  main()