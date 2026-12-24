# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r6` es un checkpoint experimental publicado por el usuario sanggusti dentro de un estudio de ajuste por preferencias nativo (serie `s01c_language_medium`, semilla 66). Se trata de un ajuste fino mediante LoRA y SFT/RFT (rejection fine-tuning) sobre el modelo base Qwen/Qwen3.5-2B, entrenado específicamente con un conjunto de problemas aritméticos GSM8K en indonesio (`sanggusti/gsm8k-id-rft`, 807 filas).

El objetivo del experimento es medir si una adaptación LoRA de bajo rango sobre un modelo conversacional de 2B parámetros mejora el razonamiento matemático en indonesio estándar (`id`) y, por transferencia, en otras lenguas del archipiélago (javanés, sundanés, madurés, minangkabau, banjar, banyumasan) sin degradar el rendimiento en inglés. Los resultados publicados muestran mejoras de entre +2,4 y +5,5 puntos de precisión sobre el modelo base en todos los idiomas evaluados, lo que convierte al checkpoint en una referencia útil para estudiar transferencia cross-lingual en lenguas de bajos recursos.

Es relevante ahora porque (a) demuestra una estrategia reproducible (datos, revisiones fijadas, hiperparámetros documentados) para adaptar modelos 2B a lenguas no representadas en el preentrenamiento masivo, y (b) porque las etiquetas `lora`, `sft`, `preference-tuning` y `research` dejan claro que es un artefacto de investigación, no un modelo de producción. Licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura `qwen3_5_text` según las tags de Hugging Face); adaptador LoRA sobre Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (la model card no indica el conteo; el tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (no se documenta en la model card) |
| Tipos de cuantizacion | No disponible (el repositorio publica safetensors; no se listan variantes cuantizadas) |
| Idiomas soportados | `id` (indonesio) como idioma de entrenamiento; la evaluación cubre además `ban`, `bjn`, `en`, `jv`, `min`, `su` |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer denso de aproximadamente 2.000 millones de parámetros con id de arquitectura `qwen3_5_text` en la librería `transformers`. Sobre ese base se entrenó un adaptador LoRA de rango 16 (`lora_r=16`), `lora_alpha=32` y `lora_dropout=0.05` aplicado a todos los módulos lineales (`all-linear`), incluidos los proyectores específicos del base: `in_proj_qkv`, `in_proj_b`, `in_proj_z`, `in_proj_a`, `out_proj`, además de `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento duró 3 épocas con `batch_size=4`, `learning_rate=2e-4`, planificador coseno con `warmup_ratio=0.03`, `scheduler_num_cycles=0.5`, `max_grad_norm=1.0` y `weight_decay=0.0`.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-id-rft` (revisión fijada `d5054faddb3ab733e15efc48a6542b4ed86cec1a`), con 807 filas y una cobertura reportada de 0,807. La metodología se denomina RFT-SFT (rejection fine-tuning seguido de supervisión) y se documenta en el estudio `s01c_language_medium` con semilla 66. La evaluación se realizó con el scorer `numeric_match_locale` (coincidencia numérica con normalización por configuración regional), decodificación greedy (`temperature=0.0`) y `max_tokens=2048`, con intervalos de confianza de Wilson al 95 % y n=1319 por conjunto.

## Capacidades

- Generación de texto conversacional en indonesio, heredada del ajuste sobre Qwen/Qwen3.5-2B.
- Razonamiento aritmético con cadenas de razonamiento de formato GSM8K; el checkpoint está específicamente entrenado para resolver problemas verbales de matemáticas.
- Capacidades multilingües parciales: aunque el entrenamiento es solo en `id`, la evaluación reporta mejoras sobre el base en lenguas relacionadas (`jv`, `su`, `min`, `ban`, `bjn`) y también en inglés.
- Manejo de cadenas de pensamiento largas (hasta 2048 tokens en la configuración de evaluación).
- Inferencia compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Tokenizador y configuraciones de `transformers` listos para uso directo con la librería estándar.
- Capacidad de agente o tool calling: no disponible (no documentada en la información proporcionada).

## Casos de uso

- Evaluación de transferencia cross-lingual: usar el checkpoint como línea base para comparar cómo un ajuste LoRA en indonesio afecta a lenguas cercanas (javanés, sundanés, minangkabau, madurés, banjar, banyumasan) frente al modelo base; los intervalos de Wilson publicados permiten detectar mejoras o regresiones con rigor estadístico.
- Investigación de métodos RFT/SFT: reproducer el pipeline con los hiperparámetros documentados y la revisión fijada del dataset para estudiar la sensibilidad a semillas y a la configuración de la serie `s01c_language_medium`.
- Prototipado de tutores aritméticos en indonesio: integrar el modelo en una interfaz de chat pequeño para resolver problemas de primaria en indonesio, con evaluación controlada de la precisión numérica frente a un dataset local.
- Monitorización de regresión multilingüe: usar la evaluación en inglés como control de olvido catastrófico; el modelo muestra un incremento del +2,96 puntos en inglés, lo que lo hace apto como punto de referencia en experimentos de fine-tuning con preservación de idiomas.
- Estudio de coste-calidad en modelos de 2B: el checkpoint cabe en una GPU de consumo y permite medir trade-offs de precisión frente a modelos más grandes en tareas GSM8K para lenguas de bajos recursos.
- Generación de datos sintéticos para lenguas de bajos recursos: las cadenas de razonamiento generadas pueden filtrarse y revisarse manualmente para new datasets de entrenamiento (con auditoría humana obligatoria por el riesgo de alucinación).
- Base para adaptaciones futuras: al estar bajo licencia MIT y en formato safetensors estándar, puede servir como semilla para continuar el fine-tuning en otras lenguas del archipiélago.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todos los conjuntos tienen n=1319; el scorer es `numeric_match_locale`, decodificación greedy y `max_tokens=2048`. Los intervalos son Wilson al 95 %; el delta es la diferencia en puntos de precisión respecto al base fijado.

| Evaluación | Condición | Precisión | Base | Delta | Dataset |
|---|---|---|---|---|---|
| ban | pivot indonesio (entrenado en `id`) | 0,2168 [0,195–0,240] | 0,1827 | +3,41 | `sanggusti/gsm8k-ban@cfd6043c` |
| bjn | pivot indonesio (entrenado en `id`) | 0,3829 [0,357–0,409] | 0,3450 | +3,79 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | regresión en inglés | 0,8203 [0,799–0,840] | 0,7908 | +2,96 | `sanggusti/gsm8k-en@675872dd` |
| id | nativo (mismo idioma en entrenamiento y eval) | 0,6861 [0,661–0,711] | 0,6619 | +2,43 | `sanggusti/gsm8k-id@4123fdb5` |
| id (pro1) | nativo en re-instanciación pro1 | 0,6437 [0,617–0,669] | 0,6096 | +3,41 | `sanggusti/gsm8k-id-pro1@a7e7dae6` |
| jv | pivot indonesio (entrenado en `id`) | 0,2896 [0,266–0,315] | 0,2350 | +5,46 | `sanggusti/gsm8k-jv@2b92d78b` |
| min | pivot indonesio (entrenado en `id`) | 0,3086 [0,284–0,334] | 0,2775 | +3,11 | `sanggusti/gsm8k-min@d468efb6` |
| su | pivot indonesio (entrenado en `id`) | 0,2835 [0,260–0,308] | 0,2441 | +3,94 | `sanggusti/gsm8k-su@f1708e79` |

No se publican resultados de MMLU, HumanEval ni otros benchmarks generales.

## Requisitos de hardware

- No se publica el conteo de parámetros del checkpoint; la model card declara que el recuento de parámetros no está verificado y que no se infiera el tamaño de pesos ni la VRAM a partir de él.
- El tamaño del repositorio es de 3,9 GB.
- El modelo base es Qwen/Qwen3.5-2B (aproximadamente 2.000 millones de parámetros), lo que sugiere que la inferencia en fp16/bf16 debería caber holgadamente en GPUs de consumo con 8–12 GB de VRAM, pero esta estimación no está respaldada por datos oficiales del checkpoint.
- GPU recomendadas: no disponibles en la documentación; por el tamaño del base, un modelo de 2B es ejecutable en tarjetas como RTX 3060 12 GB, RTX 4070 Ti o superiores, y en GPUs de datacenter (A100, H100) sin problema, pero no hay mediciones publicadas.
- Opciones de despliegue: librería `transformers` (formato safetensors), y compatibilidad declarada con endpoints de Hugging Face (tag `endpoints_compatible`).
- vLLM, llama.cpp, Ollama o TGI: no documentado para este checkpoint; depende de que el adaptador LoRA se fusione o se cargue junto al base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r6` | No disponible (base 2B) | No disponible | MIT | Checkpoint LoRA de investigación sobre Qwen/Qwen3.5-2B; evalúa GSM8K en 7 lenguas de Indonesia y en inglés |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | No disponible | Referencia de base usada en el delta; precisión en `id` 0,6619 frente a 0,6861 del checkpoint |
| Otros checkpoints de la misma serie `s01c_language_medium` | No disponible | No disponible | MIT (presumible) | No se listan en la información proporcionada |

No se detallan comparaciones con modelos externos como SapBERT, Llama 3.2 1B u otros ajustes en lenguas de Indonesia; esa comparación no está disponible.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "research artifact; see the study reports for scope"; no está validado para producción.
- Riesgo de alucinación: las precisiones en `id`, `id (pro1)` y las lenguas relacionadas están entre el 21 % y el 69 %, de modo que un alto porcentaje de respuestas son incorrectas; se recomienda verificación humana en cualquier escenario sensible.
- La precisión en lenguas de bajos recursos (javanés 28,96 %, sundanés 28,35 %, banjar 21,68 %) es muy baja, por lo que no es adecuado para uso pedagógico o de producción en esas lenguas sin un filtro y revisión.
- Sesgos multilingües: los conjuntos eval usan el indonesio como pivote para las lenguas cercanas; la dialéctica, la variación ortográfica y la presencia de números en texto natural en esas lenguas no están garantizadas.
- Contexto: no se documenta la ventana de contexto máxima; se recomienda asumir el contexto del base Qwen/Qwen3.5-2B y no depender de ventanas largas sin medir previamente.
- Restricciones de licencia: la licencia MIT permite uso comercial y modificación con atribución, pero no es un modelo clínicamente validado ni ha pasado auditorías de seguridad; el autor no ofrece garantías.
- No se publican cuantizaciones, despliegue verificado en vLLM/llama.cpp ni benchmarks estándar (MMLU, HumanEval); cualquier promesa de rendimiento fuera de GSM8K está sin verificar.
- El recuento de parámetros no está verificado y el tamaño del repositorio (3,9 GB) puede incluir el adaptador más los archivos del base; no se debe asumir que el checkpoint sea de un tamaño diferente al del base.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r6
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Eval `ban`: https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Eval `bjn`: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Eval `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Eval `id`: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Eval `id (pro1)`: https://huggingface.co/datasets/sanggusti/gsm8k-id-pro1
- Eval `jv`: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Eval `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Eval `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
