# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r8

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r8` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) del modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como parte de un estudio de investigación sobre ajuste por preferencias en lenguas de bajos recursos ("native-preference-tuning study", configuración `s01c_language_medium`, semilla 88).

El objetivo declarado es mejorar el rendimiento en tareas aritméticas (GSM8K) en javanés (`jv`), una lengua de bajos recursos, manteniendo el rendimiento en inglés. El entrenamiento se realizó con LoRA sobre el modelo base, usando el dataset `sanggusti/gsm8k-jv-rft-pairs` (325 filas, cobertura 0.325) con `loss_type: kto`, `beta: 0.1`, `lora_r: 16` y `learning_rate: 5e-06`.

Es relevante como artefacto de investigación reproducible: la model card documenta hiperparámetros, revisiones de dataset y resultados de evaluación con intervalos de confianza de Wilson, lo que permite auditar la metodología. No obstante, el autor lo etiqueta explícitamente como "research artifact" y no está pensado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-2B (transformer, tag `qwen3_5_text`); ajuste fino con LoRA sobre todas las capas lineales |
| Parametros totales | no disponible (recuento de parámetros sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó `max_length: 3072`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | javanés (`jv`) declarado en la model card; inglés evaluado como regresión |
| Licencia | MIT (según la model card; la ficha de Hugging Face no la muestra) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen 3.5 en su variante de 2B parámetros (tag `qwen3_5_text`). Sobre él se aplica un ajuste fino con LoRA (`lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05`) en todos los módulos lineales (`all-linear`), incluyendo `gate_proj`, `v_proj`, `in_proj_qkv`, `k_proj`, `out_proj`, `down_proj`, `in_proj_z`, `q_proj`, `o_proj`, `up_proj`, `in_proj_a` e `in_proj_b`.

El método de alineación es KTO (`loss_type: kto`) con `beta: 0.1`, entrenado durante 3 épocas sobre el dataset `sanggusti/gsm8k-jv-rft-pairs` (325 filas, revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`). Hiperparámetros adicionales: `batch_size: 4`, `gradient_accumulation_steps: 2`, `per_device_batch_size: 2`, `learning_rate: 5e-06`, `lr_scheduler_type: cosine`, `warmup_ratio: 0.03`, `max_grad_norm: 1.0`, `weight_decay: 0.0`, `n_epochs: 3`, `train_on_inputs: True`, `max_length: 3072`. No se documentan innovaciones técnicas adicionales ni detalles sobre la composición del dataset de entrenamiento más allá del número de filas y la cobertura.

## Capacidades

- Generación de texto y razonamiento aritmético orientado a problemas de tipo GSM8K.
- Resolución de problemas matemáticos de varios pasos en javanés e inglés (evaluado con el scorer `numeric_match_locale`).
- Capacidad multilingüe limitada: el ajuste se centra en javanés (`jv`) y se evalúa la regresión en inglés (`en`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- El modelo se presenta como artefacto de investigación, sin garantías de robustez fuera del dominio de GSM8K.

## Casos de uso

- Investigación en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 88, configuración `s01c_language_medium`) frente a otras variantes del mismo estudio para medir el efecto de KTO en javanés.
- Evaluación de regresión multilingüe: útil para estudiar cuánto se degrada el rendimiento en inglés (delta +0,76 puntos en la evaluación reportada) al ajustar sobre datos en javanés.
- Experimentos de reproducibilidad: la model card documenta revisiones de dataset e hiperparámetros, lo que permite replicar el entrenamiento y comparar resultados con el modelo base.
- Análisis de metodologías de alineación (KTO frente a DPO u otras): el checkpoint es un ejemplo concreto de aplicación de KTO con LoRA sobre un modelo de 2B.
- Prototipado educativo: para demostrar cómo se documenta un estudio de ajuste fino con intervalos de confianza de Wilson y evaluación por locale.
- Base para experimentos posteriores de ajuste: al estar en formato `transformers`/safetensors, puede cargarse con la librería `transformers` y continuar el ajuste o fusionar los adaptadores LoRA.

## Benchmarks y rendimiento

Resultados reportados en la model card (scorer `numeric_match_locale`, temperatura 0.0, `max_tokens: 2048`, intervalos de Wilson al 95 %, `n = 1319`):

| Evaluación | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7983 [0,776; 0,819] | 1319 | 0,7908 | +0,76 |
| jv | Checkpoint KTO nativo | 0,2805 [0,257; 0,305] | 1319 | 0,2350 | +4,55 |

Datos de evaluación: `sanggusti/gsm8k-en@7b1298ef` y `sanggusti/gsm8k-jv@2b92d78b`. El delta se expresa en puntos de precisión (checkpoint menos base).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parámetros no está verificado y no se debe inferir del tamaño del repo de 3,9 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la librería `transformers` y pesos en safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + KTO LoRA) | no disponible | no disponible | jv: 0,2805; en: 0,7983 | MIT (model card) | Hugging Face (47 descargas) |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | jv: 0,2350; en: 0,7908 | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con otras alternativas de ajuste en javanés o con modelos de 2B de otros desarrolladores.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente "Research artifact; see the study reports for scope"; no está pensado para producción.
- Rendimiento bajo en javanés: precisión de 0,2805 en GSM8K-jv, insuficiente para uso fiable en aplicaciones reales.
- Riesgo de alucinación: no se documenta evaluación de alucinación ni de robustez fuera de GSM8K.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: el ajuste se centra en javanés; el resto de idiomas no se evalúa.
- Licencia: la model card declara MIT, pero la ficha de Hugging Face no muestra licencia; conviene verificar antes de uso comercial.
- Tamaño del dataset de entrenamiento muy reducido (325 filas, cobertura 0,325), lo que limita la generalización.
- No se documentan requisitos de hardware ni opciones de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
