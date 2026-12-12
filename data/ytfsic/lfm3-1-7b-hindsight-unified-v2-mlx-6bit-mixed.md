# ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-6bit-mixed

## Resumen

LFM3-1.7B-Hindsight-Unified-v2-MLX-6bit-mixed es una exportación cuantizada en formato MLX de 6 bits mixtos del modelo LFM3-1.7B-Hindsight-Unified-v2, un ajuste fino del modelo base Liquid LFM3 de 1.700 millones de parámetros orientado especificamente a la gestión de memoria de agentes de IA locales a través del framework Hindsight. El modelo resuelve el problema de la memoria a largo plazo en agentes conversacionales: extrae hechos y entidades (Retain), actualiza modelos mentales, consolida memorias y responde preguntas basándose en memorias previas (Reflect), todo ello en local y en inglés y portugués.

La relevancia de esta ficha reside en que se trata de una exportación para Apple Silicon (MLX) que reduce el peso del checkpoint original de 3,458 GB (BF16) a 1,755 GB mediante cuantización mixta: 6 bits para 60 matrices feed-forward interiores y 8 bits para otras 70 matrices grandes. El autor reporta que los pesos reconstruidos coinciden con el token superior del modelo fuente en 257 de 264 posiciones muestreadas, aunque advierte que la coincidencia de tokens no garantiza la calidad de la memoria.

El modelo está pensado para integrarse en el ecosistema Hindsight manteniendo los modelos de embedding, recuperación, reranking y decisión existentes del usuario. No se han publicado datos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; la evaluación del autor se centra en comparaciones de síntesis de memoria contra un modelo frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Liquid LFM3); detalles internos no disponibles |
| Parametros totales | 1.728.801.536 (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit mixto (6 bits para 60 matrices FFN interiores, 8 bits para 70 matrices grandes); existen variantes GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M, MLX-8bit, BF16 y ONNX BF16 |
| Idiomas soportados | Inglés (en), portugués (pt) |
| Licencia | lfm1.0 (licencia Liquid; etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (MLX); también GGUF, BF16 safetensors y ONNX en otros repos |
| Tamano del repo | 1,8 GB |
| Libreria | mlx |
| Modelo base | ytfsic/LFM3-1.7B-Hindsight-Unified-v2 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint LFM3-1.7B-Hindsight-Unified-v2, que a su vez deriva de la familia Liquid LFM3. La información disponible no detalla la arquitectura interna más allá de la referencia a "liquid" en las etiquetas y a un transformer de 1,7B parámetros. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable de esta exportación concreta es la cuantización mixta en MLX: se asignan 6 bits a 60 matrices feed-forward interiores y 8 bits a 70 matrices grandes, logrando un ahorro de 236 MB respecto a la versión MLX-8bit (1,991 GB) con una concordancia de token superior del 97,3% (257/264) en posiciones muestreadas de 22 extractos sintéticos. El autor advierte explícitamente que esta métrica de concordancia no equivale a paridad de calidad en tareas de memoria. El modelo incorpora un modo de razonamiento ("thinking") que debe activarse para respuestas finales de Reflect, ediciones de modelos mentales y cambios de consolidación, y desactivarse para Retain.

## Capacidades

- Extracción de hechos y entidades (Retain) a partir de texto conversacional, con salida JSON estructurada.
- Consolidación de memorias (Consolidation): fusión y depuración de recuerdos almacenados.
- Actualización de modelos mentales (Mental Models) sobre el estado del agente.
- Recuperación y respuesta basada en memorias (Reflect), incluyendo generación de consultas de búsqueda y llamadas a recall.
- Soporte de tool calling / function calling para integración con el framework Hindsight.
- Salida estructurada en JSON con esquemas definidos por el usuario.
- Modo de razonamiento (etiquetas think) activable para tareas de síntesis y consolidación.
- Capacidades bilingües inglés-portugués.
- Diseñado para ejecución local en Apple Silicon (MLX) y en CPU/GPU vía llama.cpp.

## Casos de uso

- Memoria a largo plazo de agentes conversacionales: el modelo actúa como extractor de hechos en cada turno (Retain), guardando qué dijo cada interlocutor y permitiendo recuperar esa información en conversaciones posteriores mediante Reflect.
- Asistente personal local con privacidad: al ejecutarse en Apple Silicon vía MLX, permite mantener memorias del usuario sin enviar datos a la nube, adecuado para diarios, notas o gestión de tareas personales.
- Consolidación periódica de memoria: ejecutar el modelo en modo thinking para fusionar memorias duplicadas o contradictorias y depurar el almacén de recuerdos de un agente de producción.
- Extracción de entidades para bases de conocimiento: generar JSON estructurado con personas, proyectos y fechas a partir de transcripciones, que luego se indexa en un sistema de recuperación existente.
- Actualización de modelos mentales de agentes: mantener un estado resumido del mundo del agente (proyectos, relaciones, preferencias) que se edita tras cada interacción relevante.
- Automatización de atención al cliente bilingüe (inglés-portugués): extraer hechos de conversaciones multi-turno y conservar el contexto del cliente entre sesiones sin reentrenar el modelo.
- Integración en pipelines de agentes con tool calling: el modelo puede invocar funciones de recall y escritura de memoria dentro de un router local, manteniendo los modelos de embedding y reranking existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única evaluación reportada por el autor es una comparación de síntesis de memoria en 200 casos contra un modelo frontera no identificado, usando GGUF Q8_0:

| Evaluación | Resultado |
|---|---|
| Victorias | 105 |
| Empates | 51 |
| Derrotas | 44 |
| Tasa de victoria + empate | 78% |

El autor indica que el modelo fue más fuerte escribiendo consultas de búsqueda y llamando a recall, y más débil acortando respuestas y fusionando memorias. En 24 pruebas estrictas de Retain, Q8_0 superó 20, Q6_K 19, Q5_K_M 18 y Q4_K_M 19. En un cribado corto de 120 casos, Q4_K_M obtuvo 111 frente a 110 de Q8_0, pero falló un caso de atribución de hablante que Q8_0 superó.

## Requisitos de hardware

- VRAM estimada: el checkpoint MLX-6bit-mixed pesa 1,755 GB; la inferencia requiere aproximadamente 2-3 GB de memoria unificada en Apple Silicon, incluyendo overhead de runtime.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y superiores) con Metal; en el ecosistema llama.cpp puede ejecutarse en CPU o GPU convencionales.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; en el mundo NVIDIA, la variante GGUF Q8_0 (1,846 GB) cabe en GPUs con 4 GB o más de VRAM.
- Opciones de despliegue: MLX (mlx 0.32.5, mlx-lm 0.32.2, transformers 5.26.0), llama.cpp, LM Studio, Ollama, Docker, ONNX Runtime en CPU.
- Latencia y throughput: no disponibles en la información proporcionada. El autor recomienda probar primero con `--cpu` y luego con Metal, repitiendo los mismos prompts para comprobar truncamiento y fuga de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Hindsight-Unified-v2-MLX-6bit-mixed | 1,7B | No disponible | lfm1.0 | MLX safetensors | Especializado en memoria de agentes; 1,755 GB |
| LFM3-1.7B-Hindsight-Unified-v2 (BF16) | 1,7B | No disponible | lfm1.0 | safetensors BF16 | Checkpoint fuente; 3,458 GB; mayor fidelidad |
| LFM3-1.7B-Hindsight-Unified-v2-GGUF Q8_0 | 1,7B | No disponible | lfm1.0 | GGUF | 1,846 GB; evaluado en los benchmarks del autor |
| LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit | 1,7B | No disponible | lfm1.0 | MLX safetensors | 1,991 GB; recomendado como primera opción en MLX |

No se dispone de comparación con modelos de memoria de agentes de otros fabricantes (por ejemplo, MemGPT o sistemas basados en embeddings) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización agresiva puede hacer que un modelo pequeño pierda una habilidad específica aunque su JSON siga siendo válido; el autor recomienda verificar atribución de hablante, correcciones y entradas que no deberían producir hechos antes de usar cuantizaciones menores.
- El modelo puede proponer hechos incorrectos en Retain; el autor aconseja revisar los hechos propuestos antes de guardarlos.
- Riesgo de repetición y de fuga de razonamiento (reasoning leakage) en las respuestas; se recomienda repetir prompts y comprobar truncamiento.
- La concordancia de tokens (257/264) no garantiza la calidad de la memoria; no se ha establecido paridad de tareas con Q8.
- Idiomas limitados a inglés y portugués; no se garantiza un rendimiento adecuado en castellano.
- La licencia lfm1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE del repositorio.
- El modelo requiere mantener juntos el código Python de arquitectura y el tokenizador incluidos; el autor recomienda revisar `lfm3_mlx.py` y `run_mlx.py` antes de ejecutarlos.
- No se han publicado datos de benchmarks estándar ni de longitud de contexto, lo que dificulta evaluar su idoneidad para conversaciones muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-6bit-mixed
- Checkpoint fuente: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2
- Variante GGUF: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF
- Variante MLX-8bit: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit
- Variante ONNX BF16: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16
- Colección Hindsight Unified v2: https://huggingface.co/collections/ytfsic/hindsight-unified-v2-6b1da37e09012bdd9f220a5c
- Framework Hindsight: https://github.com/hindsightai/hindsight
- Foro de discusión: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2/discussions
- Guía de despliegue: DEPLOYMENT.md (incluida en el repositorio)
- Ejemplos de peticiones: examples.json (incluido en el repositorio)
- Papers referenciados: arxiv:2612.00514, arxiv:2512.12818
