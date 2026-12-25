# Xeiron/qwen3.8-27b-xeiron

## Resumen
Xeiron/qwen3.8-27b-xeiron es una cuantizacion experimental del modelo multimodal Qwen/Qwen3.8-27B realizada con el metodo XEIRON (cuantizacion polar sobre el toro de Clifford) y almacenada en el formato propietario `.xeiron`. Lo desarrolla el autor independiente Xeiron (Axel Rocholl Gullon), no Qwen, y se publica como obra derivada modificada bajo licencia Apache 2.0. El objetivo es hacer viable un modelo de 27 000 millones de parametros con torre de vision y capa MTP en tarjetas graficas de consumo de 16 GB de VRAM.

Cada archivo reune todo el modelo en una sola descarga: el modelo de texto con bits por peso variables (entre 3,384 y 4,263 bits), la capa MTP para decodificacion especulativa a 4 bits y la torre de vision a 4 bits, con 1199 tensores en total (851 de texto, 15 de MTP y 333 de vision). El modelo base Qwen3.8-27B no esta descripto en detalle en la informacion disponible mas alla de su identificador, tamano y modalidad image-text-to-text.

Es relevante ahora porque propone una alternativa de cuantizacion sub-4 bits que mantiene un modelo de 27B multimodal dentro de los 16 GB de una RTX 5070 Ti con contexto de hasta 81 920 tokens, aunque con soporte limitado al codigo y servidor propios de XEIRON y sin benchmarks estandar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base Qwen/Qwen3.8-27B; incluye modelo de texto, capa MTP de decodificacion especulativa y torre de vision) |
| Parametros totales | 27B (segun nombre del modelo base Qwen3.8-27B) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 81 920 tokens en A3-S, A3-L y A3-G16; 8192 tokens en A4-S |
| Tipos de cuantizacion | Formato propietario `.xeiron` con bits por peso variables: A3-S (3,384), A3-L (3,756), A3-G16 (3,797), A4-S (4,263). Capa MTP y torre de vision a 4 bits (MTP opcional en A4-S, A6-S, A8-S y bf16) |
| Idiomas soportados | Ingles y espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xeiron` (binario propietario; no compatible con `transformers` sin el codigo XEIRON) |

## Arquitectura y entrenamiento
El modelo no se entrena desde cero: es una cuantizacion del modelo base Qwen/Qwen3.8-27B mediante el metodo XEIRON, descrito por el autor en el articulo "XEIRON: AI Tensor Quantization in Transformed Space. Polar Geometry with Clifford-Torus Angles and the .xeiron Binary Format on Consumer GPUs" (preprint v1.0.0, Zenodo DOI 10.5281/zenodo.24864290). La tecnica se basa en cuantizacion polar en el toro de Clifford con angulos y bits por peso variables por tensor.

Cada archivo `.xeiron` contiene 1199 tensores: 851 del modelo de texto, 15 de la capa MTP y 333 de la torre de vision. La capa MTP y la torre de vision se activan o desactivan al cargar el modelo, de modo que lo que no se activa no consume VRAM; ademas, la torre de vision puede mantenerse en RAM y trasladarse a la GPU solo durante la codificacion de imagenes ("vision on demand"). No se dispone de datos sobre la composicion del dataset de entrenamiento, numero de tokens ni uso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades
- Generacion de texto y conversacion multimodal imagen-texto (pipeline `image-text-to-text`).
- Capacidad de razonamiento y codigo heredada del modelo base Qwen3.8-27B (no se detallan capacidades especificas en la model card).
- Decodificacion especulativa mediante capa MTP que puede activarse o reemplazarse de forma independiente (MTP A4-S, A6-S, A8-S o bf16).
- Vision: codificacion de imagenes con la torre de vision a 4 bits (SQNR medio de 24,1 dB frente a bf16; similitud coseno de 0,9988), con carga bajo demanda para ahorrar VRAM.
- Multilingue: ingles y espanol.
- Servidor compatible con las APIs de OpenAI (`/v1`) y Ollama (`/api`), con escucha por defecto en `127.0.0.1`.
- Soporte de tool calling / function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso
- Despliegue local multimodal en tarjeta de consumo: un modelo de 27B con vision cabe en una RTX 5070 Ti de 16 GB con el archivo A3-G16 (15 318 MiB de VRAM en pico sin vision), permitiendo asistencia imagen-texto sin infraestructura en la nube.
- Atencion al cliente automatizada: el contexto de hasta 81 920 tokens de los archivos A3 permite gestionar conversaciones multi-turno extensas y documentos largos junto con imagenes adjuntas de los clientes, con la torre de vision cargada bajo demanda.
- Analisis de documentos con imagenes: capturas de pantalla, formularios escaneados o graficos pueden enviarse al modelo junto con texto; la torre de vision en "vision on demand" mantiene la VRAM libre entre peticiones.
- Generacion y revision de codigo asistida: el modelo base Qwen3.8-27B conserva las capacidades textuales bajo cuantizacion sub-4 bits (perplejidad 5,458 en A3-G16), ejecutable en un servidor local compatible con OpenAI API.
- Experimentacion en investigacion de cuantizacion: los cuatro archivos con distinto bits por peso (3,384-4,263) y las perplejidades medidas permiten estudiar la relacion entre tasa de bits y calidad en un modelo de 27B.
- Prototipos con API compatible con Ollama/OpenAI en entornos locales: el servidor XEIRON expone `/v1` y `/api` en `127.0.0.1`, facilitando integrar el modelo en aplicaciones existentes sin reescribir clientes.
- Flujos con decodificacion especulativa: la capa MTP a 4 bits mejora el throughput (hasta 116,3 tokens/s en A3-G16 a 3K en la medicion del autor) frente a decodificacion normal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que no hay benchmarks de tareas, ni divergencia KL ni referencia bf16 (no cabe), y que solo ofrece metricas propias en una unica maquina.

Metricas publicadas por el autor:

| Archivo | Tamano (GB) | Bits/peso | Perplejidad | Contexto | Velocidad (tokens/s) | VRAM pico sin vision (MiB) | VRAM pico con vision bajo demanda (MiB) |
|---|---|---|---|---|---|---|---|
| A3-S | 11,78 | 3,384 | 5,631 | 81 920 | 100,4 a 32K; 113,6 a 3K | 13 936 | 14 012 |
| A3-L | 13,07 | 3,756 | 5,471 | 81 920 | 95,6 a 32K; 109,7 a 3K | 15 130 | 15 248 |
| A3-G16 | 13,21 | 3,797 | 5,458 | 81 920 | 88,5 a 32K; 116,3 a 3K | 15 318 | 15 340 |
| A4-S | 14,83 | 4,263 | 5,393 | 8192 | 100,9 a 8K; 111,2 a 3K | 15 442 | 15 612 |

Condiciones de medida: una NVIDIA RTX 5070 Ti (16 GB), Windows 11, MTP y cache KV a 4 bits (`mtp-kv4`), 3 repeticiones por punto. La perplejidad se midio en 40 ventanas de 1024 tokens sobre las versiones solo texto; no es comparable con perplejidades medidas en otro corpus.

Calidad de cuantizacion de la torre de vision (4 bits frente a bf16): SQNR medio de 24,1 dB y 22,3 dB en la peor de 25 imagenes no usadas para calibracion (similitud coseno 0,9988).

## Requisitos de hardware
- VRAM estimada: entre 13 936 MiB (A3-S, 81 920 de contexto) y 15 612 MiB (A4-S con vision bajo demanda, 8192 de contexto), segun medidas del autor en RTX 5070 Ti.
- Compatibilidad: requiere tarjeta NVIDIA y el codigo XEIRON; no funciona con `transformers` estandar.
- Cabe en GPU de consumo de 16 GB; A3-S, A3-L y A3-G16 caben con contexto de 81 920. A4-S solo cabe con 8192 de contexto y llena la tarjeta.
- GPU recomendadas: no disponible mas alla de la RTX 5070 Ti usada en las mediciones; modelos como A100, H100 o RTX 4090 no se mencionan en la informacion.
- Opciones de despliegue: servidor propio de XEIRON (`scripts-transformer\server\launch_server.bat`) con APIs compatibles con OpenAI y Ollama; vLLM, llama.cpp, Ollama nativo o TGI no son compatibles con el formato `.xeiron` segun la informacion disponible.
- Variables de ejecucion: `XEIRON_AUTO_LOAD` (archivo, por defecto `Qwen3.8-27B-A3-G16`), `XEIRON_VARIANT` (`normal`, `kv4`, `mtp`, `mtp-kv4`; por defecto `mtp-kv4`) y `XEIRON_CTX` (por defecto 81 920). Requiere `transformers==5.25.0`.
- Latencia y throughput: entre 88,5 y 116,3 tokens/s segun archivo y contexto, con MTP y KV a 4 bits activados; no hay mediciones sin MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento / calidad | Disponibilidad |
|---|---|---|---|---|---|---|
| Xeiron/qwen3.8-27b-xeiron | 27B | Hasta 81 920 (A3); 8192 (A4-S) | `.xeiron` (3,384-4,263 bits/peso) | Apache 2.0 | Perplejidad 5,393-5,631 (corpus propio); sin benchmarks estandar | HF, requiere codigo XEIRON y GPU NVIDIA |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | No disponible | No disponible | No disponible | HF (referenciado como base) |
| Cuantizaciones GGUF tipo Q4_K_M de un 27B | 27B | Depende del motor | GGUF (~4,5 bits/peso) | Depende del modelo base | No disponible | Amplia compatibilidad con llama.cpp/Ollama |
| Otras cuantizaciones sub-4 bits (p. ej. AQLM, IQ3) | 27B | Depende del motor | Especifico del metodo | Depende del modelo base | No disponible | Requiere kernels especificos |

No se dispone de comparativas independientes del autor frente a otros formatos de cuantizacion; el propio autor senala que no pudo costear el computo necesario y agradece comparaciones independientes.

## Limitaciones y advertencias
- Primera version experimental: el formato `.xeiron` no funciona con `transformers` por si solo; exige el codigo XEIRON de GitHub y una GPU NVIDIA.
- Sin benchmarks de tareas estandar, sin divergencia KL y sin referencia bf16; las metricas proceden de una unica maquina y un unico dia, por lo que su reproducibilidad general es incierta.
- No se ha medido la velocidad sin MTP activado.
- La torre de vision no ha sido evaluada con benchmarks estandar de comprension de imagenes; el video no esta soportado.
- La calidad bajo cuantizacion sub-4 bits (perplejidad 5,393-5,631) implica degradacion frente a precisión completa, cuya magnitud no puede cuantificarse con los datos publicados.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; aplican los del modelo base Qwen3.8-27B.
- Idiomas limitados a ingles y espanol.
- A4-S solo admite 8192 tokens de contexto y no deja margen de VRAM en tarjetas de 16 GB.
- Compatibilidad de APIs restringida al servidor propio; no hay integracion con llama.cpp, vLLM, TGI ni Ollama nativo.
- Licencia Apache 2.0 permite uso comercial, pero el autor aclara que es obra derivada modificada y no cuenta con el aval de Qwen.
- Requiere fijar `transformers==5.25.0`; versiones distintas pueden romper la carga.

## Enlaces
- Hugging Face: https://huggingface.co/Xeiron/qwen3.8-27b-xeiron
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Organizacion en Hugging Face: https://huggingface.co/Xeiron
- Codigo en GitHub: https://github.com/Aishor/xeiron
- Web del proyecto: https://xeiron.dev y https://xeiron.dev/#llm
- Paper (DOI): https://doi.org/10.5281/zenodo.24864290
- Paper en ingles (PDF): https://zenodo.org/records/24864290/files/xeiron-paper-v1-en.pdf
- Paper en espanol (PDF): https://zenodo.org/records/24864290/files/xeiron-paper-v1-es.pdf
