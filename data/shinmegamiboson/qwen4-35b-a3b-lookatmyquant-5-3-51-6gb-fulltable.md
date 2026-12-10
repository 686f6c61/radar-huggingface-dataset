# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-51.6GB-FullTable

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-5.3-51.6GB-FullTable es una cuantización extrema del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token. La publica el usuario shinmegamiboson bajo el paraguas del proyecto LookAtMyQuant, una herramienta de compresión y streaming de pesos orientada a ejecutar modelos grandes en hardware con memoria limitada. El checkpoint empaqueta el modelo en un esquema de "streaming desde disco" que reduce el pico de RAM a 5,3 GB manteniendo en disco 51,6 GB de pesos, con las tablas dispersas (embedding de entrada y tabla n-gram de 40,96 GB) preservadas en BF16 de 16 bits.

El problema que resuelve es concreto: permitir la inferencia de un MoE de 35B en equipos con poca memoria, incluyendo Apple Silicon vía MLX y GPUs NVIDIA vía CUDA, mediante una división entre pesos "calientes" residentes en memoria (4,59 GB) y expertos "fríos" almacenados en ficheros binarios alineados a 4.096 bytes que se leen bajo demanda con una caché LRU de 256 MB. Es relevante ahora porque demuestra una vía práctica de servir modelos MoE grandes con un pico de VRAM de tan solo 5,19 GB en una H100, a costa de un throughput bajo (3,4-3,7 tokens/s en decodificación en caliente).

La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face; el modelo base Qwen4-35B-A3B no está descrito en la información proporcionada, por lo que muchos detalles de arquitectura y entrenamiento se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer; pesos empaquetados con el formato propietario `qwen4-packed-1-split` del proyecto LookAtMyQuant |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Checkpoint pre-cuantizado con streaming a disco; tablas dispersas en BF16 (16 bits); pesos densos y expertos calientes comprimidos por LookAtMyQuant v4 (14,0 GB FullTable como origen). No se detallan los esquemas de cuantización por capa |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`steering.safetensors`) más ficheros binarios `layer_XX_cold.bin` alineados a 4.096 bytes; requiere la librería `lookatmyquant >= 0.6.2` |
| Tamano del repo | 15,2 GB (descarga); 51,6 GB en disco tras el split completo |
| Pico de RAM/VRAM | 5,30 GB (4,59 GB pesos calientes + 256 MB caché LRU + ~0,45 GB KV cache y overhead); 5,19-5,20 GB en H100 |
| Tabla n-gram compartida | 40,96 GB en BF16, descargada aparte desde el repo `Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16` (56,18 GB total en disco) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B con 3B activos. La model card no describe la arquitectura interna del modelo base (número de capas, dimensión oculta, número de expertos por capa, mecanismo de atención) ni los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Toda esa información se marca como no disponible.

La innovación técnica de este checkpoint es el esquema de empaquetado y streaming de LookAtMyQuant: los pesos densos, la cabeza de salida, los routers conmutables y los 1.956 expertos enrutados más "calientes" (4,59 GB) permanecen residentes en memoria; los 8.284 expertos "fríos" restantes (9,57 GB) se almacenan en ficheros `layer_XX_cold.bin` y se leen bajo demanda con una caché LRU de 256 MB. Las dos tablas dispersas (embedding de entrada de 1,02 GB y tabla n-gram de capa 1 de 40,96 GB) se mantienen intactas en BF16 y se transmiten desde disco sin ocupar RAM adicional. El checkpoint incluye tres modos de router conmutables en `steering.safetensors`: `stock` (idéntico al checkpoint de 14,0 GB FullTable), `balanced` y `fast`, que intercambian tasa de acierto de caché, lectura de disco por token y fidelidad de la distribución de pensamiento.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento matemático: la model card reporta una media agrupada de 84,19% en AIME 2025 (2 extracciones, modo `xhigh`).
- Razonamiento científico de nivel posgrado: 87,71% en GPQA Diamond (según la model card).
- Generación de código: evaluado en LiveCodeBench v6 como parte de la media agrupada.
- Conocimiento factual: 29,00% (87/300) de precisión en PopQA+SimpleQA en held-out, con KL factual de cola larga de 0,4839.
- Modo de "pensamiento" (thinking): la model card menciona métricas de "held-out thinking KL" y un modo `xhigh`, lo que indica decodificación con etiquetas think; no se detalla el formato exacto.
- Idiomas: solo inglés según los metadatos.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible explícitamente; la presencia de modos de router y decodificación de pensamiento sugiere soporte, pero no se confirma.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Inferencia de un MoE de 35B en portátiles con Apple Silicon: usando MLX y el modo `fast`, el modelo cabe en un pico de RAM de 5,3 GB, lo que permite ejecutar un modelo de 35B en un MacBook con 16 GB de RAM leyendo los expertos fríos desde SSD.
- Servicio de bajo coste en una única GPU consumer o profesional: con 5,19 GB de VRAM en H100 (y presumiblemente cifras similares en RTX 4090 o A100), se puede servir el modelo sin necesidad de múltiples GPUs, a cambio de un throughput de 3,4-3,7 tokens/s.
- Razonamiento matemático y científico de alta dificultad: los resultados reportados en AIME 2025 (84,19% agrupado) y GPQA Diamond (87,71%) lo hacen adecuado para asistentes de investigación que priorizan precisión sobre latencia.
- Evaluación de conocimiento factual con control de fidelidad: los modos `stock`, `balanced` y `fast` permiten intercambiar fidelidad (KL de pensamiento de 0,0128 a 0,0386 nats/token) por velocidad, útil en experimentos de calibración de cuantizaciones.
- Prototipado en entornos con memoria restringida: investigadores que necesitan comparar el comportamiento de un MoE grande frente a variantes cuantizadas pueden usar el modo `stock` para garantizar paridad con el checkpoint de 14,0 GB.
- Despliegue en dispositivos móviles o edge con streaming desde flash: el modo `fast` reduce la lectura de disco por token a 79,0 MB y eleva la tasa de acierto de caché al 80,1%, lo que encaja en escenarios de inferencia intermitente con almacenamiento flash rápido.
- Reproducción de experimentos de cuantización: al conservar las tablas dispersas en BF16 y ofrecer routers conmutables, sirve como banco de pruebas para estudiar el impacto de la compresión de expertos en la calidad factual.

## Benchmarks y rendimiento

Datos reportados en la model card (modo `stock`, checkpoint de 14,0 GB FullTable como referencia):

| Benchmark | Resultado |
|---|---|
| PopQA + SimpleQA (held-out, 300 ejemplos) | 29,00% (87/300) |
| KL factual de cola larga | 0,4839 |
| Media agrupada AIME 2025 + GPQA Diamond + LiveCodeBench v6 (2 extracciones, `xhigh`) | 84,19% |
| GPQA Diamond | 87,71% |

Rendimiento del checkpoint en H100 (CUDA, `lookatmyquant v0.6.2`):

| Modo de router | Tasa de acierto RAM+LRU (%) | Lectura de flash por token (MB) | KL de pensamiento (nats/tok) | VRAM pico H100 (GB) | Decodificación en caliente (tok/s) |
|---|---:|---:|---:|---:|---:|
| `stock` | 62,9 | 144,7 | 0,0128 | 5,19 | 3,4 |
| `balanced` | 68,7 | 121,8 | 0,0372 | 5,19 | 3,5 |
| `fast` | 80,1 | 79,0 | 0,0386 | 5,20 | 3,7 |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: 5,30 GB de pico (4,59 GB pesos calientes + 256 MB caché LRU + ~0,45 GB KV cache y overhead). En H100 se midió 5,19-5,20 GB de VRAM asignada.
- Almacenamiento: 51,6 GB en disco para el checkpoint completo más 40,96 GB de la tabla n-gram compartida (56,18 GB totales); la descarga inicial es de 15,2 GB.
- GPU recomendadas: NVIDIA H100 (verificado en la model card); por el bajo consumo de VRAM, cualquier GPU con al menos ~6 GB libres debería poder alojar los pesos calientes, aunque no se han publicado mediciones en A100, RTX 4090 u otras.
- Cabe en GPU consumer: sí, en principio, dado el pico de 5,3 GB; se requiere almacenamiento SSD rápido porque la lectura de flash por token es de 79-145 MB según el modo.
- Apple Silicon: soportado vía MLX (`pip install lookatmyquant`); requiere `lookatmyquant >= 0.6.2`.
- Opciones de despliegue: exclusivamente la librería `lookatmyquant` (comandos `lamq generate`), con backend MLX o CUDA. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,4 tokens/s en modo `stock`, 3,5 en `balanced` y 3,7 en `fast` (decodificación en caliente en H100). La latencia depende fuertemente de la velocidad del almacenamiento por la lectura de expertos fríos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LookAtMyQuant-5.3-51.6GB-FullTable | 35B totales, 3B activos | no disponible | no disponible | `lookatmyquant` (MLX/CUDA), streaming desde disco | Pico de 5,3 GB; 3,4-3,7 tok/s en H100 |
| Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable | 35B totales, 3B activos | no disponible | no disponible | `lookatmyquant` | Checkpoint de referencia del que deriva este; misma calidad en modo `stock` |
| Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB | 35B totales, 3B activos | no disponible | no disponible | `lookatmyquant` | Variante compacta de 22,09 GB de descarga mencionada en la model card |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | no disponible | safetensors estándar | Modelo original sin cuantizar; requiere hardware muy superior |

No se dispone de información sobre otros modelos comparables de la misma categoría (por ejemplo, otros MoE de ~30-40B con 3B activos) en la documentación proporcionada.

## Limitaciones y advertencias

- Idiomas: solo inglés según los metadatos; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que consultar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de cualquier despliegue en producción.
- Throughput muy bajo: 3,4-3,7 tokens/s en H100 en decodificación en caliente, insuficiente para aplicaciones interactivas de baja latencia.
- Dependencia fuerte del almacenamiento: la lectura de flash por token (79-145 MB) hace que el rendimiento dependa de la velocidad del SSD; en discos lentos la latencia puede degradarse mucho.
- Fidelidad degradada en modos no `stock`: `balanced` y `fast` aumentan el KL de pensamiento de 0,0128 a 0,0372-0,0386 nats/token, lo que puede afectar a la calidad del razonamiento.
- Precisión factual limitada: 29,00% en PopQA+SimpleQA held-out indica un riesgo notable de alucinación en preguntas factuales de cola larga.
- Ecosistema restringido: solo funciona con la librería `lookatmyquant >= 0.6.2`; no hay soporte para vLLM, llama.cpp, Ollama ni TGI, lo que limita su integración en pipelines estándar.
- Modelo de nicho con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados reportados.
- No se detalla la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- El formato propietario `qwen4-packed-1-split` y los ficheros `layer_XX_cold.bin` no son estándar; la portabilidad a otras herramientas es nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-51.6GB-FullTable
- Checkpoint de referencia 14.0GB FullTable: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable
- Tabla n-gram BF16 compartida: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16
- Variante compacta 5.3-17.5GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la librería LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
