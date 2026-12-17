# nndl-team-moe/captioning-moe

## Resumen

`nndl-team-moe/captioning-moe` es un repositorio de experimentos de investigación publicado por el equipo `nndl-team-moe` que agrupa 31 ejecuciones de entrenamiento de un modelo de captioning (generación de descripciones) con arquitectura Mixture of Experts (MoE). El repositorio no contiene un modelo final empaquetado, sino un conjunto de checkpoints organizados por run, cada uno con su estado de optimizador (`ckpt.pt`), el mejor checkpoint según NLL de desarrollo (`best.pt`), el historial de entrenamiento (`log.jsonl`) y el vocabulario empleado (`vocab.json`).

El objetivo del proyecto es comparar variantes de un bloque MoE frente a una línea base densa (identificada como `MoE layer -1`), variando la capa donde se inserta el bloque experto (bloque 1 o bloque 2), el coeficiente lambda de la penalización de balanceo (0.0, 0.001, 0.01 y 0.1), el esquema de balanceo (`word`, `split`, `pooled`) y la semilla (0, 1 y 2). Todos los runs se entrenaron durante 4 épocas, salvo `try_block2`, que solo completó 1 época.

Es relevante ahora porque documenta de forma reproducible una comparativa de ablaciones sobre MoE en una tarea de captioning, con métricas de NLL de desarrollo por run (en torno a 2.12-2.14 para los runs de 4 épocas), lo que permite analizar el efecto de la localización del bloque MoE y del término de balanceo. El tamaño del repositorio es de 10,3 GB y no se declara licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre un modelo de captioning; bloque MoE insertado en la capa 0 o 1, con línea base densa (`MoE layer -1`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`ckpt.pt` con estado de optimizador y `best.pt` solo con pesos del modelo); vocabulario en `vocab.json` |

## Arquitectura y entrenamiento

La model card describe un modelo de captioning con un bloque MoE configurable: los runs `block1_*` insertan el bloque experto en la capa 0 y los `block2_*` en la capa 1, mientras que `dense_*` (con `MoE layer -1`) actúa como línea base densa sin expertos. Existen además runs `shared_*` que exploran esquemas de compartición de expertos con balanceo `split` y `pooled`. No se detalla el número de expertos, la dimensión del modelo, el número de capas ni la función de enrutamiento.

El entrenamiento se realizó durante 4 épocas en la mayoría de los runs (1 época en `try_block2`) con tres semillas (0, 1 y 2) y cuatro valores de lambda para la penalización de balanceo: 0.0 (`nobal`), 0.001, 0.01 (`bal`) y 0.1. El esquema de balanceo predominante es `word`, con variantes `split` y `pooled` en los runs `shared_*`. La métrica registrada es la NLL de desarrollo por época en `log.jsonl`. No se especifica el dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de descripciones (captioning) de imágenes o entradas multimodales, según el nombre del proyecto (`nndl_project` captioning model).
- Evaluación mediante NLL de desarrollo por época, con checkpoints seleccionables (`ckpt.pt` para reanudar entrenamiento, `best.pt` para inferencia con el mejor NLL).
- Gestión de vocabulario propio por run mediante `vocab.json`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, modo thinking, audio ni visión más allá de la tarea de captioning implícita.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en arquitecturas MoE para captioning: el repositorio permite reproducir las ablaciones de localización del bloque MoE (capa 0 frente a capa 1) y comparar frente a la línea base densa usando los NLL de desarrollo registrados.
- Estudio del efecto del término de balanceo: los runs con lambda 0.0, 0.001, 0.01 y 0.1 permiten analizar cómo varía la NLL de desarrollo y el equilibrio de carga entre expertos.
- Análisis de robustez por semilla: las tres semillas por configuración permiten estimar la varianza del entrenamiento y distinguir mejoras reales de ruido.
- Reanudación de entrenamiento: `ckpt.pt` incluye el estado del optimizador, por lo que se puede continuar el entrenamiento desde la última época en entornos de investigación.
- Evaluación con el mejor checkpoint: `best.pt` (seleccionado por menor NLL de desarrollo) se puede cargar con `eval_models.py --ckpt best` para obtener métricas de inferencia sin necesidad de reentrenar.
- Integración en pipelines de generación de descripciones: el modelo puede emplearse como componente de captioning en sistemas de indexación o descripción automática, siempre que se valide su calidad en el dominio objetivo, ya que no se publican benchmarks estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, etc.). La única métrica reportada es la NLL de desarrollo por run, resumida a continuación:

| Run | MoE layer | Lambda | Balance | Seed | Epocas | Mejor dev NLL |
|---|---|---|---|---|---|---|
| `block1_bal_s0` | 0 | 0.01 | word | 0 | 4 | 2.1359 |
| `block1_bal_s1` | 0 | 0.01 | word | 1 | 4 | 2.1305 |
| `block1_bal_s2` | 0 | 0.01 | word | 2 | 4 | 2.125 |
| `block1_lam0.001_s0` | 0 | 0.001 | word | 0 | 4 | 2.1325 |
| `block1_lam0.001_s1` | 0 | 0.001 | word | 1 | 4 | 2.1311 |
| `block1_lam0.001_s2` | 0 | 0.001 | word | 2 | 4 | 2.1257 |
| `block1_lam0.1_s0` | 0 | 0.1 | word | 0 | 4 | 2.1352 |
| `block1_lam0.1_s1` | 0 | 0.1 | word | 1 | 4 | 2.1286 |
| `block1_lam0.1_s2` | 0 | 0.1 | word | 2 | 4 | 2.1261 |
| `block1_nobal_s0` | 0 | 0.0 | word | 0 | 4 | 2.1286 |
| `block1_nobal_s1` | 0 | 0.0 | word | 1 | 4 | 2.1279 |
| `block1_nobal_s2` | 0 | 0.0 | word | 2 | 4 | 2.1229 |
| `block2_bal_s0` | 1 | 0.01 | word | 0 | 4 | 2.1286 |
| `block2_bal_s1` | 1 | 0.01 | word | 1 | 4 | 2.1258 |
| `block2_bal_s2` | 1 | 0.01 | word | 2 | 4 | 2.1239 |
| `block2_lam0.001_s0` | 1 | 0.001 | word | 0 | 4 | 2.1317 |
| `block2_lam0.001_s1` | 1 | 0.001 | word | 1 | 4 | 2.1314 |
| `block2_lam0.001_s2` | 1 | 0.001 | word | 2 | 4 | 2.1279 |
| `block2_lam0.1_s0` | 1 | 0.1 | word | 0 | 4 | 2.1316 |
| `block2_lam0.1_s1` | 1 | 0.1 | word | 1 | 4 | 2.1288 |
| `block2_lam0.1_s2` | 1 | 0.1 | word | 2 | 4 | 2.1211 |
| `block2_nobal_s0` | 1 | 0.0 | word | 0 | 4 | 2.1292 |
| `block2_nobal_s1` | 1 | 0.0 | word | 1 | 4 | 2.1281 |
| `block2_nobal_s2` | 1 | 0.0 | word | 2 | 4 | 2.1269 |
| `dense_s0` | -1 | - | - | 0 | 4 | 2.1395 |
| `dense_s1` | -1 | - | - | 1 | 4 | 2.1359 |
| `dense_s2` | -1 | - | - | 2 | 4 | 2.137 |
| `shared_block1_nobal_s0` | 0 | 0.0 | split | 0 | 4 | 2.1285 |
| `shared_block1_pooled_s0` | 0 | 0.01 | pooled | 0 | 4 | 2.1326 |
| `shared_block1_split_s0` | 0 | 0.01 | split | 0 | 4 | 2.1387 |
| `try_block2` | 1 | 0.01 | word | 0 | 1 | 2.378 |

El mejor NLL de desarrollo global es 2.1211, logrado por `block2_lam0.1_s2`. La línea base densa se sitúa entre 2.1359 y 2.1395.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 10,3 GB e incluye 31 runs; el tamaño de un único checkpoint no se detalla en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar sin conocer el número de parámetros del modelo.
- Opciones de despliegue: el flujo documentado es mediante el script `hub.py` para descargar runs al directorio `moe/runs/` y `eval_models.py` para evaluación. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nndl-team-moe/captioning-moe` | no disponible | no disponible | Mejor dev NLL 2.1211 (`block2_lam0.1_s2`) | no disponible | Repositorio de checkpoints de investigación en Hugging Face |
| Alternativas de captioning MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta la composición del dataset ni posibles sesgos.
- Riesgo de alucinación: no evaluado en la información disponible; la métrica reportada es NLL de desarrollo, no calidad factual de las descripciones.
- Limitaciones de contexto o idioma: no disponible; no se declara longitud de contexto ni idiomas soportados.
- Restricciones de licencia: la licencia no está declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- Es un repositorio de runs de investigación, no un modelo final listo para producción: los checkpoints incluyen estado de optimizador (`ckpt.pt`) y requieren el código del proyecto (`hub.py`, `eval_models.py`) para su uso.
- El run `try_block2` solo completó 1 época y su NLL (2.378) no es comparable con los runs de 4 épocas.
- El tamaño del repositorio (10,3 GB) dificulta su descarga y almacenamiento en entornos con recursos limitados.
- No se publican benchmarks estándar ni evaluaciones cualitativas de las descripciones generadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nndl-team-moe/captioning-moe
