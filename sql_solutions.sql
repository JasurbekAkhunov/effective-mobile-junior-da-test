-- Блок 3. SQL
-- Решения для тестового задания Junior Data Analyst.


-- Задание 1. Абитуриенты
-- Создать колонку с позицией абитуриента в общем рейтинге.
-- При одинаковых баллах абитуриенты получают одинаковую позицию.

SELECT
    id,
    scores,
    RANK() OVER (ORDER BY scores DESC) AS rating_position
FROM examination
ORDER BY rating_position, id;


-- Если требуется строго уникальный порядковый номер, можно использовать:
-- ROW_NUMBER() OVER (ORDER BY scores DESC, id) AS rating_position


-- Задание 2. FULL JOIN
-- При уникальных ключах:
-- минимально 30 и максимально 50 строк.
--
-- Если ключи не уникальны и возможны дубликаты, максимум может быть 600 строк:
-- 30 * 20 = 600.


-- Задание 3. Покупки
-- Вывести ID клиентов, которые за последний месяц по всем своим счетам
-- совершили покупок меньше, чем на 5000 рублей.
-- Без подзапросов и оконных функций.
--
-- Предположение: покупка обозначается как type = 'BUY'.

SELECT
    a.client_id
FROM account AS a
LEFT JOIN "transaction" AS t
    ON t.account_id = a.id
    AND t.transaction_date >= CURRENT_DATE - INTERVAL '1 month'
    AND t.transaction_date < CURRENT_DATE
    AND t.type = 'BUY'
GROUP BY
    a.client_id
HAVING
    COALESCE(SUM(t.amount), 0) < 5000;
