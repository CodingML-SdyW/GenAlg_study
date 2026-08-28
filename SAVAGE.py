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
			{f'{foreign_key.column_name} VARCHAR, FOREIGN KEY ({foreign_key.column_name} REFERENCES {foreign_key.table_name} (id))'
				if foreign_key else ''}
			)
	""")

	if primary_key and not foreign_key:
		database_connection.execute(f"""
			CREATE TABLE 
			IF NOT EXISTS
			{table_name} (
				id VARCHAR PRIMARY KEY
				)
		""")

	elif primary_key and foreign_key:
		database_connection.execute(f"""
			CREATE TABLE 
			IF NOT EXISTS
			{table_name} (
				id VARCHAR PRIMARY KEY,
				{foreign_key.column_name} VARCHAR, 
				FOREIGN KEY ({foreign_key.column_name} 
				REFERENCES {foreign_key.table_name} (id))
				)
		""")

	elif foreign_key and not primary_key:
		database_connection.execute(f"""
			CREATE TABLE 
			IF NOT EXISTS
			{table_name} (
				{foreign_key.column_name} VARCHAR, 
				FOREIGN KEY ({foreign_key.column_name} 
				REFERENCES {foreign_key.table_name} (id))
				)
		""")

create_and_update_tables(batch['events'],
						 'Events',
						 database_connection=db)
