# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

Checkpoint de ajuste fino por preferencias (KTO) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como parte de un estudio de investigación sobre ajuste fino de preferencias nativo (`s01c_language_medium`). El modelo está especializado en el idioma min (minangkabau, una lengua regional de Indonesia) y se entrena sobre un conjunto de pares de preferencia derivados de GSM8K traducidos a min, con el objetivo de mejorar el razonamiento matemático en un idioma de bajos recursos.

La relevancia del checkpoint es metodológica: demuestra que un ajuste fino con KTO y LoRA sobre un modelo de 2B parámetros puede mejorar la precisión en el idioma objetivo (+6,29 puntos sobre la base en `gsm8k-min`) a costa de una ligera regresión en inglés (-2,35 puntos). Es un artefacto de investigación, no un modelo listo para producción.

El repositorio ocupa 3,9 GB y se distribuye en formato safetensors bajo la librería `transformers`, con arquitectura `qwen3_5_text`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer, según el modelo base Qwen/Qwen3.5-2B) |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (max_length de entrenamiento: 3072) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | min (minangkabau); el modelo base soporta multilingüe, pero no se detalla |
| Licencia | MIT (según la model card; el campo de licencia de HF figura como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un transformer de 2B parámetros, y se ajusta mediante KTO (Kahneman-Tversky Optimization), una variante de optimización por preferencias que no requiere pares emparejados. El ajuste se realiza con LoRA (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `all-linear`) sobre los módulos `in_proj_z`, `q_proj`, `out_proj`, `in_proj_qkv`, `in_proj_a`, `gate_proj`, `down_proj`, `k_proj`, `v_proj`, `up_proj`, `o_proj` e `in_proj_b`.

Los hiperparámetros principales son: `batch_size=4`, `per_device_batch_size=2`, `gradient_accumulation_steps=2`, `learning_rate=5e-06`, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`, `n_epochs=3`, `beta=0.1`, `max_length=3072`, `train_on_inputs=True`, `weight_decay=0.0`, `max_grad_norm=1.0`. El conjunto de entrenamiento es `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y cobertura 0,329. La semilla es 33.

## Capacidades

- Generación de texto y razonamiento matemático en el idioma min (minangkabau), evaluado sobre GSM8K traducido.
- Razonamiento aritmético de varios pasos (el dataset de entrenamiento deriva de GSM8K).
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas en el idioma objetivo.
- Capacidades multilingües heredadas del modelo base Qwen/Qwen3.5-2B (no detalladas en la información disponible).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre ajuste fino de preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 33, hiperparámetros documentados) para estudiar el efecto de KTO frente a otros métodos en min.
- Evaluación de transferencia lingüística: permite medir el compromiso entre mejora en el idioma objetivo (+6,29 puntos en `gsm8k-min`) y regresión en inglés (-2,35 puntos en `gsm8k-en`) para diseñar estrategias de mitigación.
- Generación de respuestas matemáticas en min: útil para prototipar asistentes educativos en minangkabau sobre problemas aritméticos de nivel escolar.
- Baseline para experimentos de ajuste con LoRA: los módulos objetivo y los hiperparámetros están documentados, lo que facilita reproducir o extender el ajuste.
- Estudio de calibración de KTO: el valor `beta=0.1` y la configuración de pérdida permiten analizar la sensibilidad del método en modelos pequeños.
- Validación de pipelines de evaluación multilingüe: el scorer `numeric_match_locale` con intervalos de Wilson al 95% y decodificación a temperatura 0,0 se puede reutilizar en otros checkpoints de la serie.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7672 [0,744; 0,789] | 1319 | 0,7908 | -2,35 | `sanggusti/gsm8k-en@7b1298ef` |
| min | KTO nativo | 0,3404 [0,315; 0,366] | 1319 | 0,2775 | +6,29 | `sanggusti/gsm8k-min@d468efb6` |

Scorer `numeric_match_locale`, decodificación con temperatura 0,0 y máximo de 2048 tokens. Intervalos de confianza de Wilson al 95%.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño de pesos no está verificado; el repo ocupa 3,9 GB, lo que sugiere pesos en fp16/bf16 de un modelo de ~2B, pero no se infiere VRAM a partir de ello).
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo base (2B), cabría en GPU de consumo como RTX 4090 o RTX 3090 en cuantizaciones de 4-8 bits, pero esto no está confirmado.
- Opciones de despliegue: compatible con `transformers` (librería declarada). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (gsm8k-min KTO Qwen3.5-2B) | no verificado (~2B base) | no disponible | 0,3404 en gsm8k-min; 0,7672 en gsm8k-en | MIT (model card) | Hugging Face, 45 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 0,2775 en gsm8k-min; 0,7908 en gsm8k-en | no disponible | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope". No está pensado para producción.
- Precisión baja en el idioma objetivo: 0,3404 en `gsm8k-min`, lejos de un uso fiable en matemáticas.
- Regresión en inglés: -2,35 puntos respecto a la base en `gsm8k-en`, lo que indica un compromiso de transferencia lingüística.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no evaluado en la información disponible.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Idiomas: solo se evalúa min e inglés; el resto de capacidades multilingües del modelo base no están verificadas.
- Datos de entrenamiento limitados: 329 filas con cobertura 0,329, lo que puede provocar sobreajuste.
- No se documentan cuantizaciones ni formatos alternativos a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
