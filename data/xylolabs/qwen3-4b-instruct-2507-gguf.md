# Xylolabs/Qwen3-4B-Instruct-2507-GGUF

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.022.468.096 parametros (aproximadamente 4B) desarrollado por Alibaba Qwen y cuantizado por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base esta orientado a generacion de texto conversacional en modo instruct, y esta version cuantizada resuelve el problema de ejecutar un modelo de 4B en hardware de consumo o en servidores sin GPU de gran memoria, ofreciendo 18 variantes de cuantizacion desde Q8_0 (4,28 GB) hasta IQ1_S (1,06 GB).

La relevancia actual del repositorio radica en que incluye una evaluacion cuantitativa de la degradacion por cuantizacion: el autor publica tablas de divergencia KL y acuerdo top-1 frente al GGUF BF16 del modelo original sobre conjuntos WikiText-2, chat y held-out, lo que permite elegir el nivel de compresion segun la tolerancia a perdida de calidad. El repo ocupa 37,0 GB e incluye ficheros imatrix (7,77 MB cada uno) para cuantizaciones con importancia matricial, y es compatible con endpoints de inferencia estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecucion usa `-c 32768` (32.768 tokens) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base; solo indica que se trata de cuantizaciones GGUF de Qwen/Qwen3-4B-Instruct-2507, un modelo denso de 4.022.468.096 parametros. El pipeline declarado es text-generation y la libreria gguf, con etiquetas que indican uso conversacional y compatibilidad con llama.cpp y endpoints.

La innovacion tecnica destacable de este repositorio es el proceso de cuantizacion con imatrix: se incluyen dos ficheros sidecar (`Qwen3-4B-Instruct-2507-c.imatrix` y `Qwen3-4B-Instruct-2507-imat.imatrix`, ambos de 7,77 MB) que alimentan las variantes IQ (IQ4_NL, IQ4_XS, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S). Todas las metricas de precision se calcularon frente al GGUF BF16 del modelo original con llama.cpp en el commit cd959ba, usando 40 chunks de WikiText-2, 20 de chat y 20 held-out de 512 tokens.

## Capacidades

- Generacion de texto conversacional en modo instruct (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo y matematicas: capacidades heredadas del modelo base Qwen3-4B-Instruct-2507, aunque no se detallan en la informacion proporcionada.
- Compatibilidad con llama.cpp en CUDA, Metal y CPU, lo que permite despliegue en GPU, Apple Silicon y CPU pura.
- Soporte de plantillas de chat mediante `--jinja` en llama-server.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatil o estacion de trabajo: con la cuantizacion Q4_K_M (2,50 GB) o IQ4_XS (2,27 GB) el modelo cabe en 4-6 GB de VRAM y puede ejecutarse con llama-server en una GPU de consumo, manteniendo un 92-93% de acuerdo top-1 con el modelo BF16.
- Despliegue en CPU sin GPU: las variantes Q3_K_M (2,08 GB) o IQ3_M (1,96 GB) permiten inferencia en servidores sin acelerador, con una perdida de calidad moderada (85-87% de top-1) y un contexto configurable de hasta 32.768 tokens.
- Evaluacion de calidad de cuantizaciones en pipelines de MLOps: el repositorio publica tablas de divergencia KL y top-1 por variante, lo que permite seleccionar el punto de equilibrio tamano/calidad de forma empirica antes de desplegar.
- Generacion de codigo en entornos con restricciones de memoria: un modelo de 4B cuantizado a Q5_K_M (2,89 GB) puede integrarse en herramientas de autocompletado o revision de codigo en IDE local, con latencia baja en GPU de consumo.
- Clasificacion y resumen de documentos con contexto largo: el ejemplo de ejecucion con `-c 32768` indica soporte de ventanas de 32K tokens, adecuado para resumir articulos o extraer informacion de documentos extensos.
- Prototipado rapido de aplicaciones conversacionales: la compatibilidad con endpoints y con `--jinja` permite sustituir rapidamente el modelo en una API compatible con OpenAI y validar flujos multi-turno antes de escalar a modelos mayores.
- Investigacion sobre cuantizacion: los ficheros imatrix y las tablas de precision permiten reproducir experimentos de cuantizacion con importancia matricial y comparar variantes IQ frente a K-quants.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas de fidelidad de cuantizacion frente al GGUF BF16 del modelo base:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,28 GB | 0,001135 | 97,98% | 0,001029 | 98,41% | 0,001171 | 98,33% |
| Q6_K | 3,31 GB | 0,003562 | 96,83% | 0,003293 | 97,08% | 0,004247 | 96,92% |
| Q5_K_M | 2,89 GB | 0,008654 | 95,78% | 0,007662 | 96,33% | 0,008508 | 96,00% |
| Q4_K_M | 2,50 GB | 0,025232 | 93,22% | 0,025308 | 93,20% | 0,028534 | 92,49% |
| Q4_K_S | 2,38 GB | 0,029255 | 92,78% | 0,029378 | 92,65% | 0,033345 | 91,88% |
| IQ4_NL | 2,38 GB | 0,034763 | 91,80% | 0,029846 | 92,20% | 0,037214 | 91,37% |
| IQ4_XS | 2,27 GB | 0,034747 | 91,75% | 0,031469 | 92,41% | 0,038051 | 91,33% |
| Q3_K_M | 2,08 GB | 0,091507 | 86,67% | 0,095613 | 87,41% | 0,122130 | 84,41% |
| IQ3_M | 1,96 GB | 0,108891 | 85,68% | 0,094616 | 86,92% | 0,111469 | 84,25% |
| IQ3_S | 1,90 GB | 0,114534 | 85,39% | 0,096059 | 86,65% | 0,118058 | 84,12% |
| IQ3_XXS | 1,67 GB | 0,223205 | 80,73% | 0,195760 | 81,92% | 0,255444 | 77,33% |
| Q2_K | 1,67 GB | 0,318030 | 76,89% | 0,299582 | 78,16% | 0,425826 | 70,82% |
| IQ2_M | 1,51 GB | 0,396547 | 73,55% | 0,345230 | 76,04% | 0,468907 | 69,08% |
| IQ2_S | 1,42 GB | 0,518591 | 70,08% | 0,470756 | 71,43% | 0,641448 | 63,78% |
| IQ2_XS | 1,35 GB | 0,603497 | 68,03% | 0,571938 | 69,00% | 0,774259 | 60,39% |
| IQ2_XXS | 1,25 GB | 0,996246 | 58,70% | 0,968939 | 58,57% | 1,320591 | 49,06% |
| IQ1_M | 1,13 GB | 1,567235 | 49,39% | 1,783026 | 44,78% | 2,250679 | 32,73% |
| IQ1_S | 1,06 GB | 2,632436 | 34,98% | 3,184695 | 27,84% | 3,972533 | 16,57% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,06 GB (IQ1_S) y 4,28 GB (Q8_0) solo para pesos, mas overhead de contexto KV. Con 32.768 tokens de contexto la VRAM adicional depende de la arquitectura del modelo base y no se detalla en la informacion proporcionada.
- GPU recomendadas: el autor indica compatibilidad con CUDA, Metal y CPU mediante llama.cpp. No se especifican modelos de GPU concretos.
- Cabe en GPU de consumo: si. Las variantes Q4_K_M (2,50 GB) e IQ4_XS (2,27 GB) caben en GPU con 6-8 GB de VRAM; las variantes Q3 e IQ3 caben en GPU de 4 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), con soporte de CUDA, Metal y CPU. No se mencionan vLLM, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Version minima de llama.cpp: commit `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-GGUF | 4,02B | No disponible (ejemplo con 32K) | Metricas de cuantizacion publicadas; sin benchmarks de tareas | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3-4B-Instruct-2507 | 4,02B | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a otras cuantizaciones del mismo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la informacion proporcionada; es un riesgo inherente a modelos de 4B en modo instruct.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto maximo del modelo base no se detalla, aunque el ejemplo de ejecucion usa 32.768 tokens.
- Degradacion por cuantizacion: las variantes por debajo de Q3 muestran perdidas notables (IQ2_XXS cae a 49-58% de top-1; IQ1_S a 16-34%), por lo que no son recomendables para produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe consultar el fichero `NOTICE` y `LICENSE` del repositorio.
- Caveat de produccion: el modelo base es un 4B, por lo que su capacidad de razonamiento y conocimiento es limitada frente a modelos mayores; las metricas publicadas miden fidelidad de cuantizacion, no calidad de tareas.
- Compatibilidad: requiere llama.cpp en el commit `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior para el correcto funcionamiento de las cuantizaciones IQ.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: ./BENCHMARKS.md (dentro del repositorio)
