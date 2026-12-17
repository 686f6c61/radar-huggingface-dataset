# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r6

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-kto-r6` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de preference tuning nativo para lenguas de bajos recursos, en concreto indonesio (`id`). El modelo resuelve el problema de alinear un modelo pequeño con respuestas preferidas en tareas aritméticas de tipo GSM8K en indonesio, partiendo de pares de preferencia generados con RFT (rejection sampling fine-tuning) del dataset `sanggusti/gsm8k-id-rft-pairs`.

Se trata de un adaptador LoRA (r=16, alpha=32, dropout=0.05, `all-linear`) entrenado con KTO, beta=0.1, learning rate 5e-6, 3 épocas y longitud máxima de 3072 tokens, sobre 388 filas del dataset. El resultado es un artefacto de investigación que mejora la precisión del base tanto en indonesio (+2,05 puntos, 0,6823 frente a 0,6619) como en inglés (+1,74 puntos, 0,8082 frente a 0,7908), lo que indica que el ajuste no degrada la regresión en inglés.

Es relevante ahora porque documenta una metodología reproducible de preference tuning para lenguas de bajos recursos sobre un modelo pequeño (2B), con evaluación numérica con intervalos de Wilson y comparación explícita contra el base fijado en el mismo split.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (familia `qwen3_5_text`, transformer decoder-only con capas lineales de atención; detalles exactos no disponibles) |
| Parametros totales | 2B (según el nombre del modelo base Qwen/Qwen3.5-2B; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; `max_length` de entrenamiento = 3072 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (`id`), con evaluación de regresión en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-2B, no un modelo entrenado desde cero. La arquitectura base pertenece a la familia Qwen3.5 (`qwen3_5_text`), un transformer decoder-only; la información proporcionada no detalla si incorpora mecanismos híbridos o de atención lineal más allá de los módulos objetivo del LoRA, que incluyen `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `down_proj`, `up_proj`, `gate_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj` y `out_proj`.

El entrenamiento usa KTO (Kahneman-Tversky Optimization) como función de pérdida de preferencia, con beta=0.1, learning rate 5e-6, scheduler coseno con warmup_ratio 0.03, weight_decay 0.0, max_grad_norm 1.0, batch_size 4 (per_device 2, gradient accumulation 2), 3 épocas y `train_on_inputs=True`. Los datos provienen de `sanggusti/gsm8k-id-rft-pairs` (revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), con 388 filas y cobertura 0.388. La evaluación se realiza con el scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048 e intervalos de confianza de Wilson al 95%.

## Capacidades

- Generación de texto en indonesio y, por herencia del base, en inglés.
- Resolución de problemas aritméticos de tipo GSM8K con respuestas numéricas evaluadas por `numeric_match_locale`.
- Ajuste fino por preferencias (KTO) orientado a mejorar la calidad de las respuestas preferidas en el dominio de matemáticas de primaria en indonesio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: indonesio como idioma objetivo; inglés evaluado como regresión.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación en preference tuning para lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 66, configuración `s01c_language_medium`) frente a otros métodos y semillas del mismo estudio, con evaluación numérica y intervalos de Wilson.
- Evaluación de regresión multilingüe: permite medir si el ajuste en indonesio degrada el rendimiento en inglés; los datos muestran +1,74 puntos en inglés, lo que lo hace útil como control en experimentos de alineación.
- Tutoría aritmética en indonesio: el modelo está especializado en resolver problemas de matemáticas de primaria (GSM8K) en indonesio, con una precisión de 0,6823 en el split evaluado, adecuado para prototipos de asistencia educativa en ese idioma.
- Generación de pares de preferencia: al estar entrenado con KTO sobre pares RFT, puede usarse como generador de candidatos para construir nuevos datasets de preferencia en indonesio.
- Baseline para modelos pequeños alineados: con 2B parámetros y licencia MIT, sirve como referencia de bajo coste computacional en estudios de alineación antes de escalar a modelos mayores.
- Despliegue experimental en pipelines de transformers: al estar en formato safetensors y librería transformers, se integra directamente en scripts de evaluación con `numeric_match_locale` y temperatura 0.0 para reproducir los resultados publicados.

## Benchmarks y rendimiento

| Eval | Condición | Accuracy | n | Base | Delta | Dataset de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,8082 [0,786; 0,829] | 1319 | 0,7908 | +1,74 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint KTO nativo | 0,6823 [0,657; 0,707] | 1319 | 0,6619 | +2,05 | `sanggusti/gsm8k-id@4123fdb5` |

Intervalos de confianza de Wilson al 95%. Scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo es de 3,9 GB, lo que da una cota superior del espacio en disco para pesos en safetensors.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; con 2B parámetros es plausible en GPUs de consumo, pero no se confirma con datos del autor.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible en la información proporcionada.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-id-s01c_language_medium-qwen35-2b-kto-r6 | 2B (base Qwen3.5-2B) | no disponible | 0,6823 (n=1319) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 0,6619 (n=1319) | no disponible en la información proporcionada | Hugging Face |
| Otros checkpoints del estudio s01c_language_medium | 2B (base Qwen3.5-2B) | no disponible | no disponible | MIT (según el patrón del estudio) | no disponible en la información proporcionada |

No se dispone de datos de otros modelos comparables fuera del propio estudio en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está pensado para producción sin validación adicional.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; el dominio evaluado es aritmética con scorer numérico, no generación abierta.
- Limitaciones de contexto o idioma: el idioma objetivo es indonesio; el inglés se evalúa solo como regresión. La longitud de contexto efectiva no está documentada.
- Restricciones de licencia: licencia MIT, permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Caveats para producción: el entrenamiento usa solo 388 filas (cobertura 0,388) y 3 épocas; las mejoras son modestas (+2,05 puntos en indonesio, +1,74 en inglés) y los intervalos de Wilson son amplios. El checkpoint es un adaptador LoRA, no un modelo fusionado, por lo que requiere cargar el base Qwen/Qwen3.5-2B.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación (indonesio): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
