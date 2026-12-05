# zdh2026/MLA-NonLoop-450M-20B

## Resumen

MLA-NonLoop-450M-20B es un modelo de lenguaje base de tipo next-token prediction publicado por el usuario zdh2026 en Hugging Face, correspondiente al checkpoint no-loop del trabajo de investigación TALA (arXiv:2611.39694), titulado "Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents". El modelo forma parte de un par de comparación diseñado para aislar el efecto de la caché persistente de tokens latentes compartidos frente a una línea base con caché de historial completo (MLA content rank 264 por capa).

Arquitectónicamente es un transformer de 18 capas físicas con 1 recursión, 421.404.048 parámetros únicos, 32 dimensiones posicionales y una ventana de contexto de 4.096 tokens sobre el vocabulario GPT-2 de 50.257 tokens. Se entrenó sobre FineWeb-Edu con atención causal de documentos empaquetados y reinicios de posición, procesando 20.000.014.336 posiciones a lo largo de 38.147 actualizaciones, con un decaimiento WSD final. Este checkpoint de 20B continúa desde la fase estable pre-decay de su ejecución de 10B.

Su relevancia es fundamentalmente de investigación: sirve como referencia cuantitativa (NLL de validación, CS9 y NIAH6) para medir el impacto del mecanismo de caché compartida del trabajo TALA. No es un modelo orientado a producción: es un base LM sin ajuste por instrucciones, sin RLHF ni DPO, y su utilidad práctica se limita a reproducción de experimentos y estudios comparativos de arquitecturas de caché.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MLA (multi-head latent attention), 18 capas físicas, 1 recursión |
| Parámetros totales | 421.404.048 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, predominantemente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32, 218 tensores) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atención latente multi-cabeza (MLA) y una única recursión sobre 18 capas físicas. La atención MLA comprime las claves y valores en un espacio latente de rango 264 por capa, lo que reduce el coste de almacenamiento de la caché KV. El checkpoint emplea historial completo (full history), a diferencia de la variante TALA, que introduce una caché persistente de tokens latentes compartidos. Las dimensiones posicionales son 32 y el vocabulario es el de GPT-2 (50.257 tokens, con ID de fin de texto 50.256, codificado con tiktoken).

El entrenamiento consistió en predicción de siguiente token sobre FineWeb-Edu con atención causal sobre documentos empaquetados y reinicios de posición. Se procesaron 20.000.014.336 posiciones en 38.147 actualizaciones, con un decaimiento WSD (warmup-stable-decay) al final. No se documenta RLHF, DPO ni ajuste por instrucciones: es un modelo base puro. El consumo de entrenamiento reportado es de 56 EFLOPs. El bundle incluye `model.safetensors`, `resolved_config.json` y `release_manifest.json`, con verificación SHA-256 del fichero de pesos (1.685.639.032 bytes).

## Capacidades

- Generación de texto por completación de siguiente token (next-token completion); no es un modelo de instrucciones ni de chat.
- Razonamiento de contexto corto limitado a 4.096 tokens.
- Recuperación de aguja en contexto (needle retrieval) evaluada con RULER NIAH6 a 4K, con un 60,82 % de acierto medio.
- Tareas zero-shot de conocimiento y comprensión evaluadas en el conjunto CS9 (incluye variantes de LAMBADA y MMLU en formato de continuación).
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingües no documentadas; el corpus de entrenamiento es FineWeb-Edu, de predominio inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reproducción de experimentos de investigación: sirve como línea base no-loop para comparar contra la variante TALA en estudios de caché KV, cargando el bundle con la herramienta `tala-complete` y ejecutando las validaciones empaquetadas del repositorio.
- Estudio de arquitecturas MLA: permite analizar el comportamiento de la atención latente con rango 264 y 1 recursión en un modelo pequeño, útil para tesis y publicaciones sobre eficiencia de memoria.
- Evaluación de mecanismos de recuperación en contexto: el benchmark NIAH6 a 4K permite medir la degradación de la recuperación de información en función de la posición dentro de la ventana.
- Completación de texto controlada en entornos de CPU: el modelo cabe en memoria de CPU y permite generar secuencias cortas (8 tokens en los smoke tests) con forwards de prefijo completo, útil para pruebas de integración de pipelines de inferencia.
- Docencia sobre transformers: su tamaño reducido (421 M de parámetros en FP32, 1,7 GB de repo) lo hace manejable para demostrar atención causal, empaquetado de documentos y reinicios de posición en cursos de aprendizaje automático.
- Verificación de integridad de artefactos: el manifest SHA-256 y el protocolo de carga estricta sirven como ejemplo de buenas prácticas de empaquetado y reproducibilidad de checkpoints.

## Benchmarks y rendimiento

Resultados publicados en el paper (tablas 15–17, al final del entrenamiento de 20B):

| Modelo | Parámetros únicos | KV BF16 B/token | EFLOPs de entrenamiento | NLL de validación | CS9 % | NIAH6 % |
|---|---:|---:|---:|---:|---:|---:|
| MLA non-loop | 421.404.048 | 10.656 | 56 | 2,618 | 46,85 | 60,82 |
| TALA non-loop | 455.245.200 | 10.656 | 60 | 2,582 | 48,19 | 75,81 |

CS9 es la media de nueve tareas zero-shot (incluye ambas variantes de LAMBADA y MMLU en formato de continuación). NIAH6 es la media de seis tareas de recuperación de aguja de RULER a 4K.

## Requisitos de hardware

- Inferencia en CPU: viable con los pesos FP32 (1,7 GB); el comando de referencia del autor ejecuta forwards completos de prefijo en CPU con Python 3.12.14, PyTorch 2.10.0, safetensors 0.8.0 y tiktoken 0.14.0.
- VRAM estimada en FP32: en torno a 1,7 GB solo para pesos, más el estado de activaciones y caché KV; cabe holgadamente en GPUs consumer de 8 GB o más.
- VRAM estimada en BF16: aproximadamente 0,85 GB para pesos; cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP32; no requiere A100 ni H100.
- Opciones de despliegue: el autor documenta la herramienta `tala-complete` del paquete `tala[release]` (instalable desde el repositorio GitHub de TALA). No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que el comportamiento de serving y la memoria pico en dispositivo requieren mediciones separadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | NLL validación | CS9 % | NIAH6 % | Licencia |
|---|---:|---:|---:|---:|---:|---|
| MLA non-loop (este) | 421.404.048 | 4.096 | 2,618 | 46,85 | 60,82 | Apache 2.0 |
| TALA non-loop | 455.245.200 | 4.096 | 2,582 | 48,19 | 75,81 | Apache 2.0 (según proyecto) |

No se dispone de comparaciones con modelos de propósito general de tamaño similar (por ejemplo, GPT-2 medium o Pythia-410M) en la información proporcionada; los únicos datos comparativos publicados son frente a la variante TALA del mismo trabajo.

## Limitaciones y advertencias

- Es un modelo base de completación, no ajustado por instrucciones ni por preferencias humanas (sin RLHF ni DPO); no debe usarse como asistente conversacional sin un ajuste posterior.
- Ventana de contexto limitada a 4.096 tokens; no admite contextos largos.
- Idiomas soportados no documentados; el entrenamiento sobre FineWeb-Edu implica un sesgo hacia el inglés y posibles sesgos de dominio y de estilo del corpus.
- Riesgo de alucinación y de generación de contenido factualmente incorrecto, inherente a un modelo de next-token prediction sin verificación.
- No soporta tool calling, agentes ni razonamiento multi-paso; su uso en pipelines de producción requeriría capas adicionales.
- El bundle excluye el orden original de los datos de entrenamiento; solo proporciona agregados, lo que limita la reproducibilidad exacta del preentrenamiento.
- El modelo tiene 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso en producción ni de validación por terceros.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo base sin garantías, el usuario asume el riesgo de calidad y sesgo en aplicaciones derivadas.

## Enlaces

- Hugging Face: https://huggingface.co/zdh2026/MLA-NonLoop-450M-20B
- Paper: https://arxiv.org/abs/2611.39694v1
- Página del proyecto: https://ddshif.github.io/TALA/
- Resultados v1 (reproducibilidad): https://github.com/ddshif/TALA/tree/main/reproducibility/v1
- Repositorio TALA: https://github.com/ddshif/TALA
- Guía de E/S del modelo: https://github.com/ddshif/TALA/blob/main/docs/model_io.md
- Guía de evaluación: https://github.com/ddshif/TALA/blob/main/docs/evaluation.md
- Configuración resuelta: https://github.com/ddshif/TALA/blob/main/configs/paper/nonloop/continuations/resolved/02_mla_s_20b.json
