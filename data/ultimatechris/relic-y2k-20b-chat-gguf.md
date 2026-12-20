# ultimatechris/Relic-Y2K-20B-Chat-GGUF

## Resumen

Relic-Y2K-20B-Chat GGUF (imatrix) es un repositorio de cuantizaciones GGUF del modelo base GeneralReasoning/Relic-Y2K-20B-Chat, un modelo de chat denso de 20.356.438.400 parametros (unos 20B) con fecha de corte de conocimiento el 31 de diciembre de 1999. Lo publica el usuario ultimatechris como lanzamiento comunitario no oficial, no afiliado ni respaldado por General Reasoning, y esta pensado para ejecutarse en runtimes compatibles con llama.cpp.

El valor principal del repositorio es que las cuantizaciones se han generado con matriz de importancia (imatrix) mediante `llama-imatrix` y `llama-quantize --imatrix`, lo que reduce la perdida de calidad frente a cuantizaciones sin imatrix del mismo tamano. El autor publica mediciones de divergencia KL y acuerdo top-1 frente a los pesos BF16 para cada archivo, ademas de velocidad de generacion en una NVIDIA L4 de 24 GB.

Es relevante ahora porque permite ejecutar un modelo de 20B en GPU de consumo con cuantizaciones de 11,5 a 21,6 GB, y porque documenta un limite tecnico concreto de la arquitectura del modelo (tamanos de tensor no divisibles por 256) que afecta a cualquier cuantizacion estandar de llama.cpp de este modelo. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, arquitectura "Aion" de llama.cpp (segun la model card) |
| Parametros totales | 20.356.438.400 (aproximadamente 20B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 4096`) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ4_XS, IQ2_M; tambien se incluyen Q8_0 y Q4_K_M de ngxson sin imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), cuantizado con imatrix; el modelo base esta en BF16 |

Datos adicionales del repositorio: tamano total del repo 88,0 GB; 419 descargas; 0 likes; creado el 2026-12-20 y actualizado el mismo dia; pipeline text-generation; libreria llama.cpp.

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 20B con arquitectura denominada Aion en llama.cpp, con tamano oculto de 4480 y tamano feed-forward de 22400. El repositorio no entrena ningun modelo: solo cuantiza los pesos BF16 de GeneralReasoning/Relic-Y2K-20B-Chat a formatos GGUF de menor precision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la model card remite a la del modelo base para el diseno, la evaluacion y las limitaciones.

La innovacion tecnica destacable es el uso de matriz de importancia. El autor ejecuto `llama-imatrix` sobre los pesos BF16 con 500 chunks de 512 tokens, usando los conjuntos `combined_en_medium`, `tools_medium` y `combined_math_code_medium` del dataset eaddario/imatrix-calibration (revision e87ed55), mezclados con semilla 1999. La matriz resultante se incluye como `Relic-Y2K-20B-Chat.imatrix.gguf`. La cuantizacion se hizo con `llama-quantize --imatrix` desde BF16 sin otras opciones; los tensores de embedding y de salida no tienen datos de importancia.

Un detalle tecnico importante: los formatos K-quant y la mayoria de formatos IQ de llama.cpp requieren filas de tensor divisibles por 256, y ni el tamano oculto (4480) ni el feed-forward (22400) lo son. Por ello `llama-quantize` sustituyo el tipo solicitado por un tipo de bloque 32 cercano (IQ4_NL, Q4_0, Q5_0, Q5_1 o Q8_0) en 301 de los 553 tensores de cada archivo. Solo los tensores de salida de atencion, con 8192 columnas, admiten tipos de bloque 256. En la practica no existe una opcion real de 2 o 3 bits: IQ2_M es un archivo de 4,53 bits por peso y IQ4_XS de 4,61 bits.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat ChatML incrustada en cada archivo.
- Modo de razonamiento previo a la respuesta mediante etiquetas think, tal como se describe en la model card.
- Conocimiento limitado a la fecha de corte del 31 de diciembre de 1999, lo que define su perfil de respuestas sobre hechos historicos y cultura de finales de los noventa.
- Cuantizacion con imatrix que preserva mejor la distribucion de prediccion del modelo BF16 (menor KL, mayor acuerdo top-1).
- Ejecucion en runtimes compatibles con llama.cpp; requiere una compilacion reciente (probado con el commit 79513e8).
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues mas alla del ingles en la informacion disponible.

## Casos de uso

- Despliegue local en GPU de consumo: con Q4_K_M (15,0 GB) o IQ4_XS (11,7 GB) el modelo cabe en tarjetas de 16 GB o 12 GB respectivamente, lo que permite ejecutar un modelo de 20B en un equipo personal sin depender de la nube.
- Simulacion de asistente con contexto temporal de 1999: el prompt de sistema sugerido ("You are a helpful AI assistant called ChatY2K. Today's date is Friday, December 31, 1999.") permite construir demos, juegos de rol o interfaces retro que responden como si estuvieran en esa fecha, sin filtrar conocimiento posterior.
- Evaluacion comparativa de cuantizaciones: las metricas de KL, acuerdo top-1 y velocidad publicadas por el autor permiten a investigadores y desarrolladores estudiar el impacto de imatrix frente a cuantizaciones sin imatrix del mismo modelo.
- Servicio de chat en servidor con una sola L4: el autor midio entre 11,5 y 20,6 tok/s segun la cuantizacion en una NVIDIA L4 de 24 GB con todas las capas en GPU, lo que sirve como referencia para dimensionar un endpoint de baja concurrencia.
- Integracion en pipelines de llama.cpp: los archivos funcionan con `llama-cli`, `llama-server` y otros binarios compatibles, por lo que se pueden usar en entornos con `-ngl 99` para descargar todas las capas a GPU.
- Prototipado de investigacion sobre cuantizacion en arquitecturas con dimensiones no alineadas a 256: el repositorio documenta el efecto de la forma del modelo en el reparto de tipos de tensor, util para quienes estudian formatos GGUF.
- Base para fine-tuning o experimentos de chat en ingles con licencia permisiva: al ser Apache 2.0, se puede usar en proyectos comerciales, siempre que se cumplan las obligaciones de atribucion del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de fidelidad de cuantizacion y velocidad de generacion, medidas con `llama-perplexity` sobre los primeros 32 chunks de 2048 tokens del test de WikiText-2 y con `llama-bench` en una NVIDIA L4 de 24 GB con todas las capas en GPU:

| Archivo | Tamano | Bits/peso reales | Tipo principal de tensor | KL media | KL p99 | Acuerdo top-1 | Generacion |
|---|---:|---:|---|---:|---:|---:|---:|
| Q6_K | 21,2 GB | 8,33 | Q8_0 | 0,0006 | 0,003 | 98,7% | 11,7 tok/s |
| Q5_K_M | 16,2 GB | 6,35 | Q5_1 | 0,0019 | 0,013 | 97,7% | 15,4 tok/s |
| Q4_K_M | 15,0 GB | 5,89 | Q5_0 | 0,0057 | 0,037 | 96,1% | 16,4 tok/s |
| Q3_K_M | 12,4 GB | 4,88 | Q4_0 | 0,0116 | 0,080 | 94,6% | 19,6 tok/s |
| IQ4_XS | 11,7 GB | 4,61 | IQ4_NL | 0,0094 | 0,067 | 95,1% | 20,4 tok/s |
| IQ2_M | 11,5 GB | 4,53 | IQ4_NL | 0,0134 | 0,086 | 94,2% | 20,6 tok/s |
| ngxson Q8_0 (sin imatrix) | 21,6 GB | 8,50 | Q8_0 | 0,0005 | 0,003 | 98,8% | 11,5 tok/s |
| ngxson Q4_K_M (sin imatrix) | 15,0 GB | 5,89 | Q5_0 | 0,0069 | 0,045 | 95,8% | 16,4 tok/s |

Nota: KL y acuerdo top-1 comparan las predicciones del siguiente token de cada archivo con los pesos BF16; menor KL y mayor acuerdo son mejores. Segun el autor, Q4_K_M con imatrix tiene la misma cuantizacion que el Q4_K_M de ngxson pero un 17% menos de KL media. Los numeros completos, incluida la perplejidad, estan en measurements.csv del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,5 GB (IQ2_M) y 21,6 GB (Q8_0) solo para los pesos; hay que sumar el espacio del contexto KV, no cuantificado en las cifras publicadas.
- GPU recomendadas: el autor midio en una NVIDIA L4 de 24 GB con todas las capas en GPU; por tamano de pesos, Q6_K y Q8_0 encajan en GPUs de 24 GB, Q5_K_M y Q4_K_M en GPUs de 16 GB, e IQ4_XS e IQ2_M en GPUs de 12 GB.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB (Q4_K_M) y de 12 GB (IQ4_XS) segun el tamano de pesos; no se dispone de mediciones en RTX 4090 u otras consumer concretas.
- Opciones de despliegue: llama.cpp (libreria declarada), con binarios como `llama-cli`, `llama-server` y `llama-bench`; el ejemplo del autor es `llama-cli -hf ultimatechris/Relic-Y2K-20B-Chat-GGUF:Q4_K_M -ngl 99 -c 4096`. Requiere una compilacion reciente de llama.cpp (probado con el commit 79513e8); las compilaciones antiguas pueden fallar al cargar.
- Latencia y throughput: 11,5 a 20,6 tok/s en una NVIDIA L4 de 24 GB con todas las capas en GPU, segun la cuantizacion (ver tabla de benchmarks). No se publican datos de latencia por peticion ni de concurrencia.

## Comparativa con modelos similares

No hay datos de comparacion con otros modelos de 20B en la informacion proporcionada. La unica comparativa disponible es frente a las cuantizaciones sin imatrix del mismo modelo publicadas por ngxson:

| Criterio | ultimatechris (imatrix) | ngxson (sin imatrix) |
|---|---|---|
| Q4_K_M, tamano | 15,0 GB | 15,0 GB |
| Q4_K_M, KL media | 0,0057 | 0,0069 |
| Q4_K_M, acuerdo top-1 | 96,1% | 95,8% |
| Q8_0, tamano | 21,2 GB (Q6_K) / 21,6 GB (Q8_0) | 21,6 GB |
| Q8_0, KL media | 0,0006 (Q6_K) / 0,0005 (Q8_0) | 0,0005 |
| Metodo | imatrix con dataset de calibracion | sin matriz de importancia |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible; el modelo base es de General Reasoning y su model card no se incluye en este repositorio.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible. El corte de conocimiento en 1999 implica que el modelo no conoce hechos posteriores y puede responder de forma desactualizada o inventada sobre ellos.
- Limitaciones de contexto e idioma: solo ingles; no se especifica la longitud de contexto del modelo, y el ejemplo de uso limita a 4096 tokens.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con obligaciones de atribucion; el repositorio incluye las LICENSE y NOTICE originales. Es un lanzamiento comunitario no oficial, no afiliado ni respaldado por General Reasoning.
- Caveat de produccion: la arquitectura Aion exige una compilacion reciente de llama.cpp; compilaciones anteriores pueden no cargar los archivos. Ademas, por la forma del modelo, las cuantizaciones de 2 y 3 bits no son reales: IQ2_M es de 4,53 bits/peso e IQ4_XS de 4,61 bits/peso, y el autor desaconseja Q3_K_M e IQ2_M porque IQ4_XS es mas pequeno y preciso que Q3_K_M, e IQ2_M solo ahorra 0,2 GB frente a IQ4_XS con un 44% mas de KL media.
- Las metricas de KL se midieron sobre texto enciclopedico moderno (WikiText-2), no sobre chat, por lo que no son benchmarks de tarea y pueden no reflejar el rendimiento conversacional.
- Los tensores de embedding y de salida no tienen datos de importancia en la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ultimatechris/Relic-Y2K-20B-Chat-GGUF
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Cuantizaciones sin imatrix de ngxson: https://huggingface.co/ngxson/Relic-Y2K-20B-Chat-GGUF
- Dataset de calibracion imatrix: https://huggingface.co/datasets/eaddario/imatrix-calibration
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado para las pruebas: https://github.com/ggml-org/llama.cpp/commit/79513e8fbb9d1d668b5d5f085789576aa077b061
- PR de conversion GGUF de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35159
- Mediciones completas: measurements.csv (en el repositorio)
- Script de evaluacion: eval/eval_colab.py (en el repositorio)
- Resultados en bruto: eval/results.json (en el repositorio)
