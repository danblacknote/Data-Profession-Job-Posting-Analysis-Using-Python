import pandas as pd
from datasets import load_dataset
import matplotlib.pyplot as plt

dataset= load_dataset('lukebarousse/data_jobs')
df=dataset['train'].to_pandas()

#print(df.describe())
#print(df.head())
#print(df.groupby('job_title_short')['salary_year_avg'].agg(['min','max','median']))
us_job= df[df['job_country'] == "United States"]
us_sum=us_job.groupby('job_title_short')['salary_year_avg'].agg(['min','max','median','count'])

#print(us_sum)

date_count=df.job_posted_date.value_counts()
date_count.plot(kind='line')
#plt.xticks(rotation=45, ha='right')
#plt.show()

df=df.loc[:,'salary_rate':'salary_hour_avg'].dropna(subset='salary_rate')
print(df)


