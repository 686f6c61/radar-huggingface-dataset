# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r4

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r4` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de investigacion sobre ajuste por preferencias nativo (`s01c_language_medium`) orientado a lenguas de bajos recursos, en concreto el idioma `min` (minangkabau, Indonesia), usando el conjunto de datos `sanggusti/gsm8k-min-rft-pairs`.

El modelo se distribuye como adaptador LoRA fusionado o checkpoint derivado del base, con licencia MIT, y su proposito principal es mejorar el rendimiento en tareas aritmeticas (estilo GSM8K) en minangkabau sin degradar significativamente el rendimiento en ingles. Es un artefacto de investigacion, no un modelo de produccion generalista.

La relevancia actual radica en que documenta un experimento reproducible de DPO sobre un modelo pequeno (familia Qwen3.5-2B) para un idioma de bajos recursos, con evaluacion comparativa frente al base en dos condiciones (ingles y minangkabau) y metricas con intervalos de confianza Wilson al 95 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B, tipo `qwen3_5_text`) |
| Parametros totales | No disponible (no verificado; el recuento de parametros del repo no debe usarse para inferir tamano) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (minangkabau); evaluado tambien en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta mediante DPO con perdida sigmoide (`dpo_sigmoid`) usando LoRA. La configuracion de LoRA emplea `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos lineales completos (`all-linear`), incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones especificas del bloque de atencion (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). El hiperparametro `beta` de DPO es 0.1.

El entrenamiento se realizo durante 3 epocas con `learning_rate=5e-06`, `batch_size=4`, `gradient_accumulation_steps=4`, `per_device_batch_size=1`, planificador coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `max_length=3072` con `truncation_mode=keep_end`. Se activa `train_on_inputs=True`. La semilla es 44.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y cobertura 0.329. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en minangkabau (`min`) e ingles.
- Razonamiento aritmetico y resolucion de problemas matematicos de estilo GSM8K, evaluado con el scorer `numeric_match_locale`.
- Ajuste por preferencias (DPO) para alinear respuestas en el idioma objetivo.
- Soporte de inferencia con `transformers` y endpoints compatibles.
- Capacidad multilingue limitada: el base Qwen3.5-2B es multilingue, pero el ajuste se centra en `min`.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como referencia reproducible de un experimento DPO sobre minangkabau, con hiperparametros y datos fijados por revision, adecuado para comparar tecnicas de alineacion.
- Evaluacion de regresion multilingue: permite medir si el ajuste en `min` degrada el rendimiento en ingles (delta de +0.61 puntos en el experimento), util para estudiar el trade-off entre idiomas.
- Generacion de respuestas aritmeticas en minangkabau: el modelo puede resolver problemas numericos sencillos en `min`, con una precision del 30.10 % en el conjunto de evaluacion, adecuado para prototipos de tutoria matematica en ese idioma.
- Base para experimentos de destilacion o continuacion del ajuste: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, se puede reutilizar como punto de partida para nuevos ciclos de DPO o SFT.
- Analisis de sesgo y alucinacion en modelos pequenos: su tamano reducido y su evaluacion acotada lo hacen util como caso de estudio de fallos en razonamiento numerico.
- Docencia y formacion: sirve como ejemplo practico de pipeline DPO con LoRA, con configuracion completa de hiperparametros y datos versionados.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0.0, max tokens 2048, intervalos Wilson al 95 %. El delta es la diferencia en puntos de precision frente al base evaluado en el mismo split.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0.7968 [0.774, 0.818] | 1319 | 0.7908 | +0.61 |
| min | Checkpoint DPO-sigmoid nativo | 0.3010 [0.277, 0.326] | 1319 | 0.2775 | +2.35 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos a partir de el).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r4` | No disponible (base Qwen3.5-2B) | No disponible | 30.10 % en `min`, 79.68 % en `en` | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 27.75 % en `min`, 79.08 % en `en` | No disponible en la informacion | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente que es un "research artifact" y remite a los informes del estudio para el alcance.
- Precision baja en minangkabau: 30.10 % en el conjunto de evaluacion, insuficiente para uso en produccion sin supervision humana.
- Riesgo de alucinacion en razonamiento numerico: al tratarse de un modelo de 2B ajustado con 329 filas, la fiabilidad en problemas complejos es limitada.
- Cobertura de datos reducida: el dataset de entrenamiento tiene 329 filas con cobertura 0.329, lo que limita la generalizacion.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse antes de uso comercial.
- Caveat de produccion: no se han publicado requisitos de hardware ni opciones de despliegue optimizadas; el checkpoint esta pensado para evaluacion e investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
