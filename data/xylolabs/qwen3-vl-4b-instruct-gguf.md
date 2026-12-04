# Xylolabs/Qwen3-VL-4B-Instruct-GGUF

## Resumen

Qwen3-VL-4B-Instruct-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Qwen3-VL-4B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba y empaquetado para llama.cpp por Xylolabs. Resuelve un problema muy concreto: permitir ejecutar un modelo vision-lenguaje de 4.022 millones de parametros en hardware de consumo y en entornos sin GPU de datacenter, manteniendo una fidelidad numerica medible frente a la referencia BF16.

El paquete ofrece una escalera de cuantizaciones que va de Q2_K (1,67 GB) a Q8_0 (4,28 GB), calibradas con imatrix, lo que mejora la calidad respecto a cuantizaciones genericas en los mismos tamanos. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial.

Es relevante ahora porque combina tres factores poco frecuentes en un mismo artefacto: tamano reducido (4B), capacidades de vision y lenguaje, y una tabla de evaluacion de divergencia KL publicada por el autor, que permite elegir la cuantizacion adecuada con datos objetivos en lugar de a ojo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), derivada de Qwen3-VL |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K segun la tabla de hardware del autor (contexto nativo del modelo base no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-4B-Instruct, un transformer multimodal de la familia Qwen3-VL que procesa entradas de texto e imagen. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; estos datos deben consultarse en la model card del modelo base Qwen/Qwen3-VL-4B-Instruct.

La contribucion de este repositorio es la cuantizacion: se generan ocho variantes GGUF calibradas con imatrix (matriz de importancia) a partir del checkpoint `ebb281ec` del modelo base. El autor publica una evaluacion de fidelidad frente a un GGUF BF16 de referencia, midiendo divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada, lo que permite cuantificar la perdida de calidad por nivel de compresion.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: text-generation).
- Procesamiento de imagenes y texto combinados, por herencia del modelo base Qwen3-VL.
- Razonamiento e instrucciones en modo instruct (sufijo Instruct del modelo base).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- Capacidades de tool calling, agentes, thinking mode o audio: no disponibles en la informacion proporcionada; deben verificarse en la model card del modelo base.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de vision en local: con Q4_K_M (2,50 GB) el modelo cabe en una GPU de 8 GB y permite describir imagenes, responder preguntas sobre capturas o extraer texto de documentos sin enviar datos a la nube.
- Despliegue en portatiles y estaciones de trabajo sin GPU dedicada: las variantes Q2_K y Q3_K_M (1,67-2,08 GB) permiten inferencia en CPU con llama.cpp, utiles para prototipos y demos offline.
- Clasificacion y moderacion de contenido visual: procesar lotes de imagenes con un modelo de 4B reduce coste frente a alternativas mayores, y la licencia Apache 2.0 permite integrarlo en productos comerciales.
- Extraccion de informacion de documentos escaneados: combinando entrada de imagen y texto, el modelo puede transcribir y estructurar datos de facturas o formularios en pipelines internos.
- Evaluacion y benchmarking de cuantizaciones: la tabla KL/top-1 publicada convierte este repo en un banco de pruebas para estudiar el impacto de la cuantizacion imatrix en modelos multimodales pequenos.
- Edge computing y dispositivos con memoria limitada: Q4_K_S (2,38 GB) o IQ4_XS (2,27 GB) son opciones razonables para entornos con 4-6 GB de VRAM disponible, manteniendo un acuerdo top-1 superior al 91 % segun el autor.
- Servicio de chat con contexto largo: con Q8_0 y 32K de contexto en GPUs de 24 GB o mas, se pueden mantener conversaciones multi-turno con historial extenso e imagenes intercaladas.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (no benchmarks de tarea como MMLU o HumanEval, que no estan disponibles en la informacion proporcionada). Se comparan contra el GGUF BF16 de referencia:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,67 GB | 0,336552 | 76,05 % | 0,353277 | 75,66 % |
| Q3_K_M | 2,08 GB | 0,109679 | 86,50 % | 0,107540 | 86,75 % |
| IQ4_XS | 2,27 GB | 0,040277 | 91,82 % | 0,036905 | 91,78 % |
| Q4_K_S | 2,38 GB | 0,037197 | 91,94 % | 0,037601 | 91,64 % |
| Q4_K_M | 2,50 GB | 0,034793 | 92,48 % | 0,031710 | 92,32 % |
| Q5_K_M | 2,89 GB | 0,014166 | 95,50 % | 0,012058 | 95,50 % |
| Q6_K | 3,31 GB | 0,005376 | 96,76 % | 0,005425 | 96,53 % |
| Q8_0 | 4,28 GB | 0,001742 | 98,22 % | 0,001975 | 98,19 % |

Lectura practica: Q4_K_M es el punto de equilibrio (92,48 % top-1 con 2,50 GB); Q5_K_M sube a 95,50 % con solo 0,39 GB mas; Q2_K pierde aproximadamente un cuarto de los tokens top-1 y no es recomendable para tareas sensibles.

## Requisitos de hardware

- VRAM estimada: desde ~1,7 GB (Q2_K) hasta ~4,3 GB (Q8_0) solo para pesos; anadir margen para KV cache y buffers de vision segun el contexto.
- GPU recomendadas por el autor: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: si; cualquier GPU con 8 GB o mas puede ejecutar Q4_K_M o Q5_K_M, y las variantes Q2_K/Q3_K_M funcionan en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier frontend compatible con GGUF; vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-GGUF | 4,02B | 32K (segun tabla) | Si | Apache 2.0 | GGUF |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4,02B | no disponible | Si | Apache 2.0 | safetensors |
| Otros GGUF de la familia Qwen3-VL | no disponible | no disponible | Si | Apache 2.0 | GGUF |

La comparacion con alternativas de otros fabricantes (Llama 3.2 Vision 11B, Gemma 3 4B, Phi-4-multimodal) no puede completarse con los datos proporcionados; no disponible.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: Q2_K baja a 76,05 % de acuerdo top-1, lo que puede degradar tareas de razonamiento o extraccion fina.
- Los benchmarks publicados son de fidelidad respecto a BF16, no de capacidad real en tareas; no sustituyen a MMLU, HumanEval o evaluaciones multimodales.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada; deben consultarse en la model card de Qwen3-VL-4B-Instruct.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de OCR o descripcion de imagenes con detalle fino.
- La tabla de hardware asume contexto de 32K con Q8_0; contextos mayores o vision con imagenes de alta resolucion incrementan el consumo de memoria.
- Idiomas soportados no declarados en este repo; verificar en el modelo base antes de desplegar en produccion multilingue.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y de las dependencias (llama.cpp) en el producto final.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
