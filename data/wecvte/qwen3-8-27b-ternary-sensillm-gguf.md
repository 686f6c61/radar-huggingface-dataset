# wecvte/Qwen3.8-27B-Ternary-SensiLLM-GGUF

## Resumen
Qwen3.8-27B-Ternary-SensiLLM-GGUF es un repackagerización no oficial del modelo GGUF ternario LoyalAI/loyal-6gb, a su vez una versión ternaria (formato `TQ1_0`, pesos −1/0/+1) de Qwen/Qwen3.8-27B, publicado por el usuario wecvte. Se trata del mismo checkpoint base sin ningún entrenamiento ni ajuste posterior: se recompiló una única tensor, la cabeza de salida (`output.weight`), pasándola de `Q3_K` a `IQ2_XS` mediante una matriz de importancia, con el objetivo de dejar el archivo por debajo de los 6 GB.

El archivo final ocupa 5,99 GB (5.985.049.312 bytes) frente a 6,16 GB del original (−177 MB, −2,9 %). El coste en calidad es medible: perplejidad 8,55 frente a 8,08 del original (+5,8 %) y coincidencia del siguiente token con la predicción del original en el 86,3 % de los casos (KLD media 0,058). El repositorio solo contiene el GGUF ternario, el script de reempaquetado y el runtime parcheado, y no incluye documentación de capacidades, idiomas ni benchmarks estándar.

Su relevancia es acotada: no aporta una arquitectura ni un modelo nuevo, sino una variante de tamaño mínimo para entornos con un límite estricto de 6 GB. Requiere la versión parcheada de llama.cpp que exige el modelo original (metadata `prism.hadamard.*`, modo de signo `explicit-post`), por lo que no funciona en Ollama, LM Studio ni llama.cpp sin parche.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (matrices ternarias `TQ1_0` en 400 capas + 96 matrices `ssm_alpha`/`ssm_beta`), según metadatos del GGUF original |
| Parametros totales | 26.895.998.464 (26,9 B) según metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria `TQ1_0` (−1, 0, +1) en los 400 tensores de capa; `Q2_K` en embeddings de tokens; `IQ2_XS` en la cabeza de salida; `F16` en 96 matrices `ssm_alpha`/`ssm_beta`; `F32` en norms |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `Qwen3.8-27B-Ternary-SensiLLM-IQ2XS.gguf`, 5.985.049.312 bytes, SHA-256 `6974ba2d0d98f9781f40859493c0796a83f113a123e0e41a34fd813448f17795`) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura ternaria del original: 400 matrices de capa cuantizadas a trits (`TQ1_0`, −1/0/+1) que ocupan 5,131 GB, embeddings de tokens `[5120 × 248320]` en `Q2_K` (0,417 GB), cabeza de salida `[5120 × 248320]` (0,546 GB en `Q3_K` en el original, `IQ2_XS` en esta versión), 96 matrices `ssm_alpha`/`ssm_beta` en `F16` (0,047 GB) y norms en `F32` (0,011 GB). La metadata `prism.hadamard.*` con modo de signo `explicit-post` indica una base rotada de pesos que requiere un parche específico de llama.cpp. No se realizó entrenamiento ni ajuste posterior: el autor declara explícitamente que todos los tensores salvo la cabeza son idénticos byte a byte al archivo original.

El proceso consistió en generar una matriz de importancia con `llama-imatrix` incluyendo la cabeza (`--process-output`), sobre un texto de calibración independiente (unos 600 KB de Wikipedia en español, novelas de dominio público, código fuente, artículos científicos y arXiv), y recompilar la cabeza con `llama-quantize --allow-requantize --output-tensor-type iq2_xs`, forzando `ssm_alpha`/`ssm_beta` a `F16`. La evaluación se hizo con 30 ventanas de 512 tokens de los mismos tipos de fuente sin solapamiento, midiendo divergencia KL y coincidencia de top token frente a las predicciones del original. También se comprobó la codificación sin pérdida de los trits: la entropía de la distribución (−1: 33,6 %, 0: 32,8 %, +1: 33,6 %) es de 1,585 bits por peso frente a los 1,6 bits de `TQ1_0`, lo que solo ahorraría unos 46 MB (más ~82 MB en escalas fp16), insuficiente para justificar un formato nuevo en llama.cpp.

## Capacidades
- Generación de texto en formato conversacional (tag `conversational` y pipeline `text-generation`).
- Capacidades de razonamiento y código e idiomas: no documentadas en la información disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (etiquetas `think`): no disponible en la información del repositorio.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso
- Despliegue en entornos con un límite estricto de 6 GB de almacenamiento o memoria cuantificada: el archivo ocupa 5,99 GB y permite cargar el modelo en máquinas donde 6,16 GB no caben, a cambio de una pérdida de perplejidad del 5,8 %.
- Prototipado local con llama.cpp parcheado: útil para pruebas personales o de investigación en un portátil o una GPU de gama media cuando no se dispone de espacio para una cuantización mayor.
- Generación de texto en los mismos idiomas que el modelo base (español, entre otros, según los textos de calibración), en aplicaciones de baja criticidad donde la deriva de calidad del 13,7 % en coincidencia de top token sea aceptable.
- Evaluación comparativa de métodos de cuantización: el repositorio incluye los scripts (`method/contar.py`, `method/variantes.sh`) y la matriz de importancia para reproducir el estudio de perplejidad y divergencia KL en otras familias de modelos.
- Investigación académica sobre formatos ternarios: el análisis de entropía de los trits y de las escalas fp16 sirve como base para justificar o descartar futuros formatos de codificación sin pérdida en llama.cpp.
- Escenarios de CI o pruebas automatizadas: al no necesitar GPU grande y estar orientado a text-generation, puede emplearse en tests de integración de pipelines de texto con presupuesto de memoria mínimo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente reporta métricas internas de fidelidad frente al archivo original de LoyalAI:

| Variante de cabeza | Embeddings | Imatrix | Tamano | Perplejidad | Coincidencia top token | KLD media |
|---|---|:---:|---:|---:|---:|---:|
| `Q3_K` (original) | `Q2_K` | — | 6,16 GB | 8,08 | 100 % | 0 |
| `Q2_K` | `Q2_K` | no | 6,03 GB | 8,66 | 85,4 % | 0,067 |
| `Q2_K` | `Q2_K` | sí | 6,03 GB | 8,35 | 89,1 % | 0,039 |
| `IQ2_S` | `Q2_K` | sí | 6,02 GB | 8,40 | 87,5 % | 0,047 |
| `IQ2_XS` (esta ficha) | `Q2_K` | sí | 5,99 GB | 8,55 | 86,3 % | 0,058 |
| `IQ2_XXS` | `Q2_K` | sí | 5,95 GB | 8,76 | 84,0 % | 0,085 |
| `IQ3_XXS` | `Q2_K` | no | 6,10 GB | 8,45 | 88,8 % | 0,042 |
| `Q3_K` | `IQ1_M` | no | 6,02 GB | 17,31 | 66,2 % | 0,822 |

## Requisitos de hardware
- El archivo pesa 5,99 GB; cabe en GPUs de consumo de 8 GB (RTX 3060 8 GB, RTX 4060, RTX 2070) y, con 6 GB justos, en modelos como RTX 2060 6 GB o RTX 3050 6 GB, siempre que el runtime parcheado admita la carga.
- No se dispone de datos oficiales de consumo de VRAM en inferencia con KV cache; el tamaño del archivo marca el mínimo.
- No funciona en Ollama, LM Studio ni llama.cpp estándar: requiere llama.cpp en el commit indicado por LoyalAI más su parche, copiados en `runtime/` del repositorio (Apache 2.0).
- No se han publicado mediciones de latencia ni throughput.
- La evaluación del autor se realizó con `-ngl 99` (todos los layers en GPU) y ventanas de 512 tokens.

## Comparativa con modelos similares
| Modelo | Parametros | Tamaño GGUF | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| wecvte/Qwen3.8-27B-Ternary-SensiLLM-GGUF | 26,9 B | 5,99 GB | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| LoyalAI/loyal-6gb (original) | 26,9 B | 6,16 GB | no disponible | Apache 2.0 | Hugging Face; requiere runtime parcheado |
| Qwen/Qwen3.8-27B (pesos completos) | 26,9 B | no disponible | no disponible | no disponible en la información | Hugging Face / Qwen / Alibaba Cloud |

El único criterio de diferenciación medido es el tamaño y la fidelidad al original: esta variante ahorra 177 MB a cambio de 0,47 puntos de perplejidad y un 13,7 % menos de coincidencia de top token. Si hay espacio para 6,16 GB, el autor recomienda el original.

## Limitaciones y advertencias
- Es una versión no oficial y modificada: no está respaldada por LoyalAI, Qwen ni Alibaba Cloud.
- Pérdida de calidad medible: perplejidad 8,55 frente a 8,08 del original (+5,8 %) y coincidencia de top token del 86,3 %.
- Requiere un runtime específico: llama.cpp parcheado con rotación `prism.hadamard.*` y modo `explicit-post`; otros motores darán salida incorrecta o no cargarán el archivo.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo día de la publicación; no hay verificación externa de resultados.
- No hay información sobre sesgos, idiomas efectivamente soportados, riesgo de alucinación ni longitud de contexto.
- El proceso de calibración y evaluación está en español y fuentes técnicas; el rendimiento en otros idiomas no está medido.
- La licencia declarada es Apache 2.0, heredada del repositorio; conviene revisar las condiciones del modelo base (Qwen3.8-27B) antes de uso comercial.
- El archivo incluye un único GGUF; no hay cuantizaciones alternativas publicadas en este repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/wecvte/Qwen3.8-27B-Ternary-SensiLLM-GGUF
- Modelo base en el Hub: https://huggingface.co/LoyalAI/loyal-6gb
- Runtime parcheado del modelo base: https://huggingface.co/LoyalAI/loyal-6gb/tree/main/runtime
- Proyecto SensiLLM-GGUF: https://github.com/Andres-PC3901/SensiLLM-GGUF
- Modelo Qwen3.8-27B referenciado en la model card: https://huggingface.co/Qwen/Qwen3.8-27B
