# sri891/my-finetuned-model

## Resumen

`sri891/my-finetuned-model` es un ajuste fino mediante LoRA del modelo `Qwen/Qwen2.5-0.5B-Instruct`, creado por el usuario `sri891` y alojado en Hugging Face. Se trata de un adaptador de bajo rango (rank 16, alpha 32, cuantización 4-bit NF4) entrenado sobre un dataset personalizado denominado `kaveri_kirana_items_train_40.jsonl`, orientado a la generación de conversación en el dominio de artículos de tienda kirana.

El proyecto se presenta como un entorno de entrenamiento BYOC (bring your own compute) gestionado por la plataforma Kaveri, con el modelo base de 0,5 mil millones de parámetros y una ventana de contexto de 32 768 tokens heredada de Qwen2.5. A fecha de la ficha, el entrenamiento figura como «staging-pending-gpu»: los pesos finales en safetensors no están publicados y el repositorio contiene la plantilla de model card y los ficheros de configuración del proceso de entrenamiento.

Es relevante como caso de estudio de un flujo de ajuste fino LoRA reproducible y de bajo coste sobre GPU consumer (Kaggle T4), con controles de privacidad (redacción de PII conforme al DPDP indio) y una declaración de conformidad con el EU AI Act, aunque su utilidad práctica en producción queda condicionada a la publicación efectiva de los pesos entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (rank 16, alpha 32) |
| Parametros totales | no disponible (modelo base Qwen2.5-0.5B-Instruct: ~0,49B; adaptador entrenable de bajo rango) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (modelo base Qwen2.5-0.5B-Instruct: 32 768 tokens) |
| Tipos de cuantizacion | 4-bit NF4 para entrenamiento LoRA; exportación objetivo en safetensors float16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos completos fusionados; no publicados todavía) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de aproximadamente 0,49 mil millones de parámetros con atención causal estándar. Sobre esa base se aplica un ajuste fino con LoRA de rango 16 y alpha 32, cuantizado en 4-bit NF4 (QLoRA), lo que reduce el consumo de memoria durante el entrenamiento a los requisitos propios de una GPU T4 de Kaggle. El entrenamiento se configura a 3 épocas con el motor BYOC de Kaveri y exporta los pesos completos fusionados (`model.safetensors`) al finalizar.

El dataset utilizado es un JSONL personalizado de 40 filas (`kaveri_kirana_items_train_40.jsonl`), sometido a un proceso de redacción de PII mediante validación Verhoeff para identificadores de 12 dígitos; la model card indica 0 filas y 0 tokens PII redactados, lo que sugiere que el archivo se encontraba vacío o no cargado en el momento de la sincronización. No se documentan datos de RLHF, DPO ni composición lingüística del corpus. El repositorio incluye además una firma contrarrestante BLA (`BLA-MODEL-SHIELD-2D0878558E636667`) y una declaración de conformidad con el EU AI Act.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Ajuste orientado al dominio de artículos de tienda kirana, según el nombre del dataset de entrenamiento.
- Compatibilidad con el template de chat de Qwen2.5 (`chat_template.jinja` incluido).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) específicas para este adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de catálogo para tiendas de barrio: el modelo puede responder consultas sobre productos, precios y disponibilidad si el ajuste LoRA sobre el dataset kirana se completa; su tamaño reducido permite desplegarlo en hardware modesto.
- Clasificación o normalización de nombres de artículos en un inventario: dado el dominio del dataset, su uso natural es mapear descripciones informales a categorías de producto consistentes.
- Prototipado rápido de chatbots con plantilla de chat de Qwen2.5: el repositorio incluye `chat_template.jinja` y un `Modelfile`, lo que facilita probar el flujo con Ollama o transformers antes de integrar en producción.
- Evaluación de pipelines BYOC de entrenamiento LoRA: sirve como plantilla reproducible (`train_byoc.py`) para equipos que quieran validar ajuste fino QLoRA en GPU T4 gratuita de Kaggle.
- Generación de respuestas cortas de bajo coste en entornos edge: con 0,5B parámetros base, es viable en CPU o GPU consumer tras cuantización a GGUF.
- Base para derivaciones adicionales de otros dominios: el adaptador LoRA puede reutilizarse como punto de partida y reentrenarse con otros datasets de 40 filas siguiendo el mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Entrenamiento: GPU T4 de Kaggle (16 GB VRAM) en configuración QLoRA 4-bit NF4, según la model card.
- Inferencia en float16: entorno de 1,5-2 GB de VRAM para el modelo base fusionado de 0,5B parámetros más overhead del runtime.
- Inferencia en 4-bit (GGUF Q4): aproximadamente 0,4-0,6 GB de memoria, apto para CPU y GPU consumer básicas (RTX 3050, RTX 4060, incluso Raspberry Pi 5 con llama.cpp).
- GPU recomendadas: cualquier GPU con >=4 GB VRAM para float16; T4, A100 y H100 para despliegue servido con throughput alto.
- Opciones de despliegue: transformers (según quickstart), llama.cpp/GGUF tras conversión, Ollama (hay `Modelfile`), vLLM y TGI para serving compatible con el formato Qwen2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `sri891/my-finetuned-model` | ~0,49B (base) + LoRA | no disponible (base: 32 768) | Apache 2.0 | Staging, pesos no publicados | Ajuste LoRA sobre Qwen2.5-0.5B-Instruct |
| `Qwen/Qwen2.5-0.5B-Instruct` | ~0,49B | 32 768 | Apache 2.0 | Publicado | Modelo base oficial, benchmarks publicados |
| `Qwen/Qwen2.5-1.5B-Instruct` | ~1,54B | 32 768 | Apache 2.0 | Publicado | Misma familia, mayor capacidad y consumo |
| `HuggingFaceTB/SmolLM2-360M-Instruct` | ~0,36B | 8 192 | Apache 2.0 | Publicado | Alternativa de tamaño similar para entornos edge |

## Limitaciones y advertencias

- Los pesos finales no están publicados: el repositorio se encuentra en estado «staging-pending-gpu» y los safetensors definitivos sustituirán la tarjeta provisional tras finalizar el entrenamiento.
- El dataset de entrenamiento se describe con 0 filas y 0 tokens PII redactados, lo que sugiere que el archivo pudo estar vacío; el ajuste efectivo puede no haberse aplicado.
- Riesgo de alucinación: al partir de un modelo de 0,5B parámetros, la tasa de invención de datos es mayor que en modelos de mayor tamaño.
- Limitaciones de idioma: no se documenta la composición lingüística del dataset; el modelo base Qwen2.5-0.5B-Instruct está optimizado para inglés y chino, por lo que el rendimiento en castellano u otros idiomas será limitado.
- Categoría de riesgo: la declaración EU AI Act y la firma BLA son documentos autoemitidos por el pipeline del autor; no equivalen a certificación externa.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5 tiene su propia licencia Apache 2.0 con términos que conviene revisar antes de desplegar.
- Etiquetas de naturaleza operativa (`staging-pending-gpu`, `byoc`, `kaveri-ai`) indican que el repositorio es un artefacto de pipeline, no un modelo validado para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sri891/my-finetuned-model
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Ficheros de configuración BYOC incluidos en el repo: `train_byoc.py`, `Modelfile`, `byoc_sync_manifest.json`, `trust_certificate.json`, `EU_AI_ACT_MODEL_CARD.md`
- Otros enlaces (paper, blog, demo): no disponibles
