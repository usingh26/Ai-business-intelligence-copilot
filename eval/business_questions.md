# Business Questions

These questions represent the types of business queries that the AI Business
Intelligence Copilot should eventually understand and answer using the
warehouse schema.

## Sales and Orders

1. What was the total sales amount during a given month?

2. Which are the top 5 products by sales amount?

3. How many orders were placed in each order status?

4. How have the number of orders and sales amount changed month by month?

## Customer Analysis

5. Which regions generated the highest sales amount?

6. Which customer segments generated the highest sales amount?

## Returns Analysis

7. Which product categories have the highest returned amount?

8. What is the return rate for each product category?

## Support and Targets

9. How many support tickets were raised in each category and customer region?

10. How does actual monthly sales compare with the revenue target for each region?

---

## Notes and Assumptions

- These are business questions, not final SQL queries.
- Sales calculations must define how discounts and order statuses are handled.
- Customer region and segment analysis must account for customer history
  (`valid_from` and `valid_to`).
- Return-rate calculations must define the numerator and denominator clearly.
- Actual sales must be aggregated to region and month before comparison
  with revenue targets.
- Salary information is excluded because the handbook identifies it as
  restricted data.
- SQL queries and expected results will be added in a later stage.
