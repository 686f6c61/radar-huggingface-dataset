# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r1

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r1` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimisation) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como artefacto de investigación dentro de un estudio denominado «native-preference-tuning» (configuración `s01c_language_medium`, semilla 11). El objetivo declarado es mejorar el rendimiento en razonamiento matemático de nivel escolar (GSM8K) en lengua `su` (sondanés), un idioma de bajos recursos, sin degradar el rendimiento en inglés.

El ajuste se realiza mediante LoRA sobre el modelo base y utiliza el conjunto de datos `sanggusti/gsm8k-su-rft-pairs` (345 filas). La evaluación publicada muestra una mejora de +6,67 puntos de precisión en `su` (de 0,2441 a 0,3108) y una variación mínima en inglés (+0,23 puntos, de 0,7908 a 0,7930), lo que sugiere que el ajuste preserva razonablemente las capacidades del modelo base.

Su relevancia radica en que documenta una receta reproducible de preferencias para idiomas de bajos recursos sobre un modelo de 2B, con hiperparámetros, revisión exacta del dataset y métricas con intervalos de confianza de Wilson. No obstante, se trata de un artefacto de investigación con rendimiento absoluto bajo en el idioma objetivo (31 % de precisión), no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo de modelo `qwen3_5_text`); ajuste fino con LoRA (adaptador KTO) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; el modelo base se denomina Qwen3.5-2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (sondanés) como idioma objetivo declarado; evaluación también en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino con LoRA de rango 16 (`lora_r: 16`), `lora_alpha: 32`, `lora_dropout: 0.05` y módulos lineales completos (`all-linear`), incluyendo proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones de estado `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`. El método de optimización es KTO (`loss_type: kto`) con `beta: 0.1`, sobre el dataset `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0105497c49c4352713cac1dffc24f576e`, 345 filas, cobertura 0,345).

Hiperparámetros de entrenamiento: `learning_rate: 5e-06`, `batch_size: 4`, `per_device_batch_size: 2`, `gradient_accumulation_steps: 2`, 3 épocas, `max_length: 3072`, `warmup_ratio: 0.03`, `weight_decay: 0.0`, `max_grad_norm: 1.0`, planificador coseno con `scheduler_num_cycles: 0.5`, `min_lr_ratio: 0.0` y `train_on_inputs: True`. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Generación de texto conversacional (`pipeline: text-generation`, etiqueta `conversational`).
- Razonamiento matemático de nivel escolar orientado a GSM8K, con evaluación específica en `su` e inglés.
- Ajuste por preferencias con KTO para alinear respuestas en el idioma objetivo.
- Soporte del idioma `su` (sondanés) como idioma de bajos recursos.
- Capacidad multilingüe heredada del modelo base Qwen3.5-2B (no detallada en la model card).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Investigación en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 11, configuración `s01c_language_medium`) frente al modelo base y a otras variantes del estudio, gracias a la trazabilidad de dataset, hiperparámetros y métricas.
- Evaluación de regresión multilingüe: permite medir cuánto se degrada el rendimiento en inglés al ajustar en `su` (delta de +0,23 puntos en la evaluación publicada), útil para diseñar estrategias de ajuste que no dañen el idioma dominante.
- Prototipado de tutores matemáticos en sondanés: el modelo puede generar explicaciones paso a paso para problemas aritméticos de GSM8K, aunque con una precisión absoluta del 31 % que exige validación humana.
- Generación de pares de preferencia y datos sintéticos: al estar entrenado con KTO sobre pares RFT, puede emplearse como generador candidato en pipelines de anotación para ampliar el dataset `gsm8k-su-rft-pairs`.
- Estudio de técnicas LoRA sobre modelos de 2B: los módulos objetivo (incluidas proyecciones de estado `in_proj_*`) y los hiperparámetros publicados permiten replicar el experimento en entornos con recursos limitados.
- Base para experimentos de destilación o currículo: el checkpoint puede servir como inicialización para ajustes posteriores en `su` con más datos o mayor rango LoRA, dado su bajo coste de inferencia al partir de un modelo de 2B.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo de 2048 tokens e intervalos de confianza de Wilson al 95 %. La referencia base es el modelo fijado evaluado en el mismo split; el delta es la diferencia en puntos de precisión.

| Evaluación | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7930 [0,770, 0,814] | 1319 | 0,7908 | +0,23 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint KTO nativo | 0,3108 [0,286, 0,336] | 1319 | 0,2441 | +6,67 | `sanggusti/gsm8k-su@f1708e79` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 3,9 GB en safetensors; el modelo base se denomina Qwen3.5-2B, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: compatible con `transformers` y con endpoints (`endpoints_compatible` en las etiquetas). No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia interna del propio estudio, el checkpoint se compara únicamente con su modelo base `Qwen/Qwen3.5-2B` en los dos conjuntos de evaluación (ver sección de benchmarks).

| Modelo | Parámetros | Contexto | Precisión GSM8K `su` | Precisión GSM8K `en` | Licencia |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r1` | no disponible (base 2B) | no disponible | 0,3108 | 0,7930 | MIT |
| `Qwen/Qwen3.5-2B` (base) | no disponible (2B) | no disponible | 0,2441 | 0,7908 | no disponible en esta ficha |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como «research artifact» y remite a los informes del estudio para delimitar su alcance.
- Precisión absoluta baja en el idioma objetivo: 0,3108 en `su` (IC 95 % [0,286, 0,336]), insuficiente para uso en producción sin supervisión humana.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o de tasas de alucinación; el ajuste por preferencias no garantiza corrección factual.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Cobertura de datos limitada: el entrenamiento usa 345 filas del dataset `gsm8k-su-rft-pairs` (cobertura 0,345), lo que restringe la generalización a dominios distintos de GSM8K.
- Longitud de contexto: no se especifica la ventana nativa del modelo; el entrenamiento se realizó con `max_length: 3072`, por lo que secuencias más largas no están validadas.
- Restricciones de licencia: licencia MIT, sin restricciones comerciales declaradas, aunque el estado de investigación desaconseja su uso directo en producción.
- Idiomas: solo se documenta evaluación en `su` e inglés; el comportamiento en otros idiomas es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
