# safakelkit/qwen2.5-1.5b-instruct-gguf-m1-benchmarks

## Resumen

Este repositorio no contiene un modelo nuevo, sino un conjunto de artefactos GGUF y una campana de benchmarks sobre Qwen2.5-1.5B-Instruct, el modelo instructivo de 1,54 mil millones de parametros desarrollado por el equipo Qwen de Alibaba. El autor, safakelkit, publica cuatro builds de llama.cpp (FP16, Q8_0, Q4_K_M sin calibrar y Q4_K_M calibrado con importance matrix) junto con mediciones de perplejidad en WikiText-2 y de throughput en un MacBook Air M1 con 16 GB de memoria unificada. El valor practico esta en la comparacion controlada: todas las variantes derivan del mismo GGUF FP16 y se evaluan con la misma build de llama.cpp (b13088, commit 4f9c6e7bf).

La relevancia es doble. Por un lado, demuestra que la calibracion con iMatrix reduce la perplejidad de Q4_K_M de 10,6565 a 10,3865 (−2,53%) cerrando el 53,1% de la brecha frente a FP16, con un coste de 256 bytes adicionales y menos del 1% de diferencia de velocidad. Por otro, cuantifica el rendimiento real en Apple Silicon: Q8_0 alcanza 1,60x y Q4_K_M 2,50x la velocidad de generacion de tokens de FP16, con procesamiento de prompt en el entorno de 500-630 tokens/s.

El modelo base es un transformer decoder-only denso de Qwen2.5, con 1.543.714.304 parametros reales, contexto nativo de 32.768 tokens (ampliable a 131.072 en la familia Qwen2.5) y licencia Apache 2.0. Este repositorio concreto es util para quien quiera desplegar Qwen2.5-1.5B-Instruct en equipos con poca memoria o en portatiles Apple, y para quien necesite decidir entre cuantizaciones con datos medidos en lugar de estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-1.5B-Instruct (no verificado en este repo) |
| Tipos de cuantizacion | FP16, Q8_0, Q4_K_M, Q4_K_M + iMatrix |
| Idiomas soportados | no disponible en la informacion del repositorio (el modelo base Qwen2.5 es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atencion causal estandar, RoPE y las mejoras introducidas en la familia Qwen2.5 (normalizacion RMSNorm, activacion SwiGLU, atencion con query/key/value bias). No es un modelo MoE ni hibrido: todos los parametros se activan en cada token, lo que simplifica el despliegue pero limita el rendimiento por parametro frente a arquitecturas dispersas.

Este repositorio no entrena ningun modelo. Su aportacion tecnica es la cadena de cuantizacion: conversion desde los pesos originales a GGUF FP16 con llama.cpp, generacion de una importance matrix sobre el split de entrenamiento de WikiText-2 (4.918 chunks de 512 tokens), y cuantizacion Q4_K_M calibrada con esa matriz. La evaluacion usa el split de test de WikiText-2 (584 chunks de 512 tokens de contexto) con `llama-perplexity`. La build fijada es b13088 (commit 4f9c6e7bf) con backend Metal/BLAS y cuatro hilos de CPU. No se documentan en esta informacion los detalles de RLHF, DPO ni la composicion del dataset de preentrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional en formato instruct, con soporte de system prompt y plantilla ChatML de Qwen.
- Razonamiento basico y resolucion de problemas de complejidad media, limitado por el tamano de 1,5 B.
- Generacion de codigo y explicacion de fragmentos, adecuada para autocompletado y tareas acotadas.
- Aritmetica y matematicas elementales; los problemas de varios pasos superan con frecuencia la capacidad del modelo.
- Soporte de tool calling y function calling segun el formato de Qwen2.5 (no verificado en este repositorio).
- Capacidades multilingues heredadas del modelo base, incluyendo castellano, aunque el repositorio no las cuantifica.
- Sin vision, sin audio y sin modo thinking explicito.
- Inferencia local en CPU y Metal mediante llama.cpp, con API compatible con OpenAI a traves de `llama-server`.

## Casos de uso

- Despliegue en portatiles Apple Silicon: el Q4_K_M + iMatrix ocupa 986 MB y genera a unos 48 tokens/s en un M1 de 16 GB, lo que permite asistentes locales con latencia interactiva sin conexion.
- Clasificacion y etiquetado de texto a gran escala: con 32.768 tokens de contexto y un coste por token bajo, se puede procesar lotes de documentos para extraer entidades, sentimiento o categorias en pipelines por CPU.
- Autocompletado y asistencia de codigo en el editor: el modelo cabe en memoria junto al IDE y responde en decenas de milisegundos por token, suficiente para sugerencias inline en entornos con GPU integrada.
- Prototipado de agentes con tool calling: `llama-server` expone una API compatible con OpenAI, de modo que frameworks de agentes pueden apuntar a este endpoint local sin cambiar el codigo.
- Generacion de respuestas en atencion al cliente de bajo volumen: conversaciones multi-turno con contexto moderado, ejecutadas en hardware de gama baja o en un servidor sin GPU dedicada.
- Filtrado y resumen previo en pipelines RAG: el modelo puede reescribir consultas, resumir fragmentos recuperados y descartar pasajes irrelevantes antes de enviarlos a un modelo mayor, reduciendo coste de API.
- Educacion y demostraciones: al ser Apache 2.0 y caber en menos de 1 GB, sirve para talleres y pruebas de concepto de cuantizacion con perplejidad medida y reproducible.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 (test, 512 tokens de contexto):

| Variante | Tamano GGUF (bytes) | PPL test ↓ |
|---|---:|---:|
| FP16 | 3.093.669.632 | 10,1476 ± 0,07055 |
| Q8_0 | 1.646.573.312 | 10,1517 ± 0,07055 |
| Q4_K_M | 986.048.768 | 10,6565 ± 0,07504 |
| Q4_K_M + iMatrix | 986.049.024 | 10,3865 ± 0,07254 |

Throughput en MacBook Air M1 (16 GB, Metal/BLAS, 4 hilos, llama.cpp b13088), tokens/s:

| Variante | pp128 | pp512 | tg128 |
|---|---:|---:|---:|
| FP16 | 631,25 ± 9,54 | 579,58 ± 19,33 | 17,18 ± 0,63 |
| Q8_0 | 585,06 ± 13,82 | 604,50 ± 9,35 | 27,52 ± 1,38 |
| Q4_K_M (run base) | 514,19 ± 15,38 | 495,40 ± 6,26 | 43,03 ± 0,76 |
| Q4_K_M (run pareado) | 552,04 ± 1,48 | 560,03 ± 4,72 | 48,18 ± 0,68 |
| Q4_K_M + iMatrix (pareado) | 550,11 ± 1,72 | 562,12 ± 1,55 | 48,59 ± 0,75 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 3,1 GB para FP16, 1,65 GB para Q8_0 y 0,99 GB para Q4_K_M (con o sin iMatrix), segun los tamanos de fichero reportados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para Q4_K_M; A100, H100 o RTX 4090 quedan sobredimensionadas para este modelo y solo tienen sentido en despliegues con muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, en GTX 1650, RTX 3050, RTX 4060 y superiores, y en cualquier Mac con chip M1 o posterior.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio y cualquier runtime que consuma GGUF; vLLM y TGI requieren pesos en safetensors del modelo base, no estos GGUF.
- Latencia y throughput medidos: en M1, 48,59 tokens/s de generacion y 550-562 tokens/s de procesamiento de prompt con Q4_K_M + iMatrix; en GPU dedicada se espera un throughput muy superior, aunque no hay mediciones en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| Qwen2.5-1.5B-Instruct (este repo) | 1,54 B | 32.768 | Apache 2.0 | GGUF en HF | Cuatro cuantizaciones con PPL y throughput medidos en M1 |
| Qwen2.5-1.5B-Instruct (original) | 1,54 B | 32.768 | Apache 2.0 | Safetensors en HF | Pesos de referencia, sin cuantizar |
| Llama 3.2 1B Instruct | 1,24 B | 128.000 | Llama 3.2 Community License | Safetensors y GGUF | Contexto mayor, licencia con restricciones de uso |
| Gemma 2 2B Instruct | 2,61 B | 8.192 | Gemma Terms of Use | Safetensors y GGUF | Mayor numero de parametros, contexto menor y licencia no permisiva |
| SmolLM2 1.7B Instruct | 1,71 B | 8.192 | Apache 2.0 | Safetensors y GGUF | Alternativa permisiva de tamano comparable, contexto mas corto |

Los datos de rendimiento de los modelos alternativos no estan disponibles en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de 1,5 B: la calidad en razonamiento complejo, matematicas de varios pasos y codigo de produccion es notablemente inferior a la de modelos de 7 B o mas; no debe usarse como sustituto de un modelo grande en tareas criticas.
- Riesgo de alucinacion elevado en preguntas factuales y en generacion de citas o referencias, especialmente con cuantizacion Q4.
- La calibracion iMatrix se hizo sobre WikiText-2, un corpus en ingles de Wikipedia; la mejora de perplejidad esta medida en ese dominio y puede no trasladarse a otros idiomas o generos.
- El repositorio no documenta los idiomas soportados ni evalua el rendimiento en castellano; las capacidades multilingues se heredan del modelo base sin verificar.
- La incertidumbre de la diferencia entre variantes no se estimo; las comparaciones de perplejidad se basan en las estimaciones de `llama-perplexity` por puntuacion individual.
- Los tiempos de repeticion individuales no estaban disponibles al preparar la model card, lo que limita la reproducibilidad estadistica fina.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre los artefactos cuantizados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/safakelkit/qwen2.5-1.5b-instruct-gguf-m1-benchmarks
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Fichero FP16: https://huggingface.co/safakelkit/qwen2.5-1.5b-instruct-gguf-m1-benchmarks/blob/main/qwen2.5-1.5b-instruct-f16.gguf
- Fichero Q8_0: https://huggingface.co/safakelkit/qwen2.5-1.5b-instruct-gguf-m1-benchmarks/blob/main/qwen2.5-1.5b-instruct-q8_0.gguf
- Fichero Q4_K_M: https://huggingface.co/safakelkit/qwen2.5-1.5b-instruct-gguf-m1-benchmarks/blob/main/qwen2.5-1.5b-instruct-q4_k_m.gguf
- Fichero Q4_K_M + iMatrix: https://huggingface.co/safakelkit/qwen2.5-1.5b-instruct-gguf-m1-benchmarks/blob/main/qwen2.5-1.5b-instruct-q4_k_m-imatrix.gguf
- Importance matrix: https://huggingface.co/safakelkit/qwen2.5-1.5b-instruct-gguf-m1-benchmarks/blob/main/calibration/qwen2.5-1.5b-wikitext2-train-imatrix.gguf
- Resumen de benchmarks en CSV: https://huggingface.co/safakelkit/qwen2.5-1.5b-instruct-gguf-m1-benchmarks/blob/main/benchmark-summary.csv
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/4f9c6e7bfd87267bc80fee13132d0c6227ccf247
- Dependencias de conversion GGUF: https://github.com/ggml-org/llama.cpp/blob/4f9c6e7bfd87267bc80fee13132d0c6227ccf247/requirements/requirements-convert_hf_to_gguf.txt
