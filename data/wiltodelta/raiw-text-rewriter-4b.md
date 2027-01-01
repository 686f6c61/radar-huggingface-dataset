# wiltodelta/raiw-text-rewriter-4b

## Resumen

raiw-text-rewriter-4b es un modelo de reescritura de texto centrado en la transferencia de estilo factual (factual style transfer) y la eliminación de marcas de agua de IA, desarrollado por wiltodelta (Victor Kuznetsov). Se presenta como un "humanizador" de textos generados por IA: reescribe borradores manteniendo los hechos, los números y las listas, pero alterando la formulación superficial para que el resultado no sea detectable como texto sintético. El modelo se publica con el apodo "AI Text Humanizer 4B", aunque sus pesos completos declarados en el Hub alcanzan 7.941.100.874 parámetros (8B nominales).

El modelo deriva de `google/gemma-4-E4B-it` mediante fine-tuning y una etapa posterior de DPO (checkpoint interno `gemma4-e4b-v11-2-dpo`). Está orientado a una tarea estrecha —reescritura con preservación estricta de hechos— y se distribuye en 9 idiomas (inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano) con builds cuantizados para Apple Silicon (MLX 4-bit) y GGUF (Q4_K_M, Q8_0) para su uso en equipos con memoria reducida.

Su relevancia práctica reside en que es un ejemplo de modelos de "style transfer factual" evaluados con métricas explícitas de preservación de hechos (NLI bidireccional con mDeBERTa-v3, coincidencia exacta de números y listas) y de probabilidad de detección de IA (Desklib), lo que permite evaluar el equilibrio entre cambio de estilo y fidelidad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `google/gemma-4-E4B-it` (tipo `gemma4`, multimodal image-text-to-text) |
| Parametros totales | 7.941.100.874 (del nombre "4B" no coincide con los metadatos del Hub; el autor lo denomina "4B/compact") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (original), MLX 4-bit (3,94 GiB), GGUF Q4_K_M (4,94 GiB), GGUF Q8_0 (7,43 GiB) |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), MLX, GGUF (con Modelfile para Ollama) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `google/gemma-4-E4B-it`, una arquitectura transformer Gemma 4 con pipeline multimodal (`image-text-to-text`), aunque la tarea de destino es exclusivamente de reescritura de texto. El autor no proporciona en la model card detalles sobre el número de tokens de entrenamiento, la composición del dataset de fine-tuning ni la receta concreta de DPO; únicamente se indica que el checkpoint final es `gemma4-e4b-v11-2-dpo` y que se ha entrenado con preferencias (DPO).

La innovación técnica principal no está en la arquitectura de red, sino en el procedimiento de evaluación y salvaguardas asociados a la tarea: NLI bidireccional con `mDeBERTa-v3` para verificar consistencia semántica, comprobaciones de coincidencia exacta de números y listas (`doc_fact_ok`, `num_exact`, `list_preserved`) y "RAIW guards" para filtrar candidatos que alteran hechos. El modelo se publica junto a un dataset/banco de evaluación (`wiltodelta/ai-text-humanizer-bench`) y utiliza etiquetas think (etiquetas think) internamente para razonamiento, según la model card.

## Capacidades

- Reescritura de texto (text rewriting) manteniendo hechos, cifras y listas.
- Transferencia de estilo factual (factual style transfer) para reducir marcadores estilísticos de texto generado por IA.
- Eliminación de marcas de agua de IA (ai-watermark-removal), orientada a reducir la probabilidad de detección.
- Coincidencia exacta de números y preservación de listas en el texto reescrito (métricas `num_exact`, `list_preserved`).
- Evaluación con NLI bidireccional para comprobar que no se invierte la causa/efecto ni se altera la referencia temporal (ejemplo de la model card: distinguir "necesita revisión" de "la revisión ya se hizo").
- Multilingüe en 9 idiomas: inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano.
- Modo conversacional / generación de texto (`pipeline_tag: text-generation`).
- Capacidades multimodales heredadas de Gemma 4 (`image-text-to-text`), aunque la model card no documenta un uso de visión específico en la tarea de reescritura.
- Soporte de modos de evaluación con "API mode" y guardas RAIW para filtrado de candidatos.

## Casos de uso

- Humanización de borradores generados por IA en publicaciones técnicas: reescribir un texto producido por un LLM manteniendo resultados experimentales, cifras y listas, verificando después con NLI bidireccional que no se han introducido contradicciones.
- Edición editorial asistida en español: dado el soporte de `es`, reescribir textos corporativos o de marketing para reducir el estilo "IA" manteniendo nombres propios, fechas y cantidades; el guard de números evita errores en datos legales o financieros.
- Procesamiento de resúmenes de revisión (reviews) con verosimilitud numérica: por ejemplo, informes en los que un número (como 25%) debe referirse al mismo subconjunto tras la reescritura; el ejemplo de la model card ilustra este caso exacto.
- Despliegue local en Apple Silicon para flujos privados de edición: la versión MLX 4-bit (3,94 GiB) permite ejecutar la reescritura en un Mac con 8 GB de RAM sin enviar el texto a la nube.
- Integración en pipelines de CI/CD de contenido: usar el build GGUF con Ollama (`ollama run wiltodelta/ai-text-humanizer:4b`) como etapa de post-proceso de textos generados antes de publicarlos, con un guard que rechace candidatos si `doc_fact_ok` falla.
- Generación de variantes de texto para A/B testing editorial: producir reescrituras con estilo más natural en varios idiomas (en, es, de, fr, pt) manteniendo métricas de coincidencia exacta.
- Evaluación comparativa de modelos "humanizer": emplear el banco `wiltodelta/ai-text-humanizer-bench` y el leaderboard del autor para medir `0.910` NLI bidireccional y `0.077` de prob. Desklib como referencia frente a otros reescritores.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación 1-shot en 9 idiomas):

| Benchmark / metrica | Resultado | Condiciones |
|---|---|---|
| H2H NLI bidireccional (mDeBERTa-v3) | 0.910 | 28 textos multilingües, modo nativo |
| NLI en idiomas distintos del inglés (Non-EN) | 0.998 | mismo conjunto |
| Coincidencia exacta de números (EN, posts/blogs largos) | 9/12 (75%) | textos reales largos |
| Probabilidad media Desklib de IA | 0.077 | tras reescritura |
| `doc_fact_ok` | 18/18 (100%) | 18 documentos, API mode (0.7/0.9 con guards RAIW) |
| `num_exact` | 18/18 (100%) | mismo modo |
| `list_preserved` | 18/18 (100%) | mismo modo |
| Rechazos totales | 0 | mismo modo |
| Fallos de hecho por candidato | 7 (frente a 21 de `v7`, es decir, 3x menos) | mismo modo |
| Spans sin reescribir | 25,0% | mismo modo |
| NLI | 0.969 | mismo modo |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks generales de razonamiento en la información disponible; la evaluación se centra en la tarea de reescritura.

## Requisitos de hardware

- VRAM aproximada en bf16: ~16 GB para los 7.941.100.874 parámetros (2 bytes por parámetro), más memoria de contexto.
- Cuantizaciones oficiales: MLX 4-bit de 3,94 GiB (Apple Silicon); GGUF Q4_K_M de 4,94 GiB y Q8_0 de 7,43 GiB.
- Cabe en GPU de consumo: la versión GGUF Q4_K_M (4,94 GiB) entra en GPUs de 8 GB en adelante (RTX 3060 Ti/4060, RTX 4070, RTX 4090 con margen amplio); la Q8_0 (7,43 GiB) requiere al menos 8 GB libres y va cómoda en 12 GB (RTX 3060 12GB, RTX 4070 Ti) y superiores; MLX 4-bit está pensada para Mac con 8 GB o más (el autor recomienda 8 GB en un Mac como mínimo).
- GPU de datacenter: A100/H100 sobran para bf16, pero el modelo está dimensionado para despliegue local; no se documenta un caso de uso de alta concurrencia.
- Opciones de despliegue: biblioteca `transformers` con safetensors; `remove-ai-watermarks[text]` (CLI para texto); Ollama (`ollama run wiltodelta/ai-text-humanizer:4b`); MLX via `remove-ai-watermarks[text-mlx]`; GGUF mediante llama.cpp (formato Q4_K_M/Q8_0 con Modelfile de Ollama).
- Latencia y throughput: no disponibles en la información proporcionada. El autor aconseja "un borrador corto" en Mac de 8 GB, lo que sugiere que la ventana de contexto efectiva en equipos modestos es limitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wiltodelta/raiw-text-rewriter-4b | 7.941.100.874 (~8B) | no disponible | Reescritura/humanización con preservación de hechos | Apache-2.0 | HF (safetensors, MLX, GGUF) + Ollama |
| wiltodelta/raiw-text-rewriter-12b | no disponible | no disponible | Igual, versión "flagship" más grande | no disponible | HF + Ollama |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | Generación multimodal image-text-to-text | no disponible | HF |
| Modelos "humanizer" genéricos de Hugging Face | no disponible | no disponible | Reescritura de texto | variable | variable |

En la información disponible no se identifican alternativas comparables con datos cuantitativos detallados de parámetros, contexto o licencia; la comparación más directa es con el propio modelo base (`google/gemma-4-E4B-it`), del que este fine-tuning hereda la arquitectura y las capacidades multimodales, y con la variante 12B del mismo autor, para la que no se proporcionan especificaciones técnicas en la model card.

## Limitaciones y advertencias

- El modelo puede cometer errores factuales: la propia model card indica "Either model can make mistakes" y avisa de que la reescritura debe preservar la relación entre "necesitó revisión" y "revisión ya realizada".
- En textos largos en inglés la coincidencia exacta de números es del 75% (9/12), no del 100%; debe verificarse manualmente o mediante los guards RAIW antes de publicar.
- En el modo API con guards la tasa de spans sin reescribir es del 25,0%, es decir, una cuarta parte del texto queda sin modificar; esto puede ser deseable o una limitación según el uso.
- La etiqueta "AI-watermark-removal" y el uso previsto para eludir detectores de IA tienen implicaciones éticas y legales; en contextos educativos, editoriales o de cumplimiento normativo pueden estar restringidos o prohibidos.
- Riesgo de sesgo y alucinación no cuantificado en la model card; no se documentan evaluaciones de sesgo demográfico ni de seguridad.
- El número de parámetros declarado en el Hub (~7,94B) no coincide con el apodo comercial "4B"; conviene verificar la carga real en transformadores.
- La model card no detalla la longitud de contexto soportada ni el número de tokens de entrenamiento, lo que limita la planificación para producción.
- La herencia de la arquitectura multimodal (`image-text-to-text`) de Gemma 4 introduce pesos y módulos que pueden no ser necesarios para la tarea de reescritura, aumentando el consumo de memoria.
- Aunque la licencia es Apache-2.0, el uso comercial del fin "humanizer" debe revisarse por las políticas de la plataforma de destino (detectores de IA, editoriales, plataformas educativas).
- La model card no documenta evaluación en español específicamente; los idiomas listados son soportados, pero los resultados de NLI se reportan de forma agregada y en Non-EN conjuntamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Variante MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Variante GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Variante 12B: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Ollama (flagship 12B): https://ollama.com/wiltodelta/ai-text-humanizer
- Dataset de evaluación: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
- Leaderboard / demo interactiva: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Demo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- GitHub del proyecto: https://github.com/wiltodelta/ai-text-humanizer
- GitHub de la herramienta: https://github.com/wiltodelta/remove-ai-watermarks
- Página del proyecto: https://wiltodelta.com/projects/ai-text-humanizer/
- Herramienta alojada: https://raiw.cc
- Perfil del autor: https://wiltodelta.com/
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
