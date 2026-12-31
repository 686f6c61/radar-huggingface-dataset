# WarlaxZ/Qwen3.8-27B-NInfer-3090

## Resumen

Qwen3.8-27B-NInfer-3090 es una conversión cuantizada del modelo multimodal Qwen3.8-27B (desarrollado por el equipo Qwen de Alibaba) al formato nativo `.ninfer`, realizada por el fork de NInfer para RTX 3090 mantenido en `ashalliants/ninfer-3090`. El artefacto está optimizado específicamente para ejecutarse en una única GPU consumer RTX 3090 de 24 GB, algo inviable con los pesos originales del modelo base.

El modelo es multimodal (entrada de imagen y texto, salida de texto) y combina componentes de texto, visión, MTP (multi-token prediction), DFlash2 y una cabeza de propuesta de 131.072 filas. Su interés radica en que demuestra que un modelo de 27.000 millones de parámetros puede servirse en hardware consumer mediante cuantización de 4-5 bits con codificación `grouped_search` basada en una matriz de importancia (imatrix), reduciendo el tamaño del artefacto a 17,68 GiB frente a los 20,44 GB de la versión upstream.

La relevancia actual es doble: por un lado, ofrece una alternativa práctica de despliegue local para modelos multimodales grandes; por otro, introduce mejoras medibles de calidad (menor perplejidad y menor divergencia KL frente a una referencia Q8_0) y de velocidad (hasta 2,1x en decodificación frente a llama.cpp según las gráficas del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (transformer multimodal con componentes de visión, MTP y DFlash2) |
| Parametros totales | 27B (según el nombre del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la cabeza de propuesta tiene 131.072 filas, no equivale a contexto) |
| Tipos de cuantizacion | Pesos mixtos: embeddings 4-bit, cabeza de salida 6-bit, proyecciones Q4/Q5 según capa; KV cache int8 en las mediciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor versión 3, 1.190 objetos: 1.184 tensores y 6 recursos); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal de 27.000 millones de parámetros con arquitectura declarada `Qwen3_5ForCausalLM`. El artefacto de este repositorio no reentrena el modelo: es una conversión de pesos realizada por el conversor del fork NInfer-3090, que aplica una codificación distinta a la del artefacto upstream `neroued/Qwen3.8-27B-NInfer`.

La innovación técnica principal es el encoder `grouped_search`: para cada grupo de 64 pesos busca la escala FP16 óptima entre 50 candidatos minimizando el error cuadrático ponderado por importancia (media cuadrática de activaciones de entrada por canal, es decir, una imatrix). Además, permite escalas negativas para aprovechar todo el rango del código (−8 en Q4, −16 en Q5). El layout asigna 4 bits al embedding, 6 bits a la cabeza de salida y 4 o 5 bits a proyecciones de atención, GDN y MLP down según la capa (5 bits desde la capa 23 en atención, 24 en GDN y 30 en MLP down). La revisión de 2026-11-16 reubica los bytes de 5 bits en las capas donde el error ponderado por imatrix es mayor, reduciendo la divergencia KL aproximadamente un 9% respecto a la primera revisión.

El repositorio incluye `qwen3_8_27b.ninfer.conversion.json` (informe del conversor) y `qwen3_8_27b.imatrix.safetensors` (la matriz de importancia), lo que permite reconstruir el artefacto. No se dispone de información sobre el dataset de entrenamiento del modelo base, ni sobre si se empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (pipeline `image-text-to-text`), con componente de visión incluido en el artefacto.
- Decodificación especulativa mediante MTP (multi-token prediction) y DFlash2, con cabeza de propuesta de 131.072 filas.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible, aunque el corpus de evaluación incluye código y arXiv.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (la model card menciona "agent-turn decode" como carga de trabajo medida, sin detallar capacidades de agente).
- Capacidades multilingües: no disponible (el corpus de evaluación incluye Wikipedia en y zh).
- Modos especiales (thinking, audio): no disponible.

## Casos de uso

- Asistente multimodal local en estación de trabajo: con una RTX 3090 de 24 GB se puede servir el modelo en formato `.ninfer` para consultas sobre imágenes y texto sin depender de la nube, aprovechando que el artefacto ocupa 17,68 GiB.
- Evaluación de cuantización en investigación: el repositorio publica perplejidad, divergencia KL y comparativas frente a Q8_0 GGUF, lo que permite reproducir estudios de impacto de cuantización en modelos de 27B.
- Generación de código asistida en local: el corpus de evaluación incluye flujos de código (GitHub y código propio), y el modelo puede integrarse en flujos de autocompletado o revisión siempre que se valide su calidad en la tarea concreta.
- Chat conversacional con contexto de imagen: el pipeline `image-text-to-text` permite construir demos de pregunta-respuesta sobre capturas, diagramas o documentos escaneados.
- Benchmarking de motores de inferencia: las gráficas del autor comparan NInfer-3090 con llama.cpp (hasta 2,1x en decodificación) y con Lapilli en Tesla V100 32 GB, por lo que el artefacto sirve como caso de prueba para evaluar motores.
- Despliegue en hardware de gama alta con decodificación especulativa: en una Tesla V100 de 32 GB el autor reporta mediciones con DFlash2 y MTP3, útil para entornos con GPU de centro de datos antigua.
- Reproducción de artefactos cuantizados: al incluir el imatrix y el informe de conversión, es posible reconstruir y auditar el proceso de cuantización, relevante para equipos que necesitan trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de calidad de cuantización y de velocidad:

| Metrica | Upstream | Primera revision | Esta revision | Cambio vs upstream |
|---|---:|---:|---:|---:|
| Perplejidad `perplexity-1m` | 4,3428 | 4,3025 | 4,3014 | −0,95% |
| Perplejidad `perplexity-heldout-2026-09` | 4,3396 | 4,3169 | 4,3224 | −0,40% |

| Pesos | KLD medio vs Q8_0 GGUF |
|---|---:|
| Codificación y layout upstream | 0,0376 |
| Primera revision con embedding 6-bit | 0,0304 |

Velocidad: el autor reporta hasta 2,1x la velocidad de decodificación de llama.cpp en RTX 3090, y mejoras de prefill y de decodificación de turnos de agente con NInfer-3090 v0.15.1. No se detallan tokens/s absolutos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 17,68 GiB (18.979.828.480 bytes), por lo que encaja en 24 GB con margen para KV cache int8 y overhead del motor.
- GPU recomendada: RTX 3090 (24 GB), objetivo declarado del fork. También medido en Tesla V100 de 32 GB.
- Cabe en GPU consumer: sí, en RTX 3090; no hay datos para GPUs de 16 GB o menos.
- Opciones de despliegue: exclusivamente el fork `ashalliants/ninfer-3090` (comando `download-model qwen38-27b`). No es compatible con Transformers, llama.cpp, vLLM, Ollama ni TGI, y el NInfer upstream rechaza el artefacto al arranque por la ruta MLP down de 4 bits.
- Latencia y throughput: no se publican cifras absolutas; solo comparativas relativas (hasta 2,1x frente a llama.cpp en decodificación).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WarlaxZ/Qwen3.8-27B-NInfer-3090 | 27B | no disponible | `.ninfer` | Apache 2.0 | Hugging Face, requiere fork NInfer-3090 |
| neroued/Qwen3.8-27B-NInfer (upstream) | 27B | no disponible | `.ninfer` | no disponible | Hugging Face, NInfer upstream |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors | no disponible | Hugging Face |

Frente al artefacto upstream, esta versión ocupa menos (17,68 GiB frente a 20,44 GB), tiene menor perplejidad y menor KLD, y añade la ruta MLP down de 4 bits, a costa de exigir un fork concreto del motor.

## Limitaciones y advertencias

- Formato propietario: no es un checkpoint de Transformers, safetensors ni GGUF; solo funciona con los ejecutables del fork `ashalliants/ninfer-3090`.
- Dependencia de versión: builds antiguas del fork y el NInfer upstream rechazan el artefacto al arranque.
- Riesgo de alucinación: no evaluado en la información disponible; es un riesgo inherente a modelos de 27B cuantizados a 4-5 bits.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no declarados; el corpus de evaluación incluye inglés, chino, código y arXiv, pero no hay lista oficial.
- Restricciones de licencia: Apache 2.0 en el artefacto, pero la licencia del modelo base Qwen3.8-27B no se detalla en la información proporcionada; conviene verificar antes de uso comercial.
- Calidad de cuantización: la revisión actual empeora ligeramente en Wikipedia en chino (9,14 a 9,27 en perplejidad) aunque mejore en arXiv, código y chat.
- Sin datos de contexto máximo: no se puede garantizar el soporte de ventanas largas sin consultar la documentación del modelo base.
- Fechas del repositorio: creado en 2026-10-02 y actualizado en 2026-12-30; verificar la revisión descargada mediante el SHA-256 publicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WarlaxZ/Qwen3.8-27B-NInfer-3090
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Artefacto upstream: https://huggingface.co/neroued/Qwen3.8-27B-NInfer
- Motor y conversor (fork RTX 3090): https://github.com/ashalliants/ninfer-3090
- Pull request de la revisión 2026-11-16: https://github.com/ashalliants/ninfer-3090/pull/445
