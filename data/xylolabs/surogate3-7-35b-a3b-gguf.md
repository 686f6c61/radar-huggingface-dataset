# Xylolabs/Surogate3.7-35B-A3B-GGUF

## Resumen

Surogate3.7-35B-A3B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal surogate/Surogate3.7-35B-A3B, publicada por Xylolabs. El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 35.505.251.456 parametros totales y aproximadamente 3.000 millones de parametros activos por token (denotado por el sufijo A3B), lo que permite un coste de inferencia cercano al de un modelo de 3B pese a disponer de la capacidad de representacion de un modelo de 35B.

La ficha resuelve un problema practico: ofrecer pesos listos para ejecutar en llama.cpp sobre CUDA, Metal o CPU, con cuantizaciones calibradas mediante imatrix y una tabla de degradacion de precision frente a BF16. Esta orientado a cargas de trabajo de agentes y uso de herramientas (tool calling), con soporte de entrada imagen-texto y un modo de razonamiento activado por defecto (etiquetas think), desactivable mediante parametros de plantilla de chat.

Su relevancia actual radica en que permite desplegar un modelo MoE de 35B con contexto de hasta 128K en GPUs de 24 GB a 48 GB segun la cuantizacion elegida, con licencia Apache 2.0 y compatibilidad con endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer (detalles de capas no disponibles) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | Aproximadamente 3B (segun el sufijo A3B del nombre; cifra exacta no disponible) |
| Longitud de contexto | Hasta 128K (64K en configuraciones de 24 GB y 32 GB; 128K con Q8_0 en 48 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M (calibradas con imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecars mmproj e imatrix |

## Arquitectura y entrenamiento

El modelo base es una arquitectura de mezcla de expertos con 35.505.251.456 parametros totales y aproximadamente 3B activos por token. El repositorio GGUF no documenta el numero de capas, la dimension del modelo, el numero de expertos ni el mecanismo de enrutamiento; estos datos no estan disponibles en la informacion proporcionada. La pipeline declarada es image-text-to-text, lo que indica que el modelo base acepta entradas de imagen y texto, y el repositorio incluye un sidecar de proyeccion multimodal (mmproj-Surogate3.7-35B-A3B-Q8_0.gguf, 610,66 MB) necesario para habilitar la vision en llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se realizo con calibracion imatrix (Surogate3.7-35B-A3B.imatrix.gguf, 384,36 MB) y se publica una tabla de divergencia KL y acuerdo top-1 frente a BF16 en tres conjuntos (WikiText-2, Chat y Held-out), lo que permite evaluar la perdida de precision de cada variante. El modelo activa razonamiento por defecto mediante etiquetas think, desactivable con `--chat-template-kwargs '{"enable_thinking":false}'`.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (etiquetas think), desactivable para respuestas directas.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el sidecar mmproj.
- Soporte de tool calling y function calling, segun las etiquetas del repositorio (tool-use, agent).
- Casos de uso de agente y razonamiento multi-paso.
- Conversacion multi-turno con plantilla de chat compatible con `--jinja`.
- Capacidades multilingues limitadas al ingles.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).

## Casos de uso

- Agentes con uso de herramientas: el modelo puede orquestar llamadas a funciones en flujos multi-paso gracias a su soporte de tool calling y a una ventana de hasta 128K tokens, adecuada para mantener el estado de la tarea y el historial de herramientas.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno en ingles con contexto largo (64K-128K) y puede desactivar el modo de razonamiento para reducir latencia en respuestas directas.
- Analisis de documentos con imagenes: al aceptar entrada imagen-texto, permite extraer informacion de capturas, formularios o diagramas y combinarla con texto en un mismo prompt.
- Generacion de codigo asistida por herramientas: integrable en pipelines que requieran function calling para consultar documentacion, ejecutar pruebas o recuperar fragmentos de codigo.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q3_K_M (17,15 GB) y IQ4_XS (19,18 GB) caben en GPUs de 24 GB con contexto de 64K, lo que habilita asistentes locales de agentes.
- Procesamiento por lotes en CPU o Metal: al estar en GGUF, puede ejecutarse en llama.cpp sobre CPU o Apple Silicon para tareas de clasificacion, resumen o extraccion sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: la tabla de KL y top-1 frente a BF16 permite seleccionar la cuantizacion segun el compromiso entre memoria y fidelidad en entornos de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 37,74 GB | 0,008751 | 96,27% | 0,004981 | 98,01% | 0,009760 | 96,43% |
| Q6_K | 29,21 GB | 0,012814 | 95,147% | 0,007485 | 97,519% | 0,014325 | 95,627% |
| Q5_K_M | 25,35 GB | 0,017372 | 94,181% | 0,010720 | 97,009% | 0,020506 | 94,775% |
| Q4_K_M | 21,71 GB | 0,036291 | 91,868% | 0,021849 | 95,066% | 0,044122 | 91,941% |
| IQ4_XS | 19,18 GB | 0,042241 | 91,049% | 0,025082 | 94,966% | 0,051119 | 91,667% |
| Q3_K_M | 17,15 GB | 0,061865 | 89,37% | 0,036577 | 93,92% | 0,078382 | 89,64% |
| IQ3_M | 15,81 GB | 0,101532 | 86,010% | 0,058655 | 92,038% | 0,123596 | 86,961% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 15,81 GB (IQ3_M) y 37,74 GB (Q8_0) solo para los pesos; hay que sumar el sidecar mmproj (610,66 MB) y la cache KV para el contexto elegido.
- Configuraciones recomendadas por el autor: 24 GB con Q3_K_M y contexto de 64K; 32 GB con Q5_K_M y 64K; 48 GB con Q8_0 y 128K.
- GPUs de consumo: las cuantizaciones Q3_K_M (17,15 GB) e IQ4_XS (19,18 GB) caben en GPUs de 24 GB como la RTX 4090, con margen limitado para cache KV a 64K.
- GPUs de centro de datos: A100 (40/80 GB) y H100 permiten Q8_0 con contexto de 128K; GPUs de 32 GB admiten Q5_K_M a 64K.
- Opciones de despliegue: llama.cpp (llama-server) sobre CUDA, Metal o CPU, con soporte de `--jinja` y `--chat-template-kwargs`; el repositorio declara compatibilidad con endpoints.
- Version minima de llama.cpp: commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo comparte categoria (MoE de ~35B con ~3B activos) con familias como Qwen3-30B-A3B o Mixtral-8x7B, pero no hay datos en la ficha para comparar parametros activos exactos, contexto, rendimiento ni disponibilidad de esas alternativas.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Surogate3.7-35B-A3B (GGUF) | 35.505.251.456 | ~3B (no exacto) | Hasta 128K | Apache 2.0 | Solo KL/top-1 de cuantizacion |
| Alternativas MoE de ~30-35B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo ingles; no hay soporte documentado para castellano ni otros idiomas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el modo de razonamiento activado por defecto puede aumentar la latencia y el consumo de tokens.
- Cuantizaciones agresivas: IQ3_M y Q3_K_M muestran una degradacion notable (top-1 de 86,010% y 89,37% en WikiText-2 frente a BF16), por lo que no se recomiendan para tareas sensibles a la precision.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben conservar el aviso de licencia; el repositorio incluye el archivo LICENSE.
- Dependencia de version: requiere llama.cpp en el commit indicado o posterior; versiones antiguas pueden no soportar la plantilla de chat o el modo de razonamiento.
- Contexto efectivo: las configuraciones de 24 GB y 32 GB limitan el contexto a 64K; alcanzar 128K exige Q8_0 y 48 GB de memoria.
- Multimodalidad: la entrada de imagen requiere cargar el sidecar mmproj, lo que anade memoria y complejidad de despliegue.
- Datos incompletos: no hay informacion sobre datos de entrenamiento, alineacion, benchmarks de tareas ni latencia en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-GGUF
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/surogate3.7-35b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
