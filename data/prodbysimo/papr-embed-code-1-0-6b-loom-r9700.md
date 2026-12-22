# prodbysimo/papr-embed-code-1-0.6b-loom-r9700

## Resumen

`papr-embed-code-1-0.6b-loom-r9700` es una cuantización en formato GGUF Q8_0 del modelo de embeddings de código `papr-ai/papr-embed-code-1-0.6b`, empaquetada por el usuario `prodbysimo` para su uso con Loom, un runtime de inferencia orientado a GPU AMD RDNA4 (gfx1201). El modelo genera vectores normalizados de 1.024 dimensiones a partir de consultas y fragmentos de código, pensados para tareas de recuperación (code retrieval) mediante el endpoint `/v1/embeddings`.

El paquete está diseñado específicamente para ejecutarse en una AMD Radeon AI PRO R9700 de 32 GB, con un presupuesto de petición de 8.192 tokens (incluyendo tokens especiales y padding a múltiplo de 16). El GGUF ocupa 609,54 MiB y se acompaña de `model.json` y ficheros de verificación de integridad. Su relevancia radica en ofrecer una alternativa de embeddings de código ejecutable en hardware AMD consumer/prosumer, fuera del ecosistema habitual CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings, pipeline `feature-extraction`) |
| Parametros totales | 595.776.512 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (presupuesto de petición, incluyendo tokens especiales y padding) |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos y tokenizador); MIT para el programa Loom |
| Formato de pesos | GGUF (`papr-embed-code-1-0.6b-Q8_0.gguf`, 609,54 MiB) |
| Dimension de embedding | 1.024 (vectores normalizados) |
| Modelo base | papr-ai/papr-embed-code-1-0.6b |
| Libreria / runtime | hrx-loom (Loom 0.3.0) |
| Hardware objetivo | AMD Radeon AI PRO R9700 (32 GB), gfx1201, RDNA4 |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `papr-ai/papr-embed-code-1-0.6b` en la información proporcionada (ni tipo de transformer, ni datos de entrenamiento, ni si hubo RLHF/DPO). Los metadatos del Hub indican 595.776.512 parámetros y un pipeline de `feature-extraction`, coherente con un modelo encoder de embeddings de aproximadamente 0,6B de parámetros.

La innovación destacable de este paquete concreto es la integración con Loom: el runtime compila kernels de GPU para `gfx1201` (atención y pooling) al cargar el modelo, y sirve vectores normalizados de 1.024 dimensiones a través de `/v1/embeddings`. El GGUF coincide con los 310 nombres, tipos y longitudes de byte de parámetros usados por el programa. El paquete incluye 101 vectores de referencia FP32 en CPU para validar IDs de tokenizador, similitud coseno, batching y formatos de respuesta; la paridad y los tiempos en GPU en vivo no estaban verificados en el momento del empaquetado.

## Capacidades

- Generación de embeddings de código y de consultas en lenguaje natural (vectores normalizados de 1.024 dimensiones).
- Recuperación de código (code retrieval) a partir de consultas instruidas con el prefijo `Instruct: ... Query: ...`.
- Procesamiento conjunto de consulta y fragmento de código en una misma petición, devolviendo un vector por entrada.
- Presupuesto de hasta 8.192 tokens por petición, con padding a múltiplo de 16.
- Compatibilidad con el endpoint `/v1/embeddings` (formato compatible con OpenAI).
- Ejecución en GPU AMD RDNA4 (gfx1201) mediante Loom.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica de código en repositorios: indexar funciones y ficheros como vectores de 1.024 dimensiones y recuperar los fragmentos más relevantes para una consulta en lenguaje natural, aprovechando el formato instruido (`Instruct: ... Query: ...`).
- Asistentes de desarrollo con recuperación aumentada (RAG sobre código): alimentar a un LLM con los fragmentos de código más similares a la pregunta del desarrollador antes de generar la respuesta.
- Detección de código duplicado o casi duplicado: comparar embeddings de fragmentos para localizar implementaciones redundantes mediante similitud coseno.
- Enrutamiento de incidencias a módulos del código: mapear descripciones de bugs o tickets a los ficheros o funciones más probables, acelerando el triaje.
- Documentación automática y búsqueda interna: construir un índice vectorial de ejemplos de código y consultas para portales internos de conocimiento técnico.
- Despliegue en infraestructura AMD: servir embeddings de código en un servidor con Radeon AI PRO R9700 usando Loom, sin depender de CUDA, con presupuesto de 8.192 tokens por petición.
- Validación de pipelines de recuperación: usar los 101 vectores de referencia FP32 incluidos para comprobar tokenización, batching y formatos de respuesta antes de poner el servicio en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El paquete incluye 101 vectores de referencia FP32 en CPU para comprobaciones de correctitud (IDs de tokenizador, similitud coseno, batching y formatos de respuesta), pero no se reportan métricas de recuperación (por ejemplo, recall o MRR) ni tiempos de ejecución en GPU.

## Requisitos de hardware

- VRAM estimada: el GGUF Q8_0 ocupa 609,54 MiB; con overhead de runtime y buffers de contexto de hasta 8.192 tokens, el consumo real es mayor pero no se especifica en la información disponible.
- GPU objetivo: AMD Radeon AI PRO R9700 (32 GB), arquitectura RDNA4, `gfx1201`.
- No hay datos sobre compatibilidad con GPUs consumer AMD/NVIDIA ni sobre ejecución en CPU más allá de los vectores de referencia FP32 incluidos.
- Despliegue: Loom 0.3.0 (`hrx-loom==0.3.0`), servidor `loom-serve` con `--device=amdgpu --model=model.json --preset=embedding --listen=127.0.0.1:8080`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; la model card indica que la paridad y los tiempos en GPU en vivo no estaban verificados en el momento del empaquetado.
- Plataforma documentada: Windows (PowerShell); no se detalla soporte en Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| papr-embed-code-1-0.6b-loom-r9700 (este) | 595.776.512 | 8.192 tokens | 1.024 | Apache 2.0 (pesos), MIT (Loom) | GGUF Q8_0 para Loom en AMD gfx1201 |
| papr-ai/papr-embed-code-1-0.6b (base) | 595.776.512 | no disponible | no disponible | Apache 2.0 | Modelo original en Hugging Face |
| Otras alternativas de embeddings de código | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base sin cuantizar, del que este paquete es una versión Q8_0. No se dispone de datos de rendimiento comparado con otros modelos de embeddings de código.

## Limitaciones y advertencias

- Es un modelo de embeddings: no genera texto ni responde preguntas; solo produce vectores.
- La paridad y los tiempos en GPU en vivo no estaban verificados en el momento del empaquetado; solo se validó contra los 101 vectores de referencia FP32 en CPU.
- El paquete está orientado exclusivamente a AMD Radeon AI PRO R9700 (gfx1201, RDNA4) con Loom 0.3.0; no se documenta funcionamiento en otras GPUs ni runtimes.
- El presupuesto de petición es de 8.192 tokens incluyendo tokens especiales y padding a múltiplo de 16; entradas más largas quedan fuera del presupuesto.
- No se dispone de información sobre idiomas soportados, sesgos ni riesgo de alucinación (no aplica generación, pero sí posibles sesgos en la recuperación).
- Los pesos y el tokenizador usan Apache 2.0; el programa Loom usa MIT. El uso comercial está permitido por ambas licencias, pero conviene revisar `THIRD_PARTY_NOTICES.md`.
- El número de descargas (219) y likes (0) indica una adopción muy limitada; no hay evidencia comunitaria de producción.
- El paquete se distribuye con checksums (`SHA256SUMS` y SHA-256 del GGUF) y conviene verificarlos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/prodbysimo/papr-embed-code-1-0.6b-loom-r9700
- Modelo base: https://huggingface.co/papr-ai/papr-embed-code-1-0.6b
- Uso del modelo base (referenciado en la model card): https://huggingface.co/papr-ai/papr-embed-code-1-0.6b#usage
- Fichero GGUF: https://huggingface.co/prodbysimo/papr-embed-code-1-0.6b-loom-r9700/blob/main/parameter/papr-embed-code-1-0.6b-Q8_0.gguf
- Checksums: https://huggingface.co/prodbysimo/papr-embed-code-1-0.6b-loom-r9700/blob/main/SHA256SUMS
- Licencia Apache 2.0: https://huggingface.co/prodbysimo/papr-embed-code-1-0.6b-loom-r9700/blob/main/licenses/apache-2.0.txt
- Avisos de terceros: https://huggingface.co/prodbysimo/papr-embed-code-1-0.6b-loom-r9700/blob/main/THIRD_PARTY_NOTICES.md
