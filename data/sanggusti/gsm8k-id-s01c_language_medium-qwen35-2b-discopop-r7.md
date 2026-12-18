# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r7

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r7` es un checkpoint de ajuste fino con preferencias desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de *native preference tuning* (configuración `s01c_language_medium`, semilla 77) orientado a mejorar el razonamiento matemático en indonesio (`id`) mediante datos de tipo GSM8K traducidos y pares de preferencia. El método empleado es DiscOpop, que combina una pérdida DPO con una pérdida SFT sobre la respuesta elegida.

El checkpoint se distribuye como adaptador LoRA (rango 16, `all-linear`, alpha 32) fusionado o empaquetado en formato `safetensors` para la librería `transformers`, con licencia MIT. La evaluación reportada muestra mejoras modestas pero consistentes: +1,59 puntos de precisión en indonesio (0,6778 frente a 0,6619 del modelo base) y +0,83 puntos en inglés (0,7991 frente a 0,7908), medidos con el scorer `numeric_match_locale` sobre 1319 ejemplos por condición.

Su relevancia es acotada: se trata de un artefacto de investigación de bajo recurso (388 filas de entrenamiento) que documenta una receta reproducible de ajuste de preferencias multilingüe sobre un modelo de 2B, útil como referencia metodológica más que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, variante de texto `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento del Hub no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (la longitud máxima de entrenamiento fue 3072 tokens, pero no equivale al contexto nativo del modelo) |
| Tipos de cuantizacion | No disponible (pesos en `safetensors`; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | Indonesio (`id`) como idioma objetivo de entrenamiento; inglés evaluado como regresión; el modelo base Qwen3.5-2B es multilingüe pero no se detalla la cobertura |
| Licencia | MIT |
| Formato de pesos | `safetensors` (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de texto de la familia Qwen3.5, y se ajusta mediante LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo `all-linear` (entre ellos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_*`). El método DiscOpop aplica simultáneamente una pérdida DPO (`beta=0.1`, `discopop_tau=0.05`) y una pérdida SFT sobre la respuesta elegida, con pesos `[1.0, 1.0]`.

El entrenamiento usó el dataset `sanggusti/gsm8k-id-rft-pairs` (revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), con 388 filas y cobertura 0,388. Hiperparámetros destacados: `batch_size=4`, `gradient_accumulation_steps=4`, `per_device_batch_size=1`, `learning_rate=5e-06`, scheduler coseno con `warmup_ratio=0.03`, `scheduler_num_cycles=0.5`, `max_length=3072`, `truncation_mode=keep_end`, `train_on_inputs=True`, `weight_decay=0.0`, `max_grad_norm=1.0` y 3 épocas. No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá del recuento de filas.

## Capacidades

- Generación de texto conversacional en indonesio, con foco en resolución de problemas matemáticos de estilo GSM8K.
- Razonamiento aritmético de varios pasos evaluado con el scorer `numeric_match_locale` (comparación numérica con normalización local).
- Mantenimiento parcial de capacidades en inglés, evaluado como control de regresión.
- Ajuste de preferencias: el checkpoint está optimizado para preferir respuestas correctas frente a incorrectas en el dataset de pares.
- No se documenta soporte de tool calling, function calling, modo agente, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Evaluación metodológica de ajuste de preferencias: sirve como punto de comparación reproducible para estudiar el efecto de DiscOpop frente a DPO puro o SFT sobre un modelo de 2B, gracias a la configuración documentada (`s01c_language_medium`, semilla 77).
- Investigación en razonamiento matemático de bajo recurso: permite medir cuánto mejora un modelo pequeño en GSM8K en indonesio con solo 388 filas de pares de preferencia, usando el scorer `numeric_match_locale` como métrica.
- Estudio de transferencia entre idiomas: la evaluación en inglés (0,7991) y en indonesio (0,6778) permite analizar si el ajuste en `id` degrada o mejora el rendimiento en `en`.
- Generación de respuestas matemáticas en indonesio para prototipos educativos: el modelo puede resolver problemas aritméticos de nivel escolar en un contexto de demostración o validación interna, no en producción sin revisión.
- Benchmark de pipelines de entrenamiento LoRA: los hiperparámetros y módulos objetivo publicados permiten reproducir el ajuste en infraestructura de una sola GPU consumer.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, puede servir como punto de partida para experimentos adicionales de alineación en otros dominios o idiomas.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens e intervalos de confianza Wilson al 95 %.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7991 [0,777; 0,820] | 1319 | 0,7908 | +0,83 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint DiscOpop nativo | 0,6778 [0,652; 0,702] | 1319 | 0,6619 | +1,59 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El tamaño del repositorio es de 3,9 GB, lo que da una cota superior aproximada del espacio en disco de los pesos; no debe interpretarse como el tamaño exacto de parámetros ni como VRAM de inferencia.
- GPU recomendadas: no documentadas por el autor. Por el tamaño del repo, es plausible que quepa en GPU consumer de 8-16 GB en `fp16`/`bf16`, pero este dato no está confirmado en la información disponible.
- Cabe en GPU consumer: no confirmado explícitamente.
- Opciones de despliegue: la model card indica `transformers` y `endpoints_compatible`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r7` | No disponible (base 2B) | No disponible | 0,6778 (n=1319) | MIT | Hugging Face, 78 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B (según nombre) | No disponible | 0,6619 (n=1319) | No disponible en esta ficha | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos alternativos comparables en la información proporcionada; la única comparación cuantitativa disponible es frente al modelo base.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como *research artifact* y remite a los informes del estudio para conocer su alcance; no está pensado para uso en producción sin validación adicional.
- Volumen de datos muy reducido: 388 filas de entrenamiento (cobertura 0,388), lo que limita la generalización más allá de la distribución de GSM8K en indonesio.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni de tasas de alucinación; en tareas matemáticas fuera de distribución el modelo puede producir razonamientos incorrectos.
- Sesgos: no se documentan análisis de sesgos; el modelo hereda los del base Qwen3.5-2B, no caracterizados aquí.
- Cobertura lingüística: el ajuste se centra en indonesio; el rendimiento en otros idiomas distintos del inglés no está evaluado.
- Restricciones de licencia: MIT permite uso comercial, pero al derivar de Qwen3.5-2B conviene verificar la licencia del modelo base antes de redistribuir o desplegar comercialmente.
- Contexto: la longitud máxima de entrenamiento fue 3072 tokens; no se garantiza un comportamiento fiable más allá de esa longitud aunque el modelo base soporte más.
- Métrica única: la evaluación se limita a `numeric_match_locale` sobre GSM8K; no hay mediciones de calidad conversacional, tool calling ni robustez.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
