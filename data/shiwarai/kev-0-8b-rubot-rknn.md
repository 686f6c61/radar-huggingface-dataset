# ShiWarai/kev-0.8b-rubot-rknn

## Resumen

`kev-0.8b-rubot-rknn` es un ajuste fino del modelo Kev-0.8B (derivado a su vez de `Qwen/Qwen3.5-0.8B-Base`) desarrollado por el usuario ShiWarai y empaquetado en formato RKLLM para ejecutarse en SoC Rockchip RK3588 mediante su NPU. No es un modelo generativo: funciona como clasificador de decisiones (*decision-model*) que puntúa opciones candidatas a partir del estado oculto de la última capa, con una cabeza de atención ligera en fp32 sobre CPU.

El modelo combina dos compuertas de decisión en ruso: el filtro de comandos para un robot tipo panda y la compuerta RAG de la Universidad Rusa de Tecnología (РТУ МИРЭА). El artefacto principal publicado es `kev-0.8b-rubot-mirea-w8a8-200.rkllm` (w8a8, optimización nivel 0, 3 núcleos NPU, contexto configurable hasta 16384 tokens), entrenado durante 3 épocas sobre una mezcla de 6776 ejemplos.

Es relevante para desarrolladores de robótica embebida porque demuestra un patrón de despliegue completo: ajuste fino en fp32/bf16, cuantización w8a8 con RKLLM-Toolkit 2.0.0 y calibración de temperatura y umbrales de servicio orientada a la fiabilidad de las decisiones, no a la generación de texto. El repositorio pesa 2.7 GB y acumula 20 descargas y 0 likes desde su creación en noviembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-0.8B) con cabeza de clasificación q/k en fp32 sobre CPU; no generativa |
| Parámetros totales | 0.8B (modelo base); parámetros de la cabeza no disponibles |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 16384 tokens (definida en tiempo de ejecución: `max_context_len=16384`) |
| Tipos de cuantización | w8a8 (pesos y activaciones de 8 bits), `optimization_level=0`, `num_npu_core=3`, calibración con 48 filas (máximo 882 tokens) |
| Idiomas soportados | ruso (ru) e inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | RKLLM (`.rkllm`, 1287 732 084 bytes, sha256 `1c080129…`); cabeza `head.pt` / `pointer.json` y ficheros `.npy` de q/k; el modelo base usa safetensors según el ecosistema Qwen |

## Arquitectura y entrenamiento

La cadena de entrenamiento parte de `Qwen/Qwen3.5-0.8B-Base` y pasa por dos etapas documentadas: primero una delta en ruso sobre `dataset/train_full.jsonl` (22825 ejemplos, 702 pasos) que produce `jaredpalmer/kev-0.8b`; después la mezcla robot + MIREA (`combined_mix_train.jsonl`, 6776 ejemplos: 3222 de robot y 3572 de MIREA) entrenada 3 épocas (633 pasos) con `lr 2e-5`, batch 16, acumulación 2, `length_sort`, precisión bf16 con acumulación fp32 y la pérdida de puntuación ordinal `ord_w=0.5`. Los splits están declarados libres de contaminación, con `clinc150_ru` puesto en cuarentena.

En inferencia, el modelo no decodifica texto: en una única pasada de *prefill* se obtiene el estado oculto de la última capa y la cabeza q/k (dos proyecciones `Linear(1024 → 256)` en fp32 NumPy ejecutadas en CPU) puntúa cada opción como `(k(h_opt) · q(h_decide)) / sqrt(256)`, seguida de `softmax(logits / 3.102)` en la versión previa; en el build actual la temperatura ajustada es 2.2973967099940698, calibrada sobre un pool de 7265 filas con ECE fuera de muestra de 0.0071 (rango 0.0059–0.0170). Los umbrales de servicio se rebarajan para el checkpoint servido: `mirea gate 0.5`, `no_command 0.89`, `q_polite 0.34`, `q_direct 0.50`.

## Capacidades

- Clasificación de comandos de robot en ruso (compuerta de intención para un robot tipo panda).
- Clasificación binaria de admisión para la compuerta RAG del dataset РТУ МИРЭА (2101 filas en `mirea_rag_gate.jsonl`).
- Puntuación de opciones mediante similitud q/k sobre el estado oculto, no mediante generación de texto.
- Distinción de categorías de consulta: cortesías (`q_polite`), peticiones directas (`q_direct`) y ausencia de comando (`no_command`).
- Calibración probabilística explícita (temperatura ajustada con ECE) para que las puntuaciones sirvan como probabilidades de decisión.
- Soporte de tool calling, agentes o visión: no disponible (el modelo no genera texto).
- Capacidades multilingües: ruso como idioma principal y funcionamiento documentado con datos de evaluación en ruso; el tag de repositorio incluye inglés, pero no se publica evaluación en inglés.

## Casos de uso

- Compuerta de comandos en un robot físico sobre RK3588: el modelo decide entre ejecutar una orden hablada en ruso o descartarla antes de invocar el planificador, con la ventaja de ejecutarse integrado en la NPU del SoC (3 núcleos, w8a8) y con umbral `no_command` ajustable.
- Filtrado previo en un asistente RAG: la compuerta MIREA admite o rechaza consultas antes de la búsqueda documental; con 100.00% en `mirea_heldout(503)` y ECE de 0.0002 es adecuada como primer filtro de bajo coste.
- Deduplicación de intenciones en centros de atención telefónica en ruso: las puntuaciones calibradas permiten fijar umbrales `q_polite` y `q_direct` para enrutar llamadas con una tasa de falsos positivos controlada.
- Clasificador de intención embebido sin GPU: un modelo de 0.8B cuantizado a w8a8 cabe en un RK3588 y elimina la dependencia de un servidor externo para tareas de enrutamiento de baja latencia.
- Investigación sobre clasificación con LLM congelado: el repositorio publica la curva de épocas (e1/e2/e3), ECE crudo y la matriz de umbrales, lo que permite reproducir experimentos de ajuste de temperatura y umbrales sobre splits retenidos.
- Evaluación de robustez fuera de distribución: el modelo expone métricas en `razvilka` (73.33%), `clinc150_ru` OOS (80.50%) y `rusentitweet` (63.20%) para estudiar el deterioro en dominios alejados, útil como banco de pruebas de calibración antes de activar una compuerta en producción.

## Benchmarks y rendimiento

Los resultados publicados corresponden a exactitud del clasificador (invariante a la temperatura) y ECE crudo con T=1 en el checkpoint final (e3, 633 pasos), comparado con la curva de épocas y el build anterior:

| Suite (n) | e1 / 211 | e2 / 422 | e3 / 633 (este) | rubot-mirea2 (422, build previo) | robot-only previo |
|---|---:|---:|---:|---:|---:|
| robot_heldout (754) | 84.08% | 90.32% | **94.03%** | 90.58% | 94.07% |
| mirea_heldout (503) | 99.60% | 100.00% | **100.00%** | 100.00% | — |
| combined_heldout (1268) | 91.32% | 94.16% | **95.19%** | 94.01% | — |
| heldout_full / general RU (4740) | 76.71% | 77.24% | 76.92% | 77.28% | 78.12% |
| razvilka (ext, 645) | — | — | 73.33% | 72.87% | — |
| clinc150_ru OOS (ext, 1000) | — | — | 80.50% | 83.20% | — |
| rusentitweet (ext, 4763) | — | — | 63.20% | 63.03% | — |

ECE crudo (T=1) a lo largo de la curva: robot 0.0295 → 0.0220 → 0.0131; mirea 0.0136 → 0.0022 → 0.0002; combined 0.0219 → 0.0168 → 0.0151; heldout_full 0.0516 → 0.0926 → 0.1283 (corregido por la temperatura). En externos: razvilka 0.0308; clinc150_ru OOS 0.1371; rusentitweet 0.0313. La temperatura ajustada sobre el pool servido produce un ECE fuera de muestra de 0.0071 (0.0059–0.0170) y un ECE del pool bruto de 0.0859.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el fichero `.rkllm` ocupa 1287 732 084 bytes (~1.2 GB); la ejecución está pensada para la NPU del RK3588 con 3 núcleos y `optimization_level=0`, con la cabeza q/k (dos `Linear(1024 → 256)` en fp32) ejecutándose en CPU.
- GPU recomendadas: el artefacto está exportado para Rockchip RK3588; no se documenta soporte en A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No aplica al formato RKLLM; el modelo base de 0.8B en bf16 (unos 1.6 GB) cabría en cualquier GPU de consumo ≥6 GB si se reexportara, aunque no es el artefacto publicado.
- Opciones de despliegue: librería `librkllmrt >= 2.0.0` (RKLLM-Toolkit 2.0.0), con `max_context_len` fijado en tiempo de ejecución a 16384. No se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles. El único indicador de eficiencia es la queja del autor sobre el coste de calibración: una de las ejecuciones por 3 núcleos NPU; no se publican tokens/s ni latencias absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kev-0.8b-rubot-rknn` (este) | 0.8B | 16384 | Clasificación de comandos robot + compuerta RAG, ru | apache-2.0 | Hugging Face, RKLLM RK3588 |
| `jaredpalmer/kev-0.8b` (base del ajuste) | 0.8B | no disponible | Delta en ruso sobre Qwen3.5-0.8B | no disponible | Hugging Face |
| `ShiWarai/kev-0.8b-rubot-rknn` build previo (robot-only) | 0.8B | 16384 | Compuerta de comandos robot, ru | apache-2.0 | Eliminado del repo (solo procedencia) |
| `Qwen/Qwen3.5-0.8B-Base` | 0.8B | no disponible | LLM generativo de propósito general | no disponible | Hugging Face |

Los modelos comparables de la misma categoría (clasificadores de intención embebidos en NPU Rockchip) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: no puede usarse de forma directa para respuestas conversacionales, resumen ni generación de código.
- Su tarea está restringida a dos compuertas (robot y MIREA) en ruso; el rendimiento cae fuera de dominio: `clinc150_ru` OOS 80.50% y `rusentitweet` 63.20%, con ECE crudo de hasta 0.1371 en `clinc150_ru`.
- El `heldout_full / general RU` (4740) se queda en 76.92%, por lo que no conviene usarlo como clasificador general de consultas en ruso.
- Sesgos conocidos: no disponibles (no se documenta análisis de sesgo).
- Dependencia firme de la versión de runtime: requiere `librkllmrt >= 2.0.0`; el build previo exige condiciones de exportación distintas y fue eliminado del repositorio.
- La calibración de temperatura está ajustada al pool servido; el autor advierte que una temperatura ajustada solo con datos externos (1.29) degrada la mezcla servida y no se distribuye. Reutilizar la temperatura fuera de ese pool puede empeorar el ECE.
- Los umbrales de servicio (`mirea gate 0.5`, `no_command 0.89`, `q_polite 0.34`, `q_direct 0.50`) son específicos de este checkpoint y deben reajustarse si se cambia de versión.
- Las diferencias menores de ~0.5 puntos porcentuales entre ejecuciones deben tratarse como ruido de ejecución.
- Licencia apache-2.0 en el repositorio, pero la base Qwen3.5 y `jaredpalmer/kev-0.8b` tienen condiciones propias no documentadas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ShiWarai/kev-0.8b-rubot-rknn
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Modelo base intermedio: https://huggingface.co/jaredpalmer/kev-0.8b
- RKLLM-Toolkit 2.0.0 y librería `librkllmrt`: no se han proporcionado URL concretas en la información disponible.
