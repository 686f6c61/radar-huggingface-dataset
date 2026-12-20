# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r2` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como artefacto de investigacion dentro de un estudio de ajuste nativo por preferencias sobre lenguas de bajos recursos, en concreto javanes (`jv`). El objetivo declarado es mejorar el rendimiento aritmetico en javanes (tarea GSM8K traducida) sin degradar el rendimiento en ingles.

El modelo se entrena con LoRA (r=16, alpha=32, todos los modulos lineales) sobre 325 pares de preferencia del dataset `sanggusti/gsm8k-jv-rft-pairs`, con longitud maxima de 3072 tokens y 3 epocas. La evaluacion reportada por el autor muestra una mejora de +3,11 puntos de exactitud en javanes (de 0,2350 a 0,2661) y +1,90 puntos en ingles (de 0,7908 a 0,8097) respecto al modelo base evaluado en el mismo split.

Su relevancia es metodologica mas que de producto: documenta de forma reproducible (semilla 22, hiperparametros completos, revisiones de dataset fijadas) como aplicar DPO a un modelo de 2B para razonamiento matematico en una lengua de bajos recursos, y hace publicos tanto los deltas como las limitaciones. No es un modelo de proposito general listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo `qwen3_5_text` segun tags; el detalle interno del base no se documenta en la ficha) |
| Parametros totales | No disponible (el recuento del Hub no esta verificado y no debe inferirse) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible como contexto de inferencia; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | Javanes (`jv`) como idioma objetivo de entrenamiento; ingles evaluado como regresion. El resto, no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y se adapta mediante LoRA con rango 16, alpha 32, dropout 0,05 y modulos objetivo que incluyen proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) ademas de proyecciones `in_proj_*` (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), lo que sugiere componentes de tipo SSM o hibridos en el bloque base. El ajuste se hace con DPO de perdida sigmoide (`beta` = 0,1), `learning_rate` = 5e-06, scheduler coseno con `warmup_ratio` = 0,03, `weight_decay` = 0,0, `max_grad_norm` = 1,0, batch efectivo de 16 (batch 4 x acumulacion 4, con `per_device_batch_size` = 1), 3 epocas, `truncation_mode` = keep_end y `train_on_inputs` = True.

Los datos de preferencia provienen de `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a...`), con 325 filas y cobertura 0,325. La evaluacion usa el scorer `numeric_match_locale` con temperatura 0,0 y 2048 tokens maximos de generacion, con intervalos de Wilson al 95 %. No se documentan en la informacion disponible innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en el formato del modelo base (`text-generation`, tag `conversational`).
- Razonamiento aritmetico de tipo GSM8K, con evaluacion especifica en javanes e ingles.
- Ajuste por preferencias orientado a respuestas correctas en problemas de matematica de primaria traducidos a javanes.
- Capacidad multilingue heredada del base: no documentada en la ficha; solo se evaluan `jv` y `en`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el entrenamiento se limita a pares de preferencia de GSM8K.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion reproducible en DPO para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion con hiperparametros y semilla documentados (semilla 22, `s01c_language_medium`), util para replicar o refutar el delta de +3,11 puntos en javanes.
- Evaluacion de regresion multilingue: permite medir si el ajuste en javanes degrada el ingles; el autor reporta +1,90 puntos en `gsm8k-en`, por lo que es un caso de estudio de transferencia positiva.
- Estudio de metodos de preferencia: al estar etiquetado como `dpo_sigmoid` y `lora`, se puede usar para comparar DPO sigmoide frente a otras variantes (IPO, KTO) sobre el mismo dataset de 325 pares.
- Prototipado de tutoria matematica en javanes: con 2048 tokens de generacion y temperatura 0,0, el modelo produce respuestas deterministas para problemas GSM8K, adecuado para demos internas de resolucion paso a paso en javanes.
- Analisis de calibracion y cobertura: los intervalos de Wilson publicados (0,243-0,291 en javanes) permiten usar el checkpoint como referencia para estimar varianza en conjuntos de evaluacion pequenos (n=1319).
- Generacion de datos sinteticos de preferencia: el checkpoint puede servir como generador de candidatos para ampliar `gsm8k-jv-rft-pairs` mas alla de las 325 filas actuales, siempre con revision humana.

## Benchmarks y rendimiento

Evaluacion del autor con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %:

| Eval | Condicion | Exactitud | n | Base | Delta (pp) | Datos |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8097 [0,788; 0,830] | 1319 | 0,7908 | +1,90 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint DPO sigmoide nativo | 0,2661 [0,243; 0,291] | 1319 | 0,2350 | +3,11 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no publica tamanos de pesos ni cuantizaciones, y el recuento de parametros del Hub no esta verificado; no debe inferirse a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; depende del tamano real del base `Qwen/Qwen3.5-2B`, que no se documenta aqui.
- Opciones de despliegue: compatible con `transformers` y con endpoints del Hub (`endpoints_compatible` en los tags). No se publican variantes GGUF, por lo que llama.cpp u Ollama requeririan conversion propia; vLLM y TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r2` | No disponible (base Qwen3.5-2B) | Entrenamiento 3072; inferencia no disponible | GSM8K jv 0,2661; en 0,8097 | MIT | Hugging Face, 83 descargas |
| `Qwen/Qwen3.5-2B` (base) | No disponible en esta ficha | No disponible | GSM8K jv 0,2350; en 0,7908 (mismo split) | No disponible en esta ficha | Hugging Face |
| Otros checkpoints DPO de la serie `s01c_language_medium` | No disponible | No disponible | No disponible (solo se documenta la semilla 22) | No disponible | No disponible |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor lo etiqueta como `research` y remite a los informes del estudio para el alcance; no esta pensado como modelo de produccion.
- Exactitud absoluta baja en javanes: 0,2661 sobre GSM8K, es decir, aproximadamente tres de cada cuatro problemas fallan. El intervalo de Wilson (0,243-0,291) indica incertidumbre apreciable con n=1319.
- Cobertura de datos limitada: solo 325 filas de preferencia (cobertura 0,325), lo que restringe la generalizacion fuera de la distribucion de GSM8K en javanes.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; el entrenamiento con DPO sobre respuestas matematicas no garantiza correccion fuera de dominio.
- Sesgos: no se documentan analisis de sesgo; el modelo hereda los del base `Qwen/Qwen3.5-2B`, no evaluados en esta ficha.
- Idiomas: solo se evaluan javanes e ingles; el comportamiento en castellano u otras lenguas no esta medido.
- Restricciones de licencia: MIT permite uso comercial, pero al derivar de `Qwen/Qwen3.5-2B` conviene verificar los terminos del modelo base antes de distribuirlo.
- Caveat de despliegue: `train_on_inputs` = True y `truncation_mode` = keep_end pueden afectar al formato esperado de las respuestas; no se documenta la plantilla de chat empleada.
- No se publican pesos cuantizados, por lo que el despliegue en entornos con VRAM limitada exige cuantizacion propia y validacion posterior.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion (javanes): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
