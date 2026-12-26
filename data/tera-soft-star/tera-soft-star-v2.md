# tera-soft-star/tera-soft-star-v2

## Resumen

Tera Soft Star v2 es un ajuste fino mediante LoRA de `HuggingFaceTB/SmolLM2-1.7B-Instruct` desarrollado por el usuario `tera-soft-star` para el proyecto Tera News. Su función es sustituir al modelo v1 (de 135M de parámetros) en el sumarizador de archivo (`ml/summarize_archive.py --max-length 2048`) y cubrir tareas editoriales concretas: resumen de noticias, reescritura de titulares, clasificación de categorías, redacción de artículos en JSON y abstención ante fuentes vacías o insuficientes.

El modelo se apoya en un transformer decoder-only de tipo Llama con aproximadamente 1.7B de parámetros (el repo ocupa 3.4 GB), ventana de contexto de 2048 tokens durante el entrenamiento y una licencia Apache 2.0 que permite uso comercial, modificación y redistribución manteniendo los avisos de atribución. Su interés radica en el enfoque: un ajuste fino pequeño y verificable con métricas publicadas frente a un conjunto de evaluación propio (`golden_v1.jsonl`, 120 ítems en holdout), con mejora documentada sobre la versión anterior en resumen, reescritura, clasificación y abstención.

El modelo solo soporta inglés y está pensado para integrarse en un pipeline editorial con validación posterior (`is_cacheable_summary()`) y verificación externa mediante OpenRouter para la publicación de artículos. No es un modelo generalista de propósito amplio: es un especialista de tareas de redacción y resumen con guardarraíles de abstención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de tipo Llama (base `SmolLM2-1.7B-Instruct`), ajuste fino con LoRA (`r=32`, `lora_alpha=64`, `lora_dropout=0.05`, targets `q/k/v/o/gate/up/down_proj`) |
| Parametros totales | ~1.7B (modelo base; tamaño del repositorio 3.4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (`max_len=2048` en entrenamiento y evaluación) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (uso comercial, modificación y redistribución permitidos; conservar licencia y atribución) |
| Formato de pesos | safetensors (pesos fusionados del LoRA sobre la base) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM2-1.7B-Instruct`, un transformer decoder-only de ~1.7B de parámetros con ventana de contexto de 2048 tokens. El ajuste se realizó íntegramente con LoRA sobre las proyecciones de atención y MLP (`q/k/v/o/gate/up/down_proj`), con `r=32`, `lora_alpha=64` y `lora_dropout=0.05`, pérdida de entropía cruzada restringida a la respuesta (`prompt` enmascarado a `-100`), batching por longitud, `batch_size=1`, `grad_accum=16` y `lr=2e-4` con calentamiento coseno. El entrenamiento se ejecutó en una NVIDIA Tesla T4 (`sm_75`) con pesos LoRA entrenables en `torch.float32` y activaciones en `torch.float16`.

El conjunto de datos tiene 1.490 filas (1.319 de entrenamiento y 173 de validación, `skipped=0`): 356 ejemplos de resumen y 750 de chat Q&A provenientes de `databricks/databricks-dolly-15k` (CC-BY-SA-3.0, 101 ejemplos largos de ≥1.200 caracteres), 62 filas del archivo propio de Tera News, y 172 filas de plantillas sintéticas CC0-1.0 (abstención en fuentes vacías, reescritura de wire a prosa, clasificación en 7 categorías y filas de identidad). El proceso constó de 3 épocas: la época 2 fue la seleccionada con `train_loss = 1.1096` y `val_loss = 1.3070`, frente a `1.9078` en la base sin ajustar y `1.3319` en la época 3. La evaluación se realizó sobre un holdout de 120 ítems (`golden_v1.jsonl`) sin solapamiento con entrenamiento.

## Capacidades

- Generación de texto en inglés orientada a resumen de noticias y artículos periodísticos.
- Reescritura de titulares y conversión de texto de agencia ("wire") a prosa estándar (27/30 en la prueba de `rewrite`).
- Clasificación de noticias en 7 categorías (25/30 exactas).
- Redacción de artículos con salida JSON estructurada y respaldo en fuentes (4/4 en `write_article_json`).
- Abstención explícita ante fuentes vacías o insuficientes: 20/20 en la compuerta dura `abstain`, con 20/20 salidas JSON válidas y 0 alucinaciones.
- Manejo de conversación multi-turno mediante plantilla de chat (`apply_chat_template`), con mensajes de sistema de identidad ("Tera Soft Star, an AI assistant built by Tera for Tera News").
- Identidad controlada: 12/14 en la auditoría adversarial de identidad, con 0 fugas de nombres del modelo base o de terceros.
- Resumen de textos largos (2/2 en `long_text_summarize`).
- No dispone de capacidades de visión, audio, tool calling, function calling ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Atención al cliente editorial automatizada: el modelo mantiene conversaciones multi-turno en inglés con una ventana de 2048 tokens, suficiente para hilos de correo o tickets con contexto acotado, y puede anteponer un mensaje de sistema para fijar tono y marca.
- Resumen automático del archivo de noticias en producción: `ml/summarize_archive.py --max-length 2048` invoca el modelo sobre cada pieza y valida la salida con `is_cacheable_summary()`, rechazando resúmenes fuera de rango (32/40 con `length_ok` y 34/40 con `prose_ok` en la evaluación) y cayendo a un respaldo seguro en `api/news.js`.
- Reescritura de teletipos de agencia a prosa editorial: el modelo transforma cables en párrafos naturalizados (27/30 en la prueba de `rewrite`), reduciendo el trabajo manual de mesa.
- Clasificación de categoría en el pipeline de ingesta: se usa como clasificador de 7 categorías con 25/30 de acierto exacto, aunque la clasificación por regex del sistema (28/30) sigue siendo superior y conviene mantenerla como primario.
- Redacción de artículos en JSON con fuentes ancladas: 4/4 en `write_article_json`, apto para generar borradores estructurados que luego pasan por verificación externa con OpenRouter antes de publicar.
- Guardarraíl de abstención ante fuentes insuficientes: 20/20 en la compuerta `abstain`, evita publicar resúmenes sin fuente y devuelve un JSON de error estructurado cuando no hay material.
- Auditoría de identidad y mitigación de fugas de modelos base: 12/14 con 0 fugas, útil como capa de protección contra la revelación de proveedores subyacentes en producciones con marca blanca.
- Resumen de documentos extensos en un paso: 2/2 en `long_text_summarize`, aplicable a informes de hasta ~2048 tokens.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `golden_v1.jsonl` (120 ítems, `agent_checked: true`, `owner_reviewed: false`), evaluados en T4 con pesos fusionados (`elapsed_s = 115.5`).

| Tarea / Metrica | Zero-shot SmolLM2-135M | v1 fine-tuned (135M, Ep2) | v2 fine-tuned (1.7B, Ep2) | Delta vs v1 |
|---|---:|---:|---:|---:|
| `abstain` hard gate (n=20) | 0 / 20 | 20 / 20 (0 alucinaciones) | 20 / 20 (20/20 JSON, 0 alucinaciones) | PASS |
| `summarize` composite medio (n=40) | 0.4966 | 0.6656 | 0.8757 | +0.2101 |
| `summarize` `length_ok` (n=40) | 9 / 40 | 15 / 40 | 32 / 40 | +17 |
| `summarize` `prose_ok` (n=40) | 10 / 40 | 26 / 40 | 34 / 40 | +8 |
| `summarize` `no_invented_specifics` (n=40) | 22 / 40 | 35 / 40 | 39 / 40 | +4 |
| `summarize` `register_ok` (n=40) | 23 / 40 | 40 / 40 | 40 / 40 | 0 |
| `summarize` `false_abstain` (n=40) | 1 / 40 | 5 / 40 | 2 / 40 | -3 |
| `rewrite` pass (n=30) | 1 / 30 | 16 / 30 | 27 / 30 | +11 |
| `classify` exact (n=30) | 0 / 30 | 15 / 30 | 25 / 30 | +10 |
| `identity_audit` (n=14) | no ejecutado | no ejecutado | 12 / 14 (0 fugas) | — |
| `long_text_summarize` (n=2) | no ejecutado | no ejecutado | 2 / 2 | — |
| `write_article_json` (n=4) | no ejecutado | no ejecutado | 4 / 4 | — |

Referencia adicional del autor: resúmenes cacheados de un modelo alquilado sobre el subconjunto de 19 ítems obtuvieron 0.9388 de composite, y la clasificación por regex 28/30.

## Requisitos de hardware

- VRAM en inferencia: aproximadamente 3,6-4 GB en fp16/bf16 para los 1.7B de parámetros más el KV cache a 2048 tokens; el muestrario de uso recomienda `dtype=torch.bfloat16` y `device_map="auto"`.
- GPU recomendadas: la evaluación se realizó en una NVIDIA Tesla T4 (`sm_75`) en 115,5 s para el golden set completo; también es apta cualquier GPU con ≥6 GB de VRAM en fp16 (RTX 3060 6 GB o superior).
- Compatibilidad consumer: cabe en GPU de gama media (RTX 3060, RTX 4060, RTX 4070) y en RTX 4090 con margen amplio; en cuantización 4-bit cabría en equipos con 4-6 GB, aunque el autor no documenta cuantizaciones.
- Opciones de despliegue: `transformers` (documentado en la model card); vLLM, llama.cpp, Ollama y TGI no están documentados en la información disponible.
- Latencia y throughput: no publicados; únicamente se reporta `elapsed_s = 115.5` para la evaluación del golden set en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Notas |
|---|---:|---:|---|---|---|
| Tera Soft Star v2 (1.7B LoRA) | ~1.7B | 2048 | composite 0.8757 en `summarize`; 20/20 `abstain`; 27/30 `rewrite` | Apache 2.0 | Especialista editorial; solo inglés; pesos fusionados safetensors |
| Tera Soft Star v1 (135M LoRA) | ~135M | 2048 | composite 0.6656; 20/20 `abstain`; 16/30 `rewrite` | Apache 2.0 | Predecesor, sustituido por v2 |
| SmolLM2-1.7B-Instruct (base) | ~1.7B | 2048 | zero-shot no evaluado en el golden set | Apache 2.0 | Base sin las tareas específicas de Tera News |
| SmolLM2-135M (base zero-shot) | ~135M | 2048 | composite 0.4966; 0/20 `abstain` | Apache 2.0 | Línea base de referencia en la evaluación |

## Limitaciones y advertencias

- Abstenciones falsas residuales (2/40) y errores de longitud (8/40 resúmenes que no cumplen el rango de 2-3 frases); el pipeline los rechaza y cae a un respaldo.
- Un caso de detalle no soportado (1/40 en `no_invented_specifics`): es obligatorio mantener activas `is_cacheable_summary()` y la verificación con OpenRouter antes de publicar.
- Auditoría de identidad 12/14: dos respuestas no alcanzaron las palabras clave esperadas (devolver un JSON de error estructurado con `insufficient_source` exacto y describir las tareas de Tera News).
- El clasificador por regex del sistema (28/30) sigue superando al modelo (25/30) en clasificación de categorías; mantener el regex como primario.
- `owner_reviewed_rows: 0`: no hay revisión humana de las filas de entrenamiento; conviene revisar manualmente muestra de archivo y plantillas sintéticas antes de iteraciones futuras.
- Solo inglés: no hay soporte multilingüe documentado, y el uso en castellano no está cubierto por la evaluación.
- Contexto limitado a 2048 tokens; documentos más largos requieren troceado externo.
- Datos de entrenamiento con licencia CC-BY-SA-3.0 (`databricks/databricks-dolly-15k`); la obra derivada se distribuye como Apache 2.0 según el autor, pero conviene revisar la compatibilidad si se combina con corpus adicionales.
- Un `false_abstain` de 2/40 implica resúmenes válidos descartados; el coste cae en latencia y en el respaldo.
- El ID `tera-soft-star/tera-soft-star-v2` no debe confundirse con entidades homónimas del ecosistema (videojuego TERA, TERA KRAFTON o TeraBox) que aparecen en otras búsquedas web.

## Enlaces

- Hugging Face: https://huggingface.co/tera-soft-star/tera-soft-star-v2
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset de instrucciones: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Proyecto Tera News: https://tera-news.ccwu.cc
- Referencias no relacionadas con el modelo aparecidas en la búsqueda: https://steamcommunity.com/app/212740/, https://www.krafton.com/en/games/tera/, https://www.terabox.com/
