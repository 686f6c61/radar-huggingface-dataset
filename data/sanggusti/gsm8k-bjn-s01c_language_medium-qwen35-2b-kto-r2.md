# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r2

## Resumen

Checkpoint de ajuste fino por preferencias (KTO) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de ajuste fino con preferencias nativas para lenguas de bajos recursos. El objetivo concreto es mejorar el rendimiento en aritmetica de nivel escolar (GSM8K) en banjar (codigo ISO `bjn`), una lengua regional de Indonesia, partiendo de pares de respuestas generados por rejection fine-tuning (RFT) sobre el dataset `sanggusti/gsm8k-bjn-rft-pairs`.

El modelo se distribuye como adaptador LoRA (r=16, alpha=32, todos los modulos lineales) fusionado o asociado al base Qwen3.5-2B, con licencia MIT y formato safetensors. Su relevancia es metodologica: documenta de forma reproducible como el ajuste por preferencias con KTO puede elevar la precision en un idioma de bajos recursos (+9,02 puntos en `bjn`) sin degradar el ingles (+2,27 puntos), lo que resulta util para investigadores que trabajan en alineamiento multilingue con presupuestos de datos reducidos.

El checkpoint corresponde a la configuracion `s01c_language_medium`, semilla 22, con 422 filas de entrenamiento (cobertura 0,422) y 3 epocas. No es un modelo de proposito general, sino un artefacto de investigacion orientado a evaluar tecnicas de preference tuning en entornos de datos escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tipo `qwen3_5_text`), transformer con modulos lineales tipo SSM/attention hibrida segun los target modules del LoRA (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`) |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso `max_length` de 3072) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; ingles (`en`) evaluado como regresion; resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`). El ajuste se realiza con KTO (Kahneman-Tversky Optimization), una variante de optimizacion por preferencias que no requiere pares emparejados, con `beta` de 0,1 y `loss_type` kto.

Los hiperparametros documentados incluyen `learning_rate` 5e-06, `batch_size` 4 con `per_device_batch_size` 2 y `gradient_accumulation_steps` 2, scheduler coseno con `warmup_ratio` 0,03, `max_grad_norm` 1,0, `weight_decay` 0,0 y 3 epocas. El dataset de entrenamiento es `sanggusti/gsm8k-bjn-rft-pairs` (revision `ef600368cdfda4fadea303c982d21a5baa44e185`), con 422 filas y cobertura 0,422, generado mediante rejection fine-tuning sobre GSM8K traducido a banjar (`sanggusti/gsm8k-bjn`). El entrenamiento se ejecuta con `train_on_inputs` activado y `max_length` de 3072.

## Capacidades

- Generacion de texto conversacional en banjar (`bjn`) y en ingles.
- Razonamiento aritmetico de nivel escolar (GSM8K) en banjar, con mejora medida de +9,02 puntos sobre el base.
- Resolucion de problemas matematicos de varios pasos con el esquema de respuesta esperado por el scorer `numeric_match_locale`.
- Capacidad multilingue heredada del base Qwen3.5-2B (no evaluada en esta ficha).
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion en alineamiento multilingue: el checkpoint sirve como punto de comparacion reproducible (semilla 22, configuracion `s01c_language_medium`) para medir el efecto de KTO frente a otros metodos de preference tuning en lenguas de bajos recursos.
- Evaluacion de tecnicas de preferencias con datos escasos: con solo 422 filas de entrenamiento y 3 epocas, el modelo demuestra que KTO con LoRA puede producir mejoras medibles en un idioma con pocos recursos, util para disenar pipelines de ajuste con presupuestos limitados.
- Educacion matematica en banjar: el modelo puede generar explicaciones paso a paso de problemas aritmeticos escolares en banjar, aprovechando su entrenamiento especifico sobre GSM8K traducido.
- Generacion de datos sinteticos para idiomas de bajos recursos: las respuestas del checkpoint pueden usarse como candidatas para rejection sampling o para construir nuevos pares de preferencias en banjar.
- Control de regresion multilingue: al mantener y mejorar el rendimiento en ingles (+2,27 puntos), el modelo puede emplearse como referencia para verificar que el ajuste en un idioma minoritario no degrada el rendimiento en ingles.
- Prototipado de asistentes conversacionales en banjar: el modelo puede integrarse en demos de transformers para conversaciones multi-turno en banjar, aunque su alcance es de investigacion y no de produccion.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale` (principal), temperatura de decodificacion 0,0 y maximo de 2048 tokens. Intervalos de confianza Wilson al 95 %.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | checkpoint KTO nativo | 0,4352 [0,409, 0,462] | 1319 | 0,3450 | +9,02 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | regresion en ingles, checkpoint KTO | 0,8135 [0,792, 0,834] | 1319 | 0,7908 | +2,27 | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repo es de 3,9 GB, pero no se infiere de ahi el tamano de pesos ni la VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (libreria declarada, con `endpoints_compatible` en los tags); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r2` | No disponible (base Qwen3.5-2B + LoRA) | No disponible | GSM8K bjn: 0,4352; en: 0,8135 | MIT | Hugging Face (49 descargas) |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | GSM8K bjn: 0,3450; en: 0,7908 | No disponible | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | No disponible | No disponible | No disponible | MIT | No disponible |

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica `pool_exclude` y un LID por debajo del umbral de 0,90, por lo que la calidad linguistica en banjar no esta plenamente validada.
- La precision en banjar es de 0,4352, baja en terminos absolutos; el modelo no es fiable para tareas matematicas en produccion.
- Riesgo de alucinacion en razonamiento aritmetico fuera del dominio GSM8K.
- Licencia MIT: permite uso comercial, pero el modelo es un artefacto de investigacion sin garantias de robustez.
- Capacidad multilingue fuera de `bjn` y `en` no evaluada.
- No se documentan restricciones de contexto ni comportamiento en conversaciones largas; el entrenamiento uso `max_length` 3072.
- El recuento de parametros del repo no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion bjn: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion en: https://huggingface.co/datasets/sanggusti/gsm8k-en
