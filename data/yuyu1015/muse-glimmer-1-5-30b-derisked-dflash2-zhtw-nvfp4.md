# YuYu1015/Muse-Glimmer-1.5-30B-DERISKED-DFlash2-zhTW-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-DERISKED-DFlash2-zhTW-NVFP4 es un *drafter* de decodificación especulativa DFlash-2 destilado a partir de meta-models/Muse-Glimmer-1.5-30B-assistant (BF16) y pensado para acompañar al modelo objetivo Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED. Lo publica YuYu1015 en Hugging Face bajo licencia Apache 2.0 y con etiquetas de Qwen3 como familia base. No es un modelo autónomo: solo puede cargarse junto al modelo de 30B y su función es proponer borradores de tokens que el modelo objetivo verifica de forma estricta.

El problema que resuelve es doble. Por un lado, DERISKED modifica 70 matrices en las capas 13-47, lo que afecta a 4 de las 5 capas de *tap* objetivo del drafter DFlash-2 (`target_layer_ids = [1, 13, 25, 37, 49]`). Por otro, el asistente original tiene cobertura limitada de chino tradicional (zh-TW) y de llamadas a herramientas con etiquetas atem invoke, lo que reducía la longitud de aceptación (tau) en tareas técnicas y de agente. Esta versión se destila con trayectorias on-policy en zh-TW y se cuantiza a W4A16_NVFP4 para despliegue en DGX Spark / Blackwell con el formato TensorFold.

El checkpoint ocupa 1.9 GB en el repositorio (1.74 GiB de tensores) y declara unos 2.75B de parámetros, compartiendo en tiempo de ejecución los `embed_tokens` y el `lm_head` congelados del modelo objetivo. Con decodificación voraz (`temperature=0`) la salida es idéntica bit a bit a la del drafter original, de modo que el beneficio es puramente de velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel`: 5 capas, `hidden=6656`, `block_size=16`, `selector_rank=256`, `selector_top_k=16` |
| Parametros totales | ~2,75 mil millones (comparte `embed_tokens` y `lm_head` congelados del modelo objetivo en tiempo de ejecución) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16_NVFP4 (`modelopt 0.39.0`, `group_size=16`); 36 capas lineales NVFP4 + 45 tensores sensibles en BF16 sin pérdida |
| Idiomas soportados | zh (chino tradicional, zh-TW) y en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `model.safetensors.index.json`, `config.json`, `hf_quant_config.json`); layout TensorFold |

Datos adicionales del checkpoint: 153 tensores, `1.870.207.632` bytes (1,74 GiB); auditoría de cuantización con 0 NaN/Inf y SNR de ida y vuelta de 20,437 dB de media y 20,420 dB mínima; SHA-256 de `model.safetensors`: `7a22c013dab3e1cdf04dd085632b928b063cc6afa169f3dbbbb7319e78704900`.

## Arquitectura y entrenamiento

El drafter sigue la arquitectura DFlash2DraftModel, un modelo auxiliar de 5 capas con tamaño de bloque de 16 tokens y un selector con rango 256 y top-k 16. Internamente combina 36 proyecciones lineales cuantizadas en NVFP4 con 45 tensores que se mantienen en BF16 por sensibilidad numérica: `candidate_selector.*`, `attention_conv.*`, `mlp_conv.*` y las RMSNorm. El punto de partida (warm-start) es el asistente limpio en BF16 de meta-models/Muse-Glimmer-1.5-30B-assistant, con 81 tensores. El formato NVFP4 se generó con modelopt 0.39.0 y se distribuye en layout TensorFold, pensado para Blackwell y DGX Spark.

El ajuste es de parámetros completos sobre un conjunto on-policy de 3.200 secuencias y 1.267.376 tokens generados por Muse-Glimmer-1.5-30B-DERISKED, sin contaminación de chino simplificado: 50% preguntas técnicas y prosa en zh-TW, 30% prompts y generación de código en zh-TW, 15% trayectorias de agente e ingeniería inversa con etiquetas atem invoke y 5% repetición en inglés para evitar olvido. Se entrenó con AdamW8bit, `lr=2.5e-5`, 2 épocas y 1.597 pasos de optimizador, con una pérdida combinada de 0,5 x Soft KL top-64 y 0,5 x entropía cruzada dura, DPACE con alfa 0,5 y selector estricto con alfa 1,0.

## Capacidades

- Aceleración de la inferencia del modelo objetivo Muse-Glimmer-1.5-30B-DERISKED mediante decodificación especulativa con bloques de 16 tokens; no genera respuestas por sí solo.
- Cobertura reforzada de chino tradicional (zh-TW) en preguntas técnicas, prosa y generación de código.
- Soporte mejorado de llamadas a herramientas y flujos de agente con etiquetas atem invoke, orientado a tareas de ingeniería inversa.
- Mantenimiento del rendimiento en inglés gracias al 5% de replay incluido en la destilación.
- Salida verificada de forma estricta por el modelo objetivo: con decodificación voraz la generación es bit a bit idéntica a la del drafter original.
- Compatibilidad con decodificación en árbol (Tree-DFlash-2, 63 nodos) en el despliegue de referencia.
- No dispone de capacidades multimodales, de visión ni de audio.

## Casos de uso

- Aceleración de servidores de inferencia con Muse-Glimmer-1.5-30B-DERISKED en DGX Spark: se carga el drafter junto al modelo NVFP4 y se obtiene un 14,6% más de velocidad media en un flujo de 17 prompts (`44,54 t/s` frente a `38,87 t/s`).
- Generación de código en chino tradicional: la destilación con 30% de prompts de código en zh-TW eleva la longitud de aceptación de 3,29 a 3,76 y el throughput un 20,6% (`43,75 t/s` frente a `36,28 t/s` con T=0,9).
- Pipelines de agente con llamadas a herramientas: las trayectorias con etiquetas atem invoke muestran una ganancia del 26,0% en decodificación voraz (`72,21 t/s` frente a `57,29 t/s`), útil en flujos automatizados de ingeniería inversa.
- Redacción técnica larga en zh-TW: el escenario `loopbench` T9 pasa de `11,5 t/s` a `18,7 t/s`, un 62,6% más, relevante para resúmenes y documentación extensa.
- Despliegue con cuantización NVFP4 en hardware Blackwell: el layout TensorFold está listo para usarse con el modelo objetivo NVFP4 sin conversiones adicionales.
- Evaluación A/B de decodificación especulativa: el repositorio incluye curvas de entrenamiento, evaluación de aceptación cuantizada y auditoría de SNR por tensor, lo que permite validar el drafter antes de pasarlo a producción.
- Ajuste fino del umbral de aceptación: bajar `TF_MG_DF2_TAU` de 1,60 a 1,35 añade un 2,5% en zh-TW, un 4,1% en código y un 4,2% con concurrencia C=4.

## Benchmarks y rendimiento

Los benchmarks publicados son de longitud de aceptación (tau) y de throughput en DGX Spark, no de tareas de razonamiento como MMLU o HumanEval.

Longitud de aceptación media (tau) por partición de validación:

| Partición | Paso 0 (stock) | Destilado BF16 | Destilado W4A16_NVFP4 |
|---|---:|---:|---:|
| `zh_tw` (357 bloques) | 2,74 | 3,01 | 3,00 |
| `code` (400 bloques) | 3,29 | 3,80 | 3,76 |
| `re_atem` (476 bloques) | 2,00 | 2,82 | 2,77 |
| `en` (341 bloques) | 3,58 | 3,82 | 3,81 |

Throughput en NVIDIA DGX Spark (GB10), con Muse-Glimmer-1.5-30B-DERISKED-NVFP4 y Tree-DFlash-2 de 63 nodos, comparando el asistente stock NVFP4 frente al destilado NVFP4:

| Benchmark | Stock NVFP4 | Destilado NVFP4 | Ganancia |
|---|---:|---:|---:|
| Media de 17 prompts en flujo único | 38,87 t/s (tau=3,90) | 44,54 t/s (tau=4,50) | +14,6% (tau +15,4%) |
| Preguntas y prosa zh-TW (T=0,9, 3 semillas) | 29,37 t/s | 34,03 t/s | +15,9% |
| Código zh-TW (T=0,9, 3 semillas) | 36,28 t/s | 43,75 t/s | +20,6% (tau +22,4%) |
| Código zh-TW (T=0, bit-exacto) | 58,80 t/s | 61,37 t/s | +4,4% |
| Ingeniería inversa / agente (T=0 y T=0,9) | 57,29 / 51,98 t/s | 72,21 / 59,40 t/s | +26,0% / +14,3% |
| Escritura larga zh-TW (`loopbench` T9) | 11,5 t/s | 18,7 t/s | +62,6% |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: 1,74 GiB en pesos W4A16_NVFP4, más estados de selector y buffers de atención; el consumo total lo domina el modelo objetivo de 30B, cuyo requisito no se indica en la información disponible.
- GPU recomendadas: NVIDIA DGX Spark (GB10) con soporte TensorFold, entorno Blackwell para NVFP4; otras GPU compatibles con NVFP4 no se detallan.
- Uso en GPU de consumo: no disponible; no se confirma compatibilidad con RTX 4090 ni con arquitecturas anteriores a Blackwell.
- Opciones de despliegue: TensorFold mediante `DRAFTER_DIR` o `--drafter-dir`; existe una variante GGUF (`Q4_K_M`) para `llama.cpp` publicada en otro repositorio del mismo autor.
- Latencia y throughput estimados: 38,87 a 72,21 t/s según carga en DGX Spark, con las cifras detalladas en la tabla de benchmarks.
- Almacenamiento: el repositorio ocupa 1,9 GB.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YuYu1015/Muse-Glimmer-1.5-30B-DERISKED-DFlash2-zhTW-NVFP4 | Drafter DFlash-2 NVFP4 | ~2,75B | no disponible | tau 2,77-3,81; +14,6% throughput en DGX Spark | Apache 2.0 | Hugging Face |
| YuYu1015/Muse-Glimmer-1.5-30B-DERISKED-DFlash2-zhTW-GGUF | Drafter DFlash-2 GGUF Q4_K_M | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-assistant | Asistente stock BF16 (drafter de partida) | no disponible | no disponible | tau 2,00-3,58 | no disponible | Hugging Face |
| Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED | Modelo objetivo de 30B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de terceros de la misma categoría (drafters especulativos específicos para zh-TW) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo independiente: exige cargarse junto a Muse-Glimmer-1.5-30B-DERISKED NVFP4 y fallará si se intenta ejecutar solo.
- La cuantización W4A16_NVFP4 y el layout TensorFold están orientados a Blackwell y DGX Spark; el uso en otras GPU no está documentado.
- Solo cubre chino tradicional e inglés; otros idiomas, incluido chino simplificado, quedan fuera del conjunto de destilación.
- No se publica longitud de contexto ni resultados de calidad de tarea (razonamiento, matemáticas, código medido con HumanEval o similares), por lo que las cifras de velocidad no implican mejora de precisión.
- Con decodificación voraz la salida es bit a bit idéntica al drafter stock; las ganancias solo aplican al rendimiento, no a la calidad generada.
- El umbral `TF_MG_DF2_TAU` requiere ajuste manual (de 1,60 a 1,35) para aprovechar todo el potencial; un valor mal elegido reduce la longitud de aceptación.
- El autor declara la licencia Apache 2.0, pero el modelo objetivo DERISKED y el asistente base no tienen licencia documentada en la información disponible, lo que conviene verificar antes de un uso comercial.
- La auditoría de cuantización reporta 20,4 dB de SNR, un margen moderado que puede afectar a tareas muy sensibles a la precisión en los logits del drafter.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha y creado el 1 de enero de 2027: no hay validación externa ni soporte de la comunidad.
- Riesgo de alucinación del modelo objetivo no evaluado en esta ficha; el drafter solo propone tokens y la verificación la hace el modelo de 30B.

## Enlaces

- Hugging Face: https://huggingface.co/YuYu1015/Muse-Glimmer-1.5-30B-DERISKED-DFlash2-zhTW-NVFP4
- Variante GGUF: https://huggingface.co/YuYu1015/Muse-Glimmer-1.5-30B-DERISKED-DFlash2-zhTW-GGUF
- Modelo objetivo: https://huggingface.co/Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED
- Asistente base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Apoyo al autor: https://ko-fi.com/whes1015
