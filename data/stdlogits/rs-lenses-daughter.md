# stdlogits/rs-lenses-daughter

## Resumen

`stdlogits/rs-lenses-daughter` es un repositorio de herramientas de interpretabilidad, no un modelo generativo por derecho propio. Contiene los llamados R-lens y S-lens (una generalización del logit lens clásico) ajustados específicamente sobre el modelo `Sauers/daughter-eim1`, un transformer a nivel de carácter de aproximadamente 639.000 parámetros entrenado para generar poesía china.

El problema que resuelve es el de atribución y lectura de representaciones internas: los lenses son transformaciones lineales que convierten un vector del residual stream de una capa concreta en un ranking sobre el vocabulario (R-lens, hacia la salida del modelo) o que remontan una dirección de lectura hasta los embeddings de entrada (S-lens). Se distribuyen matrices en fp32 por capa, junto con escalas del residual y bases ICA para claves, queries y salidas de atención.

Su relevancia es metodológica: el repositorio forma parte de un catálogo más amplio (Qwen3, Gemma 4, OLMo 3, Pythia, entre otros) con código abierto en GitHub y un dataset asociado (`stdlogits/neuron-lens-daughter`), lo que permite comparar la legibilidad de neuronas MLP y cabezas de atención entre arquitecturas de tamaños muy distintos. El tamaño del repo es de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes lineales (R-lens y S-lens) sobre un transformer a nivel de carácter; modelo base de 2 capas y ancho d=128 |
| Parametros totales | 639K en el modelo base `Sauers/daughter-eim1`; las lentes son matrices fp32 de [d, d] por capa (tamano de repo 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los ficheros se distribuyen en fp32) |
| Idiomas soportados | No disponible (el modelo base se entrenó con 1.000 poemas chinos generados) |
| Licencia | MIT |
| Formato de pesos | Ficheros `.pt` (dicts de matrices fp32 por capa: `lens.pt`, `mid.pt`, `out.pt`, `scale.pt`, `kq-basis.pt`, `ov-basis.pt`) |

## Arquitectura y entrenamiento

El modelo base `Sauers/daughter-eim1` es un transformer a nivel de carácter de 639.000 parámetros con 2 capas, 2 cabezas de atención con claves desplazadas (*shifted-key attention*), 128 neuronas ReLU por capa, descriptores congelados de 128 características y una cabeza de copia en la salida. Sobre él se ajustaron ambas lentes con un único estimador y sobre el mismo corpus de 1.000 poemas chinos generados.

La R-lens transporta un vector (una escritura) desde la salida de la capa L hasta la salida de la penúltima capa, es decir, el residual que entra en el último bloque; `J[n-2]` y `J[n-1]` son la identidad. La S-lens hace el camino inverso: parte de los embeddings de tokens y los lleva hasta la entrada del MLP o hasta la salida de la capa L. Los ficheros `kq-basis.pt` y `ov-basis.pt` contienen bases FastICA por cabeza (con `logcosh`) ajustadas sobre activaciones de claves, queries y salidas de atención antes de `o_proj`, acompañadas de métricas de estabilidad split-half, curtosis y asimetría. La documentación del repositorio describe además una regla de lectura explícita: `out` lee salidas de MLP y entradas de atención; `mid` lee entradas de MLP y salidas de atención.

## Capacidades

- Interpretabilidad mecanística: lectura de lo que un vector del residual stream "haría decir" al modelo mediante la norma final y la matriz de unembedding `W_U` (R-lens).
- Atribución hacia atrás: identificación de qué tokens de entrada producen un vector concreto en una capa dada, vía `W_E` (S-lens).
- Catalogación de neuronas MLP y cabezas de atención: lectura de filas de compuerta/up, direcciones de escritura y consultas tardías, publicada como dataset en `stdlogits/neuron-lens-daughter`.
- Análisis de cabezas sintéticas: bases ICA de K, Q y OV por cabeza con métricas de estabilidad, curtosis y asimetría.
- Calibración métrica: fichero `scale.pt` con la desviación típica por coordenada en la entrada de cada norma, y fórmula `v = (S # Q⁻¹) c` para proyectar covariactores de lectura al espacio del residual.
- No es un modelo de generación: no procesa prompts ni produce texto por sí mismo.
- Compatibilidad de formato con el layout de `camilablank/workspace-lenses` (`J`, `n_prompts`, `source_layers`, `d_model`, `provenance`).

## Casos de uso

- Auditoría de representaciones en modelos pequeños: cargar `r-lens/lens.pt` y leer la salida de cada capa para ver qué token predice el modelo en cada punto del cómputo, útil en docencia e investigación sobre cómo cristaliza una predicción en una red de 2 capas.
- Análisis de neuronas MLP concretas: proyectar la fila de escritura de una neurona ReLU con `r-lens/lens.pt` y su fila de lectura con `s-lens/mid.pt` para determinar si la neurona actúa como detector de un carácter o patrón de verso chino.
- Estudio de cabezas de atención con claves desplazadas: usar `kq-basis.pt` para inspeccionar la separación entre las mitades desplazada y no desplazada de las claves, un diseño específico de esta arquitectura.
- Validación de metodología antes de escalar: esta release es el control de menor tamaño del catálogo del autor (frente a Qwen3, Gemma 4 o OLMo 3), por lo que sirve para comprobar el pipeline de lentes antes de aplicarlo a modelos de miles de millones de parámetros.
- Reproducibilidad de resultados de paper: el repositorio fija el corpus de 1.000 poemas, las reglas de estimación y la diferencia split-half por capa en el campo `provenance`, permitiendo reproducir las cifras citadas como §N en el artículo.
- Integración en herramientas de análisis de modelos: el formato de fichero (dicts de matrices fp32 por capa con claves estables) permite incorporar los lenses a scripts propios de visión de pesos y activaciones junto al código de `github.com/stdlogits/neuron-lens`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea en la información disponible. La única métrica proporcionada es la fiabilidad del estimador de lentes, expresada como diferencia split-half por capa:

| Elemento | Fiabilidad split-half |
|---|---|
| R-lens (desde salidas) | 0,01-0,01 |
| R-lens (desde entradas de MLP) | 0,01-0,01 |
| S-lens (hacia entradas de MLP) | 0,01-0,02 |
| S-lens (hacia salidas) | 0,02-0,02 |
| Escala del residual | 0,02-0,02 |

La model card advierte de que la cifra de R-lens mostrada corresponde a una medición a través del modelo completo, mientras que la release actual termina en la penúltima capa y su registro sustituye a ese valor.

## Requisitos de hardware

- VRAM: los ficheros de lentes son matrices de [128, 128] en fp32 para 2 capas, con tamaño de repositorio de 0,0 GB; caben holgadamente en cualquier GPU y en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier equipo de consumo puede ejecutar las operaciones.
- Despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de pesos para inferencia de texto sino una colección de matrices de análisis en formato `.pt` de PyTorch.
- Latencia y throughput: no disponibles; las operaciones implican productos de matrices de 128×128, por lo que el coste es despreciable frente a la carga del modelo base.
- Nota: para interpretar las lentes hace falta cargar el modelo base `Sauers/daughter-eim1` y su `W_U`/`W_E`; el coste de ese modelo (639K parámetros) también es mínimo.

## Comparativa con modelos similares

| Modelo | Qué es | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `stdlogits/rs-lenses-daughter` | Lentes R y S sobre Daughter (EIM1) | 0,0 GB (matrices sobre base de 639K) | No disponible | MIT | Hugging Face |
| `stdlogits/rs-lenses-pythia` | Lentes R y S sobre Pythia | No disponible | No disponible | No disponible | Hugging Face |
| `stdlogits/rs-lenses-olmicro` | Lentes R y S sobre Olmicro | No disponible | No disponible | No disponible | Hugging Face |
| `stdlogits/rs-lenses-qwen3` | Lentes R y S sobre Qwen3 | No disponible | No disponible | No disponible | Hugging Face |
| `stdlogits/rs-lenses-gemma-4` | Lentes R y S sobre Gemma 4 12B | No disponible | No disponible | No disponible | Hugging Face |
| `camilablank/workspace-lenses` | Formato y layout de referencia para lentes de workspace | No disponible | No disponible | No disponible | Hugging Face |

Todos los elementos del catálogo comparten método y formato, y difieren en la familia y el tamaño del modelo base; la release de Daughter (EIM1) es la de menor dimensión y la única con vocabulario a nivel de carácter chino en la serie citada. No se dispone de datos de rendimiento comparativo entre ellas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe consumirse como pipeline de texto; la etiqueta `pipeline: no disponible` lo refleja.
- Fiabilidad de las lentes: las diferencias split-half son de 0,01-0,02, lo que indica alta estabilidad, pero se midieron sobre 1.000 poemas generados y una única semilla de estimación; extrapolar esos números a otros corpus no está justificado.
- Restricción de capa: la R-lens de esta release llega como máximo a la penúltima capa (`J[n-2]` y `J[n-1]` son identidad); no hay transporte más allá de ese punto.
- Normalizaciones y métricas: la model card advierte de que alimentar un covariactor de lectura directamente a la R-lens produce resultados poco interpretables por las diferencias de escala por coordenada, y prescribe aplicar el factor polar `S` descrito.
- Cobertura lingüística muy sesgada: el modelo base está entrenado a nivel de carácter sobre poesía china generada; cualquier conclusión sobre semántica general no se sostiene.
- Licencia MIT para los artefactos de lentes, pero la licencia y condiciones del modelo base `Sauers/daughter-eim1` no se detallan en la información disponible y deben verificarse antes de uso comercial.
- Riesgo de interpretación errónea en neuronas ReLU: la lectura de una neurona aislada con lentes no prueba causalidad; se requiere validación con intervenciones.
- Repositorio sin actividad registrada (0 descargas, 0 likes) y creado el 24 de diciembre de 2026; no hay evidencia de mantenimiento ni de soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/rs-lenses-daughter
- Modelo base: https://huggingface.co/Sauers/daughter-eim1
- Dataset de lentes de neuronas: https://huggingface.co/datasets/stdlogits/neuron-lens-daughter
- Código y metodología: https://github.com/stdlogits/neuron-lens
- Lentes para Qwen3: https://huggingface.co/stdlogits/rs-lenses-qwen3
- Lentes para Qwen3.5: https://huggingface.co/stdlogits/rs-lenses-qwen3.5
- Lentes para Gemma 4 12B: https://huggingface.co/stdlogits/rs-lenses-gemma-4
- Lentes para OLMo 3 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Lentes para Olmo Hybrid 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid
- Lentes para Olmicro: https://huggingface.co/stdlogits/rs-lenses-olmicro
- Lentes para Pythia: https://huggingface.co/stdlogits/rs-lenses-pythia
- Formato de referencia: https://huggingface.co/camilablank/workspace-lenses
- Referencia arXiv indicada en las etiquetas: arxiv:2508.21258
