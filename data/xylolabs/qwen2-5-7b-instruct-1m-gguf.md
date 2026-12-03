# Xylolabs/Qwen2.5-7B-Instruct-1M-GGUF

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-GGUF es una familia de cuantizaciones GGUF del modelo Qwen/Qwen2.5-7B-Instruct-1M, publicada por Xylolabs para su uso con llama.cpp. El modelo base es la variante Instruct-1M de la serie Qwen2.5, desarrollada por el equipo Qwen de Alibaba Cloud, que extiende la ventana de contexto de la familia Qwen2.5-7B hasta 1 millon de tokens. Esta publicacion no introduce pesos nuevos: es un empaquetado cuantizado del modelo original con calibracion mediante matrices de importancia (imatrix).

La relevancia de esta ficha esta en el formato: ofrece una escalera de cuantizaciones desde Q2_K (3,02 GB) hasta Q8_0 (8,10 GB), lo que permite ejecutar un modelo de 7.615.616.512 parametros en GPUs de consumo con perdidas de fidelidad medibles y documentadas. El autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite elegir el nivel de cuantizacion con criterio cuantitativo en lugar de por intuicion.

El modelo hereda la licencia Apache 2.0 del original y esta pensado para generacion de texto conversacional, con soporte de contextos muy largos. El repo ocupa 40,0 GB en total porque contiene todos los ficheros de la escalera, no porque cada cuantizacion requiera ese espacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado a GGUF para llama.cpp |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.000.000 de tokens en el modelo base; el autor documenta 32K en sus pruebas de hardware |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer decoder-only denso de 7.615.616.512 parametros, con la arquitectura estandar de la familia Qwen2.5 (atención con RoPE, capas de normalización RMSNorm y MLP con activación SwiGLU). La variante Instruct-1M se distingue por ampliar la ventana de contexto hasta 1 millon de tokens mediante entrenamiento especifico de extension de contexto sobre la version Instruct estandar, e incluye ajuste por instrucciones y preferencias humanas (RLHF/DPO) segun la practica habitual de la familia Qwen2.5. Los detalles exactos de composicion del dataset y numero de tokens de entrenamiento no estan disponibles en la informacion proporcionada.

Esta publicacion concreta no reentrena el modelo: aplica cuantizacion GGUF con calibracion imatrix, un proceso que estima la importancia de cada tensor usando datos de calibracion para minimizar la perdida de calidad en niveles bajos de bits. El autor evalua la fidelidad de cada cuantizacion frente a la referencia BF16 midiendo divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada, lo que constituye la innovacion tecnica documentada de este repo.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste Instruct del modelo base.
- Razonamiento y respuesta a instrucciones en formato chat.
- Generacion de codigo y matematicas, capacidades propias de la familia Qwen2.5-7B.
- Manejo de contextos muy largos: el modelo base soporta hasta 1 millon de tokens, lo que habilita tareas de recuperacion y resumen sobre documentos extensos.
- Soporte de tool calling / function calling segun el formato de chat de Qwen2.5 (no verificado de forma independiente en esta cuantizacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada para esta ficha.
- No se documentan modos especiales (thinking, vision, audio) en la informacion disponible.

## Casos de uso

- Analisis de documentos largos: con la ventana de 1M tokens del modelo base, se puede cargar un corpus extenso (contratos, expedientes, libros tecnicos) y hacer preguntas sobre el sin trocear, usando la cuantizacion Q5_K_M o superior para preservar fidelidad.
- Asistente conversacional local: desplegado con llama.cpp u Ollama en una RTX 4090 con Q8_0 y contexto de 32K, sirve para chat multi-turno sin depender de la nube.
- Generacion de codigo en entornos con recursos limitados: la cuantizacion Q4_K_M (4,68 GB) cabe en GPUs de 8-12 GB y permite autocompletado y explicacion de codigo en estaciones de trabajo modestas.
- Prototipado de pipelines RAG: util para validar recuperacion y generacion sobre documentos largos antes de escalar a modelos mayores, gracias a la licencia Apache 2.0 y al bajo coste de inferencia.
- Resumen y extraccion de informacion de actas o informes: el contexto extendido permite procesar documentos completos y extraer entidades o conclusiones en una sola pasada.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten a un equipo decidir que nivel de cuantizacion usar en produccion segun su tolerancia a la perdida de fidelidad.
- Despliegue en hardware Apple Silicon: la tabla de hardware del autor incluye Mac Studio con memoria unificada, lo que permite ejecutar Q8_0 con 32K de contexto en equipos de sobremesa.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Si publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL reservado | Top-1 reservado |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,02 GB | 0,214133 | 78,13% | 0,206146 | 79,47% |
| Q3_K_M | 3,81 GB | 0,064945 | 88,12% | 0,059413 | 89,04% |
| IQ4_XS | 4,22 GB | 0,027086 | 92,13% | 0,025039 | 92,48% |
| Q4_K_S | 4,46 GB | 0,025255 | 92,59% | 0,022123 | 92,75% |
| Q4_K_M | 4,68 GB | 0,020642 | 93,17% | 0,017997 | 93,38% |
| Q5_K_M | 5,44 GB | 0,007809 | 95,55% | 0,007408 | 95,89% |
| Q6_K | 6,25 GB | 0,003250 | 96,89% | 0,003586 | 96,84% |
| Q8_0 | 8,10 GB | 0,001121 | 98,21% | 0,001272 | 98,04% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde 3,02 GB (Q2_K) hasta 8,10 GB (Q8_0) solo para los pesos; hay que sumar la memoria de la cache KV, que crece con el contexto.
- GPU recomendadas segun el autor: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: Q4_K_M (4,68 GB) en tarjetas de 8 GB o mas; Q8_0 en tarjetas de 12 GB o mas si se limita el contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF; el autor documenta el comando `llama-cli -hf Xylolabs/Qwen2.5-7B-Instruct-1M-GGUF:Q4_K_M`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-GGUF | 7,6B | 1M (32K documentado en pruebas) | GGUF | Apache 2.0 | Cuantizaciones con imatrix y metricas KL publicadas |
| Qwen/Qwen2.5-7B-Instruct-1M | 7,6B | 1M | safetensors | Apache 2.0 | Modelo base original en BF16 |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32K | safetensors y GGUF | Apache 2.0 | Variante estandar sin extension de contexto |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para contrastar rendimiento frente a alternativas.

## Limitaciones y advertencias

- Las cuantizaciones bajas pierden fidelidad de forma notable: Q2_K cae a 78,13% de acuerdo top-1 y Q3_K_M a 88,12%, lo que puede degradar tareas de razonamiento y codigo.
- El contexto real utilizable en la practica esta limitado por la memoria disponible: el autor documenta 32K en sus pruebas de hardware, muy por debajo del 1M teorico del modelo base.
- Riesgo de alucinacion inherente a los modelos de 7B, especialmente en contextos largos y en tareas de recuperacion precisa.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen2.5-7B-Instruct.
- Idiomas soportados: no disponible; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base original.
- El repo ocupa 40,0 GB por incluir toda la escalera de cuantizaciones; descargar solo el fichero necesario.
- Modelo con pocas descargas (44) y sin likes en el momento de la consulta: no hay validacion comunitaria amplia de estas cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio de la herramienta de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
