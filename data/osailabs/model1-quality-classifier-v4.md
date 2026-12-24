# OSAILABS/model1-quality-classifier-v4

## Resumen

`OSAILABS/model1-quality-classifier-v4`, tambien denominado `CompressNet-v4`, es un clasificador de calidad de corpus a nivel de byte desarrollado por OSAI Labs. Su funcion es puntuar documentos de texto de un corpus de preentrenamiento por calidad, capacidad de aprendizaje (learnability) y presencia de "slop" generado por modelos de lenguaje. Sera utilizado en la construccion del conjunto de datos de preentrenamiento de la familia `OSAILABS/model1-pretrain-*`.

El modelo tiene 21,32 millones de parametros y sustituye el tokenizador BPE de 248K y el transformer de 6 capas de la version anterior (`v1`, `CompressNet-v3`) por un disenio sin BPE que opera directamente sobre bytes UTF-8. Su arquitectura combina un stem de reduccion de secuencia (Stride-4 L1-Byte + hash solapado 4B/8B) con un hibrido de ConvNeXt-1D multi-escala 4:2 y atencion bidireccional con RoPE.

La relevancia actual radica en su rendimiento y velocidad: alcanza 50,0M tokens-equivalentes por segundo (B=2048) en RTX PRO 6000 Blackwell sin sobrecoste de CPU por tokenizacion BPE, frente a los 10,7-13,8M de la version anterior, manteniendo mejor precision en la prediccion de metricas reales de compresibilidad con `Qwen3-4B-Base`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido ConvNeXt-1D multi-escala (4:2) + atencion bidireccional con V-Res RoPE; stem Stride-4 L1-Byte + hash solapado 4B/8B; sin BPE |
| Parametros totales | 21.317.810 |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | No disponible (parches de 128 con curvas por parche mencionadas) |
| Tipos de cuantizacion | No disponible en la model card (pesos en safetensors, 85,28 MB) |
| Idiomas soportados | Inglés y multilingüe (segun etiquetas de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (85,28 MB), libreria PyTorch |

## Arquitectura y entrenamiento

El modelo es un clasificador de tipo transformer hibrido a nivel de byte, disenado para ser compilable con fullgraph y funcionar sin tokenizador BPE. La entrada pasa por un stem Stride-4 L1-Byte y un hash solapado de 4B/8B que reduce la secuencia sin echar mano del vocabulario BPE. Sobre esa representacion se apilan bloques ConvNeXt-1D a dos escalas en relacion 4:2 combinados con atencion bidireccional que emplea V-Res RoPE.

El entrenamiento se realizo por destilacion multi-profesor en solo 3,5 minutos sobre RTX PRO 6000 Blackwell, con 234.806 documentos estratificados de las fases Wave-1 y Wave-2. Las fuentes incluyen `OpenCoder`, `StackExchange`, `Nemotron-STEM-SFT`, `Nemotron-RQA`, `peS2o`, `Cosmopedia-v2`, `FineWeb-Edu`, `openai/math-primer`, `TinyStories` y un conjunto "Anti-Slop" construido de forma explicita.

El profesor 1 es la version anterior `OSAILABS/model1-quality-classifier-v1` (`CompressNet-v3`), que aporta salidas continuas y curvas densas de 128 parches para evitar derivas de umbral en los niveles S/A. El profesor 2 es `Qwen/Qwen3-4B-Base` real, que aporta la compresibilidad de referencia (`nll`, `ic_drop`, `ent_mean`, `ent_std`, `dec_frac`, `exe_frac`, `mass16`) y curvas locales de 128 parches sobre 23.995 documentos Wave-2. Ademas se entrena una cabeza especifica `p_slop` para rechazar relleno conversacional de LLM, spam SEO/cookie/navegacion, bucles de degeneracion, muros de licencias y volcados sinteticos.

## Capacidades

- Clasificacion de calidad de documentos de texto en tareas de curacion de datos (`data-curation`).
- Prediccion de metricas de learnability o compresibilidad reales: `nll`, `ic_drop`, `ent_mean`, `ent_std`, `dec_frac`, `exe_frac`, `mass16`.
- Deteccion anti-slop: identificacion de relleno conversacional, spam SEO/navegacion, bucles degenerados, muros de licencias y volcados sinteticos.
- Puntuacion de la curva local por parches de 128 documentos-equivalentes.
- Clasificacion a nivel de byte sin tokenizador BPE (util para filtrar codigo o texto con tokenizacion arbitraria).
- Salidas de las cabezas `edu` y `data_value`, con paridad frente a la version anterior.
- Soporte de procesamiento por lotes con B=2048 y B=4096 con throughput alto.
- Capacidades multilingues (segun etiquetas de la model card).

## Casos de uso

- Curacion del corpus de preentrenamiento de `Model 1`: puntuar millones de documentos y aplicar umbrales de calidad antes de la tokenizacion, sustituyendo el filtrado heuristico por un clasificador con predicciones correlacionadas con `Qwen3-4B-Base`.
- Deteccion y eliminacion de "slop" sintetico en datasets recolectados de forma automatica: la cabeza `p_slop` (F1 0,959 en held-out de 14.348 ejemplos) permite limpiar volcados de LLM antes de entrenar.
- Filtrado de codigo abierto: al operar sin BPE y con `OpenCoder` y `StackExchange` en el entrenamiento, elimina dependencia del tokenizador de destino y funciona igual sobre Python, C++ o ficheros de configuracion.
- Clasificacion de calidad de contenido STEM en corpus academicos: entrenado con `peS2o`, `Nemotron-STEM-SFT` y `openai/math-primer`, puede priorizar articulos y problemas matematicos utiles para SFT.
- Enrutado de datos por etapa de entrenamiento: usar `data_value` y `edu` para asignar documentos a fases de preentrenamiento (early/mid/late) segun su valor estimado.
- Pipeline de alta throughput en GPU: 50,0M tokens-equivalentes por segundo en B=2048 en RTX PRO 6000 Blackwell permite integrarlo como etapa de curacion en produccion sin cuello de botella en CPU por tokenizacion BPE.
- Filtrado de texto multilingue en campañas de preprocesamiento: con etiquetas multilingues, puede aplicarse a corpus no ingleses antes de pasar a modelos de lenguaje de referencia.

## Benchmarks y rendimiento

| Benchmark | Classifier v4 | Classifier v3 (`v1` HF) |
|---|---|---|
| Real `Qwen3-4B-Base` Wave-2 Mean R² (7 targets) | 0,8170 | 0,3618 |
| Real `Qwen3-4B-Base` NLL R² / Pearson r | 0,8762 / 0,9414 | 0,6185 / 0,8084 |
| Real `Qwen3-4B-Base` IC-Drop R² / Pearson r | 0,4454 / 0,6748 | -0,2060 / 0,4182 |
| Held-Out Anti-Slop F1 (`n=14.348`) | 0,9590 (P=0,976, R=0,942) | 0,7056 (`p_trivia`) |
| Parity with v3 `edu` R² / Spearman ρ | 0,8542 / 0,8476 | 1,0000 (teacher) |
| Parity with v3 `data_value` Spearman ρ | 0,9092 | 1,0000 (teacher) |
| Blackwell GPU speed B=2048 / B=4096 (gross) | 50,0M / 38,7M tok-eq/s | 10,7-13,8M (eager, ~9M end-to-end) |

## Requisitos de hardware

- Tamano del repo 0,1 GB y pesos en safetensors de 85,28 MB; el modelo cabe en cualquier GPU consumer actual sin cuantizacion.
- GPU recomendada para produccion: RTX PRO 6000 Blackwell (50,0M tok-eq/s en B=2048, 38,7M en B=4096).
- Acepta B=2048 y B=4096 en lotes grandes con velocidades medidas.
- En una RTX 4090 o superior se puede integrar como etapa de preprocesamiento, aunque no se han publicado cifras especificas para esa GPU.
- Caben inferencias en CPU: empaquetado UTF-8 bruto de >140M tok-eq/s en 1 nucleo como cuello previo; conviene desplegar con `torch`/`safetensors` o via PyTorch compilado con fullgraph.
- No se describe compatibilidad con vLLM, llama.cpp ni TGI (no disponible). Al usar `ConvNeXt-1D` y atencion con RoPE, la compilacion `fullgraph` es la via de despliegue documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `OSAILABS/model1-quality-classifier-v4` | 21,32M | ConvNeXt-1D + atencion, sin BPE | Calidad, learnability y anti-slop | Apache-2.0 | Hugging Face (pytorch, safetensors) |
| `OSAILABS/model1-quality-classifier-v1` (CompressNet-v3) | No disponible | Transformer 6 capas + BPE 248K | Calidad y learnability | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3-4B-Base` (profesor) | 4B | Transformer base | Modelo de lenguaje de referencia | No disponible en la ficha | Hugging Face |
| Clasificadores genericos tipo `FineWeb-Edu` (rúbrica) | No disponible | Basado en LLM juez | Calidad educativa | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo hay métricas publicadas sobre datos Wave-2 y validación interna; no está verificado su comportamiento fuera de la distribución de los profesores.
- La cabeza `ic_drop` muestra R² de 0,4454 y Pearson r de 0,6748, considerablemente inferior al NLL; fiarse de esa predicción como metrica aislada es arriesgado.
- La etiqueta de "multilingüe" no viene acompanada de evaluacion por lengua; los profesores son principalmente en inglés (`Qwen3-4B-Base`, `FineWeb-Edu`, `OpenCoder`).
- La arquitectura sin BPE opera a nivel de byte: con codificaciones no UTF-8 o binarios puede degradarse.
- El entrenamiento de 3,5 minutos en una sola GPU sugiere una cobertura limitada de dominios; la anti-slop depende mayoritariamente de la suite explicitamente construida por el autor.
- El modelo se ha disenado para curacion de datos y no como clasificador general: no predice etiquetas semanticas de tema ni sentimiento.
- La licencia Apache-2.0 permite uso comercial, pero no se ofrecen garantias ni soporte en la model card.
- Cualquier incorporacion a produccion debe monitorear la deriva de umbrales (Tier S/A) si se recalibra el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/OSAILABS/model1-quality-classifier-v4
- Repositorio de codigo: https://github.com/osailabs/model1-recipe
- No se han encontrado otros enlaces (papers, blogs o demos) en la informacion disponible.
