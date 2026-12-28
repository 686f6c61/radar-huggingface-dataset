# Xylolabs/gemma-4-E2B-it-GGUF

## Resumen

Xylolabs/gemma-4-E2B-it-GGUF es una coleccion de cuantizaciones GGUF de 18 variantes del modelo instructivo google/gemma-4-E2B-it, publicada por Xylolabs para su uso con llama.cpp. El paquete incluye proyectores multimodales Q8_0 y BF16, un fichero imatrix propio (gemma-4-E2B-it.imatrix, 5,66 MB) y scripts de calibracion, lo que permite ejecutar el modelo con vision y audio en hardware de consumo.

El modelo base es un Gemma 4 "E2B" instructivo con 4.647.450.147 parametros de pesos completos segun los metadatos del Hub. La coleccion abarca desde Q8_0 (4,951 GB) hasta IQ1_S (1,981 GB), con metricas de divergencia KL, Top-1 y rival scores publicadas para cada fichero, lo que permite elegir el compromiso precision/tamano de forma informada. La relevancia actual radica en que el ecosistema llama.cpp puede asi ejecutar un modelo de ~4,6B parametros con multimodalidad en GPUs de 8 GB, algo impensable con los pesos BF16 originales.

La licencia declarada es Apache 2.0, si bien debe verificarse contra la licencia del modelo base (Gemma suele distribuirse bajo Gemma Terms of Use), y los idiomas soportados son ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; pesos cuantizados a GGUF) |
| Parametros totales | 4.647.450.147 (pesos completos, metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.000 tokens indicado en la seccion Hardware para Q8_0 (soporte por plantilla de chat con `-c 8192` en quickstart; no se especifica el maximo oficial del modelo base) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_S, IQ3_M, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S (18 variantes) |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 (declarada por el autor) |
| Formato de pesos | GGUF (llama.cpp), con proyectores multimodales Q8_0 y BF16 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la informacion proporcionada. Los metadatos indican que se trata de un modelo Gemma 4 de la variante "E2B" en version instruct, con 4.647.450.147 parametros de pesos completos. El modelo base ha sido cuantizado por Xylolabs usando una matriz de importancia propia llamada gemma-4-E2B-it.imatrix (5,66 MB), generada con el metodo imatrix de llama.cpp, lo que explica que las variantes de baja precision mantengan divergencias KL competitivas.

La cuantizacion se realizo con ficheros de calibracion que, segun la model card, comparten pasajes con el test de chat, por lo que el autor recomienda comparar principalmente las columnas Wiki KL y Held KL al evaluar la perdida de calidad. No hay datos sobre el dataset de entrenamiento, numero de tokens, proceso de RLHF/DPO ni innovaciones tecnicas del modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Modo razonamiento: la plantilla de chat soporta un parametro `enable_thinking` (etiquetas think) que puede desactivarse con `--chat-template-kwargs '{"enable_thinking":false}'` para respuestas directas.
- Entrada multimodal: vision y audio mediante `llama-mtmd-cli`, gracias a los proyectores Q8_0 y BF16 incluidos en el repo.
- Ejecucion con llama.cpp y llama-cpp, con selector `-hf` para descarga automatica.
- Uso en agentes: la model card incluye un "prompt para agentes" que permite a un agente de programacion ejecutar directamente el modelo.
- Soporte multilingue en ingles y coreano.
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Asistente conversacional local en espanol/ingles en un portatil con GPU de 8 GB: usando Q4_K_M (~3,1 GB) o Q5_K_M (~3,35 GB) con llama.cpp y `-c 8192`, se obtiene un chatbot funcional con razonamiento activable.
- Atencion al cliente en coreano o ingles en entornos con recursos limitados: las variantes Q3_K_M o IQ3_M (~2,4-2,5 GB) permiten desplegar el modelo en dispositivos edge o en contenedores sin GPU dedicada.
- Agente de programacion local: el repo esta disenado para ser invocado por agentes de codigo (por ejemplo, con el prompt de quickstart) y soporta tool calling a traves de la plantilla Jinja, integrándose en flujos tipo CI/CD o asistentes de terminal.
- Analisis de imagenes y audio en local: mediante llama-mtmd-cli, los proyectores multimodales permiten describir imagenes o transcribir audio sin salida a la nube, util para privacidad de datos.
- Prototipado rapido de aplicaciones de IA con llama.cpp: la coleccion de 18 cuantizaciones con tabla de KL permite elegir sistematicamente el mejor compromiso precision/memoria, por ejemplo IQ4_XS (2,98 GB, KL Wiki 0,034) para entornos con 4 GB de VRAM.
- Educacion e investigacion: ejecutar un modelo instructivo Multilingue (en/ko) con razonamiento activable en hardware academico modesto, registrando divergencias KL conocidas para justificar la eleccion de cuantizacion en publicaciones.
- Evaluacion comparativa de cuantizaciones: los ficheros BENCHMARKS.md y accuracy-by-size.csv permiten reproducir el analisis de KL y Top-1 frente a BF16, util para equipos de investigacion de compresion de modelos.

## Benchmarks y rendimiento

Metricas de precision publicadas por el autor (divergencia KL frente a BF16; menor es mejor):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL |
|---|---:|---:|---:|---:|
| Q8_0 | 4,951 GB | 0,0058 | 0,0035 | 0,0050 |
| Q6_K | 4,384 GB | 0,0082 | 0,0054 | 0,0072 |
| Q5_K_M | 3,356 GB | 0,0144 | 0,0112 | 0,0138 |
| Q4_K_M | 3,107 GB | 0,0256 | 0,0168 | 0,0207 |
| Q4_K_S | 3,044 GB | 0,0295 | 0,0195 | 0,0244 |
| IQ4_XS | 2,983 GB | 0,0337 | 0,0241 | 0,0291 |
| IQ4_NL | 2,698 GB | 0,0546 | 0,0389 | 0,0568 |
| Q3_K_M | 2,536 GB | 0,0649 | 0,0495 | 0,0681 |
| IQ3_S | 2,453 GB | 0,0810 | 0,0627 | 0,0870 |
| IQ3_M | 2,373 GB | 0,0994 | 0,0770 | 0,0991 |
| Q2_K | 2,325 GB | 0,1108 | 0,0863 | 0,1125 |
| IQ3_XXS | 2,311 GB | 0,7701 | 0,5752 | 0,6903 |
| IQ2_M | 2,216 GB | 1,4933 | 1,0137 | 1,3026 |
| IQ2_S | 2,164 GB | 2,1231 | 1,4075 | 1,7320 |
| IQ2_XS | 2,142 GB | 2,3889 | 1,6652 | 2,0381 |
| IQ2_XXS | 2,085 GB | 2,5853 | 2,0337 | 2,3568 |
| IQ1_M | 2,020 GB | 3,2017 | 2,8623 | 2,9301 |
| IQ1_S | 1,981 GB | 4,3269 | 3,7606 | 3,7337 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Q8_0 (4,951 GB) cabe en una GPU de 8 GB con contexto de 32.000 tokens, segun la model card.
- Q4_K_M (3,107 GB) y Q5_K_M (3,356 GB) son las opciones recomendadas para GPUs de consumo de 6-8 GB (RTX 3060, RTX 4060, RTX 4060 Ti, RTX 4070, RTX 4090) con contexto de 8-16K.
- Variantes IQ3/IQ2/IQ1 (<2,7 GB) permiten ejecucion en GPUs de 4 GB o incluso inferencia en CPU con llama.cpp.
- Despliegue con llama.cpp (llama-cli, llama-mtmd-cli) mediante `-hf`; no hay soporte anunciado de vLLM, TGI, Ollama o FastAPI en esta ficha.
- Latencia y throughput estimados: no disponible.
- Repo de 50,7 GB: requiere espacio en disco suficiente si se descargan varias cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Xylolabs/gemma-4-E2B-it-GGUF | 4.647.450.147 | 32K (Q8_0) | apache-2.0 | 18 cuantizaciones GGUF, multimodalidad (vision/audio) via proyectores |
| google/gemma-4-E2B-it (BF16 original) | ~4,6B | no disponible | licencia Gemma (a verificar) | Mayor precision, mayor huella de memoria (no cabe en GPU 8 GB con contexto alto) |
| Otras cuantizaciones GGUF de Gemma 4 E2B | no disponible | no disponible | segun autor | No hay datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos instructivos de ~4,6B; no se aportan evaluaciones de factualidad.
- Idiomas limitados a ingles y coreano; el rendimiento en castellano no esta garantizado por la documentacion.
- La licencia declarada (apache-2.0) puede no coincidir con la del modelo base google/gemma-4-E2B-it, que debe verificarse antes de usos comerciales.
- Variantes por debajo de 4,5 bpw estan marcadas como orientadas a entornos con memoria limitada y muestran KL significativamente mayor (IQ3_XXS e inferiores superan 0,7 de KL, lo que implica degradacion seria).
- Los ficheros de calibracion comparten pasajes con el test de chat, por lo que las metricas Chat KL pueden ser optimistas; el autor recomienda usar Wiki KL y Held KL.
- El repositorio se actualizo el 2026-12-27 reemplazando IQ3_S, Q3_K_M, IQ4_NL y Q8_0; descargas anteriores pueden contener versiones obsoletas con peor KL.
- No hay datos de throughput ni de estabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-gguf/
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF/blob/main/accuracy-by-size.csv
- Grafica de KL medio: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de Top-1: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF/resolve/main/accuracy-top1-dark.png
