# Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo DeepSeek-V4.1-Flash-1214, publicado por Xylolabs sobre el modelo base de DeepSeek AI. Se trata de una cuantización de precisión reducida (4 bits con formatos NVFP4/MXFP4) pensada para reducir el peso en disco y la huella de memoria del modelo original: el repositorio ocupa 428,99 GB repartidos en 48 shards, frente a los 510,30 GB del checkpoint upstream. El modelo es multimodal (pipeline `image-text-to-text`) y está orientado a conversación, razonamiento, código y uso con agentes.

La relevancia de este checkpoint radica en que permite desplegar un modelo de gran tamaño en hardware con memoria limitada manteniendo una fidelidad alta respecto al original: según la evaluación del autor, la divergencia KL media frente al upstream es de 0,0587 y la coincidencia top-1 media es del 92,34%. La cuantización transcodifica de forma sin pérdida los expertos enrutados del backbone de MXFP4 a NVFP4 de ModelOpt, mientras que la atención, los expertos compartidos, las 3 capas MTP, el encoder de visión, los embeddings y la cabeza de salida permanecen idénticos al upstream.

El modelo base, DeepSeek-V4.1-Flash-1214, se presenta como una actualización de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017 que mejora de forma sistemática las limitaciones de versiones anteriores, con un rendimiento global comparable a modelos open source varias veces más grandes, aunque por detrás de los principales modelos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-V4.1 (transformer con expertos enrutados y expertos compartidos; incluye 3 capas MTP y encoder de visión) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE con expertos enrutados y compartidos; no se detalla el número de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, transcodificados desde MXFP4), MXFP4 con bloques de 32 (tablas Engram); atención, expertos compartidos, capas MTP, visión, embeddings y cabeza sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards) |

## Arquitectura y entrenamiento

La arquitectura es DeepSeek-V4.1, una variante de transformer con mezcla de expertos (MoE) que distingue expertos enrutados y expertos compartidos, e incorpora 3 capas MTP (multi-token prediction) y un encoder de visión, dado que el pipeline es `image-text-to-text`. El checkpoint cuantizado mantiene intactos los componentes sensibles a la precisión (atención, expertos compartidos, capas MTP, encoder de visión, embeddings y cabeza de salida) y solo reduce la precisión de los expertos enrutados del backbone (transcodificación sin pérdida de MXFP4 a NVFP4 de ModelOpt) y de las tablas Engram (MXFP4 con bloques de 32).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card del checkpoint cuantizado no detalla el proceso de entrenamiento del modelo original; únicamente documenta el proceso de cuantización y su evaluación frente al upstream.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline conversacional).
- Razonamiento y matemáticas de nivel avanzado: el modelo base obtiene 65,7 en THU-ResearchMath, un benchmark privado de 65 problemas de investigación de la Universidad de Tsinghua.
- Generación y edición de código en entornos de agente: Terminal-Bench 4.1 (61,1), Terminal-Bench Science 0.1 (46,5) y SWE-sweep (13,1), evaluados con el harness de Claude Code.
- Uso de ordenador y tareas de agente en entorno gráfico: OSWorld V2.1 (83,3).
- Llamada a herramientas en paralelo (parallel tool calling), que según el autor reduce el número de rondas de llamadas a herramientas y el tiempo de espera en tareas de agente.
- Capacidades multimodales de imagen y texto (pipeline `image-text-to-text`).
- Modo de razonamiento: la evaluación del checkpoint incluye 7 prompts de razonamiento de 40 en total, lo que indica soporte de etiquetas think.
- Capacidades multilingües: no disponible (los idiomas no están listados en la información proporcionada).

## Casos de uso

- Agentes de programación autónomos: el modelo puede integrarse en harnesses tipo Claude Code para resolver tareas de terminal y edición de código (Terminal-Bench 4.1 de 61,1 y SWE-sweep de 13,1). El soporte de llamada a herramientas en paralelo reduce las rondas necesarias y el tiempo total de finalización de tareas.
- Automatización de tareas de escritorio y navegador: con OSWorld V2.1 de 83,3, el modelo es adecuado para agentes que operan interfaces gráficas, formularios y flujos de trabajo de oficina.
- Asistencia a la investigación matemática: THU-ResearchMath de 65,7 lo sitúa como herramienta útil para exploración de problemas de nivel de investigación, con modo de razonamiento activado.
- Atención al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones en las que el usuario adjunta capturas, documentos o fotos, manteniendo el contexto conversacional.
- Análisis de documentos e imágenes en pipelines internos: el encoder de visión se mantiene sin cuantizar, por lo que la calidad de percepción visual no se ve degradada por la cuantización NVFP4.
- Despliegue en clústeres con memoria limitada: al ocupar 428,99 GB frente a 510,30 GB del upstream, permite servir el modelo en nodos con menos memoria agregada, manteniendo una coincidencia top-1 del 92,34% con el original.
- Evaluación comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, útiles para decidir entre NVFP4, GGUF, MLX-4bit y MLX-3bit según el hardware objetivo.

## Benchmarks y rendimiento

Evaluación del checkpoint cuantizado frente al upstream, medida en 2x NVIDIA H200 con PyTorch 2.15.0+cu132 y la implementación de inferencia de referencia de DeepSeek-V4.1 (8.176 tokens por split; 40 prompts greedy: 33 directos y 7 de razonamiento):

| Split | KL vs upstream | Coincidencia top-1 | Perplejidad | PPL upstream |
|---|---|---|---|---|
| WikiText-2 | 0,085909 | 91,72% | 3,2216 | 3,1291 |
| Chat | 0,033501 | 93,43% | 6,4055 | 6,4227 |
| Held-out | 0,056709 | 91,88% | 8,2318 | 8,1447 |
| Media | 0,058706 | 92,34% | - | - |

Comprobación de respuestas greedy: 40/40.

Rendimiento del modelo base DeepSeek-V4.1-Flash-1214 frente a alternativas (según la model card upstream):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---|---|---|---|---|---|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

## Requisitos de hardware

- Tamaño del repositorio: 428,99 GB en 48 shards safetensors; el checkpoint upstream ocupa 510,30 GB. La VRAM necesaria para inferencia es superior al tamaño de los pesos por el estado de KV, activaciones y buffers, pero no se proporciona una cifra concreta.
- La evaluación del autor se realizó en 2x NVIDIA H200, lo que indica que el despliegue de referencia usa hardware de datacenter de gama alta.
- No cabe en GPU de consumo: 429 GB de pesos exceden con holgura la memoria de cualquier GPU consumer actual (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: la model card cita la implementación de inferencia de referencia de DeepSeek-V4.1 con PyTorch 2.15.0+cu132. El autor publica además formatos GGUF (compatible con llama.cpp y Ollama), MLX-4bit y MLX-3bit para Apple Silicon.
- Latencia y throughput: no disponible. La model card menciona que la llamada a herramientas en paralelo reduce las rondas y el tiempo de espera en tareas de agente, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-NVFP4 (este) | no disponible | no disponible | MIT | Hugging Face | Cuantización NVFP4, 428,99 GB, coincidencia top-1 del 92,34% con upstream |
| DeepSeek-V4.1-Flash-1214 (upstream) | no disponible | no disponible | MIT | Hugging Face | Referencia sin cuantizar, 510,30 GB |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | MIT | Hugging Face | Versión anterior; peor en Terminal-Bench 4.1 (39,2 vs 61,1) y THU-ResearchMath (42,7 vs 65,7) |
| Minimax M4 | no disponible | no disponible | no disponible | no disponible | Comparado en benchmarks upstream: Terminal-Bench 4.1 de 56,6, OSWorld V2.1 de 80,0 |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible | Comparado en benchmarks upstream: Terminal-Bench 4.1 de 68,2, THU-ResearchMath de 53,9 |

## Limitaciones y advertencias

- La cuantización introduce degradación medible: la perplejidad en WikiText-2 sube de 3,1291 (upstream) a 3,2216, y la coincidencia top-1 baja al 91,72% en ese split. En tareas sensibles a la precisión conviene validar el impacto.
- El modelo base, según su propia model card, rinde por detrás de los principales modelos propietarios (GPT 6.2 Sol y Claude Opus 5.5 lo superan en THU-ResearchMath y Terminal-Bench Science 0.1).
- No se detallan sesgos conocidos ni riesgos de alucinación específicos en la información proporcionada; como cualquier modelo generativo, requiere validación en producción.
- La longitud de contexto y los idiomas soportados no están documentados en la información disponible, lo que impide garantizar el comportamiento en contextos largos o en idiomas distintos del inglés.
- La licencia MIT del upstream se mantiene en el checkpoint, por lo que el uso comercial está permitido, pero debe conservarse el aviso de licencia y el archivo NOTICE.
- El tamaño de 428,99 GB hace inviable el despliegue en hardware de consumo; es necesario hardware de datacenter o los formatos alternativos (GGUF, MLX) publicados por el mismo autor.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño del modelo ni la VRAM necesaria.

## Enlaces

- Checkpoint NVFP4 en Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión anterior: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Formato GGUF de Xylolabs: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Formato MLX-4bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Formato MLX-3bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del checkpoint: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4/blob/main/BENCHMARKS.md
- Precisión por tamaño: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4/blob/main/accuracy-by-size.csv
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organización DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
