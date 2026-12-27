# YNSScarSaiyan/goku-weights

## Resumen

Goku (`YNSScarSaiyan/goku-weights`) es un modelo de lenguaje basado en un transformer decoder-only con 213.156.864 parámetros (aproximadamente 213 M), desarrollado por el usuario YNSScarSaiyan bajo la marca "saiyan-corp". Se presenta como un modelo de tipo llama-like con atención de consultas agrupadas (GQA), 16 capas, dimensión de 1024 y una ventana de contexto muy limitada de 512 tokens. El modelo está orientado a una línea de trabajo experimental de SFT (ajuste supervisado) y mid-training sobre corpus enciclopédicos, matemáticos y de código.

La relevancia de este checkpoint radica en su trazabilidad: la model card documenta hashes de verificación y etapas intermedias de entrenamiento (base, SFT limpio, mid-train en Intel Arc A750 y continuidad en Colab A100), lo que convierte al repositorio en un registro reproducible de un pipeline de entrenamiento de bajo presupuesto. No obstante, su tamaño reducido, su contexto de 512 tokens y la ausencia de datos publicados de evaluación externa lo sitúan como un artefacto experimental más que como una alternativa lista para producción.

El repositorio ocupa 45,2 GB a pesar de sus ~213 M de parámetros, lo que sugiere la presencia de múltiples checkpoints o artefactos auxiliares (no detallados en la información disponible). La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo llama-like, con GQA (16 queries / 4 KV), head_dim=64, RoPE theta=10000, RMSNorm y embeddings compartidos |
| Parámetros totales | 213.156.864 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_seq_len) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 45,2 GB) |

Datos adicionales: 16 capas, dim=1024, hidden_dim=2816, tokenizador `bulma_sp.model` con vocabulario de 32.000 tokens, BOS=2, EOS=3.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 16 capas con dimensión oculta de 1024 y FFN de 2816, que utiliza atención de consultas agrupadas (`16Q/4KV`, `head_dim=64`) para reducir el coste de memoria de la caché KV. Aplica RoPE con theta=10000, normalización RMSNorm y embeddings compartidos entre entrada y salida, con un vocabulario de 32.000 tokens definido por el tokenizador `bulma_sp.model`. La longitud máxima de secuencia es de 512 tokens.

El entrenamiento se documenta por etapas verificables mediante hashes SHA-256. La base corresponde al checkpoint `step151500`. Posteriormente se realizó un SFT limpio en época 1 (`step163500`) con 57.460 pares limpios de un solo turno en una Intel Arc A750, con `midtrain_val PPL` de 85,70 y `SFT val1000 PPL` de 17,83. A continuación se ejecutó un mid-train enciclopédico en Arc A750 (`step06000`, 49,15 M tokens) que llevó la perplejidad de 85,70 a 28,51 (29,34 en la validación completa de 2.017.280 tokens), preservando la capa 15 con `PR=1,48`, `norm=3551` y ratios `wo/w2 s1` de 46,14x/39,71x. La etapa más reciente documentada es un mid-train por streaming en Colab A100 con doble fuente (enciclopédico, libros de texto, matemáticas y código) con LR diferencial de 0,25x para mantener estable la capa 15. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de texto continuada en un contexto reducido (512 tokens).
- Razonamiento y matematización básica: el pipeline de mid-training incluye corpus matemáticos, aunque no se aportan evaluaciones que cuantifiquen esta capacidad.
- Generación de código: el corpus de mid-training incluye fuentes de código, sin métricas publicadas (tipo HumanEval o MBPP).
- Conocimiento enciclopédico/textbook reforzado mediante mid-training (perplejidad de validación reducida de 85,70 a 28,51).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible (idiomas soportados no especificados).
- No se documenta modo de razonamiento explícito (etiquetas think), visión, audio ni capacidades multimodales.

## Casos de uso

- Experimentos de reproducción de pipelines de entrenamiento: los hashes SHA-256 y las métricas por etapa permiten replicar el flujo SFT + mid-training con presupuesto reducido (Arc A750 + A100) y estudiar la estabilidad de la capa 15.
- Investigación sobre mid-training con corpus mixtos: usar el checkpoint como punto de partida para estudiar el efecto de datos enciclopédicos y de código en un modelo de 213 M y contexto de 512 tokens.
- Generación de texto corto y tareas de completado: con 512 tokens de contexto, el modelo es adecuado para autocompletado de frases, clasificación ligera o etiquetado si se le da un prompt muy compacto.
- Evaluación de técnicas de cuantización sobre modelos pequeños: al ser un modelo de ~213 M, puede ejecutarse en GPUs consumer y utilizarse como banco de pruebas para cuantización, decodificación y throughput.
- Docencia sobre SFT y perplejidad: el repositorio documenta PPL en validación (17,83 tras SFT; 28,51 tras mid-train) y ratios de pesos, útil para enseñar métricas de salud de modelo.
- Prototipado de asistentes con contexto corto: únicamente si se limita la interacción a una o dos respuestas de 512 tokens y se asume la falta de evaluación externa en calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos cuantitativos reportados son las perplejidades del entrenamiento (`midtrain_val PPL = 85,70` y `SFT val1000 PPL = 17,83`, y tras mid-train `28,51` y `29,34` en la validación completa) y las verificaciones de la capa 15 (`PR=1,48`, `norm=3551`, `wo/w2 s1=46,14x/39,71x`).

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 los pesos ocupan ~0,85 GB (213 M × 4 bytes) más ~0,4 GB de activaciones y caché KV (contexto 512, GQA 4 KV, 16 capas); en fp16 ~0,43 GB de pesos. La cuantización no está documentada, pero a 8 bits el modelo cabría en ~0,2 GB.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060, RTX 4090). También es viable en CPU en la mayoría de portátiles.
- En consumer GPU: sí, con amplio margen; el propio autor entrenó con una Intel Arc A750.
- Opciones de despliegue: la información disponible no documenta runners concretos (no se confirma conversión a GGUF, vLLM, llama.cpp, Ollama ni TGI). Dado el formato no especificado, sería necesario verificar la disponibilidad de pesos en safetensors antes de elegir un motor de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Evaluaciones publicadas | Disponibilidad |
|---|---|---|---|---|---|
| Goku (`YNSScarSaiyan/goku-weights`) | 213 M | 512 | Apache 2.0 | Solo PPL de entrenamiento | 0 descargas, 1 like |
| Alternativas comparables de ~200 M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se hayan en la información disponible modelos comparables de forma directa; la comparativa con alternativas de la misma categoría (transformer decoder-only de ~200 M) no puede establecerse con datos en este momento.

## Limitaciones y advertencias

- Contexto limitado a 512 tokens: no apto para conversaciones largas, RAG con pasajes extensos ni procesamiento de documentos.
- Ausencia total de evaluaciones de benchmarks: no es posible estimar su calidad frente a modelos de referencia.
- Riesgo de alucinación elevado: 213 M de parámetros y ausencia de RLHF/DPO documentados; no debería usarse en producción sin validación humana.
- Sesgos: no se documenta la composición detallada ni las fuentes exactas del corpus más allá de indicar "enciclopédico, libros de texto, matemáticas y código"; se recomienda asumir sesgos típicos de corpus web.
- Idiomas soportados no especificados: no se garantiza coherencia en castellano ni en idiomas distintos del inglés.
- Repositorio de 45,2 GB para un modelo de 213 M: parece contener múltiples checkpoints o artefactos auxiliares; verificar qué se descarga antes de integrarlo.
- Número de descargas 0 y 1 like en el momento de la ficha: adopción prácticamente nula, sin revisión comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero la falta de formatos de pesos documentados puede complicar la integración en stacks estándar.
- No se documentan mecanismos de seguridad, filtros de contenido ni estándares de moderación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/YNSScarSaiyan/goku-weights
- Paper, blog o demo asociados: no disponible en la información proporcionada.
