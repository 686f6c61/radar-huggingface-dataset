# uncloseai/unOLMoE-1B-7B-0924

## Resumen

unOLMoE-1B-7B-0924 es una adaptación de profundidad recurrente (depth-recurrent) del modelo Mixture-of-Experts allenai/OLMoE-1B-7B-0924, publicada por uncloseai. La modificación no añade parámetros nuevos: adapta las capas L2–L5 (4 capas) para permitir un refinamiento recurrente amortiguado con α = 0,5 y reentrada de ancla β = 0,5, entrenado sobre prosa educativa pública de HuggingFaceFW/fineweb-edu.

El modelo conserva compatibilidad directa con la inferencia nativa (K = 1) del OLMoE original y añade la posibilidad de ejecutar bucles de inferencia con K = 2 (20 capas efectivas) o K = 3 (24 capas efectivas), lo que permite aumentar la profundidad efectiva en tiempo de cómputo sin incrementar el número de pesos.

Su relevancia radica en que propone una vía de escalado por cómputo de test-time sobre un MoE pequeño (6.919.161.856 parámetros totales en los metadatos del Hub, ~1B activos según la nomenclatura del modelo base), con licencia Apache 2.0 y pesos en safetensors, pensada para investigadores que quieran experimentar con transformers recurrentes en profundidad sin reentrenar desde cero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con adaptación de profundidad recurrente (looped-transformer, depth-recurrent); 16 capas físicas |
| Parámetros totales | 6.919.161.856 (metadatos del Hub) |
| Parámetros activos | no disponible (el modelo base se denomina 1B-7B; la model card no explicita el dato) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de allenai/OLMoE-1B-7B-0924, un Mixture-of-Experts de 16 capas físicas. La adaptación de uncloseai convierte las capas L2–L5 (4 capas, correspondientes a inner_start=2 e inner_end=6 en la API de generación) en un bloque recurrente en profundidad: en cada paso del bucle se reaplica ese tramo de capas con un factor de amortiguamiento α = 0,5 y una reentrada de ancla β = 0,5. Con K = 1 se obtienen 16 capas efectivas (comportamiento nativo); con K = 2, 20 capas; con K = 3, 24 capas.

El ajuste se realizó sobre prosa educativa limpia y pública de HuggingFaceFW/fineweb-edu, sin añadir parámetros nuevos a la arquitectura base. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se especifica el mecanismo de atención ni innovaciones adicionales más allá del bucle de profundidad con amortiguamiento y ancla.

## Capacidades

- Generación de texto autoregresiva en inglés mediante la interfaz estándar de transformers (AutoModelForCausalLM).
- Inferencia nativa K = 1 totalmente compatible con el modelo base (drop-in).
- Inferencia en bucle K = 2 y K = 3 mediante el runtime unloop_runtime (función generate_looped), que aumenta la profundidad efectiva a 20 y 24 capas.
- Mejora moderada en precisión normalizada de tareas de razonamiento de sentido común con K = 2 (67,70 % frente a 66,40 % del base en la evaluación de 4 tareas).
- Evaluación en tareas de opción múltiple: ARC-Easy, ARC-Challenge, PIQA y HellaSwag.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio, modo thinking ni multilingüismo más allá del inglés.

## Casos de uso

- Investigación en transformers recurrentes en profundidad: permite comparar K = 1, K = 2 y K = 3 sobre el mismo conjunto de pesos para estudiar el efecto del cómputo de test-time en un MoE de ~7B parámetros totales.
- Evaluación de sentido común en pipelines académicos: el modelo está evaluado en ARC-Easy, ARC-Challenge, PIQA y HellaSwag con 1000 preguntas held-out, lo que facilita reproducir comparativas frente al OLMoE base.
- Punto de partida para fine-tuning experimental: al conservar la arquitectura y los pesos del OLMoE-1B-7B-0924 con licencia Apache 2.0, puede usarse como base para ajustes sobre dominios específicos en inglés.
- Generación de texto en inglés de bajo coste computacional: con ~1B parámetros activos (según la nomenclatura del modelo base) y pesos en safetensors de 13,8 GB en el repositorio, es desplegable en GPUs de gama alta de consumo.
- Estudio de la degradación por bucle: la model card reporta un aumento de BPB en prosa limpia de +1,29 % con K = 2 y +1,01 % con K = 3 frente al base, lo que lo convierte en un caso de estudio sobre el compromiso entre profundidad efectiva y perplejidad.
- Benchmarking de runtimes de inferencia: la API generate_looped permite integrar el modelo en comparativas de latencia y throughput entre inferencia estándar y con bucle.

## Benchmarks y rendimiento

Evaluación held-out con n = 1000 preguntas nuevas (ARC-Easy, ARC-Challenge, PIQA, HellaSwag) y bits-per-byte (BPB) en prosa limpia:

| Modelo | Política | Profundidad efectiva | 4 tareas bruto | 4 tareas normalizado | Δ BPB prosa limpia |
|---|---|---:|---:|---:|---:|
| allenai/OLMoE-1B-7B-0924 (base) | K = 1 | 16L | 62,40 % (624/1000) | 66,40 % (664/1000) | +0,00 % |
| allenai/OLMoE-1B-7B-0924 (bucle zero-shot) | K = 2 | 20L | 63,40 % (634/1000) | 67,70 % (677/1000) | +3,18 % |
| unOLMoE-1B-7B-0924 | K = 1 (nativo) | 16L | 62,90 % (629/1000) | 66,30 % (663/1000) | +0,12 % |
| unOLMoE-1B-7B-0924 | K = 2 (bucle) | 20L | 62,60 % (626/1000) | 67,70 % (677/1000) | +1,29 % |
| unOLMoE-1B-7B-0924 | K = 3 (bucle) | 24L | 62,70 % (627/1000) | 66,50 % (665/1000) | +1,01 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 13,8 GB en safetensors, lo que corresponde a pesos en precisión alta (bfloat16 con ~6.919 millones de parámetros).
- VRAM estimada para inferencia en bfloat16: aproximadamente 14 GB solo para pesos, más la caché KV y activaciones; se recomienda GPU con 24 GB o más.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia en bfloat16; GPUs con 16 GB requerirían cuantización, no documentada en la model card.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con margen ajustado en bfloat16; en GPUs de 16 GB no está garantizado sin cuantización adicional no publicada.
- Opciones de despliegue: transformers (AutoModelForCausalLM) con dtype bfloat16 o dtype="auto" y device_map="auto"; inferencia con bucle mediante el paquete unloop_runtime (generate_looped). No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles. El coste de K = 2 o K = 3 multiplica las pasadas por las 4 capas recurrentes, por lo que el incremento de cómputo es proporcional al número de bucles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros totales | Contexto | Licencia | Rendimiento 4 tareas normalizado |
|---|---|---:|---|---|---:|
| unOLMoE-1B-7B-0924 | MoE + depth-recurrent, 16 capas físicas | 6,92B | no disponible | Apache 2.0 | 66,30 % (K = 1) / 67,70 % (K = 2) |
| allenai/OLMoE-1B-7B-0924 | MoE, 16 capas | ~7B (nombre del modelo) | no disponible | Apache 2.0 | 66,40 % (K = 1) / 67,70 % (K = 2 zero-shot) |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye datos de otros modelos comparables distintos del propio OLMoE base.

## Limitaciones y advertencias

- Solo soporta inglés (idioma declarado: en); no se garantiza calidad en castellano u otros idiomas.
- La inferencia con bucle (K = 2, K = 3) degrada la perplejidad en prosa limpia: +1,29 % y +1,01 % de BPB respectivamente frente al base, a pesar de la mejora en tareas normalizadas.
- El bucle zero-shot del modelo base obtiene 63,40 % bruto frente a 62,60 % de unOLMoE en K = 2; la adaptación no supera en bruto al bucle sin adaptar en este conjunto de evaluación.
- Con K = 1 los resultados son prácticamente idénticos al base (66,30 % frente a 66,40 % normalizado), con una ligera degradación de +0,12 % de BPB.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo es base, sin alineación documentada (no se reporta RLHF ni DPO).
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Longitud de contexto no especificada: no se puede asumir la ventana del OLMoE base sin verificar la configuración local.
- Licencia Apache 2.0: permite uso comercial con atribución; debe conservarse el archivo NOTICE del repositorio.
- Requiere el paquete externo unloop_runtime para la inferencia en bucle; la model card no documenta su licencia ni su mantenimiento.
- La model card no especifica número de tokens de entrenamiento ni composición exacta del dataset de adaptación (solo cita HuggingFaceFW/fineweb-edu).

## Enlaces

- Hugging Face: https://huggingface.co/uncloseai/unOLMoE-1B-7B-0924
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0924
- Dataset de adaptación: HuggingFaceFW/fineweb-edu (referenciado en la model card; no se proporciona URL directa)
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
