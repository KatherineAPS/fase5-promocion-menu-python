# Fase 5 – Evaluación Final POA · Problema 2

**Curso:** Fundamentos de Programación (213022B_2204) – UNAD
**Estudiante:** Katherine Alejandra Pinzon Suesca
**Programa:** 20303 – Ingeniería Electrónica
**Centro:** CEAD José Acevedo y Gómez

## Problema
Un restaurante gestiona su menú en una matriz `[Nombre del producto, Categoría, Precio base]`.
Se aplica un **15 % de descuento** a los productos que pertenezcan a la categoría objetivo
(**Plato fuerte**) **y** tengan un precio base **mayor a $30.000**. Si no se cumplen ambas
condiciones, se mantiene el precio base.

## Archivos
| Archivo | Descripción |
|---|---|
| `menu_restaurante.py` | Solución: matriz del menú, función `calcular_precio_final()` y reporte |

## Cómo ejecutar
```bash
python menu_restaurante.py
```

## Resultado esperado
- Bandeja paisa: $38.000 → $32.300
- Ajiaco santafereño: $32.000 → $27.200
- Los demás productos mantienen su precio (2 de 9 reciben la promoción).
