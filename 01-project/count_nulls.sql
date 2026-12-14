/*
-------------------------------------------------------------------------------
Name of the function : count_nulls
Purpose : Loop/iter over a table and count nulls in each colum

Variables : tb_name  = table name

Example:

SELECT count_nulls('avon_and_somerset_street_sep26');

NOTE: AI assisted code
-------------------------------------------------------------------------------
*/

CREATE OR REPLACE FUNCTION count_nulls(tb_name TEXT)
RETURNS TABLE (col_name TEXT, null_count BIGINT)
LANGUAGE plpgsql
AS $$
DECLARE col RECORD;
BEGIN
FOR col IN
SELECT c.column_name as col_name
FROM information_schema.columns c
WHERE table_name = tb_name AND table_schema = 'public' ORDER BY ordinal_position
LOOP
RETURN QUERY EXECUTE format(
'SELECT %L, COUNT(*) FROM %I.%I WHERE %I IS NULL',
col.col_name,
'public',
tb_name,
col.col_name
);
END LOOP;
END;
$$;
