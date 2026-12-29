# Xylolabs/Surogate3.7-35B-A3B-GGUF

## Resumen

Surogate3.7-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo multimodal surogate/Surogate3.7-35B-A3B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal y CPU. Se trata de un modelo MoE (mixture of experts) con 35.505.251.456 parametros totales y 3B parametros activos por token, disenado para tareas de agente, tool use y entrada imagen-texto. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

El modelo base es de surogate y esta orientado a flujos conversacionales con agentes: soporta llamadas a herramientas, razonamiento multi-paso y "modo pensamiento" activado por defecto (se desactiva con `enable_thinking: false`). La relevancia de esta publicacion radica en que ofrece cuantizaciones calibradas con imatrix y con metricas de divergencia KL frente a BF16 publicadas cuantizacion a cuantizacion, lo que permite elegir el equilibrio entre tamano y fidelidad con datos medidos.

El repositorio ocupa 168 GB e incluye sidecars de proyeccion multimodal (mmproj en Q8_0 y F16) para el componente de vision. El checkpoint GGUF fue actualizado el 27 de diciembre de 2026 para incorporar una nueva plantilla de chat que conserva los pensamientos previos del modelo entre turnos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; pipeline image-text-to-text |
| Parametros totales | 35.505.251.456 |
| Parametros activos | 3B (indicado por el sufijo A3B) |
| Longitud de contexto | Hasta 128K segun memoria disponible (64K recomendado con 24-32 GB, 128K con 48 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M (calibradas con imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; sidecars mmproj Q8_0 (610,66 MB) y F16 (899,28 MB) |

## Arquitectura y entrenamiento

Arquitectura MoE de 35,5B parametros totales con 3B activos por token, orientada a inferencia eficiente: solo se activa una fraccion reducida de los expertos en cada paso, lo que reduce el coste computacional frente a un modelo denso de tamano equivalente. El pipeline declarado es image-text-to-text, y el repo proporciona sidecars mmproj para procesar imagenes junto al modelo de texto.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO del modelo base. En cuanto a la publicacion GGUF, Xylolabs indica que convirtio los pesos a GGUF y los cuantizo, y que las cuantizaciones se calibraron con un fichero imatrix propio (`Surogate3.7-35B-A3B.imatrix.gguf`, 384,36 MB). Se requiere llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior, y el modelo piensa por defecto salvo que se desactive con `enable_thinking`.

## Capacidades

- Generacion de texto conversacional multi-turno con modo pensamiento activado por defecto.
- Razonamiento multi-paso dentro de flujos de agente.
- Tool calling y function calling (tags `agent`, `tool-use`).
- Procesamiento de imagenes combinado con texto mediante los sidecars mmproj.
- Soporte de plantilla Jinja con `--jinja` en llama-server.
- Capacidad multilingue limitada al ingles declarado.

## Casos de uso

- Agentes de programacion en local: integrar el modelo en un asistente de edicion de codigo via llama-server con tool calling y contexto de 64-128K para recorrer repositorios y ejecutar comandos.
- Atencion al cliente automatizada: gestionar conversaciones multi-turno en ingles con conservacion de razonamientos previos gracias a la plantilla de chat actualizada, lo que mejora la coherencia entre turnos.
- Analisis de documentos con imagenes: servir de endpoint image-text-to-text para extraer informacion de capturas, formulas o diagramas usando los sidecars mmproj Q8_0 o F16.
- Despliegue en estaciones de trabajo sin GPU de gran memoria: usar Q3_K_M (17,15 GB) o IQ4_XS (19,18 GB) en GPUs consumer de 24 GB con llama.cpp en CUDA o Metal.
- Automatizacion de flujos con herramientas externas: construir agentes que consulten APIs, bases de datos o sistemas de tickets mediante function calling y razonamiento multi-paso.
- Evaluacion y benchmarking de cuantizaciones: aprovechar las metricas KL y top-1 publicadas para seleccionar la cuantizacion optima segun el presupuesto de VRAM y la tolerancia a perdida de calidad.
- Inferencia en CPU: ejecutar el modelo con llama.cpp y cuantizaciones bajas (Q3_K_M/IQ3_M) en entornos sin acelerador, aceptando un mayor degradado de calidad medido en las tablas KL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de fidelidad de la cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 37,74 GB | 0,008751 | 96,27% | 0,004981 | 98,01% | 0,009760 | 96,43% |
| Xylolabs Q6_K | 29,21 GB | 0,012814 | 95,147% | 0,007485 | 97,519% | 0,014325 | 95,627% |
| Xylolabs Q5_K_M | 25,35 GB | 0,017372 | 94,181% | 0,010720 | 97,009% | 0,020506 | 94,775% |
| Xylolabs Q4_K_M | 21,71 GB | 0,036291 | 91,868% | 0,021849 | 95,066% | 0,044122 | 91,941% |
| Xylolabs IQ4_XS | 19,18 GB | 0,042241 | 91,049% | 0,025082 | 94,966% | 0,051119 | 91,667% |
| Xylolabs Q3_K_M | 17,15 GB | 0,061865 | 89,37% | 0,036577 | 93,92% | 0,078382 | 89,64% |
| Xylolabs IQ3_M | 15,81 GB | 0,101532 | 86,010% | 0,058655 | 92,038% | 0,123596 | 86,961% |

## Requisitos de hardware

- VRAM estimada segun tabla del autor: 24 GB -> Q3_K_M con contexto de 64K; 32 GB -> Q5_K_M con 64K; 48 GB -> Q8_0 con 128K.
- Tamano de fichero de referencia: Q4_K_M 21,71 GB, IQ4_XS 19,18 GB, Q3_K_M 17,15 GB, Q5_K_M 25,35 GB, Q6_K 29,21 GB, Q8_0 37,74 GB.
- GPU consumer: las cuantizaciones Q3_K_M e IQ4_XS caben en GPUs de 24 GB (p. ej. RTX 4090) con contexto de 64K; Q5_K_M encaja en GPUs de 32 GB.
- GPU de datacenter: Q8_0 con 128K de contexto encaja en GPUs de 48 GB (p. ej. A6000/L40S); para mayor contexto o concurrencia se recomienda H100/A100 de 80 GB.
- Opciones de despliegue: llama.cpp (llama-server) en CUDA, Metal o CPU, con soporte de `--jinja` y plantilla de chat; los tags indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles; al ser un MoE de 3B activos, el coste por token es menor que el de un denso de 35B, pero no se han publicado cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tarea ni de modelos directamente comparables en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Surogate3.7-35B-A3B (base) | 35,5B totales, 3B activos | no disponible | Apache 2.0 | Hugging Face (surogate/Surogate3.7-35B-A3B) |
| Surogate3.7-35B-A3B-GGUF (Xylolabs) | 35,5B totales, 3B activos | hasta 128K segun memoria | Apache 2.0 | Hugging Face (este repo) |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos, pero el modelo solo declara ingles, lo que limita su uso en castellano u otros idiomas.
- Alucinacion: sin datos publicados de tasas de alucinacion; el modo pensamiento por defecto incrementa el consumo de tokens y la latencia si no se desactiva.
- Contexto: 128K requiere 48 GB con Q8_0; con 24-32 GB el techo practico es 64K.
- Licencia: Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no garantiza la calidad frente al BF16; las cuantizaciones IQ3_M y Q3_K_M muestran caidas de top-1 de ~10 puntos respecto a Q8_0.
- Cambio de plantilla: si se descargo el repo antes del 27 de diciembre de 2026, la plantilla antigua descarta los pensamientos previos entre turnos; conviene descargarlo de nuevo para conversaciones multi-turno. Los pesos no cambian.
- Requisito de version: llama.cpp debe ser igual o posterior al commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-GGUF
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/surogate3.7-35b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md (en el repositorio): https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-GGUF/blob/main/BENCHMARKS.md
