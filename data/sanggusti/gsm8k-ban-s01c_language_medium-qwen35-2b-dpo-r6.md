# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r6

## Resumen

`gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r6` es un checkpoint de ajuste fino por preferencias (DPO con función de pérdida sigmoide) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino con preferencias nativas denominado `s01c_language_medium`, centrado en el idioma balinés (`ban`), una lengua de Indonesia con recursos muy limitados. El objetivo es mejorar el rendimiento aritmético en balinés (evaluado con GSM8K traducido) sin degradar el rendimiento en inglés.

El ajuste se realizó con LoRA (r=16, alpha=32, todos los módulos lineales) sobre 364 pares de preferencia del conjunto `sanggusti/gsm8k-ban-rft-pairs`, durante 3 épocas y con una longitud máxima de 3072 tokens. La evaluación reportada por el autor muestra una precisión de 0,2146 en balinés (frente a 0,1827 del base, +3,18 puntos) y de 0,8074 en inglés (frente a 0,7908 del base, +1,67 puntos), con decodificación greedy.

Se trata de un artefacto de investigación con 33 descargas y sin likes, orientado a estudiar si el ajuste por preferencias en un idioma de bajos recursos transfiere o degrada capacidades en otros idiomas. Su relevancia es metodológica: documenta de forma reproducible hiperparámetros, revisión exacta del dataset y evaluación con intervalos de confianza de Wilson.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B; el modelo base pertenece a la familia Qwen3.5) |
| Parametros totales | No disponible (el modelo base se denomina 2B; el recuento no está verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 3072 tokens (max_length usado en entrenamiento; contexto nativo del base no disponible) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Balinés (`ban`) como idioma objetivo de ajuste; inglés evaluado como regresión; multilingüismo heredado del base no documentado |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se obtiene mediante DPO (Direct Preference Optimization) con pérdida sigmoide (`loss_types: ['sigmoid']`, beta=0,1) aplicado como adaptador LoRA sobre `Qwen/Qwen3.5-2B`. Los módulos objetivo del adaptador incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los módulos de proyección de estado `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b`, lo que sugiere que el base incorpora componentes de atención lineal o híbrida además de atención estándar.

Hiperparámetros destacados: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0,05`, `learning_rate=5e-6`, `lr_scheduler_type=cosine` con `scheduler_num_cycles=0,5`, `warmup_ratio=0,03`, `weight_decay=0,0`, `max_grad_norm=1,0`, `batch_size=4` con acumulación de gradientes de 4 (batch efectivo de 16), 3 épocas, `max_length=3072`, `truncation_mode=keep_end` y `train_on_inputs=True`. La semilla es 66.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-ban-rft-pairs` (revisión `c8727510c990e33585e938b9f9c8461d2ec12a66`), con 364 filas y una cobertura declarada de 0,364. No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de su origen en GSM8K en balinés.

## Capacidades

- Generación de texto conversacional en balinés, con foco en razonamiento aritmético de problemas escolares (GSM8K).
- Resolución de problemas matemáticos de varios pasos en balinés, con evaluación mediante coincidencia numérica (`numeric_match_locale`).
- Capacidades heredadas del base `Qwen/Qwen3.5-2B` (generación, código, multilingüismo) no verificadas de forma específica en este checkpoint.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento DPO se centra en preferencias de respuesta, no en trayectorias de agente.
- Capacidades multilingües: el autor evalúa explícitamente la regresión en inglés, lo que implica que el modelo conserva competencia en inglés tras el ajuste.
- Modo de razonamiento extendido, visión o audio: no documentado.

## Casos de uso

- Investigación en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla, revisión de dataset e hiperparámetros fijados) para estudiar si DPO en balinés mejora la tarea objetivo sin degradar el inglés.
- Evaluación de transferencia cross-lingüe: útil para medir el delta de precisión entre idioma ajustado (balinés, +3,18 puntos) e idioma de regresión (inglés, +1,67 puntos) bajo el mismo protocolo de evaluación.
- Educación matemática elemental en balinés: el modelo puede resolver problemas aritméticos de nivel escolar en balinés, aunque con una precisión absoluta baja (21,46 %) que lo hace adecuado solo para prototipos o como línea base.
- Generación de datos sintéticos de preferencias: al estar ajustado con pares de preferencia, puede usarse para muestrear respuestas candidatas en balinés que luego se filtran con el scorer `numeric_match_locale`.
- Estudio de olvido catastrófico: el par de evaluaciones (balinés e inglés) permite analizar empíricamente el equilibrio entre especialización lingüística y retención de capacidades generales.
- Integración en pipelines de `transformers`: al ser un checkpoint compatible con endpoints y con pesos safetensors, puede desplegarse en infraestructura estándar de inferencia para experimentos controlados con temperatura 0,0 y 2048 tokens máximos.

## Benchmarks y rendimiento

Evaluación reportada por el autor con scorer `numeric_match_locale`, decodificación greedy (temperatura 0,0), máximo 2048 tokens e intervalos de confianza de Wilson al 95 %.

| Evaluación | Condición | Precisión | n | Base | Delta (pp) | Datos de evaluación |
|---|---|---|---|---|---|---|
| ban | Checkpoint DPO-sigmoid nativo | 0,2146 [0,193; 0,238] | 1319 | 0,1827 | +3,18 | `sanggusti/gsm8k-ban@cfd6043c` |
| en | Regresión en inglés, checkpoint DPO | 0,8074 [0,785; 0,828] | 1319 | 0,7908 | +1,67 | `sanggusti/gsm8k-en@675872dd` |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 3,9 GB en safetensors; el modelo base se denomina 2B, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no documentadas por el autor. Por el tamaño nominal del base (2B), cabría esperar ejecución en GPU de consumo, pero no hay confirmación en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; no se documentan pruebas en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión GSM8K ban | Precisión GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r6` | No verificado (base 2B) | 3072 (entrenamiento) | 0,2146 | 0,8074 | MIT | Hugging Face, 33 descargas |
| `Qwen/Qwen3.5-2B` (base) | No verificado (denominación 2B) | No disponible | 0,1827 | 0,7908 | No disponible en la información | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible en la información |

No se dispone de datos de otros modelos comparables de la misma categoría (ajuste DPO en balinés sobre base de ~2B) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo declara como tal y remite a los informes del estudio para conocer su alcance; no está pensado para producción.
- Precisión absoluta baja en balinés (21,46 %), insuficiente para uso educativo o comercial sin verificación humana.
- Sesgos conocidos: no documentados; al derivar de GSM8K, hereda el sesgo de problemas matemáticos escolares sintéticos y de su traducción al balinés.
- Riesgo de alucinación: no cuantificado; en tareas aritméticas el scorer de coincidencia numérica detecta errores, pero no se evalúan otros tipos de alucinación.
- Limitaciones de contexto: el entrenamiento usa `max_length=3072` con `truncation_mode=keep_end`; el contexto nativo del base no se documenta.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener condiciones propias no reflejadas en la información disponible; conviene verificar la licencia del base antes de uso comercial.
- Caveat de producción: 33 descargas, 0 likes y evaluación con un único scorer; no hay validación independiente ni pruebas de robustez fuera de GSM8K.
- El delta reportado (+3,18 puntos en balinés) tiene intervalos de confianza amplios (0,193–0,238), por lo que la mejora es modesta en términos absolutos.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de pares de preferencia: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft-pairs
- Dataset de evaluación en balinés: https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
