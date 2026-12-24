# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r5

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-kto-r5` es un checkpoint de ajuste fino mediante KTO (Kahneman-Tversky Optimization) publicado por el usuario `sanggusti` sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de preference tuning nativo sobre datos de GSM8K en minangkabau (`min`), una lengua regional de Indonesia, dentro de una serie de experimentos denominada `s01c_language_medium`. El objetivo es mejorar el rendimiento aritmetico en un idioma de bajos recursos sin degradar demasiado el rendimiento en ingles.

El entrenamiento utiliza LoRA con `r=16`, `alpha=32` y todos los modulos lineales, sobre el dataset `sanggusti/gsm8k-min-rft-pairs` (329 filas). La evaluacion reportada muestra una mejora de +4,25 puntos en `min` (0,3199 frente a 0,2775 del base) y una perdida de -2,20 puntos en ingles (0,7688 frente a 0,7908), lo que ilustra el compromiso tipico de los ajustes por preferencia en entornos de bajos recursos. Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card (el entrenamiento uso `max_length=3072`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Minangkabau (`min`) como idioma objetivo del ajuste; multilingue heredado del base Qwen3.5-2B |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA fusionado o cargado sobre Qwen/Qwen3.5-2B, un modelo de la familia Qwen3.5 orientada a texto (`qwen3_5_text`). El ajuste se realizo con KTO (`loss_type: kto`, `beta: 0.1`), un metodo de optimizacion por preferencias que no requiere pares de preferencia emparejados. Los hiperparametros reportados incluyen `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `learning_rate=5e-06`, `n_epochs=3`, `batch_size=4`, `gradient_accumulation_steps=2`, `max_length=3072`, `warmup_ratio=0.03` y `lr_scheduler_type=cosine`. Los modulos entrenados abarcan todas las proyecciones lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`), lo que sugiere una arquitectura con componentes de atencion lineal o hibrida en el base.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y una cobertura de 0,329. El entrenamiento se realizo con `train_on_inputs=True`. La evaluacion se hizo con el scorer `numeric_match_locale`, temperatura 0,0 y `max_tokens=2048`, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos en minangkabau (`min`) e ingles.
- Razonamiento matematico de tipo GSM8K (problemas de primaria en varios pasos).
- Capacidades multilingues heredadas del base Qwen3.5-2B, aunque el ajuste se centra en `min`.
- Formato conversacional (tag `conversational`).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion en preference tuning para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion en estudios sobre KTO frente a otros metodos (DPO, RFT) en minangkabau, gracias a que el autor publica las metricas base y delta con intervalos de Wilson.
- Evaluacion de compromiso entre idiomas: util para medir cuanto se degrada el ingles (-2,20 puntos) al mejorar el idioma objetivo (+4,25 puntos) en un modelo de 2B, lo que informa decisiones sobre presupuesto de datos y regularizacion.
- Generacion de problemas aritmeticos educativos en minangkabau: el modelo puede resolver problemas de GSM8K adaptados al idioma, aunque con una precision del 32 % que lo hace adecuado solo para prototipos o revision humana.
- Reproduccion de experimentos: los hiperparametros, revisiones de dataset y ledger de estudio (`docs/experiments.md`) permiten replicar el ajuste en un entorno de investigacion con GPU de gama media.
- Fine-tuning posterior: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, puede usarse como punto de partida para nuevos ajustes o para fusionar con otros adaptadores en pipelines de investigacion.
- Benchmarking de metodos de alineacion: el checkpoint y su base permiten comparar KTO con otros metodos en el mismo split (`sanggusti/gsm8k-min@d468efb6`), util para validar implementaciones de entrenadores.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7688 [0,745; 0,791] | 1319 | 0,7908 | -2,20 | `sanggusti/gsm8k-en@675872dd` |
| min | Checkpoint KTO nativo | 0,3199 [0,295; 0,346] | 1319 | 0,2775 | +4,25 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamano del repo es de 3,9 GB, pero el recuento de parametros no esta verificado y no se debe inferir de ese dato.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al tratarse de un ajuste sobre un modelo de 2B, es plausible que quepa en GPU consumer de gama media-alta, pero no hay datos confirmados.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles (`endpoints_compatible`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `min` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-min-s01c_language_medium-qwen35-2b-kto-r5 | No disponible | No disponible | 0,3199 (GSM8K-min) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,2775 (GSM8K-min) | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- Precision baja en el idioma objetivo: 0,3199 en GSM8K-min, insuficiente para uso en produccion sin revision humana.
- Regresion en ingles: -2,20 puntos respecto al base, lo que puede afectar tareas en ingles si se usa el checkpoint directamente.
- Riesgo de alucinacion: no se documenta, pero es esperable en un modelo de 2B ajustado con datos limitados (329 filas).
- Cobertura de datos reducida: 329 filas con cobertura 0,329 sobre el dataset de pares RFT, lo que limita la generalizacion.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que deben verificarse antes de uso comercial.
- No se documentan limitaciones de contexto ni de idioma mas alla de las indicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
