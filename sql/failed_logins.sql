SELECT
   ip,
   COUNT(*) AS fails
   FROM logins
   WHERE success=0
   GROUP BY ip 
   ORDER BY fails DESC 
   LIMIT 10;