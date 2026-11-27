---
name: comprobar-gastos-de-viaje
description: Revisa la relación de gastos de un viaje de trabajo contra la política de gastos de viaje y emite un dictamen por partida (aceptada, requiere aprobación o rechazada). Úsala cuando la persona pida revisar, validar o comprobar gastos, viáticos, facturas o reembolsos de un viaje.
license: CC-BY-4.0
metadata:
  autor: soporte-interno
  version: "1.0"
  include_tools: calcular_excedentes
---

# Comprobar gastos de viaje

## Pasos

1. Lee la política vigente con `leer_politica("gastos_de_viaje")`. No uses topes de memoria: la política es la fuente.
2. Para cada partida, identifica el concepto (`hospedaje`, `alimentos`, `transporte` u `otro`), el monto, el número de días o noches y si tiene comprobante fiscal.
3. Llama a `calcular_excedentes` con las partidas y los topes diarios de la política. La herramienta devuelve el tope total y el excedente de cada partida.
4. Decide el dictamen de cada partida con los criterios de [references/criterios.md](references/criterios.md).
5. Presenta el resultado con la plantilla de [assets/dictamen.md](assets/dictamen.md).

## Casos límite

- Si falta el monto, el concepto o el número de días de una partida, pide el dato; no lo supongas.
- Los montos están en unidades monetarias de ejemplo y dependen del país de cada organización.
- El cálculo de `calcular_excedentes` corresponde al programa [scripts/calcular_excedentes.py](scripts/calcular_excedentes.py); no lo repitas de memoria.
