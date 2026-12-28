# zdh2026/TALA-NonLoop-450M-20B

## Resumen

TALA (NonLoop) es un modelo de lenguaje base de tipo next-token, desarrollado por zdh2026 y descrito en el paper arXiv:2611.39694 ("Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents"). El modelo combina una arquitectura de transformer con atención causal estándar y un mecanismo de latentes compartidos derivados del token (Base compartida entre profundidad computacional y Stage latents compactos por capa), pensado para reducir el cuello de botella de la caché KV sin sacrificar capacidad.

Con 455.245.200 parámetros únicos, 18 capas físicas, 1 recursión y una ventana de contexto de 4.096 tokens, el modelo está entrenado sobre FineWeb-Edu con 20.000.014.336 posiciones procesadas (38.147 actualizaciones). Es relevante porque demuestra empíricamente una alternativa más eficiente en memoria KV (10.656 B/token en BF16 a 4K) frente a transformers convencionales, y porque publica los pesos bajo licencia Apache 2.0 junto con la configuración resuelta y el código de referencia.

El checkpoint se distribuye como exportación "model-only" con 256 tensores FP32 en safetensors (1,8 GB de repositorio), verificado por SHA-256 y con pruebas de carga estricta en CPU y generación determinista. Es un modelo base, no ajustado para instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención softmax sobre claves y valores compartidos (Base por token + Stage latents por capa); 18 capas físicas y 1 recursión |
| Parametros totales | 455.245.200 parámetros únicos |
| Parametros activos | No aplica (no es MoE); 1 recursión sobre 18 capas físicas |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32/safetensors; no se documentan formatos cuantizados) |
| Idiomas soportados | No disponibles (vocabulario GPT-2 de 50.257 tokens; entrenamiento en FineWeb-Edu, mayoritariamente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 256 tensores FP32, 1.821.008.288 bytes) |
| Rank de Base | 864 |
| Rank de Stage (por capa) | 216 |
| Dimensiones posicionales | 32 |
| Vocabulario | 50.257 tokens (GPT-2, end-of-text ID 50.256) |

## Arquitectura y entrenamiento

TALA parte de un transformer causal donde una misma Base derivada del token se comparte entre la profundidad computacional, y cada capa construye latentes Stage compactos a partir del estado oculto actual. En lugar de mantener una caché KV independiente por capa, cada capa suma las claves y valores de la Base y del Stage antes de aplicar una única softmax causal. La Base reutiliza la tabla de embeddings de tokens existente. La configuración pública fija rank de Base 864, rank de Stage 216 por capa, 32 dimensiones posicionales y 4.096 tokens de contexto, con historial completo y 18 capas físicas con 1 recursión.

El entrenamiento se realiza sobre FineWeb-Edu con atención causal empaquetada por documento y reseteos de posición. El endpoint de la serie procesa 20.000.014.336 posiciones en 38.147 actualizaciones, con decaimiento final WSD. Este checkpoint reanuda el entrenamiento desde la fase estable de la ejecución anterior, antes de su decaimiento de learning rate. En el paper se reporta un almacenamiento lógico persistente de KV en BF16 de 10.656 B/token a contexto de 4K, lo que constituye la innovación principal frente a transformers que escalan linealmente con la profundidad.

## Capacidades

- Generación de texto autoregresiva (next-token completion), sin ajuste de instrucciones.
- Modelado de lenguaje con atención causal completa sobre el historial hasta 4.096 tokens.
- Razonamiento básico de secuencia y tareas zero-shot medidas en el paper (CS9 y NIAH6).
- Recuperación de agujas en contexto (RULER NIAH a 4K) evaluada en el paper.
- No dispone de tool calling, function calling ni soporte de agentes documentado.
- No dispone de modo thinking ni capacidades de visión o audio.
- Capacidades multilingües: no documentadas; el vocabulario es GPT-2 y el corpus es FineWeb-Edu.

## Casos de uso

- Evaluación de investigaciones sobre atención eficiente: permite reproducir la comparación de consumo KV y NLL frente a transformers convencionales con el código de referencia del repositorio.
- Prototipado de modelos de lenguaje en CPU: el bundle safetensors se carga con PyTorch y tiktoken, y el comando tala-complete permite generar tokens en CPU sin GPU.
- Generación de texto corto en entornos con memoria limitada: los 10.656 B/token en BF16 a 4K reducen el coste de contexto frente a modelos de tamaño comparable con caché KV por capa.
- Recuperación de información en contexto hasta 4.096 tokens: validada con NIAH6; útil para pruebas de ingestión de documentos cortos.
- Investigación de arquitecturas con latentes compartidos: el resolved_config.json permite replicar exactamente la receta de entrenamiento y modificar ranks o dimensiones posicionales.
- Educación y benchmarking de modelos base: sirve como punto de partida de ajuste fino supervisado, ya que es un LM base con vocabulario GPT-2 estándar.
- Evaluación de reproducibilidad: el manifiesto y el SHA-256 permiten verificar la integridad de los pesos en pipelines de CI.

## Benchmarks y rendimiento

Resultados publicados en las Tablas 15–17 del paper (CS9 es la media de nueve tareas zero-shot; NIAH6 es la media de seis tareas RULER de recuperación a 4K):

| Modelo | KV BF16 B/token | EFLOPs de entrenamiento | NLL de validación | CS9 % | NIAH6 % |
|---|---:|---:|---:|---:|---:|
| TALA non-loop | 10.656 | 60 | 2,582 | 48,19 | 75,81 |

No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM de inferencia: los pesos en FP32 ocupan aproximadamente 1,82 GB (1.821.008.288 bytes); en BF16 serían aproximadamente 0,91 GB. La caché KV lógica en BF16 asciende a 10.656 B/token (unos 43,6 MB a 4.096 tokens).
- GPU recomendadas: no se han publicado recomendaciones específicas en la información disponible. Por tamaño, cabe en cualquier GPU consumer con 2 GB o más de VRAM (por ejemplo, RTX 3050 6 GB, RTX 3060, RTX 4060).
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM en FP32 y 1 GB en BF16.
- Opciones de despliegue: el autor solo proporciona un adaptador de CPU en Python (PyTorch 2.10.0, safetensors 0.8.0, tiktoken 0.14.0, Python 3.12.14) mediante tala-complete; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La referencia de CPU recalcula el prefijo completo en cada paso, por lo que el coste crece de forma cuadrática con la longitud generada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| TALA non-loop (este) | 455.245.200 | 4.096 | Apache 2.0 | Hugging Face (safetensors) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (transformers con latentes compartidos o modelos base de ~450M parámetros) con datos verificables para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no sigue instrucciones ni mantiene diálogo sin ajuste fino posterior.
- Riesgo de alucinación inherente a un LM base entrenado únicamente con predicción del siguiente token sobre FineWeb-Edu.
- Contexto máximo de 4.096 tokens: no admite historiales más largos sin reentrenamiento o extrapolación no documentada.
- Idiomas no documentados; el vocabulario GPT-2 y el corpus FineWeb-Edu están orientados mayoritariamente al inglés, con cobertura limitada en castellano.
- No hay datos de sesgo, toxicidad o evaluación de seguridad publicados en la información disponible.
- La implementación de referencia en CPU recalcula el prefijo completo en cada paso, lo que penaliza la generación larga; no se documentan kernels optimizados (FlashAttention, SDPA) ni decodificación especulativa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantías de rendimiento en producción.
- Las métricas CS9 y NIAH6 provienen del paper; el checkpoint de este repositorio coincide con la configuración resuelta reportada, pero no se detalla un benchmark independiente sobre estos pesos más allá de las pruebas de humo del bundle.
- Las etiquetas think no aparecen en la model card; no existe modo de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zdh2026/TALA-NonLoop-450M-20B
- Colección de checkpoints públicos: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints
- Índice por tabla del paper: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints/blob/main/INDEX.md
- Configuración de modelos: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints/blob/main/SETTINGS.md
- Inicio rápido en CPU: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints#run-a-real-checkpoint-on-cpu
- Colección de modelos TALA: https://huggingface.co/collections/zdh2026/tala-research-models
- Paper: https://arxiv.org/abs/2611.39694
- Página del proyecto: https://ddshif.github.io/TALA/
- Código: https://github.com/ddshif/TALA
- Guía de I/O del modelo: https://github.com/ddshif/TALA/blob/main/docs/model_io.md
- Guía de evaluación: https://github.com/ddshif/TALA/blob/main/docs/evaluation.md
- Configuración resuelta: https://github.com/ddshif/TALA/blob/main/configs/paper/nonloop/continuations/resolved/01_tala_20b.json
- Resultados v1: https://github.com/ddshif/TALA/tree/main/reproducibility/v1
