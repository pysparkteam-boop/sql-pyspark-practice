SELECT strftime(login_day, '%Y-%m') AS month_key, count(DISTINCT reader) AS readers
FROM logins
GROUP BY 1;
