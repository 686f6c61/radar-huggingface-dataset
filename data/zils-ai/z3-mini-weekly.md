# zils-ai/z3-mini-weekly

## Resumen

z3-mini-weekly es el repositorio de "soups" semanales de la red de minado zils, en concreto la base de minado publicada para la semana posterior a 2026-w53. No es una version oficial de z3-mini: es un checkpoint auxiliar que el juez semanal del validador selecciona sobre un conjunto privado y sellado, combinando por media simple de pesos los "cuerpos" entrenados y publicados por mineros. Los mineros parten de esta base para entrenar sus propios modelos, mientras que el entrenamiento y el servicio de clientes permanecen en el modelo publicado oficialmente.

El checkpoint corresponde a la ronda d3-mini-2026-12-28 y se construye a partir de dos ingredientes (woofwoof61/zils-mini-w53a y joamCriff123/zils-mini-m1227a), ambos con licencias permisivas. Los metadatos del Hub declaran 4.539.265.536 parametros de pesos completos y un tamano de repositorio de 18,2 GB, con arquitectura etiquetada como qwen3_5 y pipeline de extraccion de caracteristicas.

Su relevancia es operativa mas que de producto: sirve como punto de partida reproducible (con hash de soup verificable) para participantes del pool d3-mini y como referencia de como se selecciona y fusiona un modelo semanal mediante validacion sobre datos privados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, segun metadatos del Hub); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 (metadatos del Hub) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles (repo publicado en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (cada ingrediente conserva su propia licencia permisiva: Apache-2.0, MIT o BSD) |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction |
| Tamano del repo | 18,2 GB |
| Hash de soup | f76840d7752d207dfcac95d4316008f41e617419ed01c3bb12c0e070c144e5e9 |
| Temperatura ajustada | 1.359356390878526 (ajustada sobre conjunto sellado) |
| Ronda | d3-mini-2026-12-28 |

## Arquitectura y entrenamiento

El modelo es un "model soup": una media simple de los pesos de dos cuerpos publicados por mineros (woofwoof61/zils-mini-w53a en el commit 5a83bc1 y joamCriff123/zils-mini-m1227a en el commit 8b6e7a8). La fusion no implica entrenamiento adicional ni ajuste fino: el validador selecciona el soup semanal sobre un conjunto privado y sellado y publica los hashes de los ingredientes y del propio soup para garantizar reproducibilidad. La temperatura asociada (1.359356390878526) se ajusta tambien sobre ese conjunto sellado y queda registrada en los metadatos.

Los metadatos etiquetan la arquitectura base como qwen3_5 y el pipeline como feature-extraction / decision-model, pero la model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se describen innovaciones tecnicas especificas del checkpoint, mas alla del propio mecanismo de fusion por media de pesos y del protocolo de validacion con conjunto sellado.

## Capacidades

- Fusion de pesos de dos modelos de la misma familia (model soup) para obtener un checkpoint base de minado.
- Uso declarado como base de entrenamiento por mineros del pool d3-mini (no como modelo de producto).
- Extraccion de caracteristicas (pipeline feature-extraction declarado en el Hub).
- Etiquetado como decision-model en la model card.
- Verificacion de integridad mediante hash de soup y hashes de cuerpo de cada ingrediente.
- El resto de capacidades (generacion de texto, razonamiento, codigo, tool calling, agentes, multilingue) no estan documentadas en la informacion disponible.

## Casos de uso

- Arranque de entrenamiento semanal en el pool d3-mini: un minero descarga la base con `zils-miner weekly-base --pool d3-mini --week 2026-w53`, verifica el soup hash y continua el entrenamiento desde ahi, aprovechando que es el checkpoint elegido por el validador sobre el conjunto sellado.
- Auditoria de reproducibilidad: un tercero puede recomponer la media de pesos desde los dos commits de ingredientes y comprobar que coincide con el soup hash publicado.
- Segmentacion de modelos por semana: descargar semanas concretas como tags del repositorio zils-ai/z3-mini-weekly (`main` apunta a la ultima) para comparar la evolucion de la base de minado entre rondas.
- Investigacion sobre model soups: el checkpoint sirve para estudiar el efecto de promediar pesos de dos modelos entrenados de forma independiente sobre una misma arquitectura cuando la seleccion depende de un conjunto sellado.
- Base para extraccion de caracteristicas en pipelines de validacion internos, dado que el pipeline declarado es feature-extraction.
- Referencia de cumplimiento de licencias: permite verificar que todos los ingredientes cumplen el requisito de licencia permisiva (Apache-2.0, MIT o BSD) exigido por el validador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.539 millones de parametros en BF16/FP16 se situa alrededor de 9-10 GB solo de pesos (mas activaciones y cache KV), coherente con un repositorio de 18,2 GB que probablemente incluye pesos y otros artefactos. En cuantizacion de 8 bits se reduce a unos 4,5-5 GB y en 4 bits a unos 2,5-3 GB, aunque no hay cuantizaciones oficiales publicadas.
- GPU recomendadas: A100 40/80 GB, H100 80 GB y L40S para despliegue con margen de contexto; en consumer, RTX 4090 (24 GB) y RTX 3090 (24 GB) permiten carga en BF16 con contexto moderado, y tarjetas de 8-12 GB solo con cuantizacion.
- Cabida en GPU de consumo: si, en GPUs de 24 GB en precision completa y en GPUs de 8-12 GB con cuantizacion (no hay cuantizaciones oficiales en el repo).
- Opciones de despliegue: transformers (libreria declarada, con `custom_code`, por lo que requiere `trust_remote_code`); no hay artefactos GGUF, Ollama ni TGI publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| z3-mini-weekly (este) | 4.539.265.536 | no disponible | Apache-2.0 | Hugging Face, tags semanales | Soup de minado, no es release de z3-mini |
| woofwoof61/zils-mini-w53a | no disponible | no disponible | permisiva (segun repo) | Hugging Face, commit 5a83bc1 | Ingrediente del soup |
| joamCriff123/zils-mini-m1227a | no disponible | no disponible | permisiva (segun repo) | Hugging Face, commit 8b6e7a8 | Ingrediente del soup |
| z3-mini (release oficial) | no disponible | no disponible | no disponible | Referencia de la model card | Destinado a entrenamiento y servicio de clientes |

La comparativa con modelos de proposito general de tamano equivalente no esta disponible, ya que la informacion proporcionada no incluye benchmarks ni especificaciones de contexto de ninguno de los modelos citados.

## Limitaciones y advertencias

- No es una version oficial de z3-mini: la propia model card indica que el entrenamiento y el servicio de clientes permanecen en el modelo publicado. No debe usarse como sustituto del release en produccion.
- Es un checkpoint auxiliar de minado, seleccionado por un juez sobre un conjunto privado y sellado; no hay evidencia publica de rendimiento fuera de ese protocolo.
- Ausencia total de benchmarks, contexto, idiomas y datos de entrenamiento en la informacion disponible.
- Riesgo de alucinacion y sesgos: no evaluables con la informacion disponible.
- Etiqueta `custom_code` en los metadatos: cargarlo con transformers exige `trust_remote_code`, lo que implica ejecutar codigo del repositorio.
- Licencias: el soup es Apache-2.0, pero cada ingrediente mantiene su propia licencia permisiva; conviene revisar los repositorios de origen antes de cualquier uso comercial.
- El repositorio ocupa 18,2 GB para 4.539 millones de parametros, indicio de pesos en precision alta y posibles artefactos extra; planificar el almacenamiento antes de descargar.
- No hay cuantizaciones publicadas, por lo que el despliegue en GPUs pequenas requiere generarlas por cuenta propia.
- La temperatura ajustada sobre conjunto sellado no equivale a un ajuste valido para todos los dominios de uso.

## Enlaces

- Hugging Face: https://huggingface.co/zils-ai/z3-mini-weekly
- Repositorio agregado de semanas: https://huggingface.co/zils-ai/z3-mini-weekly
- Ingrediente 1: https://huggingface.co/woofwoof61/zils-mini-w53a/tree/5a83bc1b0b5492e14d88b7663b1447d6e3408f92
- Ingrediente 2: https://huggingface.co/joamCriff123/zils-mini-m1227a/tree/8b6e7a8ed335118639ec0e8240e0775018e30b5c
