# strangelab/byline-9b-humanizer

## Resumen

Byline-9B Humanizer es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-9B desarrollado por Strange Lab (strangelab), orientado a reescribir texto en inglés para eliminar el llamado "slop" o estilo de IA y producir prosa más natural y humana. Su tarea principal es convertir notas o borradores en párrafos, así como humanizar textos generados por IA en contextos de no ficción: explicaciones científicas, resúmenes de noticias, ensayos y documentación técnica.

El modelo hereda la arquitectura y el tokenizador de Qwen3.5-9B, con 8.953.803.264 parámetros (aproximadamente 8,95B), y se distribuye bajo licencia Apache 2.0. La variante principal está en safetensors (repo de 17,9 GB), pero el autor ofrece también versiones GGUF cuantizadas Q4_K_M (5,68 GB) y Q8_0 (9,53 GB) para ejecución local con llama.cpp, Ollama y LM Studio.

Su relevancia actual radica en que ofrece una alternativa específica para una tarea muy demandada —el "humanizado" de texto— con evidencia comparativa publicada por el autor frente a modelos similares como Cadence-9B, Smaug-Humanizer 12B y el propio Qwen3.5-9B base, aunque con la advertencia de que la fidelidad factual se degrada respecto al modelo base cuando se procesan textos densos o largos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B, tipo `qwen3_5_text`; detalles de capas y atención no disponibles en la información proporcionada) |
| Parámetros totales | 8.953.803.264 (~8,95B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (5,68 GB) y Q8_0 (9,53 GB); pesos completos en BF16/safetensors |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio auxiliar |

## Arquitectura y entrenamiento

Byline-9B es un ajuste fino supervisado del modelo Qwen3.5-9B de la familia Qwen3.5, con 8,95B de parámetros. La información disponible no detalla el número de tokens de entrenamiento ni la composición del dataset de ajuste, aunque el autor hace referencia a tareas de reescritura de notas a prosa y de estilo, evaluadas sobre un conjunto propio denominado `strangelab-byline-paired-writing` con 93 IDs emparejados por oponente.

El autor indica que las comparaciones se realizaron a BF16 en ambas órdenes de presentación con un juez de IA ciego, separando además las métricas de calidad de escritura y de fidelidad factual. No se documentan innovaciones técnicas de arquitectura (decodificación especulativa, atención lineal, etc.) ni métodos de optimización como RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto en inglés orientada a reescritura y humanización de prosa.
- Conversión de notas o viñetas a párrafos ("notes-to-prose").
- Reescribe borradores generados por IA para reducir patrones estilísticos artificiales ("anti-slop").
- Estilo de transferencia y parafraseado aplicado a escritura técnica, científica y periodística.
- Escritura asistida para documentos de no ficción: ensayos, briefings de noticias y explicaciones.
- Preservación de hechos como objetivo declarado, aunque con limitaciones medibles frente al modelo base.
- Compatible con endpoints y despliegue vía `transformers` y `vllm` (según las etiquetas del repositorio).
- No se documentan capacidades de visión, audio, tool calling, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Humanización de contenido generado por IA antes de publicación: reescribir borradores automáticos para reducir el estilo reconocible de IA en blogs, newsletters y artículos de no ficción.
- Redacción de explicaciones científicas a partir de notas: convertir esquemas o apuntes técnicos en párrafos legibles para divulgación científica.
- Resúmenes de prensa y briefings: transformar notas estructuradas en párrafos de estilo periodístico, como se muestra en el ejemplo del modelo con noticias de entretenimiento.
- Edición estilística de documentación técnica: pulir textos con cadencia artificial en manuales o guías, manteniendo terminología y estructura.
- Preparación de ensayos y textos académicos: reescribir borradores con estilo más natural, con revisión posterior de datos y citas.
- Integración local con ollama o llama.cpp: despliegue en estaciones de trabajo para flujos de edición sin conexión usando las versiones GGUF Q4_K_M o Q8_0.
- Pipelines editoriales asistidos por vLLM: servir el modelo por API en un sistema de edición que reciba notas o borradores y devuelva prosa reescrita.

## Benchmarks y rendimiento

El autor publica resultados de juicios ciegos con un juez de IA en ambas órdenes sobre 93 tareas emparejadas (`strangelab-byline-paired-writing`) a BF16. Todos los datos son declarados por el autor (no verificados externamente).

| Comparación (BF16, ambas órdenes) | Victorias de Byline | Derrotas | Empates | Desacuerdos de orden |
|---|---|---|---|---|
| vs Cadence-9B | 77 | 12 | 0 | 4 |
| vs Smaug-Humanizer 12B | 88 | 4 | 0 | 1 |
| vs Qwen3.5-9B base | 69 | 15 | 0 | 9 |

| Fidelidad factual vs Qwen3.5-9B base | Resultado |
|---|---|
| Victorias de Byline | 31 |
| Derrotas | 46 |
| Empates | 10 |
| Desacuerdos de orden | 6 |

Además, en 16 tareas de notas a prosa retenidas (held-out), las comparaciones ciegas favorecieron a Byline frente a Cadence-9B en las 16. No se publican resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: las versiones GGUF Q4_K_M (5,68 GB) y Q8_0 (9,53 GB) permiten inferencia local; los pesos completos en BF16 (repo de 17,9 GB) requieren sustancialmente más memoria, con cifras exactas no disponibles.
- GPU recomendadas: no especificadas por el autor; dado el tamaño (~9B), corresponde al rango de GPUs con al menos 8–12 GB de VRAM para cuantizaciones bajas y GPUs de clase profesional (A100, H100) para BF16, aunque estos datos no están disponibles en la información proporcionada.
- Consumer GPU: cabe en GPUs de consumo modernas con cuantización Q4_K_M o Q8_0, pero no se detallan modelos concretos.
- Opciones de despliegue: `transformers`, `vllm`, `llama.cpp`, `Ollama` y `LM Studio` (las tres últimas mediante los GGUF del repo `strangelab/byline-9b-humanizer-GGUF`).
- Latencia y throughput: no disponibles.
- La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints estándar, pero no se aportan cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado vs Byline (juez ciego, 93 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| byline-9b-humanizer | 8,95B | No disponible | — | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Cadence-9B | 9B (según nombre) | No disponible | Byline 77 / Cadence 12 / 4 desacuerdos | No disponible | Referenciado por el autor |
| Smaug-Humanizer 12B | 12B | No disponible | Byline 88 / Smaug 4 / 1 desacuerdo | No disponible | Referenciado por el autor |
| Qwen3.5-9B base | ~9B | No disponible | Byline 69 / Qwen 15 / 9 desacuerdos (escritura); Qwen 46 / Byline 31 en fidelidad factual | No disponible en la información | Hugging Face (Qwen/Qwen3.5-9B) |
| Stet-9B | 9B (según nombre) | No disponible | No evaluado | No disponible | Hugging Face (strangelab/stet-9b) |

## Limitaciones y advertencias

- Fidelidad factual: frente al Qwen3.5-9B base, Byline pierde en fidelidad factual (46 derrotas frente a 31 victorias, con 10 empates). El autor recomienda verificar nombres, cifras y matices contra la fuente, especialmente en pasajes densos o borradores largos.
- Riesgo de alucinación: los ejemplos de la model card muestran que modelos rivales inventan contenido; en Byline el autor advierte de posibles cambios de hechos, por lo que no debe usarse sin revisión en contextos donde la exactitud sea crítica.
- Idioma: soporta únicamente inglés; no se garantiza calidad en castellano u otros idiomas.
- Contexto: no se documenta la longitud de contexto, lo que dificulta planificar borradores extensos.
- Benchmarks no verificados: todas las métricas son declaraciones del autor (`verified: false`), con un juez de IA y un conjunto de evaluación propio, sin resultados en benchmarks estándar.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B, cuya licencia no aparece detallada en la información proporcionada.
- Producción: la ausencia de datos de latencia, throughput y contexto limita el dimensionamiento de infraestructura; la humanización puede alterar matices de estilo o terminología técnica.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/strangelab/byline-9b-humanizer
- GGUF (Q4_K_M y Q8_0): https://huggingface.co/strangelab/byline-9b-humanizer-GGUF
- Modelo relacionado Stet-9B: https://huggingface.co/strangelab/stet-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- README con mediciones y limitaciones: https://huggingface.co/strangelab/byline-9b-humanizer/blob/e1cf3caf145b3d26da300cb03098de0d78bfda80/README.md
