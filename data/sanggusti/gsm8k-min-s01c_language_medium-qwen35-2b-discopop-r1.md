# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r1

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r1` es un checkpoint de ajuste fino por preferencias del estudio de preference tuning nativo del autor `sanggusti`, construido sobre el modelo base `Qwen/Qwen3.5-2B`. El objetivo es mejorar el rendimiento en tareas aritmeticas de GSM8K en el idioma `min` (tag de idioma de Minangkabau, clasificado por el autor como idioma indonesio de bajos recursos), partiendo de un dataset de 329 pares de preferencia (`sanggusti/gsm8k-min-rft-pairs`).

El metodo empleado es DiscOpop, una combinacion de DPO con una perdida SFT adicional sobre la respuesta elegida (`loss_types: ['discopop', 'sft']`, pesos `[1.0, 1.0]`). Se trata de un adaptador LoRA de rango 16 sobre todas las capas lineales del transformer, con `lora_alpha` de 32 y `lora_dropout` de 0.05. El entrenamiento se realizo durante 3 epocas con `learning_rate` de 5e-6, `beta` de 0.1 y `max_length` de 3072.

Es relevante como artefacto de investigacion en el ambito del ajuste fino multilingue de bajos recursos: documenta de forma reproducible (revision de dataset, hiperparametros, semilla 11, evaluacion con intervalos de Wilson al 95 %) el efecto marginal de un ajuste por preferencias sobre un modelo de 2B en un idioma de bajos recursos, comparandolo con la referencia base en el mismo split.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); adaptador LoRA sobre capas lineales |
| Parametros totales | No disponible (el recuento sin verificar no debe usarse para inferir tamano; el modelo base es `Qwen/Qwen3.5-2B`) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion proporcionada) |
| Longitud de contexto | No disponible (la longitud maxima de entrenamiento fue 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (idioma de bajos recursos, indonesio); evaluacion tambien en ingles (`en`) como regresion |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un ajuste LoRA de rango 16 con `lora_alpha` 32 sobre todos los modulos lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `down_proj`, `gate_proj` y las proyecciones de entrada `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`. La presencia de proyecciones `in_proj_*` sugiere componentes de atencion o estado de tipo hibrido en el modelo base, aunque la model card no describe la arquitectura interna de `Qwen/Qwen3.5-2B`.

El entrenamiento usa DiscOpop, una variante de DPO con perdida SFT adicional sobre la respuesta elegida, con `discopop_tau` de 0.05 y `beta` de 0.1. Los datos son 329 filas del dataset `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`), con cobertura 0.329. Hiperparametros: batch efectivo de 16 (`batch_size` 4, `per_device_batch_size` 1, `gradient_accumulation_steps` 4), 3 epocas, scheduler coseno con `warmup_ratio` 0.03 y `scheduler_num_cycles` 0.5, `weight_decay` 0.0, `max_grad_norm` 1.0, `truncation_mode` `keep_end` y `train_on_inputs` True. Semilla 11.

## Capacidades

- Generacion de texto conversacional y resolucion de problemas aritmeticos de tipo GSM8K.
- Razonamiento paso a paso sobre problemas de matematicas de primaria (el dataset de entrenamiento son pares de preferencia derivados de GSM8K).
- Capacidad multilingue limitada: el ajuste se centra en `min`, con evaluacion de regresion en ingles.
- Ajuste por preferencias que favorece respuestas elegidas frente a rechazadas en el dominio de GSM8K en `min`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- Capacidades heredadas del modelo base `Qwen/Qwen3.5-2B` no detalladas en la model card.

## Casos de uso

- Investigacion reproducible en ajuste por preferencias multilingue: el checkpoint sirve como punto de comparacion para estudiar el efecto de DPO + SFT sobre un modelo de 2B en un idioma de bajos recursos, con datos de evaluacion y semilla documentados.
- Evaluacion de regresion en ingles: permite medir si el ajuste en `min` degrada el rendimiento en `en` (delta documentado de +0.53 puntos sobre la base en GSM8K en ingles).
- Generacion de soluciones aritmeticas en `min`: el modelo puede resolver problemas de GSM8K en ese idioma, aunque con precision baja (0.2782), por lo que es adecuado para prototipos y no para produccion.
- Estudio de tecnicas de preferencia (DiscOpop): util como referencia para comparar variantes de perdida (DPO puro frente a DPO + SFT) en el mismo dataset y semilla.
- Base para experimentos de destilacion o ajuste posterior: al ser un adaptador LoRA sobre `Qwen/Qwen3.5-2B`, puede combinarse o servir de inicializacion en estudios de alineacion de bajos recursos.
- Docencia y formacion en NLP de bajos recursos: ejemplo completo de pipeline de entrenamiento y evaluacion con intervalos de Wilson, revisiones fijadas de dataset y registro de hiperparametros.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0.0, max tokens 2048, intervalos de Wilson al 95 %. La referencia base es el modelo base evaluado en el mismo split; delta en puntos de precision.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0.7961 [0.773, 0.817] | 1319 | 0.7908 | +0.53 | `sanggusti/gsm8k-en@675872dd` |
| min | Checkpoint DiscOpop nativo | 0.2782 [0.255, 0.303] | 1319 | 0.2775 | +0.08 | `sanggusti/gsm8k-min@d468efb6` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es de 2B parametros y el repo ocupa 3.9 GB, pero no se publican cifras de VRAM ni de cuantizacion.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible (no se documentan requisitos).
- Opciones de despliegue: `transformers` (libreria declarada); el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El unico punto de comparacion documentado es el modelo base `Qwen/Qwen3.5-2B` sobre el mismo split de evaluacion (ver tabla de benchmarks).

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- Precision baja en `min`: 0.2782 (IC 95 % [0.255, 0.303]), insuficiente para uso en produccion.
- Mejora marginal sobre la base: +0.08 puntos en `min` y +0.53 en `en`, dentro de la incertidumbre de los intervalos de Wilson.
- Dataset de entrenamiento pequeno (329 filas, cobertura 0.329), lo que limita la generalizacion.
- Riesgo de alucinacion en razonamiento aritmetico no cuantificado en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse por separado.
- No se documentan sesgos conocidos ni limitaciones de contexto o idioma mas alla del ambito del estudio.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en
