# sanggusti/dev-gsm8k-jv-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-jv-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint experimental de ajuste fino por preferencias desarrollado por el usuario sanggusti, obtenido a partir del modelo base Qwen/Qwen3.5-2B. El modelo se ha entrenado con el método DiscOpop (combinación de DPO con una pérdida SFT sobre la respuesta elegida) sobre un conjunto de pares de preferencia en javanés (`jv`) derivados de GSM8K, con el objetivo de estudiar el ajuste por preferencias nativo en lenguas de bajos recursos.

Se trata de un checkpoint de desarrollo (pilot/smoke run) dentro de un estudio más amplio denominado `s01a_language_medium`, con semilla 11. El repositorio ocupa 3,9 GB y está pensado para investigación, no para producción. Su relevancia radica en documentar empíricamente cómo el ajuste por preferencias afecta al rendimiento en razonamiento matemático en un idioma de bajos recursos, comparando la evaluación en javanés y en inglés sobre el mismo split.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | no disponible (recuento sin verificar; el repo ocupa 3,9 GB) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | javanés (`jv`) como idioma de entrenamiento; el base Qwen3.5-2B es multilingüe |
| Licencia | MIT (según la model card; el campo de licencia de la ficha de HF figura como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5, y se ajusta mediante LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones de estado `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). El método de entrenamiento es DiscOpop, que combina la pérdida DPO con una pérdida SFT sobre la respuesta elegida. Los hiperparámetros registrados incluyen `batch_size=4`, `learning_rate=0.0002`, 3 épocas, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-jv-rft-pairs` (revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con 325 filas y una cobertura de 0,325. El conjunto está formado por pares de preferencia generados por RFT sobre GSM8K traducido al javanés. La evaluación se realiza con el scorer `numeric_match_locale`, temperatura de decodificación 0,0 y máximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto y razonamiento matemático de tipo GSM8K, con ajuste específico sobre problemas aritméticos en javanés.
- Evaluación bilingüe: el mismo checkpoint se evalúa en javanés (`jv`) y en inglés (`en`), lo que permite medir transferencia entre idiomas.
- Ajuste por preferencias: el entrenamiento DPO + SFT sobre la respuesta elegida está orientado a alinear las respuestas con pares de preferencia.
- Capacidades heredadas del base Qwen/Qwen3.5-2B (generación, instrucciones, multilingüismo), aunque no se documentan explícitamente en la ficha.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 11, hiperparámetros fijados) para medir el efecto de DiscOpop frente al modelo base en javanés e inglés.
- Evaluación de transferencia lingüística: al evaluarse sobre `gsm8k-jv` y `gsm8k-en` con el mismo split de 1319 ejemplos, permite cuantificar cuánto del ajuste en javanés se traslada al inglés y viceversa.
- Reproducción de experimentos: los pines de datasets y las rutas de exportación de evaluación (`logs/<series>/<benchmark>/<lang>/<condition>/`) permiten replicar el pipeline completo en un entorno de investigación.
- Estudio de métodos de alineación: comparar DiscOpop (DPO + SFT sobre elegido) con DPO puro u otras variantes sobre el mismo conjunto de pares de preferencia.
- Generación de problemas aritméticos en javanés para análisis cualitativo: útil para inspeccionar errores de razonamiento paso a paso en un idioma de bajos recursos.
- Base para experimentos posteriores de ajuste: al ser un checkpoint intermedio con LoRA, puede servir de punto de partida para estudios de escalado de datos o de hiperparámetros en la misma serie.

## Benchmarks y rendimiento

Datos de evaluación publicados en la model card (scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %):

| Eval | Condición | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| jv | dev eval (fuera de la matriz) | 0,2244 [0,203, 0,248] | 1319 | ? | ? |
| en | dev eval (fuera de la matriz) | 0,7817 [0,759, 0,803] | 1319 | ? | ? |

Los valores de referencia del modelo base y los deltas no están registrados en el repositorio (aparecen como `?`). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos ni la VRAM a partir de ese dato.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la librería `transformers` y pesos en safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (DiscOpop sobre Qwen3.5-2B) | no disponible | no disponible | jv 0,2244; en 0,7817 (n=1319) | MIT (según model card) | Hugging Face, 47 descargas |
| Qwen/Qwen3.5-2B (base) | no disponible en la información | no disponible | no disponible (referencia sin registrar en el repo) | no disponible en la información | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos de ajuste por preferencias en javanés o de tamaño similar.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): los hiperparámetros más allá del nombre del run no están registrados en el repositorio, lo que dificulta la replicación exacta.
- Exactitud baja en javanés (0,2244) frente a inglés (0,7817): el ajuste en un idioma de bajos recursos no garantiza un rendimiento utilizable en producción.
- Los valores de referencia del modelo base y los deltas no están publicados, por lo que no se puede atribuir la mejora o el deterioro al método DiscOpop.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar antes de un uso comercial.
- El conjunto de entrenamiento tiene solo 325 filas y una cobertura de 0,325, lo que limita la generalización.
- No se documentan capacidades de tool calling, agentes ni contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-jv-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs (revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`)
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revisión `2b92d78b`)
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en (revisión `7b1298ef`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
