# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r7

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r7` es un checkpoint de ajuste fino por preferencias (preference tuning) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como artefacto de investigación. El ajuste se realizó con el método DiscOpop, que combina una pérdida DPO con una pérdida de supervisión (SFT) sobre la respuesta elegida, aplicado mediante LoRA sobre los módulos lineales del modelo base. El objetivo del estudio es mejorar el rendimiento en tareas aritméticas de GSM8K en el idioma `min` (etiqueta de idioma de la model card, asociada a la familia de lenguas indonesias de bajos recursos), manteniendo al mismo tiempo la capacidad en inglés.

El modelo resuelve un problema concreto de investigación: evaluar si el ajuste fino por preferencias con datos de pares de bajos recursos (329 filas del dataset `sanggusti/gsm8k-min-rft-pairs`) puede mejorar la precisión en GSM8K en un idioma de bajos recursos sin degradar significativamente el rendimiento en inglés. Los resultados publicados muestran una mejora de +1,06 puntos porcentuales en `min` (de 0,2775 a 0,2881) y una regresión de -0,15 puntos en inglés (de 0,7908 a 0,7892), lo que sitúa el checkpoint como una pieza de evidencia empírica más que como un modelo listo para producción.

Es relevante ahora porque documenta de forma reproducible (semilla 77, revisiones de dataset fijadas, hiperparámetros completos) el efecto de DiscOpop sobre un modelo de 2B parámetros en un escenario de bajos recursos, un área donde escasean los experimentos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), adaptado con LoRA sobre módulos lineales |
| Parametros totales | No disponible (el recuento del repo no está verificado; no se infiere el tamaño de los pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como spec del checkpoint; la longitud máxima de entrenamiento fue de 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (etiqueta declarada en la model card); evaluación también en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5. El ajuste se aplicó con LoRA de rango 16 (`lora_r=16`), `lora_alpha=32`, `lora_dropout=0.05` y `all-linear` como módulos entrenables, cubriendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones del bloque de atención lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). El método DiscOpop combina dos pérdidas con pesos iguales (`loss_weights=[1.0, 1.0]`): DPO con `beta=0.1` y `discopop_tau=0.05`, y SFT sobre la respuesta elegida (`loss_types=['discopop', 'sft']`). El entrenamiento se hizo con `train_on_inputs=True`, truncamiento `keep_end` y `max_length=3072`.

Los datos de entrenamiento son 329 filas de `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`), con una cobertura declarada de 0,329. Se entrenó durante 3 épocas con `learning_rate=5e-06`, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `batch_size=4` y `gradient_accumulation_steps=4` (`per_device_batch_size=1`). La semilla fue 77. No se documenta en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset base de Qwen3.5-2B.

## Capacidades

- Generación de texto y razonamiento aritmético en el dominio de GSM8K, con evaluación mediante `numeric_match_locale`.
- Resolución de problemas matemáticos de varios pasos en inglés y en `min`, con precisión medida de 0,7892 en inglés y 0,2881 en `min` sobre 1319 ejemplos por condición.
- Conversación multi-turno: la model card incluye la etiqueta `conversational` y `text-generation` como pipeline.
- Ajuste por preferencias: el checkpoint está optimizado para preferir respuestas correctas frente a incorrectas en el dataset de pares, no para tool calling ni agentes.
- Capacidades multilingües limitadas a las declaradas (`min` e inglés en evaluación); no se documentan otras lenguas.
- No se documenta soporte de tool calling, function calling, modo thinking, visión, audio ni capacidades de agente en la información disponible.

## Casos de uso

- **Investigación reproducible en preference tuning de bajos recursos**: usar el checkpoint como punto de partida para replicar el experimento DiscOpop con la misma semilla (77), hiperparámetros y revisión de dataset, y comparar variantes de `s01c_language_medium`.
- **Evaluación comparativa de métodos DPO frente a SFT puro**: el checkpoint incluye métricas base y delta publicadas, lo que permite contrastar el efecto de combinar DPO y SFT sobre un modelo de 2B en GSM8K.
- **Estudio de regresión multilingüe**: el par de métricas `en` (0,7892, delta -0,15) y `min` (0,2881, delta +1,06) sirve para analizar el compromiso entre mejora en el idioma objetivo y preservación del inglés.
- **Generación de respuestas matemáticas en `min` con verificación numérica**: integrar el modelo en un pipeline que extraiga la respuesta numérica y la valide con un scorer tipo `numeric_match_locale`, dado que la precisión en `min` es baja (28,81 %) y requiere filtrado.
- **Ablación de hiperparámetros de LoRA**: el checkpoint documenta `lora_r=16`, `lora_alpha=32` y los módulos objetivo, por lo que puede usarse como referencia para estudiar el impacto de cambiar rango o módulos entrenables.
- **Prototipado de asistentes conversacionales en indonesio de bajos recursos**: aprovechar la etiqueta `conversational` y el pipeline `text-generation` para experimentos de diálogo, siempre con evaluación humana y sin uso en producción por la precisión limitada.
- **Benchmark interno de inferencia con `max_tokens=2048` y temperatura 0,0**: reproducir la configuración de evaluación declarada para medir latencia y throughput en hardware propio.

## Benchmarks y rendimiento

Los resultados publicados en la model card usan el scorer `numeric_match_locale`, decodificación con temperatura 0,0 y `max_tokens=2048`, con intervalos de Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; el delta es la diferencia en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7892 [0,766, 0,810] | 1319 | 0,7908 | -0,15 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint DiscOpop nativo | 0,2881 [0,264, 0,313] | 1319 | 0,2775 | +1,06 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K estándar en otros idiomas) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 3,9 GB, pero la información indica explícitamente que el recuento de parámetros no está verificado y que no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el checkpoint está en formato safetensors y usa la librería `transformers`; la model card incluye la etiqueta `endpoints_compatible`, lo que indica compatibilidad con endpoints de inferencia gestionados. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r7` | No disponible (base Qwen3.5-2B) | No disponible (entrenamiento a 3072 tokens) | en: 0,7892; min: 0,2881 | MIT | Hugging Face, 71 descargas |
| `Qwen/Qwen3.5-2B` (base) | No disponible en la información | No disponible | en: 0,7908; min: 0,2775 | No disponible en la información | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos verificables es frente al modelo base `Qwen/Qwen3.5-2B`, que sirve de referencia en la propia model card. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card declara explícitamente "Research artifact; see the study reports for scope", por lo que no está pensado para uso en producción.
- Precisión baja en el idioma objetivo: 0,2881 en `min` sobre 1319 ejemplos, con intervalo de Wilson [0,264, 0,313]; el modelo falla en aproximadamente el 71 % de los casos en ese idioma.
- Regresión leve en inglés: -0,15 puntos porcentuales respecto al base (0,7908 → 0,7892), dentro del intervalo de confianza pero documentada como regresión.
- Dataset de entrenamiento muy pequeño: 329 filas con cobertura 0,329, lo que limita la generalización y aumenta el riesgo de sobreajuste a la distribución de `gsm8k-min-rft-pairs`.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; en tareas aritméticas la precisión medida implica respuestas incorrectas frecuentes en `min`.
- Idiomas: solo se declara `min` en la model card y se evalúa inglés; no hay evidencia de soporte para otras lenguas.
- Licencia MIT: permite uso comercial, pero la condición de artefacto de investigación y la ausencia de evaluación de seguridad desaconsejan su despliegue sin validación adicional.
- Sin datos de cuantización, tool calling, agentes ni contexto máximo verificado más allá de los 3072 tokens usados en entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min
