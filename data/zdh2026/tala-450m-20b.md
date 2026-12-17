# zdh2026/TALA-450M-20B

## Resumen

TALA (full-history, looped) es un modelo de lenguaje base de tipo next-token completion desarrollado por el equipo de investigación de Dehong Zheng y colaboradores, publicado en el artículo arXiv:2611.39694 "Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents". El checkpoint subido por el usuario zdh2026 corresponde a la variante looped del modelo, con 445.937.312 parámetros únicos y una arquitectura que comparte un Base derivado de tokens a lo largo de la profundidad computacional y construye latentes compactos de Stage a partir del estado oculto actual.

El modelo se entrenó sobre FineWeb-Edu con atención causal empaquetada y reseteos de posición, procesando 20.000.014.336 posiciones a lo largo de 38.147 actualizaciones con decaimiento WSD final. Cuenta con 18 capas físicas y 4 recursiones, un contexto de 4.096 tokens y un vocabulario GPT-2 de 50.257 tokens. Su relevancia radica en que propone una solución al cuello de botella de la caché KV en transformers con bucle (looped), reduciendo el almacenamiento persistente de KV en BF16 a 27.904 B/token a 4K de contexto.

La ficha se basa en la información disponible en la model card y en el artículo citado; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped), 18 capas físicas y 4 recursiones, con Base compartido derivado de tokens y latentes Stage compactos |
| Parámetros totales | 445.937.312 únicos (Base 704; Stage 176 por ejecución) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | No disponible (el export contiene 257 tensores FP32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 1.783.777.192 bytes) |

## Arquitectura y entrenamiento

TALA comparte un Base derivado de tokens a través de la profundidad computacional y construye latentes Stage compactos a partir del estado oculto actual. Cada capa suma las claves y valores de contenido de Base y Stage antes de una única softmax causal. El Base reutiliza la tabla de embeddings de tokens existente. La arquitectura pública especifica 445.937.312 parámetros únicos, con Base 704 y Stage 176 por ejecución, proyecciones Stage atadas entre recursiones, 32 dimensiones posicionales, contexto de 4.096 tokens y vocabulario GPT-2 de 50.257 tokens. El modelo utiliza historial completo (full history).

El entrenamiento se realizó sobre FineWeb-Edu con atención causal empaquetada por documentos y reseteos de posición, procesando 20.000.014.336 posiciones en 38.147 actualizaciones y aplicando un decaimiento WSD final. La innovación técnica destacable es la reducción del almacenamiento persistente de KV en BF16 a 27.904 B/token a 4K de contexto, lo que aborda el cuello de botella de la caché KV en transformers con bucle. El coste de entrenamiento reportado es de 213.561 EFLOPs.

## Capacidades

- Generación de texto mediante next-token completion (modelo base, no instruido).
- Razonamiento y evaluación zero-shot en tareas downstream (CS9, media de nueve tareas zero-shot incluyendo variantes LAMBADA y MMLU continuation).
- Recuperación de agujas en contexto largo (NIAH6, media de seis tareas RULER a 4K).
- Capacidad multilingüe: no disponible.
- Soporte de tool calling / function calling: no disponible (modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades especiales: arquitectura looped con Base compartido y latentes Stage; no se reportan modos de pensamiento, visión ni audio.

## Casos de uso

- Investigación en arquitecturas looped: el modelo sirve como referencia reproducible para estudiar transformers con bucle y latentes compartidos, gracias a que el bundle incluye configuración resuelta y manifiesto de release.
- Evaluación de eficiencia de caché KV: útil para validar técnicas que reducen el almacenamiento KV persistente (27.904 B/token en BF16 a 4K) en escenarios de contexto largo.
- Experimentos de recuperación en contexto (needle retrieval): adecuado para reproducir las tareas NIAH6/RULER a 4K y comparar con otros modelos de tamaño similar.
- Fine-tuning sobre dominio específico: al ser un modelo base con licencia Apache 2.0 y 445M de parámetros, es viable ajustarlo en hardware modesto para tareas de continuación de texto.
- Prototipado de pipelines de generación con GPT-2 encoding: el uso de tiktoken con vocabulario 50.257 y end-of-text ID 50.256 facilita la integración con herramientas existentes del ecosistema GPT-2.
- Docencia y divulgación: modelo pequeño y verificable (SHA-256 público, carga estricta en CPU) para explicar conceptos de arquitecturas con bucle y compartición de latentes.

## Benchmarks y rendimiento

Resultados publicados en las Tablas 2 y 6 del artículo (CS9 es la media de nueve tareas zero-shot; NIAH6 es la media de seis tareas RULER a 4K):

| Modelo | KV BF16 B/token | EFLOPs de entrenamiento | Validation NLL | CS9 % | NIAH6 % |
|---|---:|---:|---:|---:|---:|
| TALA | 27.904 | 213.561 | 2.511 | 51.31 | 80.74 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estas mismas métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el export contiene 257 tensores FP32 y el archivo de pesos ocupa 1,783.777.192 bytes (aproximadamente 1,8 GB); en FP32 el modelo requiere del orden de 1,8 GB solo para pesos, más el almacenamiento KV (27.904 B/token en BF16 a 4K de contexto, aproximadamente 114 MB para 4.096 tokens).
- GPU recomendadas: no disponible; el modelo se validó con carga estricta en CPU y generación de ocho tokens en CPU.
- Cabe en GPU consumer: sí, por tamaño (445M de parámetros), aunque no se especifican modelos concretos.
- Opciones de despliegue: el repositorio oficial proporciona el comando `tala-complete` vía paquete `tala[release]` instalado desde GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la referencia CPU recalcula el prefijo completo en cada paso.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas directas con modelos de la misma categoría. Como referencia de categoría (modelos base de ~400-500M de parámetros con contexto de 4K), no se dispone de datos de rendimiento de alternativas en las métricas CS9 y NIAH6 dentro de la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TALA (looped) | 445.937.312 | 4.096 | Apache 2.0 | Hugging Face y GitHub |
| Alternativas de ~400-500M | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base de next-token completion, no instruido; no se debe esperar comportamiento de asistente ni seguimiento de instrucciones.
- Sesgos conocidos: no disponible; el entrenamiento sobre FineWeb-Edu puede heredar sesgos del corpus web, pero no se documentan análisis específicos.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje base; no se reportan mitigaciones.
- Limitaciones de contexto: ventana de 4.096 tokens; no se documenta soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y avisos correspondientes.
- Caveats para producción: la referencia CPU recalcula el prefijo completo en cada paso, lo que implica latencia elevada; no se documentan kernels optimizados para GPU ni integraciones con servidores de inferencia estándar.
- El checkpoint se publica como export model-only con verificación SHA-256 y pruebas de humo; no se incluye pipeline de Hugging Face (`pipeline: no disponible`).

## Enlaces

- Hugging Face: https://huggingface.co/zdh2026/TALA-450M-20B
- Colección de modelos: https://huggingface.co/collections/zdh2026/tala-research-models
- Artículo: https://arxiv.org/abs/2611.39694
- Página del proyecto: https://ddshif.github.io/TALA/
- Código: https://github.com/ddshif/TALA
- Guía de I/O del modelo: https://github.com/ddshif/TALA/blob/main/docs/model_io.md
- Guía de evaluación: https://github.com/ddshif/TALA/blob/main/docs/evaluation.md
- Configuración resuelta: https://github.com/ddshif/TALA/blob/main/configs/paper/fixed_depth/resolved/tala_l18_20b.json
- Resultados v1: https://github.com/ddshif/TALA/tree/main/reproducibility/v1
