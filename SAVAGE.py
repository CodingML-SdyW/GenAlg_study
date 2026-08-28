from collections import namedtuple

import polars as pl
import httpx as hx


fk = namedtuple('fk', ('table_name', 'column_name', 'value'))
def create_and_update_tables(data:list|dict,
							 table_name:str,
							 foreign_key:fk|None = None,
							 database_connection = None):

	if isinstance(data, dict):
		data = [data]
	for item in data:
		primary_key = None
		for key, value in item.items():
			if key == 'id':
				primary_key = value
			if isinstance(value, list|dict):
				if primary_key:
					create_and_update_tables(value, key,
											 fk(table_name, table_name[:-1] + '_id', primary_key))
				else:
					create_and_update_tables(value, key, foreign_key)
				del item[key]

	polars_df = pl.from_dicts(data,
						strict=False,
						infer_schema_length=None)

	database_connection.execute(f"""
		CREATE TABLE
		IF NOT EXISTS
		{table_name} (
			{'id VARCHAR PRIMARY KEY,' if primary_key else ''}
			{f'{foreign_key.column_name} VARCHAR,' if foreign_key else ''}
			)
	""")

	for key, value in polars_df.items():
		if key in database_connection.sql(f"""
		DESCRIBE {table_name}
		SELECT column_name)
		""")

create_and_update_tables(batch['events'],
						 'Events',
						 database_connection=db)
