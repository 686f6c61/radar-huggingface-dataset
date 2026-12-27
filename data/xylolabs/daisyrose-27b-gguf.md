# Xylolabs/DaisyRose-27B-GGUF

## Resumen

DaisyRose-27B-GGUF es la versión cuantizada en formato GGUF de RadixArk/DaisyRose-27B, un fine-tune multimodal (image-text-to-text) del modelo base Qwen3.8-27B. La publicación corre a cargo de Xylolabs, que ha generado el conjunto de cuantizaciones y los ficheros auxiliares necesarios para ejecutar el modelo en llama.cpp sobre CUDA, Metal o CPU, incluyendo el proyector de visión para entrada de imágenes.

El modelo cuenta con 27.320.697.856 parámetros en precisión completa y se distribuye con cuantizaciones desde Q2_K (9,92 GB) hasta Q8_0 (29,05 GB), lo que permite desplegarlo en GPUs de consumo de 24 GB con contexto de 32K o en GPUs de 48 GB con contexto de 128K. La model card incluye métricas propias de fidelidad de cuantización (KL sobre WikiText-2, split de chat y un conjunto held-out) en lugar de benchmarks de tareas, lo que permite elegir el nivel de compresión con datos medidos.

Su relevancia práctica reside en que ofrece un modelo multimodal de 27B con licencia Apache 2.0, capacidades conversacionales y modo de razonamiento (etiquetas think), y compatibilidad con `llama-server` y `llama-mtmd-cli`, lo que simplifica la integración en pipelines locales sin depender de servicios propietarios. El repositorio acumula 24.769 descargas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura base de Qwen3.8-27B, no disponible con más detalle |
| Parametros totales | 27.320.697.856 (27,32B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K en configuraciones de 24-32 GB; hasta 128K con Q8_0 en 48 GB (según tabla de hardware de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K; proyector de visión mmproj-Q8_0 |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors en el modelo base RadixArk/DaisyRose-27B |

## Arquitectura y entrenamiento

La información disponible indica que se trata de una cuantización GGUF de RadixArk/DaisyRose-27B, descrito en la model card como un fine-tune de Qwen3.8-27B. El pipeline declarado es image-text-to-text y se incluyen sidecars para el proyector de visión (`mmproj-DaisyRose-27B-Q8_0.gguf`, 0,629 GB) y una matriz de importancia (`DaisyRose-27B.imatrix.gguf`, 0,023 GB), lo que confirma el uso de cuantización con imatrix. No se detalla en la información disponible la composición del dataset de entrenamiento, el número de tokens vistos, ni si hubo etapas de RLHF o DPO.

El proceso de cuantización sí está documentado con métricas de fidelidad frente al modelo original: KL sobre WikiText-2, sobre el split de chat y sobre un conjunto held-out, junto con la precisión top-1. La model card señala además que el 6 de diciembre de 2026 se reconstruyeron Q2_K y Q6_K empleando block OBS/GPTQ. Los ficheros Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M e IQ3_S están marcados con una nota que indica que su calibración compartió aproximadamente un 1 % de las ventanas de 48 caracteres del split de chat original. El modelo piensa por defecto (modo razonamiento activado); es posible desactivarlo pasando `--chat-template-kwargs '{"enable_thinking":false}'`.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y coreano.
- Comprensión de imágenes con entrada de texto e imagen (pipeline image-text-to-text) mediante el proyector mmproj.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable mediante parámetro del chat template.
- Contexto de hasta 32K en los cuantizados habituales y hasta 128K con Q8_0 en configuraciones de 48 GB.
- Compatible con endpoints (`endpoints_compatible`) y con el servidor de llama.cpp (`llama-server`), lo que habilita integración como API local.
- Capacidades de código, matemáticas y tool calling: no disponibles explícitamente en la información proporcionada.

## Casos de uso

- Asistente de visión local: usar `llama-mtmd-cli` con el proyector Q8_0 para describir, clasificar o razonar sobre imágenes sin salida a la nube, aprovechando el formato GGUF y la ejecución en CUDA, Metal o CPU.
- Atención al cliente en inglés y coreano: servir el modelo con `llama-server` y contexto de 32K para gestionar conversaciones multi-turno con historial largo en un mercado bilingüe en-coreano.
- Despliegue en estación de trabajo con GPU de consumo: la cuantización Q4_K_M (16,6 GB) cabe en una GPU de 24 GB manteniendo 32K de contexto, según la tabla de hardware del autor.
- Aplicación documental con entrada de imágenes: extracción y resumen de contenido de capturas, diagramas o documentos escaneados combinando el proyector de visión con prompts encadenados.
- Razonamiento asistido en local con modo think: activar o desactivar el razonamiento según la tarea (análisis complejo frente a respuestas directas) mediante `enable_thinking`.
- Evaluación comparativa de cuantizaciones: usar las métricas KL y top-1 publicadas por el autor para seleccionar Q6_K, Q4_K_M o IQ4_XS según la memoria disponible y la pérdida de fidelidad aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica, en cambio, métricas de fidelidad de cuantización frente al modelo sin cuantizar:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,05 GB | 0,000878 | 98,64 % | 0,001442 | 99,20 % | 0,001049 | 98,92 % |
| Q6_K | 22,43 GB | 0,002062 | 97,82 % | 0,003849 | 98,33 % | 0,003036 | 98,04 % |
| Q5_K_M | 19,64 GB | 0,004663 | 96,89 % | 0,009220 | 97,78 % | 0,007632 | 96,83 % |
| Q4_K_M | 16,65 GB | 0,010676 | 95,28 % | 0,017843 | 96,93 % | 0,020638 | 95,44 % |
| IQ4_NL | 15,80 GB | 0,019442 | 93,84 % | 0,026611 | 95,43 % | 0,033561 | 94,07 % |
| Q4_K_S | 15,59 GB | 0,019707 | 93,70 % | 0,028065 | 95,43 % | 0,034555 | 93,73 % |
| IQ4_XS | 15,54 GB | 0,017650 | 94,11 % | 0,023555 | 95,74 % | 0,030512 | 94,15 % |
| Q3_K_M | 13,30 GB | 0,060269 | 89,33 % | 0,064687 | 92,24 % | 0,101615 | 88,75 % |
| IQ3_M | 12,97 GB | 0,038040 | 91,00 % | 0,051701 | 93,51 % | 0,064674 | 91,31 % |
| IQ3_S | 12,42 GB | 0,070078 | 88,53 % | 0,069604 | 92,05 % | 0,116214 | 88,46 % |
| Q2_K | 9,92 GB | 0,108982 | 85,57 % | 0,141678 | 88,08 % | 0,195700 | 84,64 % |

Los datos marcados con daga en Chat KL corresponden a calibraciones que compartieron aproximadamente un 1 % de las ventanas de 48 caracteres del split de chat original.

## Requisitos de hardware

- VRAM estimada según el fichero: Q4_K_M 16,6 GB; Q6_K 22,4 GB; Q8_0 29,0 GB. Q5_K_M ocupa 19,6 GB e IQ4_XS 15,5 GB.
- Configuraciones recomendadas por el autor: 24 GB con Q4_K_M y 32K de contexto; 32 GB con Q6_K y 32K de contexto; 48 GB con Q8_0 y 128K de contexto.
- Cabe en GPU de consumo: una RTX 3090 o RTX 4090 (24 GB) ejecuta Q4_K_M con 32K de contexto; las opciones de 32 GB permiten Q6_K.
- Opciones de despliegue: llama.cpp versión b12531 o posterior, con `llama-server`, `llama-mtmd-cli` y `-ngl 99`; soporte de CUDA, Metal y CPU. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Ficheros auxiliares necesarios para visión: `mmproj-DaisyRose-27B-Q8_0.gguf` (0,629 GB) y `DaisyRose-27B.imatrix.gguf` (0,023 GB).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-GGUF (Xylolabs) | 27,32B | 32K-128K según cuantización | Métricas KL y top-1 de cuantización; sin benchmarks de tareas | Apache 2.0 | Hugging Face, formato GGUF para llama.cpp |
| RadixArk/DaisyRose-27B (base) | 27,32B (mismo origen) | No disponible | No disponible | Apache 2.0 (heredada) | Hugging Face, pesos sin cuantizar |
| Qwen3.8-27B (modelo base declarado) | No disponible | No disponible | No disponible | No disponible en la información | No disponible en la información |

No se dispone de datos de benchmarks de tareas que permitan comparar capacidades con alternativas como LLaVA, Qwen-VL o InternVL; la comparativa se limita a los datos de fidelidad de cuantización y al linaje del modelo.

## Limitaciones y advertencias

- Idiomas oficiales limitados a inglés y coreano; el rendimiento en español no está validado.
- Riesgo de alucinación inherente a modelos generativos; no se publican evaluaciones de veracidad.
- No hay benchmarks de tareas publicados, por lo que la calidad en código, matemáticas o visión solo puede inferirse por el linaje, no por métricas directas.
- El modo de razonamiento (etiquetas think) está activado por defecto y aumenta la verbosidad y la latencia; debe desactivarse explícitamente con `enable_thinking:false` cuando no sea necesario.
- Las cuantizaciones de 3 bits y Q2_K muestran caídas apreciables de fidelidad (top-1 de 84,6 % en held-out para Q2_K), por lo que conviene evitarlas en tareas sensibles a la precisión.
- Los cuantizados marcados con daga compartieron alrededor de un 1 % de ventanas de calibración con el split de chat; sus métricas de chat pueden ser ligeramente optimistas.
- Requiere llama.cpp b12531 o posterior; versiones anteriores pueden no soportar el chat template o el proyector de visión.
- Licencia Apache 2.0 heredada del modelo base, sin restricciones comerciales adicionales declaradas, aunque el modelo original Qwen3.8-27B debiera verificarse por separado.

## Enlaces

- [Xylolabs/DaisyRose-27B-GGUF en Hugging Face](https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF)
- [RadixArk/DaisyRose-27B (modelo base)](https://huggingface.co/RadixArk/DaisyRose-27B)
- [Model Zoo run guide de Xylolabs](https://modelzoo.xylolabs.com/m/daisyrose-27b-gguf/)
- [Repositorio ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
