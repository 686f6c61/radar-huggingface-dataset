# Xeiron/qwen3.8-27b-xeiron

## Resumen

Xeiron/qwen3.8-27b-xeiron es una cuantizacion experimental del modelo Qwen/Qwen3.8-27B realizada por el autor Xeiron (Axel Rocholl Gullon) mediante un metodo propio denominado XEIRON, basado en cuantizacion polar sobre el toro de Clifford y almacenado en un formato binario propietario `.xeiron`. El objetivo es reducir un modelo multimodal de 27.000 millones de parametros hasta un rango de 11,78-14,83 GB para que pueda ejecutarse en GPUs de consumo de 16 GB, algo inviable con los pesos originales en bf16.

El repositorio contiene cuatro archivos con distintos niveles de precision (de 3,384 a 4,263 bits por peso) que empaquetan en un unico archivo el modelo de texto, una capa MTP para decodificacion especulativa y la torre de vision, ambos a 4 bits. El modelo base es Qwen/Qwen3.8-27B, con licencia Apache 2.0 y soporte de ingles y espanol. Es relevante ahora porque demuestra una via alternativa de cuantizacion sub-4 bits para modelos multimodales en hardware asequible, aunque se trata de un lanzamiento inicial y experimental con dependencias no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision) con capa MTP; arquitectura base de Qwen3.8-27B no detallada en la informacion disponible |
| Parametros totales | 27B (segun el modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | Hasta 81920 tokens (8192 en el archivo A4-S) |
| Tipos de cuantizacion | Cuantizacion polar XEIRON en formato `.xeiron`: A3-S (3,384 bits/peso), A3-L (3,756), A3-G16 (3,797), A4-S (4,263). Capa MTP y torre de vision a 4 bits |
| Idiomas soportados | Ingles y espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xeiron` (formato binario propietario; no compatible con `transformers` sin el codigo XEIRON) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen/Qwen3.8-27B, no un entrenamiento nuevo. La tecnica propietaria XEIRON aplica cuantizacion polar en el espacio transformado, con angulos sobre el toro de Clifford, y almacena los pesos en un contenedor `.xeiron`. Cada archivo integra 1199 tensores: 851 del modelo de texto, 15 de la capa MTP (decodificacion especulativa) y 333 de la torre de vision. La capa MTP y la torre de vision se activan o desactivan en la carga, de modo que lo que no se activa no consume VRAM.

Los archivos se nombran segun los bits por peso reales: la parte entera y la mitad inferior o superior del decimal (`S`/`L`). El archivo `A3-G16` corresponde a `A3-L` con una distribucion de bits distinta ajustada a tarjetas de 16 GB. Se ofrecen ademas capas MTP independientes en `mtp/` a 4, 6 y 8 bits y en bf16, firmadas. No se detallan datos de entrenamiento ni ajuste del modelo base en la informacion disponible; el autor indica que las cifras de perplejidad se midieron sobre 40 ventanas de 1024 tokens en las versiones solo texto y no son comparables con perplejidades de otros corpus.

## Capacidades

- Generacion de texto y razonamiento con el modelo base Qwen3.8-27B.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante torre de vision cuantizada a 4 bits.
- Decodificacion especulativa mediante capa MTP integrada, activable o desactivable en la carga.
- Soporte de contexto largo de hasta 81920 tokens en los archivos A3-S, A3-L y A3-G16.
- Capacidades multilingues limitadas a ingles y espanol segun la model card.
- Compatibilidad con API estilo OpenAI (`/v1`) y API estilo Ollama (`/api`) a traves del servidor incluido en el repositorio de codigo.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia local multimodal en GPU de 16 GB: el archivo `A3-S` (11,78 GB) permite cargar el modelo completo con vision y contexto de 81920 tokens en una RTX 5070 Ti, habilitando asistentes de imagen y texto sin servidores externos.
- Servidor local compatible con OpenAI y Ollama: el `launch_server.bat` expone `/v1` y `/api` en `127.0.0.1`, lo que permite sustituir backends en herramientas que ya hablan esos protocolos (clientes de chat, librerias de orquestacion).
- Generacion de codigo y texto en estaciones de trabajo con una sola GPU: el modelo de 27B cuantizado a ~3,4-3,8 bits ofrece una calidad superior a modelos de 7-14B manteniendo el consumo de VRAM por debajo de 16 GB.
- Procesamiento de documentos con imagenes: la torre de vision a 4 bits (SQNR medio de 24,1 dB frente a bf16) permite describir imagenes y extraer informacion de capturas o escaneos en local.
- Decodificacion especulativa para reducir latencia: activar la capa MTP (`XEIRON_VARIANT=mtp-kv4`) proporciona velocidades medidas de 88,5-116,3 tokens/s en la RTX 5070 Ti, adecuadas para chat interactivo.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar los cuatro niveles de bits (perplejidades de 5,631 a 5,393) para estudiar el compromiso precision-memoria en modelos multimodales.
- Despliegue con vision bajo demanda: con la torre de vision en RAM y transferida a GPU solo al codificar imagenes, el pico de VRAM se mantiene en 14 012-15 612 MiB segun archivo, permitiendo coexistir con otras cargas en la misma tarjeta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que no hay referencia en bf16, ni divergencia KL, ni mediciones sin MTP.

Datos propios publicados por el autor (RTX 5070 Ti de 16 GB, Windows 11, MTP y KV cache a 4 bits, 3 repeticiones):

| Archivo | Contexto | Velocidad (tokens/s) | VRAM pico sin vision (MiB) | VRAM pico con vision bajo demanda (MiB) | Perplejidad |
|---|---|---|---|---|---|
| A3-S | 81920 | 100,4 a 32K; 113,6 a 3K | 13 936 | 14 012 | 5,631 |
| A3-L | 81920 | 95,6 a 32K; 109,7 a 3K | 15 130 | 15 248 | 5,471 |
| A3-G16 | 81920 | 88,5 a 32K; 116,3 a 3K | 15 318 | 15 340 | 5,458 |
| A4-S | 8192 | 100,9 a 8K; 111,2 a 3K | 15 442 | 15 612 | 5,393 |

Torre de vision a 4 bits: SQNR medio de 24,1 dB frente a bf16, 22,3 dB en la peor de 25 imagenes no usadas en calibracion, similitud coseno de 0,9988. No se ha ejecutado ningun benchmark estandar de comprension de imagenes.

## Requisitos de hardware

- VRAM estimada: entre 13,9 y 15,6 GB de pico segun archivo y modo de vision, medido en una RTX 5070 Ti de 16 GB.
- GPU recomendadas: NVIDIA RTX 5070 Ti (16 GB) es la plataforma de referencia; cualquier NVIDIA con 16 GB o mas deberia poder cargar los archivos A3-S, A3-L y A3-G16. El archivo A4-S requiere contexto limitado a 8192 y deja la tarjeta practicamente llena.
- Cabe en GPU de consumo: si, en tarjetas NVIDIA de 16 GB; no se documenta soporte para GPUs AMD, Apple Silicon ni CPU.
- Opciones de despliegue: servidor propio del repositorio XEIRON (`scripts-transformer\server\launch_server.bat`) con APIs compatibles OpenAI y Ollama; requiere `transformers==5.14.1` fijado y el codigo del repositorio GitHub. No es compatible con vLLM, llama.cpp, Ollama nativo ni TGI.
- Latencia y throughput: 88,5-116,3 tokens/s con MTP y KV cache a 4 bits en RTX 5070 Ti; no hay mediciones sin MTP.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados por el autor frente a otras cuantizaciones (GGUF, AWQ, GPTQ) ni frente a modelos de tamano similar. La tabla siguiente recoge unicamente lo conocido de este repositorio y del modelo base:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xeiron/qwen3.8-27b-xeiron | 27B | Hasta 81920 | `.xeiron` | Apache 2.0 | Hugging Face, requiere codigo XEIRON |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible en la informacion | Pesos originales (no detallado) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.8-27B | 27B | Depende del formato | No disponible | Apache 2.0 (heredada) | No disponible en la informacion |

## Limitaciones y advertencias

- Primer lanzamiento experimental: el autor lo declara explicitamente como version inicial y experimental.
- Los archivos `.xeiron` no funcionan con `transformers` por si solos; requieren el codigo XEIRON y una GPU NVIDIA.
- Dependencia de una version fijada de `transformers` (`5.14.1`) y de un servidor propio; no hay integracion con ecosistemas estandar de inferencia.
- Sin benchmarks de tareas ni comparacion con bf16 ni con otras cuantizaciones; las cifras de perplejidad no son comparables con las de otros corpus.
- Mediciones realizadas en una sola maquina (RTX 5070 Ti, Windows 11) y sin medir velocidad sin MTP.
- La torre de vision no ha sido evaluada con benchmarks estandar de comprension de imagenes; el video no esta soportado.
- El archivo A4-S limita el contexto a 8192 tokens y satura la VRAM de 16 GB.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el formato y el codigo XEIRON son obra del autor y su soporte a largo plazo no esta garantizado.
- Soporte linguistico limitado a ingles y espanol segun la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xeiron/qwen3.8-27b-xeiron
- Organizacion en Hugging Face: https://huggingface.co/Xeiron
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Codigo en GitHub: https://github.com/Aishor/xeiron
- Web del proyecto: https://xeiron.dev y https://xeiron.dev/#llm
- Paper (DOI): https://doi.org/10.5281/zenodo.24864290
- Paper en ingles (PDF): https://zenodo.org/records/24864290/files/xeiron-paper-v1-en.pdf
- Paper en espanol (PDF): https://zenodo.org/records/24864290/files/xeiron-paper-v1-es.pdf
