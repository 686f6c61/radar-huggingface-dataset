# Xylolabs/Qwen2.5-14B-Instruct-GGUF

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-GGUF es una coleccion de cuantizaciones GGUF calibradas con imatrix del modelo Qwen/Qwen2.5-14B-Instruct, publicada por Xylolabs para su uso con llama.cpp y otros motores compatibles con GGUF. El modelo base es un transformer denso de 14.770.033.664 parametros desarrollado por Alibaba Qwen, afinado para instrucciones y conversacion, con licencia Apache 2.0.

El aporte de esta publicacion no es un modelo nuevo, sino un conjunto de ficheros cuantizados desde IQ1_S (3.608 GB) hasta Q8_0 (15.695 GB) con metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16/F16. Esto permite elegir el compromiso entre tamano en disco y fidelidad de salida: Q4_K_M (8.988 GB) alcanza un 94,96 % de acuerdo top-1 en el conjunto held-out, mientras que Q8_0 llega al 98,22 %.

Es relevante porque facilita desplegar un modelo de 14B en GPU de consumo de 12 GB o en Apple Silicon, manteniendo una calidad medible y documentada por cuantizacion, algo poco habitual en repositorios de cuantizacion de terceros. El repositorio ocupa 132,1 GB en total y acumula 16.278 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-14B-Instruct) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, ko (segun metadatos del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct es un transformer denso de 14.770 millones de parametros, afinado para instrucciones por el equipo Qwen de Alibaba. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base.

La contribucion de esta publicacion es el proceso de cuantizacion: ficheros GGUF generados con calibracion imatrix para llama.cpp, con 18 variantes de cuantizacion. El autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16/F16, evaluadas con `-ngl 99 -c 512` sobre WikiText-2 (80 chunks) y un conjunto held-out de 40 chunks. La ejecucion recomendada usa `llama-cli -m Qwen2.5-14B-Instruct-Q4_K_M.gguf --jinja -ngl 99`, con plantilla Jinja para el formato de chat.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct.
- Razonamiento, codigo y matematicas heredados del modelo base Qwen2.5-14B-Instruct.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp mediante `--jinja`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta cuantizacion concreta.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: los metadatos declaran en y ko; el resto de idiomas del modelo base no se detalla.
- Modo thinking y etiquetas think: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Asistente conversacional en local: con Q4_K_M (8,99 GB) se puede ejecutar un asistente de chat en una GPU de 12 GB o en un Mac con Apple Silicon, usando la plantilla Jinja para el formato de chat de Qwen.
- Generacion de codigo en estaciones de trabajo sin conexion: el modelo base esta afinado para instrucciones y el formato GGUF permite integrarlo en editores y CLIs basados en llama.cpp sin depender de la nube.
- Prototipado rapido de aplicaciones LLM: los tags `endpoints_compatible` y `llama-cpp` permiten servir el modelo con servidores compatibles con la API de OpenAI para pruebas de integracion.
- Despliegue en entornos con VRAM limitada: las variantes IQ3_S (6,693 GB) e IQ2_M (5,356 GB) permiten ejecutar el modelo en GPUs de 8 GB, aceptando una caida medible de calidad (88,56 % y 80,63 % de top-1 en held-out respectivamente).
- Evaluacion comparativa de cuantizaciones: las tablas de KL y top-1 por tamano permiten seleccionar la cuantizacion optima para un presupuesto de memoria y una tolerancia de error concretos.
- Procesamiento por lotes en CPU o Apple Silicon: con Q8_0 (15,695 GB) se obtiene la mayor fidelidad (98,22 % top-1 held-out) para tareas donde la precision prima sobre el rendimiento.
- Educacion e investigacion: el repositorio documenta metodologia de calibracion imatrix y metricas reproducibles, util para estudiar el impacto de la cuantizacion en modelos de 14B.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a la referencia BF16/F16 (divergencia KL y acuerdo top-1), no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 15.695 GB | 0.0023 | 97.56% | 0.0013 | 98.22% |
| Q6_K | 12.121 GB | 0.0065 | 96.23% | 0.0030 | 97.44% |
| Q5_K_M | 10.499 GB | 0.0143 | 95.05% | 0.0058 | 96.53% |
| Q4_K_M | 8.988 GB | 0.0426 | 92.41% | 0.0132 | 94.96% |
| Q4_K_S | 8.565 GB | 0.0540 | 91.29% | 0.0197 | 93.92% |
| IQ4_NL | 8.549 GB | 0.0584 | 90.92% | 0.0218 | 93.23% |
| IQ4_XS | 8.119 GB | 0.0580 | 90.66% | 0.0224 | 93.47% |
| Q3_K_M | 7.330 GB | 0.1351 | 86.31% | 0.0555 | 90.02% |
| IQ3_M | 6.916 GB | 0.1692 | 84.83% | 0.0691 | 88.62% |
| IQ3_S | 6.693 GB | 0.1676 | 84.88% | 0.0720 | 88.56% |
| IQ3_XXS | 5.947 GB | 0.2542 | 80.66% | 0.1173 | 85.40% |
| Q2_K | 5.770 GB | 0.3679 | 76.47% | 0.1860 | 82.52% |
| IQ2_M | 5.356 GB | 0.3844 | 75.79% | 0.2030 | 80.63% |
| IQ2_S | 5.004 GB | 0.4850 | 72.78% | 0.2854 | 77.77% |
| IQ2_XS | 4.705 GB | 0.5218 | 71.44% | 0.3263 | 76.39% |
| IQ2_XXS | 4.313 GB | 0.6523 | 67.29% | 0.4823 | 71.09% |
| IQ1_M | 3.872 GB | 1.1261 | 57.52% | 0.9050 | 60.94% |
| IQ1_S | 3.608 GB | 1.5205 | 52.10% | 1.3331 | 52.85% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que Q4_K_M (8,99 GB) encaja en GPU de 12 GB o superiores y en Apple Silicon; Q8_0 (15,70 GB) requiere 24 GB o mas.
- GPU recomendadas: no se especifican modelos concretos; por el tamano de los ficheros, Q4_K_M es apto para RTX 3060 12 GB, RTX 4070 o superiores, y Q8_0 para RTX 3090, RTX 4090 o A100/H100 con 24 GB o mas.
- Cuantizaciones para 8 GB: IQ3_S (6,693 GB) e IQ2_M (5,356 GB) son las opciones de menor tamano con calidad aceptable segun las metricas publicadas.
- Opciones de despliegue: llama.cpp (`llama-cli -m <fichero>.gguf --jinja -ngl 99`), y cualquier motor compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con servidores de endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada; las metricas se tomaron con `-ngl 99 -c 512`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-GGUF | 14.770.033.664 | no disponible | GGUF (18 cuantizaciones) | Apache 2.0 | Hugging Face, 16.278 descargas |
| Qwen/Qwen2.5-14B-Instruct | 14.770.033.664 | no disponible | safetensors | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones GGUF de Qwen2.5-14B-Instruct | 14.770.033.664 | no disponible | GGUF | Apache 2.0 | no disponible en la informacion proporcionada |

La comparativa con alternativas de otros autores o de otros modelos de 14B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de Q3_K_M muestran caidas notables de fidelidad: IQ2_XXS baja al 71,09 % de top-1 en held-out e IQ1_S al 52,85 %, con KL de 1,5205 en WikiText-2; no son adecuadas para tareas sensibles a la precision.
- Los metadatos solo declaran en y ko; no se documenta el soporte del resto de idiomas del modelo base en esta cuantizacion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; son inherentes al modelo base Qwen2.5-14B-Instruct y deben evaluarse antes de produccion.
- La longitud de contexto no se especifica en el repositorio; debe consultarse en la model card del modelo base antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion del modelo base deben verificarse en Qwen/Qwen2.5-14B-Instruct.
- El repositorio ocupa 132,1 GB; descargar todas las cuantizaciones no es necesario, conviene seleccionar solo el fichero requerido.
- La fecha de creacion (2026-11-15) y actualizacion (2026-12-22) figuran en los metadatos del Hub; verificar la vigencia de los enlaces antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-GGUF/blob/main/accuracy-by-size.csv
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
