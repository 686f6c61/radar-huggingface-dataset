# zbrek/wildai-qwen3-0.6b

## Resumen

`zbrek/wildai-qwen3-0.6b` es un detector de texto generado por IA, publicado por el usuario zbrek, obtenido mediante fine-tuning del modelo base `Qwen/Qwen3-0.6B` sobre el conjunto de datos WildAI de Pangram (subconjunto binario IA frente a humano, 1,35 millones de documentos). La tarea declarada en el Hub es `text-classification`, y el propósito del modelo es emitir una predicción binaria que distinga contenido escrito por humanos de contenido generado automáticamente.

El modelo cuenta con 596.051.968 parámetros en pesos completos (aproximadamente 0,6 mil millones), un tamaño de repositorio de 1,2 GB y un formato de pesos `safetensors`. Sus pesos completos en `float32`/`bfloat16` ocupan un espacio reducido, lo que lo hace viable en GPU de consumo y en despliegues de baja latencia. La model card declara una precisión del 99,59 % y un AUROC de 0,99991 sobre una validación equilibrada de 10.000 documentos no vistos de WildAI, y un AUROC de 0,9238 en el conjunto Clean RAID de evaluación fuera de distribución.

Su relevancia radica en que combina un modelo de lenguaje pequeño con una tarea de detección de IA evaluada tanto dentro de distribución como en generalización cero-disparo sobre dominios y generadores no vistos, una limitación histórica de los detectores basados en clasificadores ligeros.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3-0.6B; cabeza de clasificación de secuencia para `text-classification` |
| Parametros totales | 596.051.968 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | No especificada en la model card; el ejemplo de uso trunca a `max_length=1024` |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-0.6B`, un transformer decoder-only de la familia Qwen3 con aproximadamente 596 millones de parámetros, al que se ha añadido una cabeza de clasificación para la tarea binaria de detección de texto IA. La model card no detalla la configuración de capas, dimensiones ocultas ni el mecanismo de atención, por lo que esos datos concretos no están disponibles en la información proporcionada.

El entrenamiento se realizó sobre el conjunto `pangram/WildAI`, en su subconjunto binario IA frente a humano, que comprende 1,35 millones de documentos según la model card. No se documentan el número exacto de tokens, la composición detallada del dataset, ni si se emplearon técnicas de optimización por preferencias como RLHF o DPO. La evaluación publicada incluye dos escenarios: validación WildAI con 10.000 documentos equilibrados no vistos y Clean RAID con 4.800 documentos cero-disparo fuera de distribución, abarcando 8 dominios y 12 modelos generadores.

## Capacidades

- Clasificación binaria de texto para detección de contenido generado por IA frente a contenido humano.
- Inferencia directa mediante `transformers.pipeline("text-classification", ...)` con truncado a `max_length=1024`.
- Compatibilidad con Text Embeddings Inference (`text-embeddings-inference`) y con endpoints compatibles según las etiquetas del Hub.
- Evaluación documentada de generalización cero-disparo sobre 8 dominios (reseñas, resúmenes, libros, recetas, poesía, noticias, wiki y Reddit).
- Evaluación documentada de generalización frente a 12 generadores distintos, incluyendo ChatGPT, GPT-4, LLaMA-Chat, Mistral-Chat, MPT-Chat, Cohere-Chat, GPT-3, Cohere, GPT-2, Mistral base y MPT base.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes: el modelo está orientado exclusivamente a clasificación.

## Casos de uso

- Moderación de contenido en plataformas editoriales: filtrar envíos de usuarios y marcar como sospechosos aquellos textos clasificados como generados por IA, usando el umbral de decisión ajustado al coste de falsos positivos mediante las métricas TPR a FPR fijo (TPR@1%FPR = 99,86 % en WildAI).
- Verificación en flujos académicos y revisión de trabajos: pasar resúmenes, reseñas y abstracts por el clasificador para detectar posible generación automática, con especial utilidad en los dominios donde Clean RAID muestra mayor AUROC (reseñas 0,9505; abstracts 0,9379; libros 0,9337).
- Detección en contenidos de noticias y publicaciones: evaluar cuerpos de noticias y artículos de wiki, dominios donde el modelo mantiene AUROC por encima de 0,90 fuera de distribución.
- Control de calidad en pipelines de contenidos generados: como segunda capa de verificación cuando se requiere confirmar que un texto marcado como humano no procede de un modelo, con detección destacada frente a ChatGPT (TPR@0,5 = 99,25 %) y GPT-4 (98,00 %).
- Investigación sobre detectores de IA: servir como referencia de 0,6 B parámetros para comparar estrategias de fine-tuning y evaluar degradación fuera de distribución usando Clean RAID como banco de pruebas reproducible.
- Monitorización en foros y comunidades: analizar comentarios y textos de tipo Reddit, dominio con AUROC de 0,8959 y TPR@5%FPR de 76,91 %, para señalizar cuentas sospechosas de automatización.

## Benchmarks y rendimiento

| Benchmark | Accuracy | AUROC | TPR@5%FPR | TPR@1%FPR |
|---|---:|---:|---:|---:|
| WildAI Val (10.000 documentos equilibrados no vistos) | 99,59 % | 0,99991 | 100,00 % | 99,86 % |
| Clean RAID (4.800 cero-disparo OOD, 8 dominios × 12 modelos) | 66,27 % | 0,9238 | 75,93 % | 68,50 % |

Clean RAID por dominio:

| Dominio | AUROC | TPR@5%FPR | TPR@1%FPR | FPR humano (@0,5) |
|---|---:|---:|---:|---:|
| Reviews | 0,9505 | 80,91 % | 77,64 % | 0,00 % |
| Abstracts | 0,9379 | 82,18 % | 68,73 % | 0,00 % |
| Books | 0,9337 | 80,91 % | 75,45 % | 0,00 % |
| Recipes | 0,9312 | 77,82 % | 67,45 % | 0,00 % |
| Poetry | 0,9191 | 70,91 % | 60,91 % | 2,00 % |
| News | 0,9151 | 66,91 % | 59,82 % | 0,00 % |
| Wiki | 0,9073 | 76,91 % | 69,09 % | 0,00 % |
| Reddit | 0,8959 | 76,91 % | 61,82 % | 2,00 % |

Clean RAID por modelo generador:

| Generador | TPR@5%FPR | TPR@0,5 |
|---|---:|---:|
| chatgpt | 100,00 % | 99,25 % |
| gpt4 | 99,75 % | 98,00 % |
| llama-chat | 99,50 % | 98,50 % |
| mistral-chat | 98,25 % | 95,25 % |
| mpt-chat | 93,50 % | 87,25 % |
| cohere-chat | 82,75 % | 62,00 % |
| gpt3 | 76,75 % | 48,50 % |
| cohere | 50,25 % | 24,50 % |
| gpt2 | 47,75 % | 36,25 % |
| mistral (base) | 44,00 % | 24,50 % |
| mpt (base) | 43,25 % | 21,75 % |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,2-2,5 GB con pesos en `float16`/`bfloat16` (596 M de parámetros, ~1,2 GB de pesos más tensores de activación); aproximadamente 2,5-3 GB cargando el checkpoint en `float32`.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en placas de consumo como RTX 3060, RTX 4060, RTX 4090; también en GPUs de centro de datos A10, L4, A100 o H100, aunque estas últimas sobredimensionan ampliamente el modelo.
- Cabe en GPU de consumo: sí, en la práctica totalidad de las GPUs con 4 GB o más de VRAM.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (etiqueta declarada `text-embeddings-inference`), endpoints compatibles del Hub; no se documenta soporte de GGUF/Ollama ni de vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `zbrek/wildai-qwen3-0.6b` | ~596 M | no especificado (uso documentado a 1024 tokens) | Detección de texto IA (clasificación binaria) | apache-2.0 | Hugging Face |
| `Qwen/Qwen3-0.6B` | ~596 M | no especificado en esta ficha | Modelo de lenguaje generativo | Apache 2.0 | Hugging Face |
| Otros detectores de IA basados en clasificadores ligeros | no disponible | no disponible | Detección de texto IA | no disponible | no disponible |

No se dispone de datos veriicados de benchmarks de modelos comparables en la información proporcionada. `Qwen/Qwen3-0.6B` es el modelo base de este fine-tuning, pero no es comparable en tarea: genera texto frente a clasificar texto. No se identifican en la información disponible otros detectores de IA de la misma familia con métricas publicadas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La precisión de 99,59 % y AUROC de 0,99991 proceden de WildAI Val, un conjunto dentro de la distribución de entrenamiento declarada; la generalización fuera de distribución cae a Accuracy de 66,27 % y AUROC de 0,9238 en Clean RAID.
- El rendimiento cae de forma notable frente a generadores antiguos o/base: TPR@5%FPR de 47,75 % con GPT-2, 44,00 % con Mistral base y 43,25 % con MPT base, lo que limita su eficacia ante textos no modernos o no afinados.
- La tasa de falsos positivos humana en Poetry y Reddit alcanza el 2,00 % con umbral 0,5, mayor que el 0,00 % observado en el resto de dominios.
- No se documentan sesgos conocidos, idiomas soportados ni requisitos de contexto; el comportamiento multilingüe no está disponible.
- El truncado a `max_length=1024` implica que textos más largos son evaluados solo hasta ese límite, perdiendo información del resto del documento.
- La detección de IA es intrínsecamente falible y no debe usarse como prueba concluyente de autoría; conviene combinarla con revisión humana y umbrales ajustados a la tasa de falsos positivos aceptable.
- La licencia apache-2.0 permite uso comercial, pero debe cumplirse con la atribución y las condiciones de redistribución; no se indican restricciones adicionales en la información proporcionada.
- El modelo no genera texto ni admite instrucciones; no debe desplegarse como asistente conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/zbrek/wildai-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/pangram/WildAI
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
