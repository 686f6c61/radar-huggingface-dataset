# rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated-flare-20M

## Resumen
DeepSeek-V4.1-Flash-1214-abliterated-flare-20M es un artefacto de despliegue preparado por el usuario rumplestilzken a partir del checkpoint abliterado DeepSeek-V4.1-Flash-1214-abliterated. No es un modelo nuevo: es un "Flare core" firmado, generado con el motor Flare (receta tenm-context del fork hyperflare-recipes) y pensado para ejecutarse en un cluster de 4× NVIDIA DGX Spark (GB10) con tensor parallel 4. El artefacto fija un contrato de ejecución verificable: concurrencia máxima 1 (`max_active: 1`), ventana de 20.971.520 tokens (20M) y `prefill_chunk_size` de 2.048.

Su relevancia es operativa: permite cargar el checkpoint abliterado en hardware GB10 con descarga verificada por firma, layouts de pesos por rango, gráficos y kernels precompilados y estado inicial, evitando la preparación de Ignition. La limitación es igualmente operativa: solo admite una petición simultánea (c=1) y solo es compatible con recetas que pidan ese contrato exacto; las variantes de 1M con c=8 o c=16 o la de 10M son publicaciones distintas y no aceptan este core.

Los datos de parámetros, arquitectura interna e idiomas del checkpoint base no se detallan en la información proporcionada. El repositorio ocupa 517,5 GB y se distribuye en safetensors de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint DeepSeek V4.1 Flash; capas 000..039 por rango en el layout TP4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 20.971.520 tokens (20M) fijada en el contrato del core |
| Tipos de cuantizacion | 8-bit (tag `8-bit`); no se detallan esquemas adicionales |
| Idiomas soportados | no disponible |
| Licencia | other (LICENSE.model.md y enlace en la model card) |
| Formato de pesos | safetensors (descriptor firmado `model.safetensors` + 49 ficheros de carga por rango) |

Parámetros del contrato de ejecución Flare:

| Campo | Valor |
|---|---|
| `max_active` (concurrencia) | 1 |
| `max_sequence_tokens` | 20.971.520 |
| `prefill_chunk_size` | 2.048 |
| `pages` / `page_tokens` | 18 / 128 |
| Hardware | GB10 (4× NVIDIA DGX Spark) |
| Tensor parallel | 4 |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna del checkpoint base (tipo de transformer, capas, atención, datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO). Lo que sí documenta el repositorio es el formato de despliegue: pesos shardeados por rango (`weights/tp4/rank-{0..3}/layer-000..039.safetensors` y `misc.safetensors`), artefactos de ejecución por rango en `deployments/gb10-tp4-cluster/rank-{0..3}/` (grafos, kernels, estado inicial y globales) y shards Engram (`engram-{0,1}-shard-{0..3}-{weights,scales}.safetensors`).

El artefacto se preparó el 2026-12-30 con Flare (engine `80efef5bd25c67038b351a437c02d14e832abe97`, receta `6e63e56a2618f07b4a835187b215be27667324de`) a partir del checkpoint `rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated` en la revisión `ef1fe2ca0f9934c1bb3518d932d01ea23c9255f0`. Incluye `publisher.json`, `sparkrun-artifact.json` (autoridad para identidad del core, lista de ficheros por rango y licencia) y `sparkrun-manifest.json` con SHA-256 y tamaño de cada fichero, de modo que `sparkrun flare run <recipe> --cluster switch --source published` verifica la firma y omite la preparación de Ignition.

## Capacidades
- Generación de texto en pipeline `text-generation`; el resto de capacidades del checkpoint base no están documentadas en la información disponible.
- Ejecución con ventana de hasta 20.971.520 tokens según el contrato firmado, con fragmentación de prefill en bloques de 2.048 tokens.
- Carga verificada por firma: el publicador se identifica con la huella `d9491050a6d8ca2125f530ca9568f6b8e0a9c6ac3b2e80e263ea513267d734c7` en el espacio de nombres `rumplestilzken`.
- Despliegue paralelo en 4 rangos GB10 con grafos, kernels y estado inicial precompilados por rango.
- Soporte de tool calling, modo razonamiento, capacidades de agente, multilingüismo o visión: no disponible en la información proporcionada.

## Casos de uso
- Inferencia de contexto ultralargo en un clúster DGX Spark: el core fija 20.971.520 tokens de ventana, por lo que permite cargar documentos, trazas o repositorios completos en una sola petición de hasta 20M tokens, con prefill troceado en bloques de 2.048.
- Análisis forense de logs y auditoría de seguridad: procesamiento de volúmenes de trazas que exceden ventanas habituales de 128K-1M, aceptando el coste de una única petición activa.
- Evaluación de checkpoints abliterados: escenario típico de investigación comparativa de robustez y tasa de rechazos frente al checkpoint no abliterado, con trazabilidad gracias a la firma y al manifiesto SHA-256.
- Despliegue reproducible en GB10: `sparkrun flare run` con `--source published` descarga los ficheros de cada rango desde la caché del Hub, verifica la firma y evita la preparación de Ignition, útil para entornos con requisitos de trazabilidad de artefactos.
- Revisión de corpus masivos en tareas batch: un solo request activo es suficiente para trabajos no interactivos (resúmenes de libros completos, extracción de entidades sobre miles de documentos concatenados).
- Validación de contratos de publicación: el core sirve para comprobar que una receta exige `max_active: 1`, 20M y `prefill_chunk_size: 2.048`; recetas que pidan c=8, c=16 o la variante de 10M rechazarán este core y deberán usar sus publicaciones propias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Hardware de referencia: 4× NVIDIA DGX Spark (GB10) en tensor parallel 4; el paquete `deployments/gb10-tp4-cluster` está preparado específicamente para esta topología.
- Tamaño del repositorio: 517,5 GB, lo que condiciona el espacio de almacenamiento por nodo/clúster antes de la carga.
- VRAM estimada: no disponible; la model card no ofrece cifras y el tamaño de parámetros no está verificado.
- GPU de consumo (RTX 4090 y similares): no soportado por este artefacto, cuyas gráficas, kernels y estado inicial están preparados para GB10 TP4.
- Opciones de despliegue: `sparkrun flare run <recipe> --cluster switch --source published` (o `--source auto`); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la concurrencia está limitada a 1 petición activa, y el prefill se ejecuta en bloques de 2.048 tokens con 18 páginas de 128 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-abliterated-flare-20M | no disponible (repo 517,5 GB; 8-bit) | 20.971.520 tokens | no disponible | other | safetensors por rango, GB10 TP4, c=1 |
| DeepSeek-V4.1-Flash-1214-abliterated (base) | no disponible | no disponible | no disponible | other | repositorio base en Hugging Face |
| Variante Flare 1M c=8/c=16 | no disponible | 1.048.576 tokens (prefill 8.192) | no disponible | other | publicación distinta, incompatible con este core |
| Variante Flare 10M | no disponible | 10.485.760 tokens (prefill 2.048) | no disponible | other | publicación distinta, incompatible con este core |

No se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias
- Concurrencia = 1: un solo request activo; este core no debe usarse en servicios multi-usuario con peticiones simultáneas.
- Incompatibilidad de recetas: cualquier receta que pida más de una petición concurrente (1M c=8 o c=16) o la ventana de 10M rechazará este core.
- Ventana fijada en la preparación (20.971.520 tokens): no es reconfigurable; `prefill_chunk_size` queda en 2.048.
- Requisito hardware estricto: GB10 TP4; no hay artefactos para otras GPU en este repositorio.
- Licencia "other": deben revisarse `LICENSE.model.md` y el enlace de licencia de la model card antes de cualquier uso comercial; no hay confirmación de permisos de redistribución o uso comercial en la información disponible.
- `sparkrun-artifact.json` es la autoridad para identidad, ficheros por rango y licencia; mezclar ficheros de distintas publicaciones invalida la selección firmada.
- Es un checkpoint abliterado: el propio origen indica manipulación para reducir rechazos, con el riesgo asociado de respuestas inseguras y mayor tasa de alucinación; no hay evaluaciones publicadas en este repo.
- Idiomas, sesgos, calidad y comportamiento en producción: no disponibles.
- Recuento de parámetros sin verificar: no debe inferirse tamaño de pesos ni VRAM a partir de ese dato.
- Artefacto recién publicado (0 descargas, 0 likes): sin validación comunitaria ni evidencia de estabilidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated-flare-20M
- Modelo base: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated
- Revisión del checkpoint base: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated/tree/ef1fe2ca0f9934c1bb3518d932d01ea23c9255f0
- Licencia del checkpoint: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated/blob/ef1fe2ca0f9934c1bb3518d932d01ea23c9255f0/LICENSE
- Recetas Flare: https://huggingface.co/rumplestilzken/hyperflare-recipes
