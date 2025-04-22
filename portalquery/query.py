import pandas as pd
from datetime import datetime
import json
from dateutil import parser
import numpy as np

import warnings
warnings.simplefilter(action='ignore', category=pd.errors.SettingWithCopyWarning)

class ProjectDataAnalyser:
    def __init__(self,filepath):
      pd.set_option('display.max_rows', None)
      pd.set_option('display.max_colwidth',None)

      self.data = pd.read_csv(filepath, delimiter='\t')
      self.data = self.data.drop(columns=['description', 'title', 'ad_ref'])
      self.data.rename(columns={"end_date" : "end-date"}, inplace=True)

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
        self.projects_without_pi = self.data[self.data['pi'].isna()]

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
        return df[column].to_numpy()
    
def main():

  # replace filepath with the correct filepath
  filepath = 'data/202502-results.txt'
  analyser = ProjectDataAnalyser(filepath)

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

  # e.g if you wanted to print the  names of the projects with empty meta data
  print('projects with empty meta data: ', analyser.get_array(analyser.empty_meta_data,'name'))

  # e.g if you wanted to print the pi's of the projects with invalid/ no end dates
  print('projects with invalid/ no end date: ' , analyser.get_array(analyser.invalid_or_no_end_date,'pi'))

  # e.g if you wanted to print the complete expired projects DataFrame
  print('expired_projects: ', analyser.expired_projects)


if __name__ == '__main__':
  main()