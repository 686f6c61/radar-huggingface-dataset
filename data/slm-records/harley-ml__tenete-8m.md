# SLM-Records/Harley-ml__Tenete-8M

## Resumen

Tenete-8M es un modelo de lenguaje de tipo small language model (SLM) desarrollado por SLM-Records bajo la línea Harley-ml, publicado en Hugging Face con arquitectura basada en Qwen3 (`qwen3` como tag arquitectural). Cuenta con 8.293.120 parámetros totales, lo que lo sitúa en la categoría de modelos ultraligeros orientados a ejecución en CPU, dispositivos embebidos y entornos con recursos muy limitados.

El modelo está etiquetado como `text-generation` con soporte exclusivo para inglés y licencia MIT, lo que permite uso comercial sin restricciones significativas. Su relevancia radica en servir como caso de estudio de modelos de menos de 10M de parámetros entrenados sobre datasets abiertos como `kmfoda/booksum`, `nampdn-ai/tiny-textbooks` y `fabiochiu/medium-articles`, ofreciendo una referencia para investigar los límites prácticos de los SLM en tareas de razonamiento, sentido común y comprensión lectora.

El model card reporta benchmarks en tareas de elección múltiple (ANLI, ARC, HellaSwag, MMLU, PiQA, SWAG, TruthfulQA) y generación (GSM8K), con resultados propios de un modelo de este tamaño: por encima del azar en algunas tareas y muy por debajo en razonamiento matemático o de sentido común.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3 (transformer, tag `qwen3`) |
| Parametros totales | 8.293.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura del modelo se enmarca dentro de la familia Qwen3, segun las etiquetas de Hugging Face (`qwen3`), por lo que se trata de un transformer decoder-only con las mejoras propias de dicha generación (atención con RoPE, normalización RMSNorm, etc.). El número exacto de capas, dimensión oculta y cabezas de atención no esta publicado en la informacion disponible.

El entrenamiento se realizo sobre los datasets `kmfoda/booksum`, `nampdn-ai/tiny-textbooks` y `fabiochiu/medium-articles`, todos ellos conjuntos abiertos con contenido en inglés orientado a resumen de libros, libros de texto y articulos de Medium. No se proporcionan datos sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplico RLHF, DPO o SFT. No se declaran innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en inglés en modo `text-generation`.
- Evaluado en tareas de eleccion multiple de razonamiento y sentido comun (ANLI, ARC, HellaSwag, MMLU, PiQA, SWAG, TruthfulQA).
- Evaluado en generacion de razonamiento matematico (GSM8K) y generacion libre (TruthfulQA Gen).
- Capacidad multilingue: no, solo ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible; los resultados en GSM8K sugieren escasa capacidad de razonamiento complejo.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Clasificacion y eleccion multiple de bajo coste: dado su tamano de 8M de parametros, puede emplearse como clasificador ligero en tareas de entailment (ANLI), seleccion entre opciones (PiQA, SWAG) y preguntas de conocimiento (MMLU), ejecutandose en CPU casi sin huella de memoria.
- Prototipado academico de SLM: como referencia para investigacion en entrenamiento y evaluacion de modelos de menos de 10M de parametros, con resultados publicados en el model card para comparar tecnicas de entrenamiento.
- Experimentacion en docencia sobre transformers: el modelo cabe en cualquier portatil y permite ilustrar el pipeline completo de inferencia con `transformers` y `safetensors` en un entorno sin GPU.
- Generacion de texto de relleno o borradores muy cortos en ingles: util en pruebas de integracion de pipelines (por ejemplo, para validar endpoints con `vLLM` o `llama.cpp` antes de sustituir por modelos mayores), sin expectativas de calidad.
- Evaluacion de benchmarks: el model-index detallado (ANLI, ARC, HellaSwag, MMLU, PiQA, SWAG, TruthfulQA, GSM8K) lo hace util como entrada de relleno en tablas comparativas de evaluacion de SLM.
- Filtrado o priorizacion de candidatos en problemas de eleccion multiple (por ejemplo, preseleccionar la respuesta mas probable de una lista) en entornos de recursos restringidos.
- Inferencia en dispositivos embebidos completamente en CPU: cabe holgadamente en memoria (del orden de decenas de MB en `float16`/`int8`) y permite ejecuciones repetidas en Raspberry Pi o moviles para pruebas de concepto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (0-shot salvo indicacion):

| Tarea | Metrica | 0-shot | 5-shot |
|---|---|---|---|
| ANLI R1 | acc | 0.369 | 0.350 |
| ANLI R2 | acc | 0.331 | 0.334 |
| ANLI R3 | acc | 0.3233 | 0.325 |
| ARC Challenge | acc / acc_norm | 0.1809 / 0.221 | 0.1843 / 0.2184 |
| ARC Easy | acc / acc_norm | 0.3283 / 0.3194 | 0.338 / 0.3215 |
| HellaSwag | acc / acc_norm | 0.2649 / 0.2677 | 0.2644 / no disponible |
| MMLU | acc | 0.23 | no disponible |
| MMLU Humanities | acc | 0.2429 | no disponible |
| MMLU Other | acc | 0.235 | no disponible |
| MMLU Social Sciences | acc | 0.2168 | no disponible |
| MMLU STEM | acc | 0.2185 | no disponible |
| PiQA | acc / acc_norm | 0.5544 / 0.5571 | no disponible |
| SWAG | acc / acc_norm | 0.3024 / 0.3297 | no disponible |
| TruthfulQA MC1 | acc | 0.2705 | no disponible |
| TruthfulQA MC2 | acc | 0.4591 | no disponible |
| GSM8K | exact_match (flexible-extract / strict-match) | 0.0114 / 0.0015 | no disponible |
| TruthfulQA Gen | bleu_acc / rouge1_acc / rougeL_acc | 0.2399 / 0.2864 / 0.2815 | no disponible |
| TruthfulQA Gen | bleu_max / rouge1_max / rougeL_max | 10.7605 / 22.1008 / 20.7733 | no disponible |
| TruthfulQA Gen | bleu_diff / rouge1_diff / rougeL_diff | -1.2697 / -2.4981 / -2.28 | no disponible |

No se han publicado resultados de benchmarks adicionales en la informacion disponible fuera de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: en `float32` aproximadamente 34 MB solo para pesos; en `float16` o `bf16` en torno a 17 MB; en cuantizacion `int8` aproximadamente 9 MB; en `int4` en torno a 5 MB, sin contar overhead de activaciones ni cache KV.
- GPU recomendadas: cualquier GPU moderna sirve; puede ejecutarse tambien en CPU sin problemas. No se requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer (RTX 3060, 4090, GTX serie 10, incluso iGPU) y en Raspberry Pi o moviles de gama media.
- Opciones de despliegue: compatible con `transformers` (formato safetensors). Para `llama.cpp`, `Ollama`, `vLLM` o `TGI` no se confirma soporte en la informacion disponible; habria que convertir pesos y verificar la arquitectura Qwen3 concreta.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano (8M parametros), en CPU se esperan tiempos de generacion del orden de decenas o cientos de tokens por segundo en hardware moderno, aunque sin mediciones oficiales.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos comparativos con otros SLM de tamano equivalente (por ejemplo, TinyStories, SmolLM pequeños, picoGPT u otros modelos sub-10M). La comparativa con alternativas concretas no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenete-8M | 8.293.120 | No disponible | MIT | Hugging Face |
| Alternativas de menos de 10M | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento muy limitado: GSM8K strict-match 0.0015 y flexible-extract 0.0114; MMLU en torno al 23 %, propio de un SLM de 8M de parametros.
- Riesgo alto de alucinacion: por tamano y entrenamiento, no es fiable para generacion factual, resumenes largos ni razonamiento complejo.
- Solo ingles: no se garantiza calidad en castellano ni en otros idiomas.
- Resultados de benchmark declarados por el autor (`verified: false` en el model-index), por lo que deben tratarse como no auditados.
- Longitud de contexto no documentada; debe probarse empiricamente antes de usarlo con entradas largas.
- No se documenta soporte de tool calling, formato de chat ni plantilla de prompt, lo que dificulta su integracion directa en stacks conversacionales.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda mantener aviso de copyright.
- El model card esta muy escueto y no documenta datos de entrenamiento detallados (tuplas de hiperparametros, tokens, regimen de ajuste), algo relevante para evaluar su reproducibilidad.
- Aunque las etiquetas incluyen `sota` y `small`, no hay evidencia en la informacion disponible que respalde afirmaciones de estado del arte en su rango de tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/Harley-ml__Tenete-8M
- Dataset `kmfoda/booksum`: https://huggingface.co/datasets/kmfoda/booksum
- Dataset `nampdn-ai/tiny-textbooks`: https://huggingface.co/datasets/nampdn-ai/tiny-textbooks
- Dataset `fabiochiu/medium-articles`: https://huggingface.co/datasets/fabiochiu/medium-articles
