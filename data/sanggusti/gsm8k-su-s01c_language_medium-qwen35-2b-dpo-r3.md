# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r3

## Resumen
El modelo `gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r3` es un checkpoint experimental publicado por el usuario `sanggusti` dentro de un estudio de ajuste por preferencias denominado `s01c_language_medium`. Se construye sobre el modelo base `Qwen/Qwen3.5-2B` y aplica DPO (Direct Preference Optimization) con funcion de perdida sigmoidea sobre el dataset `sanggusti/gsm8k-su-rft-pairs` (345 filas), orientado al idioma `su` (sunda) en un contexto de lenguas con pocos recursos.

Su relevancia reside en que documenta de forma reproducible el efecto del ajuste por preferencias en un modelo pequeno (2B) sobre una lengua de bajos recursos: segun la evaluacion del autor, mejora la precision en `su` en 5 puntos (de 0,2441 a 0,2942) y en `en` en 2,12 puntos (de 0,7908 a 0,8120) con el scorer `numeric_match_locale` sobre 1319 ejemplos. Es, por tanto, un artefacto de investigacion para investigacion sobre alineamiento multilingue, no un modelo de proposito general.

El repositorio ocupa 3,9 GB, emplea `transformers` y `safetensors`, y se distribuye con licencia MIT. Los enlaces de linea de investigacion (configuracion de la serie, revisiones de datos, ledger de experimentos) se describen en la propia model card, aunque no se proporcionan URLs publicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) ajustado mediante LoRA + DPO de preferencias |
| Parametros totales | 2B (segun el modelo base `Qwen/Qwen3.5-2B`); recuento no verificado |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso `max_length` 3072) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin indicacion de cuantizaciones precomputadas) |
| Idiomas soportados | `su` (sunda) como idioma objetivo; evaluacion de regresion en `en` |
| Licencia | MIT |
| Formato de pesos | `safetensors` (via libreria `transformers`) |

## Arquitectura y entrenamiento
El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un ajuste LoRA (r=16, alpha=32, dropout 0,05, `all-linear`) seguido de entrenamiento por preferencias con DPO y perdida `sigmoid`, con beta=0,1. El entrenamiento se realizo sobre 345 filas del dataset `sanggusti/gsm8k-su-rft-pairs` (revision `3dd765e0`), con 3 epocas, learning rate 5e-6, scheduler coseno con `warmup_ratio` 0,03, `weight_decay` 0,0, `max_grad_norm` 1,0, `batch_size` 4 y `per_device_batch_size` 1 (`gradient_accumulation_steps` 4), `max_length` 3072, `truncation_mode` `keep_end`, `train_on_inputs` True y semilla 33.

Los modulos objetivo son lineales de atencion, MLP y proyecciones internas propias de la arquitectura (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_*`). La evaluacion se realizo con scorer `numeric_match_locale`, temperatura 0,0, 2048 tokens maximos e intervalos de confianza Wilson al 95 %. El arbol de linaje (configuracion de serie, revisiones de datos, exportaciones de evaluacion y ledger de experimentos) se describe en la model card, aunque no se listan enlaces publicos.

## Capacidades
- Generacion de texto conversacional en `su` (sunda) y en `en`, heredadas del modelo base Qwen3.5-2B.
- Razonamiento aritmetico tipo GSM8K (el dataset de ajuste proviene del conjunto GSM8K adaptado al idioma `su`), medido con `numeric_match_locale`.
- Capacidades generales del modelo base Qwen3.5-2B (lenguaje, codigo y razonamiento), no detalladas en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento de multiples pasos: no disponible en la informacion; el ajuste es de preferencias, no de encadenamiento explicito.
- Capacidades multilingues: restringidas al par `su`/`en` en la informacion disponible.
- Capacidades especiales (modo pensamiento, vision, audio): no disponible; la informacion no menciona modos multimodales ni de razonamiento extendido.

## Casos de uso
- Investigacion sobre alineamiento multilingue: reentrenar o comparar checkpoints DPO sobre una lengua de bajos recursos para medir el impacto de la perdida sigmoidea y del beta en tareas numericas.
- Evaluacion de regresion en ingles: verificar que el ajuste por preferencias no degrade el rendimiento en `en` (delta +2,12 puntos medidos) antes de adoptar la receta en produccion.
- Experimentos de investigacion en `su` con Google Summer of Code / Tesis doctoral sobre lenguas austronesias: usar el modelo como linea base para comparar con SFT y RLHF completo.
- Educacion y alfabetizacion en sunda: explotar el ajuste sobre problemas aritmeticos en `su` como ayuda educativa con supervision limitada.
- Reproduccion de pipelines de entrenamiento: reutilizar los hiperparametros (LoRA r=16, DPO sigmoid, 3 epocas, cosine) como receta de referencia en estudios con presupuesto de GPU pequeno.
- Prototipado de asistentes conversacionales locales en `su`: servir en `transformers` o vLLM en entornos con GPU consumer aprovechando el tamano 2B.
- Evaluacion de sesgos y robustez en lenguas de bajos recursos: usar el checkpoint y su contraparte base como comparativa controlada.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (scorer `numeric_match_locale`, temperatura 0,0, `max_tokens` 2048, n=1319, intervalos Wilson al 95 %):

| Evaluacion | Condicion | Precision | n | Base | Delta | Conjunto de evaluacion |
|---|---|---|---|---|---|---|
| `en` | DPO checkpoint (regresion en ingles) | 0,8120 [0,790; 0,832] | 1319 | 0,7908 | +2,12 | `sanggusti/gsm8k-en@675872dd` |
| `su` | DPO checkpoint (ajuste nativo) | 0,2942 [0,270; 0,319] | 1319 | 0,2441 | +5,00 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card. El recuento de parametros del propio checkpoint no esta verificado; el modelo base es de 2B y el repositorio ocupa 3,9 GB (pesos en safetensors), lo que sugiere que caben en GPU con al menos 8-12 GB en fp16/bf16, y menos si se cuantiza a GGUF.
- GPU recomendadas: no especificadas. El tamano del modelo base (2B) permite despliegue en A100, H100, RTX 4090, RTX 3090 y potentes tarjetas consumer.
- Cabe en GPU consumer: si, sujeta a la VRAM disponible; no se indican cifras exactas.
- Opciones de despliegue: `transformers` es la libreria declarada. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion; el tag `endpoints_compatible` sugiere compatibilidad con inferencia estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r3` | 2B (no verificado) | no disponible | 0,2942 en `su`; 0,8120 en `en` | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B | no disponible | 0,2441 en `su`; 0,7908 en `en` | segun modelo Qwen | Hugging Face |
| Otros modelos de 2B de la misma serie de estudio | no disponible | no disponible | no disponible | MIT (segun estudio) | Hugging Face |

La comparativa externa con modelos de 2B de proposito general no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Artefacto de investigacion: la model card declara explicitamente "Research artifact; see the study reports for scope". No esta orientado a uso en produccion sin evaluacion adicional.
- Precision absoluta baja en `su` (0,2942): el rendimiento en el idioma objetivo sigue siendo limitado incluso tras el ajuste.
- Intervalos de confianza amplios en `su` ([0,270; 0,319]) por el tamano muestral reducido (1319 ejemplos) y la linea base elevada en `en`.
- Datos de entrenamiento muy reducidos (345 filas), lo que favorece sobreajuste al dominio GSM8K y no garantiza generalizacion fuera de tareas aritmeticas.
- Sesgos conocidos: no disponibles; no se han documentado sesgos especificos del checkpoint ni del dataset.
- Riesgo de alucinacion: no cuantificado; el ajuste sobre un conjunto aritmetico no elimina la probabilidad de respuestas incorrectas o incoherentes en otros dominios.
- Limitaciones de contexto: la model card no publica la longitud de contexto del modelo base; el entrenamiento uso `max_length` 3072, lo que no garantiza la ventana real de inferencia.
- Restricciones de licencia: licencia MIT, uso comercial permitido segun los terminos de la licencia; no obstante, el uso de una licencia MIT no exime de cumplir con la licencia del modelo base Qwen.
- Caveats de produccion: no hay versiones cuantizadas oficiales, ni benchmarks de latencia, ni pruebas de robustez publicadas; el recuento de parametros no esta verificado.
- Idiomas: el alcance evaluado se limita a `su` y `en`; no hay evidencia de soporte multilingue adicional.

## Enlaces
- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en sunda: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Informe del estudio, paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada (la model card menciona `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `logs/` y `docs/experiments.md`, sin enlaces publicos).
