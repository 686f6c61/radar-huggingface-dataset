# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r1

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r1` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino por preferencias nativo (`s01c_language_medium`, semilla 11) orientado a lenguas de bajos recursos, en concreto el idioma min (minangkabau, una lengua austronesia de Indonesia). El modelo se entrenó con LoRA sobre un conjunto de 329 pares de preferencia derivados de GSM8K traducidos a min.

Su relevancia radica en que documenta un experimento reproducible de alineamiento en un idioma de bajos recursos con un modelo pequeno (2B parametros), midiendo tanto la mejora en el idioma objetivo como la regresion en ingles. El checkpoint reporta una exactitud de 0,3146 en el conjunto de evaluacion en min (frente a 0,2775 del modelo base, +3,71 puntos) y 0,7961 en ingles (frente a 0,7908, +0,53 puntos). Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, basada en Qwen/Qwen3.5-2B (tipo `qwen3_5_text`) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (longitud maxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | min (minangkabau); evaluado tambien en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de 2B parametros, y se ajusta mediante LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos lineales objetivo (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`). El metodo de alineamiento es DPO con perdida sigmoide (`dpo_sigmoid`), `beta=0.1`, `learning_rate=5e-06`, `batch_size=4` con `gradient_accumulation_steps=4`, `n_epochs=3`, `max_length=3072`, `truncation_mode=keep_end`, `warmup_ratio=0.03`, `lr_scheduler_type=cosine` y `max_grad_norm=1.0`. La semilla es 11.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y una cobertura de 0,329. La evaluacion emplea el scorer `numeric_match_locale` con temperatura de decodificacion 0,0 y `max_tokens=2048`, con intervalos de confianza de Wilson al 95 %. El checkpoint se genero el 10 de diciembre de 2026 y se actualizo el 17 de diciembre de 2026.

## Capacidades

- Generacion de texto conversacional en formato de chat (`conversational`).
- Razonamiento aritmetico y resolucion de problemas matematicos de tipo GSM8K, en min y en ingles.
- Ajuste fino por preferencias que mejora la exactitud numerica en el idioma objetivo.
- Capacidad multilingue limitada: entrenado en min y evaluado en ingles; no se documentan otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- El modelo declara compatibilidad con endpoints (`endpoints_compatible`).

## Casos de uso

- Investigacion en alineamiento de lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar el efecto de DPO sigmoide sobre un modelo de 2B en minangkabau, comparando deltas frente al modelo base con intervalos de Wilson.
- Evaluacion de regresion multilingue: el par de metricas en min e ingles permite medir si el ajuste por preferencias degrada la capacidad en ingles mientras mejora el idioma objetivo.
- Generacion de respuestas aritmeticas en min: util para prototipar asistentes educativos en minangkabau sobre problemas de matematicas de primaria, con la advertencia de que la exactitud es baja (0,3146).
- Reproduccion de experimentos: los hiperparametros, revisiones de dataset y configuracion de serie (`configs/series/s01c_language_medium.yaml`) permiten replicar el entrenamiento con LoRA sobre el modelo base.
- Analisis de datos de preferencia: los 329 pares de `gsm8k-min-rft-pairs` pueden reutilizarse para entrenar o evaluar otros metodos de alineamiento sobre el mismo modelo base.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B, puede combinarse o continuarse con otros adaptadores en estudios comparativos de alineamiento.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, `max_tokens=2048`, intervalos de Wilson al 95 %:

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,7961 [0,773; 0,817] | 1319 | 0,7908 | +0,53 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint DPO sigmoide nativo | 0,3146 [0,290; 0,340] | 1319 | 0,2775 | +3,71 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parametros no esta verificado y no se infiere tamano de pesos ni VRAM a partir de el).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: transformers (libreria declarada); el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Tamano del repositorio: 3,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r1 | no disponible (base 2B) | no disponible | 0,3146 en min; 0,7961 en en | MIT | Hugging Face (147 descargas) |
| Qwen/Qwen3.5-2B (modelo base) | 2B (segun nombre del modelo) | no disponible | 0,2775 en min; 0,7908 en en | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica que es un `research artifact` y remite a los informes del estudio para el alcance.
- Exactitud baja en el idioma objetivo: 0,3146 en min, lo que limita su uso en produccion para tareas aritmeticas.
- Conjunto de entrenamiento pequeno: 329 pares de preferencia, con cobertura de 0,329, lo que restringe la generalizacion.
- Sesgos conocidos: no disponibles.
- Riesgo de alulcinacion: no se documenta; al tratarse de un modelo de 2B ajustado con DPO sobre datos aritmeticos, cabe esperar respuestas plausibles pero incorrectas fuera del dominio evaluado.
- Limitaciones de contexto e idioma: solo se documenta min y evaluacion en ingles; la longitud de contexto del modelo base no esta disponible.
- Licencia MIT: permite uso comercial segun los terminos de la licencia, pero el modelo es un artefacto de investigacion sin garantias de calidad.
- Caveat para produccion: el checkpoint es un adaptador LoRA sobre Qwen3.5-2B; debe cargarse junto con el modelo base y no como modelo independiente.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
