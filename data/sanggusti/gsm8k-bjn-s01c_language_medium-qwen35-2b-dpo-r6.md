# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r6

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r6` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino por preferencias nativo (`s01c_language_medium`, semilla 66) orientado a mejorar el razonamiento aritmetico en banjar (`bjn`), una lengua de Indonesia con recursos limitados, usando pares de preferencia derivados de GSM8K traducidos a ese idioma.

El modelo se distribuye como adaptador LoRA sobre el modelo base, con rango 16 y `lora_alpha` 32 aplicado a todas las capas lineales, y se ha entrenado durante 3 epocas sobre 422 filas del dataset `sanggusti/gsm8k-bjn-rft-pairs`. Su relevancia es metodologica: documenta de forma reproducible el efecto de DPO sigmoide sobre un modelo de 2B de parametros en un idioma de bajos recursos, con evaluacion tanto en banjar como en ingles para medir regresion.

El resultado principal es una mejora de +2,96 puntos porcentuales en exactitud de coincidencia numerica en banjar (0,3745 frente a 0,3450 del base) y +1,52 puntos en ingles (0,8059 frente a 0,7908), lo que sugiere que el ajuste no degrada el rendimiento multilingue del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `Qwen/Qwen3.5-2B`, tipo `qwen3_5_text`) con adaptador LoRA |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos ni VRAM a partir de el) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso `max_length` 3072) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; ingles (`en`) evaluado para regresion; el resto, no disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (rango 16, `lora_alpha` 32, `lora_dropout` 0,05) sobre `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen 3.5. Los modulos objetivo cubren todas las proyecciones lineales del bloque de atencion y del MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`) y tambien las proyecciones de estado del bloque hibrido (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), lo que indica que el modelo base incorpora componentes de tipo SSM o atencion lineal junto a la atencion estandar.

El ajuste se realizo con DPO de perdida sigmoide (`beta` 0,1), `learning_rate` 5e-06, programacion coseno con `warmup_ratio` 0,03, `weight_decay` 0,0, `max_grad_norm` 1,0, `batch_size` 4 con `gradient_accumulation_steps` 4 (`per_device_batch_size` 1), 3 epocas, `max_length` 3072, `truncation_mode` `keep_end` y `train_on_inputs` activado. Los datos provienen de `sanggusti/gsm8k-bjn-rft-pairs` en la revision `ef600368cdfda4fadea303c982d21a5baa44e185`, con 422 filas y cobertura 0,422.

## Capacidades

- Generacion de texto conversacional en formato de chat.
- Razonamiento aritmetico de varios pasos sobre problemas de tipo GSM8K, con respuesta numerica final.
- Comprension y generacion en banjar (`bjn`) dentro del alcance del conjunto de entrenamiento.
- Mantenimiento del rendimiento en ingles tras el ajuste (0,8059 de exactitud en `gsm8k-en`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible; el entrenamiento se limita a problemas aritmeticos.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en ajuste fino por preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 66, configuracion `s01c_language_medium`) frente a otros metodos y semillas del mismo estudio.
- Evaluacion de regresion multilingue: al incluir metricas en ingles ademas de banjar, permite medir si el ajuste en un idioma de bajos recursos degrada el rendimiento del modelo base en otro idioma.
- Tutoria aritmetica en banjar: el modelo puede resolver problemas verbales de primaria en banjar con una exactitud del 37,45 % en el split evaluado, util como base para prototipos educativos que requieran mejora adicional.
- Generacion de pares de preferencia sinteticos: el modelo ajustado puede usarse para muestrear respuestas candidatas en banjar que alimenten nuevas rondas de DPO o RFT.
- Estudio de hiperparametros de DPO: la configuracion completa (beta, rango LoRA, modulos objetivo, truncation mode) permite reproducir y variar sistematicamente el efecto de cada eleccion.
- Linea base para modelos Qwen 3.5 de 2B en tareas de matematicas con contexto largo: el entrenamiento con `max_length` 3072 y `keep_end` documenta el comportamiento de truncado en cadenas de razonamiento largas.
- Despliegue ligero en entornos con recursos limitados: al ser un adaptador sobre un modelo de 2B, puede cargarse junto al base en GPUs de consumo para pruebas de investigacion.

## Benchmarks y rendimiento

Evaluacion con el scorer `numeric_match_locale` (principal), temperatura de decodificacion 0,0 y `max_tokens` 2048. Los intervalos son Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; delta es la diferencia en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | Checkpoint DPO-sigmoide nativo | 0,3745 [0,349, 0,401] | 1319 | 0,3450 | +2,96 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | Regresion en ingles, checkpoint DPO | 0,8059 [0,784, 0,826] | 1319 | 0,7908 | +1,52 | `sanggusti/gsm8k-en@675872dd` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la libreria declarada es `transformers` y el repo esta marcado como `endpoints_compatible`; no se documentan opciones de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 3,9 GB, que incluye los pesos del adaptador y artefactos asociados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (bjn / en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r6` | No disponible (base Qwen3.5-2B + LoRA) | No disponible | 0,3745 / 0,8059 | MIT | Hugging Face, 71 descargas |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 0,3450 / 0,7908 | No disponible en la informacion | Hugging Face |
| Otros checkpoints del mismo estudio `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica `pool_exclude` con puntuacion LID por debajo del umbral de 0,90, por lo que la calidad de los datos en banjar no esta garantizada.
- Exactitud absoluta baja en banjar (0,3745): el modelo falla en aproximadamente dos de cada tres problemas del split evaluado, por lo que no es adecuado para uso autonomo en produccion sobre esa tarea.
- El ajuste se limita a problemas aritmeticos de tipo GSM8K; no hay evidencia de mejora en otras tareas de razonamiento, codigo o generacion general.
- Riesgo de alucinacion: no se documenta evaluacion de fidelidad ni de tasas de respuesta incorrecta mas alla de la coincidencia numerica.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia, no disponible en la informacion proporcionada y que debe verificarse antes de uso comercial.
- El recuento de parametros del repo no esta verificado; no debe usarse para estimar requisitos de memoria.
- Checkpoint de investigacion con 0 likes y 71 descargas: sin validacion comunitaria ni soporte mantenido.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion en banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
