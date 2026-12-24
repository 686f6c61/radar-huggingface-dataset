# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r6

## Resumen

El modelo `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r6` es un checkpoint experimental de ajuste por preferencias (DPO con funcion sigmoide) derivado del modelo base Qwen/Qwen3.5-2B. Lo publica el usuario `sanggusti` como parte de un estudio de ajuste por preferencias nativo denominado `s01c_language_medium`, con foco en el idioma sundanés (`su`), una lengua de bajos recursos del grupo indonesio. El objetivo es mejorar la competencia numérica en sundanés utilizando un conjunto de datos reducido de pares de preferencia (345 filas) generado a partir de GSM8K traducido.

Es relevante porque ejemplifica una linea de investigacion sobre adaptacion de modelos pequenos multilingues a idiomas de bajos recursos mediante LoRA y DPO, partiendo de modelos ya capaces en ingles y matematicas. El checkpoint se distribuye como adaptador LoRA sobre el modelo base, con licencia MIT, y se evalua con un scorer de coincidencia numerica localizado (`numeric_match_locale`).

El modelo no es un producto listo para produccion: es un artefacto de investigacion con un tamaño de repositorio de 3.9 GB, 137 descargas y sin votos en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en el modelo base Qwen/Qwen3.5-2B, ajustado con LoRA y DPO sigmoide |
| Parametros totales | No disponible (el putuador indica 2B en la arquitectura base; alcance sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanes (`su`) como idioma objetivo; evaluacion de regresion en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (repositorio de 3.9 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y aplica un ajuste LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos lineales seleccionados (`in_proj_qkv`, `in_proj_b`, `k_proj`, `v_proj`, `gate_proj`, `down_proj`, `o_proj`, `in_proj_a`, `up_proj`, `in_proj_z`, `out_proj`, `q_proj`), lo que sugiere una arquitectura base con componentes de atencion lineales o hibridos. El ajuste se realiza con DPO sigmoide (`loss_types: ['sigmoid']`, `beta=0.1`), `learning_rate=5e-06`, `weight_decay=0.0`, `max_grad_norm=1.0`, `warmup_ratio=0.03` y planificador coseno (0.5 ciclos) durante 3 epocas con `per_device_batch_size=1`, `batch_size=4` y `gradient_accumulation_steps=4`. La longitud maxima de secuencia es 3072 y se usa `truncation_mode: keep_end`, con `train_on_inputs: True` y semilla 66.

Los datos provienen de `sanggusti/gsm8k-su-rft-pairs` (revision `3dd765e0105497c49c4352713cac1dffc24f576e`), con 345 filas y cobertura reportada de 0.345.

## Capacidades

- Generacion de texto conversacional en el idioma objetivo (`su`).
- Resolucion de problemas matematicos aritmeticos derivados de GSM8K, con evaluacion mediante coincidencia numerica localizada.
- Capacidades heredadas del modelo base Qwen/Qwen3.5-2B (no detalladas en la informacion disponible).
- Regresion controlada en ingles, con evaluacion en GSM8K-en.
- Sin datos disponibles sobre tool calling, uso de agentes, vision, audio o modo de razonamiento explicito.

## Casos de uso

- Investigacion academica sobre adaptacion a idiomas de bajos recursos: el checkpoint sirve como punto de comparacion en experimentos de DPO con LoRA sobre GSM8K traducido a sundanés.
- Evaluacion de regresion multilingue: permite medir cuanto se degrada el rendimiento en ingles (`0.7908` de base, `0.8120` tras el ajuste) al especializar el modelo en `su`.
- Prototipado de tutores aritmeticos en sundanés: el modelo responde a problemas de suma, resta y similares con la precision reportada (0.2934 de exactitud), suficiente para experimentacion con aviso de fiabilidad limitada.
- Reproduccion de estudios de preferencias: los hiperparametros, dataset y configuracion estan documentados, lo que facilita replicar el pipeline.
- Base para ajustes adicionales: al ser un adaptador LoRA sobre Qwen3.5-2B, puede combinarse o continuarse en nuevas rondas de entrenamiento.
- Comparacion de tecnicas de alineacion: util como referencia frente a variantes del mismo estudio (s01c_language_medium, seed 66).

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0.0, `max_tokens=2048`, intervalos de Wilson al 95 %:

| Eval | Condicion | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0.8120 [0.790, 0.832] | 1319 | 0.7908 | +2.12 |
| su | Checkpoint nativo DPO-sigmoide | 0.2934 [0.269, 0.319] | 1319 | 0.2441 | +4.93 |

El delta indica puntos de accuracy sobre el modelo base. No hay otros benchmarks disponibles.

## Requisitos de hardware

- El repositorio ocupa 3.9 GB, coherente con un modelo de ~2B en safetensors; el tamano exacto de pesos no esta verificado, por lo que no se infiere VRAM.
- VRAM estimada: no disponible con certeza; por el orden de magnitud de un modelo 2B, la inferencia en fp16 requeriria del orden de 4-5 GB y en cuantizacion de 4 bits bastante menos, pero es estimacion orientativa, no dato del autor.
- GPU recomendadas: no disponible en la informacion.
- Compatibilidad con GPU de consumo: probable en GPUs con 8 GB o mas en cuantizacion, no confirmado.
- Opciones de despliegue: `transformers` es la libreria indicada; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r6 | Base 2B (LoRA) | No disponible (max 3072 en entrenamiento) | en: 0.8120; su: 0.2934 | MIT | Hugging Face, 137 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | en: 0.7908; su: 0.2441 | No disponible | Hugging Face |
| Otras variantes del estudio s01c_language_medium | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un artefacto de investigacion; la model card indica explicitamente "Research artifact; see the study reports for scope".
- Precision en sundanés de 0.2934: baja en terminos absolutos, adecuada solo para experimentacion.
- El conjunto de entrenamiento tiene solo 345 filas, lo que limita la generalizacion.
- No hay informacion sobre sesgos del modelo ni sobre datos de alineacion adicional.
- Riesgo de alucinacion en razonamiento numerico no cuantificado en la informacion disponible.
- No se declaran cuantizaciones oficiales ni contexto efectivo mas alla de 3072 tokens de entrenamiento.
- El uso comercial esta permitido bajo MIT, pero el modelo no esta validado para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r6
- Dataset: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Eval en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Eval en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
