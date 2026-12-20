# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r7

## Resumen
`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r7` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de preference tuning nativo. El modelo está especializado en la resolución de problemas matemáticos de tipo GSM8K en el idioma min (minangkabau, lengua regional de Sumatra), un escenario de muy bajos recursos.

El problema que aborda es la brecha de rendimiento de los modelos multilingües en lenguas de bajos recursos: el ajuste fino con RFT-SFT (reinforcement fine-tuning supervisado) sobre 427 filas del dataset `sanggusti/gsm8k-min-rft` mejora la precisión en min de 0.2775 a 0.3851 (+10.77 puntos), manteniendo una regresión controlada en inglés de -2.43 puntos.

Es relevante ahora como artefacto de investigación reproducible: publica hiperparámetros completos, revisiones fijadas de datasets y intervalos de confianza Wilson 95% para las evaluaciones, algo poco habitual en modelos de ajuste fino de bajo perfil. El tamaño del repo (3.9 GB) corresponde al checkpoint completo en safetensors, no a un adaptador LoRA aislado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-2B, ajuste fino con LoRA) |
| Parametros totales | No disponible (el ID indica base de 2B, pero el recuento no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | min (minangkabau); evaluación de regresión en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5, y se ajusta mediante LoRA con rangos y módulos documentados: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `lora_trainable_modules=all-linear`, con módulos objetivo que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z` y `out_proj`. La presencia de módulos `in_proj_*` y `out_proj` sugiere componentes con proyecciones de entrada/salida adicionales en el bloque base (posible atención lineal o híbrida), aunque la model card no describe la arquitectura interna del base.

El entrenamiento usa RFT-SFT (reinforcement fine-tuning supervisado) sobre el dataset `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con 427 filas y cobertura 0.427. Hiperparámetros: batch size 4, learning rate 2e-4, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, 3 épocas, `train_on_inputs=True`. Seed 77. No se documenta el volumen de tokens de entrenamiento ni la composición completa del dataset más allá del número de filas.

## Capacidades
- Generación de texto y razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos) en idioma min.
- Evaluación de regresión en inglés: mantiene capacidad de resolución de problemas matemáticos en inglés (0.7665 de precisión en el split `gsm8k-en`).
- Ajuste orientado a preferencias (preference tuning) mediante RFT-SFT, lo que puede reflejar mejoras en la alineación de respuestas dentro del dominio de entrenamiento.
- Conversacional: la model card incluye el tag `conversational`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidades multilingües: limitadas a min e inglés según la evaluación; no se documentan otros idiomas.

## Casos de uso
- Investigación en procesamiento de lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar cómo el ajuste fino con LoRA y RFT-SFT afecta el rendimiento en min frente a inglés, con métricas e intervalos de confianza publicados.
- Evaluación de olvido catastrófico (catastrophic forgetting): el par de evaluaciones en inglés y min permite medir el compromiso entre mejora en el idioma objetivo y regresión en inglés, útil para diseñar estrategias de ajuste multilingüe.
- Generación de problemas matemáticos resueltos en min: el modelo puede generar soluciones paso a paso para problemas aritméticos en minangkabau, aprovechable en materiales educativos o datasets sintéticos.
- Benchmarking de métodos de preference tuning: al publicar hiperparámetros, seed y revisiones de datos, permite replicar el experimento y comparar RFT-SFT con otras técnicas (DPO, ORPO) sobre el mismo base.
- Prototipado de asistentes educativos en min: integrable vía `transformers` con `text-generation` para responder consultas matemáticas sencillas en minangkabau en entornos de investigación.
- Estudio de adaptación de modelos Qwen3.5 a lenguas regionales: el checkpoint documenta qué módulos LoRA (`all-linear`) y qué rangos funcionan para una tarea numérica en un idioma de bajos recursos.
- Generación de datos de entrenamiento sintéticos: las salidas del modelo en min pueden filtrarse y usarse para aumentar datasets de GSM8K en minangkabau, aunque con supervisión humana por el riesgo de alucinación.

## Benchmarks y rendimiento

Scorer `numeric_match_locale`, decodificación con temperatura 0.0, máximo 2048 tokens. Intervalos de confianza Wilson 95%. La columna "Base" es la referencia del modelo base evaluado en el mismo split; "Delta" es la diferencia en puntos de precisión.

| Evaluación | Condición | Precisión | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0.7665 [0.743, 0.789] | 1319 | 0.7908 | -2.43 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Nativa (idioma de train y eval coinciden) | 0.3851 [0.359, 0.412] | 1319 | 0.2775 | +10.77 | `sanggusti/gsm8k-min@d468efb6` |
| min (pro1) | Nativa en la reinstanciación pro1 | 0.3525 [0.327, 0.379] | 1319 | 0.2418 | +11.07 | `sanggusti/gsm8k-min-pro1@8734bdeb` |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentación. El tamaño del repo (3.9 GB) corresponde al checkpoint en safetensors; el ID indica base de 2B, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir del tamaño de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repo (3.9 GB) sugiere que podría caber en GPUs de consumo con 8-12 GB en precisión reducida, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: `transformers` (pipeline `text-generation`), con tag `endpoints_compatible`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en min (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA SFT) | base 2B (no verificado) | no disponible | 0.3851 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (según ID) | no disponible | 0.2775 | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen3.5-2B + LoRA en pro1 | base 2B | no disponible | 0.3525 (pro1) | MIT | Hugging Face (variante del mismo estudio) |

No se dispone de datos de otros modelos comparables en idioma min en la información proporcionada.

## Limitaciones y advertencias
- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope". No está pensado para producción sin validación adicional.
- Precisión absoluta baja: 0.3851 en min y 0.7665 en inglés; el modelo falla en más de la mitad de los problemas en minangkabau.
- Regresión en inglés: -2.43 puntos respecto al base, lo que indica cierto olvido catastrófico tras el ajuste.
- Riesgo de alucinación: al ser un modelo de 2B ajustado sobre 427 filas, la generación de pasos intermedios en problemas matemáticos puede contener errores no detectados por el scorer de coincidencia numérica.
- Cobertura de datos limitada: 427 filas con cobertura 0.427; el ajuste puede sobreajustar a patrones del dataset y generalizar mal fuera de la distribución de GSM8K-min.
- Idiomas: solo se evalúan min e inglés; no hay garantías en otros idiomas.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado antes de uso comercial.
- Sin datos de contexto máximo, cuantizaciones ni requisitos de hardware publicados; cualquier despliegue en producción requiere caracterización propia.
- El recuento de parámetros no está verificado; no se debe asumir el tamaño de 2B sin comprobación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación en min (pro1): https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
