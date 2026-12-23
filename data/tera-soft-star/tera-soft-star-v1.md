# tera-soft-star/tera-soft-star-v1

## Resumen

Tera Soft Star v1 es un adaptador LoRA sobre `HuggingFaceTB/SmolLM2-135M-Instruct` desarrollado por el usuario tera-soft-star para tareas de resumen de noticias en inglés. El modelo está pensado para ejecutarse en servidor como capa de resumen rutinario y de abstención ante fuentes vacías dentro del proyecto Tera News, con un modelo remoto de OpenRouter como vía de escalado cuando la calidad no es suficiente.

El adaptador se entrena con LoRA de rango 16 sobre los módulos de atención y MLP del modelo base, con solo 4.884.480 parámetros entrenables (3,50 % del total). El modelo base tiene 134.515.008 parámetros y una ventana de contexto de 8.192 tokens según la documentación de SmolLM2, aunque la ficha del autor no la detalla explícitamente. La licencia es Apache 2.0, lo que permite uso comercial, modificación y redistribución.

Su relevancia es limitada pero concreta: demuestra un flujo de ajuste fino extremadamente ligero (menos de 16 minutos de entrenamiento en CPU de 4 núcleos) para una tarea acotada, y documenta de forma inusualmente honesta sus modos de fallo y sus métricas de evaluación sobre un conjunto dorado de 120 ejemplos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) con adaptador LoRA |
| Parámetros totales | 134.515.008 (modelo base); 4.884.480 entrenables en el adaptador (3,50 %) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (modelo base SmolLM2); `max_len=512` en entrenamiento |
| Tipos de cuantización | No disponible (el autor menciona int8 ONNX como ruta heredada, no como cuantización del adaptador) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parámetros. La configuración LoRA usa `r=16`, `lora_alpha=32`, `lora_dropout=0.05` y ataca las proyecciones `q/k/v/o/gate/up/down_proj`. La pérdida es cross-entropy solo sobre la respuesta (el prompt se enmascara con `-100`), con batching agrupado por longitud.

El conjunto de entrenamiento combina 25 artículos del archivo propio de Tera News (disjuntos del conjunto de evaluación), 140 filas de resumen humanas de `databricks/databricks-dolly-15k` (CC-BY-SA-3.0), y plantillas sintéticas CC0-1.0: 48 filas de abstención con entrada vacía, 50 de reescritura de cable a prosa y 32 de clasificación balanceada. El entrenamiento son 2 épocas en CPU de 4 núcleos (`batch_size=2`, `grad_accum=4`, `max_len=512`, `lr=3e-4` en época 1 y `2e-4` en época 2 con decaimiento coseno), con `val_loss` bajando de 2,6581 a 1,4416. Tiempo total: 921,6 segundos.

## Capacidades

- Resumen de noticias en inglés, orientado a 2-3 frases en prosa plana.
- Abstención determinista ante entradas vacías o sin contenido sustantivo (20/20 en el conjunto dorado).
- Clasificación de categorías (15/30 de acierto exacto, macro-F1 0,4703).
- Reescritura de texto tipo cable a prosa (16/30 de aprobación).
- Generación de JSON válido en la tarea de abstención (20/20 válidos).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Soporte multilingüe: solo inglés.

## Casos de uso

- Resumen rutinario en servidor de titulares y entradillas de noticias: el adaptador procesa artículos de hasta 512 tokens y devuelve 2-3 frases, integrándose en `api/news.js` con `action: 'summarize'`.
- Filtro de abstención ante fuentes vacías: cuando la entrada es hueca (menos de 200 caracteres o sin cuerpo sustantivo), el modelo devuelve `insufficient_source` de forma determinista, evitando llamadas innecesarias al modelo remoto.
- Capa de bajo coste antes de un modelo mayor: el sistema escala al modelo de OpenRouter solo cuando el adaptador se abstiene o la calidad es insuficiente, reduciendo el gasto en inferencia.
- Clasificación preliminar de categorías en un pipeline editorial: aunque el acierto es bajo (15/30), puede usarse como señal débil o como segunda opinión frente a la regex de `lib/categories.js`.
- Reescritura supervisada de cables a prosa: con revisión humana obligatoria, dado que 14/30 reescrituras fallaron por inventar detalles o mantener palabras sensacionalistas.
- Entorno de experimentación para ajuste fino de bajo coste: sirve como referencia reproducible de un flujo LoRA completo en CPU con métricas y modos de fallo documentados.
- Despliegue con interruptor de emergencia: el sistema admite `TERA_SOFT_STAR_DISABLED=true` para desactivar el modelo propio sin tocar el código.

## Benchmarks y rendimiento

Resultados del conjunto dorado `ml/evals/golden_v1.jsonl` (120 ejemplos, todos `agent_checked`, ninguno `owner_reviewed`):

| Tarea / métrica | ONNX navegador antiguo | SmolLM2-135M zero-shot | v1 ajustado (época 2) | Remoto cacheado / regex |
|---|---:|---:|---:|---:|
| `abstain` puerta dura (n=20) | 0/20 | 0/20 | 20/20 | no ejecutado |
| `summarize` `length_ok` (n=40) | 0/40 | 9/40 | 15/40 | 17/19 |
| `summarize` `prose_ok` (n=40) | 0/40 | 10/40 | 26/40 | 17/19 |
| `summarize` `no_invented_specifics` (n=40) | 2/40 | 22/40 | 35/40 | 19/19 |
| `summarize` `register_ok` (n=40) | 40/40 | 23/40 | 40/40 | 19/19 |
| `summarize` `false_abstain` (n=40) | 0/40 | 1/40 | 5/40 | 0/19 |
| `summarize` entailment proxy medio (n=40) | 0,0112 | 0,9463 (eco de entrada) | 0,7300 | 0,9447 |
| `summarize` compuesto medio (n=40) | 0,1128 | 0,4966 | 0,6656 | 0,9388 |
| `rewrite` aprobado (n=30) | 0/30 | 1/30 | 16/30 | no ejecutado |
| `classify` exacto (n=30) | 0/30 | 0/30 | 15/30 (macro-F1 0,4703) | 28/30 (regex, 0,9325) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la ficha. El modelo base tiene 134,5 millones de parámetros; en fp16 ocupa aproximadamente 270 MB de pesos, y en int8 unos 135,7 MB según cita el propio autor.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM libre es suficiente para el modelo base en fp16; el adaptador añade unos 10 MB en fp16.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, y previsiblemente en iGPU con memoria suficiente.
- Opciones de despliegue: el autor menciona un servidor propio `ml/serve.py` y una ruta heredada `models/tera_v2_int8.onnx` para navegador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento completo en CPU de 4 núcleos tardó 921,6 segundos, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tera Soft Star v1 | 134,5 M (base) + 4,88 M LoRA | 8.192 (base) | Resumen de noticias en inglés | Apache 2.0 | Hugging Face, 0 descargas |
| SmolLM2-135M-Instruct | 134,5 M | 8.192 | Instrucciones generales | Apache 2.0 | Hugging Face, ampliamente usado |
| `sarvamai/sarvam-1` | 2,5 B | No disponible | Multilingüe (India) | Sarvam AI Research License (no comercial) | Hugging Face, descartado por el autor |
| `EleutherAI/pythia-14m` | 14 M | No disponible | Base sin ajuste a instrucciones | Apache 2.0 | Hugging Face, citado como alternativa rechazada |

## Limitaciones y advertencias

- Abstenciones falsas en artículos sustantivos: 5/40 casos marcaron `insufficient_source` en textos reales sobre Signal, SQLite, cargadores de VE, PostgreSQL y agentes de IA por mensajería. Mitigación: escalado al modelo remoto cuando el cuerpo supera 200 caracteres.
- Resúmenes cortos, eco del titular o truncados: 25/40 fallaron `length_ok`; en algunos casos el modelo repitió solo el titular o cortó a mitad de palabra al alcanzar `max_new_tokens=160`.
- Alucinaciones en reescritura de titulares: 14/30 fallos, con invención de detalles ("Tera Technologies", "$200", "RISK!") y mantenimiento de palabras sensacionalistas. El autor advierte explícitamente de no servir `/rewrite` sin supervisión.
- Colapso de sesgo en clasificación: 15/30 de acierto, con predicción de `apple` en 18/30 ítems y 0/4 en `microsoft`. No debe sustituir a la regex de `lib/categories.js` (28/30).
- Idioma: solo inglés; no hay evaluación en castellano ni en otros idiomas.
- Revisión humana pendiente: `owner_reviewed_rows: 0` y `owner_reviewed: false` en los 120 ejemplos dorados; las métricas son autoinformadas por el autor.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de atribución al redistribuir pesos.
- Datos de entrenamiento: 140 filas de Dolly (CC-BY-SA-3.0) y plantillas sintéticas CC0; el archivo de noticias propio son 25 artículos, lo que limita la generalización.
- Interruptor de emergencia: `TERA_SOFT_STAR_DISABLED=true` desactiva el modelo propio en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tera-soft-star/tera-soft-star-v1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Dataset de instrucciones: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Alternativa rechazada: https://huggingface.co/sarvamai/sarvam-1
- Alternativa rechazada: https://huggingface.co/EleutherAI/pythia-14m
- Proyecto Tera News: https://tera-news.ccwu.cc
- Los resultados de búsqueda web devueltos corresponden al videojuego TERA (KRAFTON, Steam, Gameforge) y a la comuna francesa Téra, sin relación con este modelo.
