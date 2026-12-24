# NoMusic/LSLM-1-L

## Resumen

LSLM 1-L (donde la L significa "language") es un modelo de lenguaje de ~253 millones de parámetros entrenado desde cero por el autor NoMusic para comprobar una hipótesis concreta: si un modelo entrenado mayoritariamente con lenguaje ordinario, y aplicando el truco del "menos por menos" (forzar al modelo a seguir un pasaje aunque contradiga el mundo real), puede aprender a leer y razonar sin memorizar hechos. El resultado es negativo: la hipótesis no se cumplió. El modelo se publica como registro documental del experimento.

Es relevante precisamente por su condición de resultado negativo documentado con transparencia: incluye los datos de entrenamiento, los benchmarks por conjunto de preguntas, los logs y el análisis de por qué el enfoque falló (la longitud de secuencia de 1024 truncó más de la mitad de los ejemplos sintéticos y el 81% de FineWeb-Edu reintrodujo hechos en los pesos). La arquitectura base no se detalla en la model card; se describe como un transformer de ~253M de parámetros con longitud de contexto original de 1024 tokens extendida a 8192 mediante YaRN.

La versión siguiente, LSLM 1-F, cambia de enfoque: solo datos sintéticos, sin lenguaje natural, y con hechos eliminados mediante un mundo ficticio generado por reglas con entidades nuevas en cada ejecución. El modelo se distribuye bajo licencia Apache 2.0 en safetensors (bf16) y GGUF (Q8_0), solo en inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle de capas y cabezas no disponible) |
| Parametros totales | ~253M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens original; extendida a 8192 con YaRN (factor 8, orig-max 1024, mscale 1.208) |
| Tipos de cuantizacion | Q8_0 en GGUF; bf16 en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, ~506 MB) y GGUF (Q8_0, ~270 MB) |
| Repositorio | 4.6 GB en total (incluye resultados, logs y 1.14B tokens de datos de entrenamiento web) |

## Arquitectura y entrenamiento

La model card no especifica el número de capas, cabezas de atención ni dimensiones internas; describe un modelo de ~253M de parámetros entrenado desde cero en tres etapas. La primera es un pre-entrenamiento sobre 7,92B tokens con secuencia de 1024: 81% FineWeb-Edu (6,4B), 1,49B de datos sintéticos de lectura y tool calling, 22M de chat y 3,4M de contradicciones. La segunda es una extensión de contexto de 0,2B tokens aplicando YaRN de 1024 a 8192. La tercera es una continuación de 2,0B tokens con secuencia 8192 y mezcla 50/50 de lenguaje y herramientas. El total acumula ~10,1B tokens, aproximadamente 40 tokens por parámetro, entrenado con 8 tarjetas RTX 5070 Ti.

El modelo se compara con el anterior LSLM 1 (3,8B tokens, ~90% datos sintéticos de lectura y 10% lenguaje, secuencia 2048). La innovación técnica pretendida era el truco del "menos por menos": entrenar con pares de pasaje y contradicción para que el modelo siguiera el texto en lugar de recuperar conocimiento memorizado. La model card documenta tres causas del fracaso: el truncado del 51,6% de los documentos sintéticos (mediana de 1036 tokens, por encima de la secuencia de 1024), la reintroducción de hechos en los pesos por parte de FineWeb-Edu, y la propia caída de la métrica `edited` de 90% a 50%. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés.
- Lectura y razonamiento sobre pasajes (reading comprehension) mediante datos sintéticos de lectura.
- Tool calling, en particular la herramienta `search_knowledge` integrada con knowledge packs; el modelo decide por sí mismo si debe buscar en el entorno.
- Razonamiento sobre conflictos y contradicciones en el contexto (el conjunto `conflict` obtiene 0% en entorno).
- Capacidad aritmética limitada (conjunto `maths`: 10% en entorno, 0% en LSLM 1).
- Soporte de diálogo (22M tokens de chat en pre-entrenamiento).
- No se documentan capacidades de visión, audio, agentes multi-paso ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Evaluación de enfoques de data-centric training: el modelo sirve como punto de referencia documentado para investigadores que estudien cómo la proporción de lenguaje natural frente a datos sintéticos afecta a la memorización y a la habilidad de lectura. Los logs, resultados por pregunta y tokens de entrenamiento están publicados.
- Investigación sobre tool calling en modelos pequeños: los 1,49B tokens sintéticos incluyen datos de lectura y herramientas; el modelo ejecuta `search_knowledge` sobre knowledge packs y decide cuándo buscar, lo que permite reproducir el flujo completo con el fichero `tokens/lslm_0_web_train.bin`.
- RAG sobre packs extensos en CPU o GPU de gama baja: con ~270 MB en Q8_0 y 815 tok/s bajo greedy decoding (según la model card), es viable prototipar pipelines de recuperación y lectura en secuencia de 8192 tokens sin hardware dedicado.
- Experimentos reproducibles de YaRN: el uso documentado de factor 8, orig-max 1024 y mscale 1.208 permite replicar la extensión de contexto en modelos de escala similar.
- Estudio de alucinación y fidelidad al contexto: los conjuntos `absent` (73%) y `edited` (50%) miden cuándo el modelo responde a preguntas sin respuesta o contradice el mundo real; útil para diseñar pipelines de evaluación propios.
- Base para fine-tuning de demostración en modelos pequeños: el peso bf16 (~506 MB) es manejable para ajuste supervisado en una sola GPU consumer.
- Formación académica sobre resultados negativos: la documentación del fracaso y del plan de LSLM 1-F es material directo para estudiar el diseño experimental.

## Benchmarks y rendimiento

Métricas de la model card. Entorno (env) = knowledge packs + herramienta `search_knowledge`, con el modelo decidiendo cuándo buscar; 369 preguntas por modelo; decodificación greedy; cuantización Q8_0.

| Modelo | env | closed | edited | absent | reason | maths | tok/s |
|---|---|---|---|---|---|---|---|
| LSLM 1-L (este) | 43% | 13% | 50% | 73% | 52% | 10% | 815 |
| LSLM 1 | 57% | 0% | 90% | 87% | 56% | 0% | 803 |
| LFM3-1.7B | 89% | 44% | 98% | 100% | 73% | 60% | 226 |
| LFM2.5-1.2B | 38% | 39% | 48% | 50% | 56% | 0% | 473 |
| LFM2.5-230M | 29% | 33% | 35% | 57% | 35% | 40% | 956 |

Desglose por conjunto (env) de LSLM 1-L: popular 68%, facts 64%, edited 50%, absent 73%, maths 10%, conflict 0%, reason 52%, infer 2%.

No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,27 GB con GGUF Q8_0; ~0,5 GB con safetensors bf16, más el espacio de caché KV para 8192 tokens de contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM libre; el entrenamiento se realizó en 8× RTX 5070 Ti, no como requisito de inferencia.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y también en CPU; con Q8_0 el modelo completo cabe en memoria de un portátil.
- Opciones de despliegue: llama.cpp o cualquier runtime compatible con GGUF para el fichero `lslm1l-Q8_0.gguf`; Transformers u otro framework de safetensors para bf16. No se documenta soporte como servicio en vLLM, TGI u Ollama.
- Rendimiento: 815 tok/s con decodificación greedy en Q8_0 según la model card; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | env | edited | Licencia | Formatos |
|---|---|---|---|---|---|---|
| LSLM 1-L | ~253M | 1024 → 8192 (YaRN) | 43% | 50% | Apache 2.0 | safetensors, GGUF |
| LSLM 1 | no disponible (anterior al 1-L) | 2048 | 57% | 90% | no disponible | no disponible |
| LFM2.5-230M | ~230M | no disponible | 29% | 35% | no disponible | no disponible |
| LFM2.5-1.2B | ~1,2B | no disponible | 38% | 48% | no disponible | no disponible |
| LFM3-1.7B | ~1,7B | no disponible | 89% | 98% | no disponible | no disponible |

Los modelos LFM se incluyen como referencia de la propia model card. LSLM 1-L supera a LFM2.5-230M y LFM2.5-1.2B en `env` pese a tener menos parámetros, pero queda por detrás de su predecesor LSLM 1 en `env` y `edited`, y muy lejos de LFM3-1.7B.

## Limitaciones y advertencias

- Resultado negativo documentado: el propio autor indica que el experimento "no funcionó" y que la hipótesis del "menos por menos" no se sostuvo. No está destinado a uso en producción.
- Solo inglés: la model card declara únicamente `en`; no hay soporte multilingüe documentado.
- Contexto original de 1024 tokens: aunque se extendió a 8192 con YaRN, el rendimiento a longitudes intermedias no está documentado de forma granular más allá de las cifras globales.
- Sesgos conocidos: no disponible; el entrenamiento incluye 6,4B tokens de FineWeb-Edu, con los sesgos propios de datos web filtrados, pero no se documenta un análisis específico.
- Riesgo de alucinación: alto en el conjunto `closed` (13% de aciertos sin packs ni herramientas) y en `absent` (73%); el conjunto `conflict` obtiene 0%, por lo que no se puede confiar en el modelo para detectar contradicciones en el contexto.
- Rendimiento muy bajo en razonamiento e inferencia: `infer` 2%, `maths` 10%, `reason` 52%.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación sin restricciones adicionales, pero la calidad del modelo desaconseja cualquier despliegue real.
- Caveat de producción: la decodificación recomendada en la model card es greedy con Q8_0; los resultados de los benchmarks están obtenidos bajo esa configuración y no se garantizan con otras cuantizaciones o muestreo.
- El repositorio pesa 4,6 GB, de los que solo ~0,8 GB son pesos; el resto son resultados, logs y 1,14B tokens de datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/NoMusic/LSLM-1-L
- Modelo anterior LSLM 1: https://huggingface.co/NoMusic/LSLM-1
- Repositorio de código: https://github.com/andrewtab4-commits/LSLM
- Fichero de pesos safetensors: `lslm1l-model.safetensors` (~506 MB)
- Fichero de pesos GGUF: `lslm1l-Q8_0.gguf` (~270 MB)
- Resultados por pregunta: carpeta `results/`
- Logs de entrenamiento: carpeta `logs/`
- Tokens de entrenamiento web: `tokens/lslm_0_web_train.bin` (1,14B tokens)
