# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r1

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r1` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste de preferencias nativo (configuracion `s01c_language_medium`) orientado a idiomas de bajos recursos, en concreto el idioma `su` (sundanes), y se centra en tareas de razonamiento aritmetico del conjunto GSM8K.

El modelo se ha entrenado con LoRA sobre todas las capas lineales y un conjunto de datos de 345 filas de pares de preferencia (`sanggusti/gsm8k-su-rft-pairs`). Su relevancia es fundamentalmente investigadora: documenta el impacto de DPO en un idioma de bajos recursos y compara la precision nativa en `su` frente a la regresion en ingles. El autor lo declara explicitamente como artefacto de investigacion.

El checkpoint se publica en formato safetensors con la libreria `transformers`, ocupa 3,9 GB en el repositorio y ha registrado 43 descargas y 0 likes desde su creacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no inferir tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la ficha; el entrenamiento uso `max_length` de 3072 |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | `su` (sundanes) segun la model card; evaluacion tambien en ingles (`en`) |
| Licencia | MIT (segun la model card) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 3,9 GB |
| Metodo de ajuste | DPO con perdida sigmoide y LoRA (rango 16, alpha 32) |
| Modelo base | Qwen/Qwen3.5-2B |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con etiqueta de arquitectura `qwen3_5_text`. Sobre esa base se aplica un ajuste fino mediante LoRA con rango `r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo que cubren todas las proyecciones lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`). La presencia de modulos `in_proj_*` sugiere componentes de atencion lineal o hibrida dentro de la arquitectura Qwen3.5, aunque la ficha no detalla su funcionamiento.

El entrenamiento emplea DPO con funcion de perdida sigmoide (`loss_types: ['sigmoid']`), `beta=0.1`, 3 epocas, tasa de aprendizaje `5e-06` con scheduler coseno y `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `batch_size=4` con `gradient_accumulation_steps=4` y `per_device_batch_size=1`. La longitud maxima de secuencia es 3072 con `truncation_mode: keep_end` y `train_on_inputs: True`. El conjunto de datos es `sanggusti/gsm8k-su-rft-pairs` (revision `3dd765e0`), con 345 filas y una cobertura de 0.345. No se documenta el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto y razonamiento aritmetico orientado a problemas de GSM8K.
- Resolucion de problemas matematicos de nivel escolar en sundanes (`su`) e ingles (`en`).
- Ajuste por preferencias que mejora la precision nativa en `su` respecto al modelo base (+5,61 puntos).
- Capacidad multilingue limitada a los idiomas evaluados (`su` e `en`); no se documentan otros.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documentan capacidades de codigo ni de generacion estructurada.

## Casos de uso

- Investigacion sobre ajuste de preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 11, configuracion `s01c_language_medium`) para medir el efecto de DPO sigmoide frente al modelo base en `su`.
- Evaluacion de regresion multilingue: permite cuantificar cuanto se degrada o mejora el rendimiento en ingles al ajustar en sundanes, con una delta documentada de +2,81 puntos en `en`.
- Prototipado de tutoria matematica en sundanes: el modelo puede resolver problemas aritmeticos de GSM8K en `su` con una precision del 30,02 %, util para validar pipelines de evaluacion antes de escalar a modelos mayores.
- Generacion de datos sinteticos de preferencia: al estar entrenado sobre pares de preferencia, puede emplearse para estudiar la calidad de las respuestas generadas en `su` y alimentar ciclos iterativos de DPO.
- Benchmarking de tecnicas de cuantizacion: al publicarse en safetensors, es un candidato para medir el impacto de cuantizaciones GGUF o AWQ en tareas de razonamiento en idiomas de bajos recursos.
- Reproducibilidad de estudios: el linaje documentado (configuracion de serie, pines de datasets, exportaciones de evaluacion) permite reproducir el experimento en entornos de investigacion con `transformers`.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0.0 y `max_tokens` 2048. Intervalos de confianza de Wilson al 95 %. La referencia base es el modelo base evaluado en el mismo split.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0.8188 [0.797, 0.839] | 1319 | 0.7908 | +2.81 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint DPO-sigmoide nativo | 0.3002 [0.276, 0.326] | 1319 | 0.2441 | +5.61 | `sanggusti/gsm8k-su@f1708e79` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros no esta confirmado y el autor advierte de no inferir tamano de pesos ni VRAM a partir de el. El repositorio ocupa 3,9 GB en safetensors.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamano real del modelo base `Qwen/Qwen3.5-2B`, no verificado.
- Opciones de despliegue: `transformers` (libreria declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r1` | No verificado | No disponible (entrenamiento con max_length 3072) | 0.3002 en `su`, 0.8188 en `en` | MIT | Hugging Face (43 descargas) |
| `Qwen/Qwen3.5-2B` (base) | No verificado | No disponible | 0.2441 en `su`, 0.7908 en `en` | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No verificado | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo declara explicitamente como tal; no esta pensado para produccion.
- Precision nativa en `su` baja (30,02 %), insuficiente para aplicaciones reales sin validacion adicional.
- Riesgo de alucinacion no cuantificado; el modelo es pequeno (base 2B) y el ajuste se limita a 345 filas.
- Cobertura de datos baja: 0,345 sobre el conjunto de pares de preferencia, lo que limita la generalizacion.
- Idiomas soportados no documentados mas alla de `su` y `en`; no hay garantia de comportamiento en castellano ni en otros idiomas.
- Licencia MIT declarada en la model card, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- El recuento de parametros no esta verificado; no debe inferirse VRAM ni tamano de pesos a partir de el.
- Sin datos de sesgos conocidos, latencia ni throughput.
- El modelo base `Qwen/Qwen3.5-2B` puede tener sus propias restricciones de licencia no reflejadas aqui.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en
