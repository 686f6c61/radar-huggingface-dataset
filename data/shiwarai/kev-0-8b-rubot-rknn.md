# ShiWarai/kev-0.8b-rubot-rknn

## Resumen

kev-0.8b-rubot-rknn es un modelo de decisión (clasificación de texto) derivado de Qwen/Qwen3.5-0.8B-Base y afinado por el usuario ShiWarai para dos puertas de decisión concretas: comandos de robot en ruso (proyecto "rubot") y una puerta RAG del РТУ МИРЭА. No genera texto: realiza un único pase de prefill, lee el estado oculto de la última capa de cada token y una cabeza de puntuación en NumPy (fp32, CPU) puntúa las opciones candidatas mediante un producto escalar con softmax escalado.

El artefacto publicado es un fichero RKLLM de 1 337 636 340 bytes, cuantizado w8a8 con `optimization_level=0`, `num_npu_core=3` y `max_context=16384`, pensado para ejecutarse en la NPU del Rockchip RK3588. La cadena de entrenamiento parte de `jaredpalmer/kev-0.8b` (delta en ruso sobre 22 825 ejemplos), al que se aplica un mix de 6 776 filas (3 222 de robot + 3 572 de MIREA) durante 3 épocas con pérdida de score ordinal (`ord_w=0.5`).

La relevancia actual es acotada pero específica: demuestra un patrón de despliegue de clasificadores de intención de bajo coste sobre hardware embebido (RK3588) con calibración de temperatura y umbrales de servicio ajustados por checkpoint, algo poco habitual en modelos de 0.8B orientados a decisión en lugar de generación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B-Base) con cabeza de puntuación lineal q/k de 1024→256 en fp32 sobre CPU |
| Parámetros totales | 0.8B (modelo base); cabeza adicional: 2 mapas lineales de 1024×256 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 16 384 tokens (`max_context=16384` en el build RKLLM) |
| Tipos de cuantización | w8a8 (pesos y activaciones a 8 bits), `optimization_level=0` |
| Idiomas soportados | ruso (ru) e inglés (en), según etiquetas de la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rkllm` (RKLLM-Toolkit 1.3.1); cabeza en `.npy` (`q_weight/q_bias/k_weight/k_bias.npy`) y `head.pt`/`pointer.json` |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-0.8B-Base (commit `dc7cdfe…`), un transformer decoder-only de 0.8B parámetros. Sobre él se aplica un delta en ruso (`runs/kev-08b-ru3`, 22 825 ejemplos, 702 pasos) partiendo de `jaredpalmer/kev-0.8b`, y después un mix combinado (`combined_mix_train.jsonl`, 6 776 filas: 3 222 de robot + 3 572 de MIREA) durante 3 épocas (633 pasos) con lr 2e-5, batch 16, accum 2, length_sort, bf16/fp32, `ord_w=0.5` y seed 0. Los splits están decontaminados (`clinc150_ru` en cuarentena).

La innovación clave es que el modelo no decodifica texto: en un solo pase de prefill se extrae el estado oculto de la última capa y la cabeza calcula `score(option) = (k(h_opt) · q(h_decide)) / sqrt(256)`, aplicando `softmax(logits / T)` con temperatura ajustada por checkpoint (T = 2.2973967099940698 para este build, con ECE OOF de 0.0071). Los umbrales de servicio se reajustan por checkpoint: puerta MIREA 0.5, `no_command` 0.89, `q_polite` 0.34, `q_direct` 0.50. La calibración de cuantización usa 48 filas (robot 20 / mirea 16 / ruso general 12, máximo 882 tokens).

## Capacidades

- Clasificación de intención / decisión sobre opciones candidatas (no generación de texto libre).
- Puerta de comandos de robot en ruso (aceptación/rechazo de comandos y selección entre opciones).
- Puerta RAG para el РТУ МИРЭА (decidir si una consulta requiere recuperación).
- Distinción entre consultas políticas (`q_polite`, umbral 0.34) y directas (`q_direct`, umbral 0.50).
- Detección de ausencia de comando (`no_command`, umbral 0.89).
- Soporte bilingüe ru/en según etiquetas de la model card.
- Inferencia en un único pase de prefill con cabeza en CPU; sin tool calling, sin agentes multi-paso, sin visión ni audio.

## Casos de uso

- Control por voz de un robot Panda en ruso: el modelo actúa como puerta que decide si la transcripción corresponde a un comando válido y cuál de las opciones candidatas selecciona, con latencia de un solo prefill en la NPU del RK3588.
- Despliegue en hardware embebido Rockchip RK3588: el fichero w8a8 con 3 núcleos NPU y contexto de 16 384 permite integrarlo en dispositivos de borde sin GPU dedicada.
- Filtro de comandos inválidos en asistentes de voz: el umbral `no_command=0.89` rechaza entradas que no son órdenes, reduciendo falsos positivos antes de invocar el sistema de control.
- Puerta RAG en un asistente académico del РТУ МИРЭА: decide si una consulta del usuario requiere recuperación documental antes de responder, con 100 % de acierto en el conjunto `mirea_heldout` (503 filas).
- Enrutado de consultas en atención al cliente en ruso: la distinción `q_polite`/`q_direct` permite clasificar el tono y dirigir la conversación a un flujo u otro.
- Clasificación de intenciones de bajo coste en producción: al no generar texto y ejecutarse sobre una cabeza NumPy en CPU, el coste por inferencia es mínimo comparado con un LLM generativo del mismo tamaño.
- Evaluación comparativa de calibración en modelos pequeños: el repositorio documenta curvas de épocas, ECE y barridos de umbral, útil como referencia metodológica para clasificadores desplegados en borde.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el checkpoint servido (kernels fusionados en CPU, T=1 en crudo; la exactitud es invariante a T, el ECE es en crudo):

| Suite (n) | e1 / 211 | e2 / 422 | e3 / 633 (este build) | rubot-mirea2 (422, build previo) | build robot-only antiguo |
|---|---:|---:|---:|---:|---:|
| robot_heldout (754) | 84.08 % | 90.32 % | **94.03 %** | 90.58 % | 94.07 % |
| mirea_heldout (503) | 99.60 % | 100.00 % | **100.00 %** | 100.00 % | — |
| combined_heldout (1268) | 91.32 % | 94.16 % | **95.19 %** | 94.01 % | — |
| heldout_full / ruso general (4740) | 76.71 % | 77.24 % | 76.92 % | 77.28 % | 78.12 % |
| razvilka (ext, 645) | — | — | 73.33 % | 72.87 % | — |
| clinc150_ru OOS (ext, 1000) | — | — | 80.50 % | 83.20 % | — |
| rusentitweet (ext, 4763) | — | — | 63.20 % | 63.03 % | — |

ECE en crudo (T=1) a lo largo de la curva: robot 0.0295 → 0.0220 → 0.0131; mirea 0.0136 → 0.0022 → 0.0002; combined 0.0219 → 0.0168 → 0.0151; heldout_full 0.0516 → 0.0926 → 0.1283 (corregido por temperatura); razvilka 0.0308; clinc150_ru OOS 0.1371; rusentitweet 0.0313. El autor indica que las diferencias inferiores a ~0.5 pp deben leerse como ruido entre ejecuciones.

## Requisitos de hardware

- Hardware objetivo: Rockchip RK3588 con NPU (3 núcleos configurados), fichero w8a8 con `optimization_level=0`.
- VRAM equivalente: no aplica; el modelo se ejecuta en la NPU del SoC. El fichero ocupa 1 337 636 340 bytes (~1.34 GB) en almacenamiento.
- La cabeza de puntuación (q/k de 1024→256) corre en CPU en fp32 con NumPy; requiere memoria despreciable.
- No está pensado para GPU de escritorio (A100, H100, RTX 4090); el formato `.rkllm` es específico de RKLLM-Toolkit 1.3.1.
- Opciones de despliegue: RKLLM Runtime sobre RK3588. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kev-0.8b-rubot-rknn (este) | 0.8B | 16 384 | Clasificación/decisión ru, robot + RAG | Apache 2.0 | Hugging Face, formato RKLLM |
| jaredpalmer/kev-0.8b (base de la cadena) | 0.8B | no disponible | Decisión general en ruso | no disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B-Base (modelo base) | 0.8B | no disponible | Generación de texto general | no disponible | Hugging Face |
| ShiWarai/kev-0.8b-rknn (repo general RU) | 0.8B | 16 384 | Decisión general en ruso, RKLLM | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo puntúa opciones candidatas predefinidas.
- El rendimiento en ruso general es moderado: 76.92 % en `heldout_full` y 63.20 % en `rusentitweet`, lo que limita su uso fuera de las dos puertas para las que fue entrenado.
- El ECE en crudo de `heldout_full` (0.1283) es alto y solo se corrige aplicando la temperatura ajustada; sin ella, las probabilidades no son calibradas.
- El ECE de `clinc150_ru` OOS (0.1371) es el peor del conjunto, y la exactitud bajó 2.70 pp respecto al build de 2 épocas (80.50 % vs 83.20 %).
- Diferencias inferiores a ~0.5 pp entre ejecuciones deben considerarse ruido, según el propio autor.
- El formato `.rkllm` ata el despliegue a RKLLM-Toolkit 1.3.1 y a la NPU del RK3588; no es portable a otras plataformas sin reconversión.
- Los umbrales de servicio son específicos de este checkpoint y deben reajustarse si se cambia de build.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el modelo intermedio de la cadena (`jaredpalmer/kev-0.8b`) tienen licencias no detalladas en la información disponible; conviene verificarlas antes de producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en dominios fuera de distribución (por ejemplo, consultas ajenas a robot o RAG).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShiWarai/kev-0.8b-rubot-rknn
- Modelo base intermedio: https://huggingface.co/jaredpalmer/kev-0.8b
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio general RU del mismo autor: https://huggingface.co/ShiWarai/kev-0.8b-rknn
- RKLLM-Toolkit (Rockchip): no disponible en la información proporcionada
