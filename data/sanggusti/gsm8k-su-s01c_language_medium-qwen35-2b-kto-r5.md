# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r5

## Resumen

Checkpoint de ajuste fino por preferencias (KTO) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el autor sanggusti dentro de un estudio de ajuste por preferencias nativo (configuración `s01c_language_medium`). El modelo está especializado en el idioma `su` (sundanés) aplicado a la tarea de razonamiento matemático de GSM8K, con el objetivo de mejorar el rendimiento en un idioma de bajos recursos sin degradar el rendimiento en inglés.

Se trata de un artefacto de investigación: el ajuste se realizó mediante LoRA (r=16, alpha=32, todos los módulos lineales) con la pérdida KTO y un conjunto de datos de 345 filas (`sanggusti/gsm8k-su-rft-pairs`). El resultado reportado es una mejora de +7,28 puntos de precisión en sundanés (de 0,2441 a 0,3169) con una variación mínima en inglés (+0,45 puntos, de 0,7908 a 0,7953) sobre el mismo split de evaluación.

Es relevante porque documenta de forma reproducible un experimento de alineación por preferencias en un idioma de bajos recursos, con hiperparámetros, revisiones de datos y métricas de evaluación explícitas, lo que permite evaluar la viabilidad de transferir técnicas de RLHF/KTO a lenguas con poca cobertura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo `qwen3_5_text`, según tags del repo); detalles de capas y atención no disponibles |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere tamaño de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como spec del modelo; `max_length` de entrenamiento = 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (sundanés) según la model card; evaluación también en inglés (`en`) |
| Licencia | MIT (según frontmatter de la model card) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y aplica un ajuste LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, además de `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`). El método de alineación es KTO (`loss_type=kto`) con `beta=0.1`, sobre el dataset `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0`, 345 filas, cobertura 0,345).

Hiperparámetros de entrenamiento: `learning_rate=5e-06`, `n_epochs=3`, `batch_size=4`, `per_device_batch_size=2`, `gradient_accumulation_steps=2`, `lr_scheduler_type=cosine` con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `max_length=3072`, `train_on_inputs=True`, semilla 55. No se detalla la composición completa del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del KTO.

## Capacidades

- Generación de texto y razonamiento matemático orientado a problemas tipo GSM8K.
- Evaluación específica en sundanés (`su`) e inglés (`en`) con el scorer `numeric_match_locale`.
- Ajuste por preferencias mediante KTO sobre un modelo base de 2B (Qwen3.5-2B).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a `su` (entrenamiento) e inglés (evaluación de regresión); otros idiomas no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación en alineación de idiomas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar cómo KTO con LoRA afecta a un modelo de 2B en sundanés, comparando contra el base con las mismas revisiones de datos y splits de evaluación.
- Evaluación de regresión multilingüe: útil para medir si el ajuste en `su` degrada el rendimiento en inglés; el autor reporta +0,45 puntos en `en`, lo que permite validar que el ajuste no perjudica la tarea en el idioma de control.
- Razonamiento matemático en sundanés: aplicable a problemas aritméticos de primaria (GSM8K) en contexto educativo o de investigación lingüística, con una precisión reportada de 0,3169 en `su`.
- Generación de datos sintéticos de entrenamiento: el modelo ajustado puede usarse para producir pares de respuesta en sundanés que alimenten pipelines de destilación o aumento de datos en idiomas de bajos recursos.
- Línea base para comparativas de métodos de preferencia: al estar documentados los hiperparámetros (beta, lora_r, lr, épocas), es replicable como referencia frente a DPO, ORPO u otros métodos en el mismo idioma y tarea.
- Estudio de transferencia entre idiomas: permite analizar la brecha de rendimiento `en` vs `su` (0,7953 frente a 0,3169) y diseñar experimentos posteriores de aumento de datos o currículum de entrenamiento.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale` (primario), temperatura de decodificación 0,0, `max_tokens=2048`. Intervalos de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; delta es la diferencia en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7953 [0,773; 0,816] | 1319 | 0,7908 | +0,45 | `sanggusti/gsm8k-en@7b1298ef` |
| su | KTO nativo | 0,3169 [0,292; 0,343] | 1319 | 0,2441 | +7,28 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parámetros no está verificado y no se infiere tamaño de pesos ni VRAM a partir de él).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería indicada es `transformers`; no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 3,9 GB (dato del repo, no implica requisito de VRAM).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-su-s01c_language_medium-qwen35-2b-kto-r5`) | No disponible (base Qwen/Qwen3.5-2B) | No disponible (entrenamiento a 3072) | GSM8K `su`: 0,3169; `en`: 0,7953 | MIT | Hugging Face, 37 descargas |
| Qwen/Qwen3.5-2B (base) | No disponible en la información | No disponible | GSM8K `su`: 0,2441; `en`: 0,7908 | No disponible en la información | Hugging Face |
| Alternativas de la misma categoría (otros ajustes KTO/DPO sobre Qwen3.5-2B en idiomas de bajos recursos) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "research artifact" y remite a los informes del estudio para el alcance.
- Precisión baja en sundanés: 0,3169 sobre GSM8K, lo que limita su uso en producción para tareas matemáticas en ese idioma.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 2B ajustado con LoRA sobre 345 filas, la fiabilidad fuera de la distribución de GSM8K no está garantizada.
- Limitaciones de idioma: entrenado solo en `su`; el resto de idiomas no está cubierto.
- Restricciones de licencia: MIT según la model card, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-2B antes de uso comercial, ya que no se detalla en la información disponible.
- Caveat de producción: el ajuste se hizo con `train_on_inputs=True` y `max_length=3072`; no hay datos de latencia, throughput ni cuantizaciones validadas.
- El recuento de parámetros del repo no está verificado; no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
