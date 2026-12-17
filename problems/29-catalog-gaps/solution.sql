SELECT i.line_id, i.sku FROM items i
WHERE NOT EXISTS (SELECT 1 FROM catalog c WHERE c.sku = i.sku);
