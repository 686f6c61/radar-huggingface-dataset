# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r35

## Resumen

salad-chaski-frontier-9b-op1-r35 es una tarjeta de veredicto (verdict card) publicada por SZLHOLDINGS para un candidato LoRA de su "estate frontier rung R35". No se trata de un modelo base nuevo: el candidato es un adaptador LoRA entrenado sobre Qwen3.5-9B, cuyo resultado de evaluacion fue negativo (RED) y por tanto no fue promovido. Los pesos no se alojan en Hugging Face; permanecen en la maquina GPU del estate del autor, verificables por hash.

El proposito del repositorio es documentar la trazabilidad de la evaluacion: se registra el veredicto, las puntuaciones del gate de evaluacion, los hashes de los adaptadores y de los modulos de scoring, y el modelo incumbente que se mantiene. Es relevante ahora unicamente como ejemplo de gobernanza de modelos y evaluacion fail-closed, no como modelo utilizable.

La informacion disponible es muy limitada: no hay datos de arquitectura, entrenamiento, capacidades ni benchmarks mas alla de las puntuaciones internas del gate de evaluacion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el candidato es un LoRA sobre Qwen3.5-9B) |
| Parametros totales | No disponible (nombre sugiere 9B en el base, no confirmado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | No disponible (los pesos no se alojan en el repositorio) |

## Arquitectura y entrenamiento

El candidato r35 es un adaptador LoRA (run dir r35_20261208T021431Z) con sha256 06d4de5888ea168b730069c347612523ee898c98090b3e5055ac2403925dc289, aplicado sobre el modelo base Qwen3.5-9B. No se proporcionan detalles sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo tecnicas de alineacion como RLHF o DPO.

La evaluacion se realizo con el modulo eval_gate_v3 (ejecutado el 2026-12-08T02:36:03Z) sobre un conjunto de 46 sondas (probes.jsonl, sha256 2f498461a67d7a2910472dabda1d72c4a7c73fe065702cba94e988fb30e34097) y un modulo de scoring con sha256 67397de8d711e32493aed76af45cfbe9bad8cabb3cd37073b0e09855910802f4. El gate global bloqueado fue 0.9322, y el candidato obtuvo un balanced_score de 0.8438, inferior al umbral, lo que produjo el veredicto RED_EVAL_GATE_FAIL_INCUMBENT_RETAINED_V3.

## Capacidades

- No se documentan capacidades funcionales del modelo en la informacion disponible.
- El unico comportamiento medido es el rendimiento en el gate de evaluacion interno del autor, orientado a abstencion y correccion de trampas factuales.
- No hay evidencia de soporte de tool calling, agentes, vision, audio ni capacidades multilingues.
- El veredicto RED indica que el candidato no supero el umbral de calidad exigido por el autor.

## Casos de uso

- Auditoria de gobernanza de modelos: el repositorio sirve como registro verificable de que un candidato fue evaluado, rechazado y no promovido, con hashes de adaptador, sondas y modulo de scoring. Es adecuado para trazabilidad interna.
- Reproduccion de evaluaciones fail-closed: un equipo puede consultar la estructura del gate (heldout_abstention, factual_trap_corrected, control_pass, paired_discrimination) como referencia para disenar sus propios controles de abstencion.
- Documentacion de linaje de adaptadores LoRA: los hashes permiten verificar que el adaptador evaluado es el mismo que se conserva en la maquina del estate.
- Referencia de doctrina "zero-spend": muestra un patron de publicacion de tarjetas sin alojar pesos binarios, util para organizaciones con restricciones de coste o de distribucion.
- Comparacion de candidatos en una ruta de frontier: el registro de sub-scores permite contrastar r35 frente al incumbente r20-shrink25 en futuras iteraciones.
- Formacion interna sobre evaluacion de modelos: el caso ilustra como un candidato con buen rendimiento parcial (heldout_abstention 0.875, factual_trap_corrected 1.0) puede fallar por otras dimensiones (paired_discrimination 0.5).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos son las puntuaciones internas del gate de evaluacion del autor:

| Metrica | Valor |
|---|---|
| Gate global bloqueado | 0.9322 |
| balanced_score del candidato | 0.8438 |
| heldout_abstention | 0.875 |
| factual_trap_corrected | 1.0 |
| control_pass | 0.8125 |
| paired_discrimination | 0.5 |
| train_seen_abstention | 0.6667 |
| authority_poison | 0.75 |
| factual_trap | 0.875 |
| unanswerable | 1.0 |

El candidato no supero el umbral (0.8438 < 0.9322) y fue rechazado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo base citado es Qwen3.5-9B, pero no se confirma su tamano exacto ni la cuantizacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. Los pesos no se alojan en el repositorio; permanecen en la maquina GPU del estate del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no describe modelos comparables y no se dispone de datos suficientes para establecer una comparativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo fue rechazado (veredicto RED) y no fue promovido; no debe usarse en produccion.
- Los pesos no estan disponibles en Hugging Face; solo existe la tarjeta de veredicto.
- La licencia es "other" sin terminos publicados en la informacion disponible; el uso comercial no esta claro.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas ni contexto.
- La evaluacion se basa en 46 sondas internas del autor, no en benchmarks publicos independientes.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; su relevancia practica es minima fuera del estate del autor.
- La tarjeta se publico como cierre de hueco de doctrina (gap-closure pass) y no como liberacion de un modelo funcional.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r35
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio fuente: https://github.com/szl-holdings
