# nxtlvltech/B-Line-Mini-Inkling-2-Mini-DBlaze-FT-V4

## Resumen
B-Line-Mini-Inkling-2-Mini-DBlaze-FT-V4 es un checkpoint de *drafter* especulativo (no un modelo completo) publicado por Mark Abass (nxtlvltech) bajo licencia Apache-2.0. Se trata de un cabezal Markov de 3 capas denominado DFlare / `Inkling2MarkovHead` que actúa como reemplazo directo del `mtp.safetensors` original de `thinkingmachines/Inkling-2-Mini`, un modelo MoE de 26.4B parámetros totales y ~3B activos con 24 capas físicas y 48 visitas en bucle (looped transformer).

El artefacto pesa 606.35 MiB (635.801.560 bytes) y contiene 54 tensores BF16 con 317.90M parámetros. Su función es acelerar la decodificación especulativa del modelo objetivo: propone varios tokens por paso de verificación, con puntos de muestreo de bucle en `[5, 23, 41, 48]` y un cabezal Markov de rango 256. El ajuste se realizó sobre 1.000 trayectorias de razonamiento on-policy del propio Inkling-2-Mini (~0.8M tokens en matemáticas, código, herramientas, prosa y chat) mediante una pérdida de Variación Total acotada (`TV(p_0.95, q) = 1 - sum_k min(p_nuc_k, q_k)`, con `ce=0` y `wd=0`), orientada a concentrar masa en el núcleo de la distribución sin inflar la entropía de la cola.

Su relevancia práctica es que mejora el rendimiento de inferencia en hardware Intel Arc (B70/B60, SYCL) tanto en el servidor C++ nativo `bline-server` como en `vllm-inkling-b70`, con incrementos medidos de hasta +3.62% en media a temperatura 0 y +10.17% en modo greedy bajo vLLM, sin tocar los pesos del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo DFlare de 3 capas (looped transformer con puntos de muestreo `[5, 23, 41, 48]` y cabezal `Inkling2MarkovHead` de rango 256) |
| Parametros totales | 317.90M (solo el drafter; el modelo objetivo Inkling-2-Mini tiene 26.4B totales) |
| Parametros activos | ~3B en el modelo objetivo (MoE); no disponible para el drafter |
| Longitud de contexto | No disponible en la ficha del drafter; el benchmark usa 32K de contexto con KV int8 |
| Tipos de cuantizacion | No disponible para el drafter (pesos BF16); el objetivo se ejecuta en nvfp4/mxfp8/q8 con KV int8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`mtp.safetensors`, 54/54 tensores BF16) |

## Arquitectura y entrenamiento
El drafter es un módulo de predicción especulativa de 3 capas que se acopla al modelo objetivo `thinkingmachines/Inkling-2-Mini`, un transformer con arquitectura en bucle (24 capas físicas ejecutadas como 48 visitas). El checkpoint `mtp.safetensors` mantiene exactamente los nombres, formas y puntos de muestreo del drafter original (`dflare.safetensors`), por lo que es intercambiable sin cambios de esquema. El cabezal `Inkling2MarkovHead` opera con rango 256 y produce las propuestas de tokens que luego se verifican en paralelo contra el modelo base.

El entrenamiento se realizó en modo on-policy sobre 1.000 trayectorias de razonamiento generadas por Inkling-2-Mini, cubriendo matemáticas, código, uso de herramientas, prosa y conversación, con un total aproximado de 0.8M tokens. La función objetivo es una Variación Total acotada sobre la distribución nuclear `p_0.95`: `TV(p_0.95, q) = 1 - sum_k min(p_nuc_k, q_k)`, con `ce=0` y `wd=0`. El resultado reportado es un aumento de la masa top-16 de 0.9701 a 0.9750 sin incrementar la entropía de la cola. No se especifica el número de pasos, el optimizador ni la composición exacta del dataset más allá de las cinco categorías citadas.

## Capacidades
- Generación especulativa de tokens para el modelo objetivo Inkling-2-Mini (propone secuencias de hasta 7 tokens por paso, `depth=7`).
- Decodificación especulativa compatible con el servidor C++ `bline-server` (v1.4.5) y con `vllm-inkling-b70` (vLLM 0.34.1rc1, backend `dspark`, `num_speculative_tokens=7`).
- Aceleración en dominios concretos: chat, código, prosa, matemáticas y uso de herramientas, con mejoras medidas por dominio.
- Soporte de verificación en lotes (`rows=8`) y ejecución en GPU Intel Arc Pro B70/B60 con SYCL.
- No es un modelo generativo autónomo: no dispone de capacidades propias de razonamiento, visión, audio ni tool calling independientes; todas ellas dependen del modelo objetivo.
- No soporta multilingüismo más allá del inglés declarado (`language: en`).

## Casos de uso
- Servicio de inferencia de baja latencia en Intel Arc Pro B70: desplegar `bline-server --drafter 1 --drafter-depth 7 --drafter-model /path/to/repo` con KV int8 y 32K de contexto para servir un solo usuario, donde el drafter eleva el throughput de 54.27 a 77.16 tok/s en media a T=1.0, p=0.95.
- Generación de código en pipelines internos: el drafter mejora el dominio Code un +4.18% a T=1.0 y un +6.45% en greedy, lo que reduce el tiempo por respuesta en asistentes de autocompletado y revisión de código.
- Razonamiento matemático en modo greedy: con T=0.0 el drafter alcanza 121.99 tok/s frente a 107.52 del stock (+13.46%), útil en pipelines de verificación simbólica o resolución de problemas donde se prioriza determinismo.
- Chat multi-turno con contexto largo: con 32K de ventana y KV int8, el drafter mantiene ganancias de +9.42% en el dominio Chat a T=1.0, p=0.95, adecuado para asistentes conversacionales en una sola GPU de 32 GiB.
- Evaluación comparativa de drafters especulativos: usar el checkpoint como referencia reproducible en experimentos de decodificación especulativa sobre Inkling-2-Mini, dado que el SHA-256 y los benchmarks están publicados.
- Integración en despliegues vLLM sobre XPU: en `vllm-inkling-b70` con `dspark`, el drafter ofrece +10.17% en greedy (92.84 vs 84.27 tok/s) manteniendo paridad estadística a T=1.0, útil para servir cargas deterministas en infraestructura Intel.

## Benchmarks y rendimiento
Resultados medidos en 1× Intel Arc Pro B70 (32 GiB), NEO 26.44.40734.8, suite PROMPTS_10 de 5 dominios con `max_tokens=512`, Copy Lookup OFF, `FAULT_DELTA = 0`.

**bline-server nativo (nvfp4-mxfp8-q8, KV int8, 32K, depth=7):**

| Modo | VRAM pico | T=1.0, p=0.95 media/agg (tok/s) | T=1.0 tok/step | Greedy T=0.0 media/agg (tok/s) | T=0.0 tok/step |
|---|---|---|---|---|---|
| Plain (`--drafter 0`) | 17.49 GiB | 54.27 / 54.24 | 1.000 | 54.41 / 54.41 | 1.000 |
| Stock `dflare.safetensors` | 18.03 GiB | 75.50 / 71.06 (1.391×) | 2.330 | 83.05 / 80.71 (1.526×) | 2.640 |
| DBlaze-FT V4 (`mtp.safetensors`) | 18.03 GiB | 77.16 / 73.20 (1.422×, +2.20% media vs stock) | 2.409 (+3.39%) | 86.06 / 81.69 (1.582×, +3.62% media vs stock) | 2.671 (+1.17%) |

**vllm-inkling-b70 (vLLM 0.34.1rc1, dspark, num_speculative_tokens=7):**

| Modo | T=1.0, p=0.95 media/agg (tok/s) | T=1.0 tok/step | Greedy T=0.0 media/agg (tok/s) | T=0.0 tok/step |
|---|---|---|---|---|
| Stock `mtp.safetensors` | 82.46 / 78.63 | 2.606 (pos1=63.44%) | 84.27 / 80.59 | 2.579 |
| DBlaze-FT V4 | 82.61 / 78.27 (+0.18%) | 2.574 (pos1=63.88%) | 92.84 / 85.26 (+10.17%) | 2.727 (+0.148) |

Mejoras por dominio en `bline-server`: Chat +9.42% (59.37 vs 54.26), Code +4.18% (96.43 vs 92.56) y Prose +2.38% (63.56 vs 62.08) a T=1.0, p=0.95; Math +13.46% (121.99 vs 107.52, pico 123.35 tok/s) y Code +6.45% (98.16 vs 92.21) en greedy. Concurrencia C=8 con `--slots 8 --context 4096`: Plain 150.91 tok/s agregado (18.18 GiB) frente a 53.04 tok/s con drafter activo (18.76 GiB), por el batching 8×8 de verificación en v1.4.5.

## Requisitos de hardware
- VRAM: el drafter añade ~0.54 GiB sobre el modelo objetivo (18.03 GiB con drafter frente a 17.49 GiB en plain en `bline-server`; 18.76 GiB con C=8).
- GPU recomendadas: Intel Arc Pro B70 (32 GiB) y B60; el autor no reporta resultados en NVIDIA (A100, H100, RTX 4090) ni en otras marcas.
- Cabe en GPU de consumo: no hay datos para GPUs de consumo; el modelo objetivo de 26.4B totales/~3B activos no se ha probado en tarjetas de gama doméstica en la información disponible.
- Despliegue: `bline-server` (C++ nativo, SYCL) y `vllm-inkling-b70` (vLLM 0.34.1rc1 sobre XPU). No se mencionan llama.cpp, Ollama ni TGI.
- Throughput y latencia: 77.16 tok/s media (T=1.0, p=0.95) y 86.06 tok/s media (greedy) en 1× B70 con `bline-server`; 82.61 tok/s media (T=1.0) y 92.84 tok/s media (greedy) en vLLM XPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (1× B70, greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DBlaze-FT V4 (este) | 317.90M (drafter) | 32K en benchmark | 86.06 tok/s media (bline-server); 92.84 tok/s media (vLLM) | Apache-2.0 | Hugging Face (nxtlvltech) |
| Stock `dflare.safetensors` | No disponible | 32K en benchmark | 83.05 tok/s media (bline-server); 84.27 tok/s media (vLLM) | Apache-2.0 (Inkling-2-Mini) | Hugging Face (thinkingmachines) |
| Stock `mtp.safetensors` | No disponible | 32K en benchmark | 84.27 tok/s media (vLLM) | Apache-2.0 (Inkling-2-Mini) | Hugging Face (thinkingmachines) |

No se dispone de comparativas con drafters especulativos de otros modelos (por ejemplo EAGLE o Medusa) en la información proporcionada.

## Limitaciones y advertencias
- Es un drafter, no un modelo completo: no puede usarse de forma autónoma; requiere los pesos de `thinkingmachines/Inkling-2-Mini`, que no se redistribuyen en este repositorio.
- Solo inglés (`language: en`); no hay soporte multilingüe declarado.
- Paridad greedy limitada: en `bline-server` v1.4.5, ni el stock ni DBlaze-FT V4 producen coincidencia exacta de 512 tokens frente a Plain (0/10 casos; mediana de 340 caracteres idénticos para DBlaze frente a 293 del stock), debido al redondeo de reducción BF16 entre la verificación `rows=8` y la ejecución `rows=1`. No es un artefacto de los pesos del drafter, pero implica divergencias en cadenas de razonamiento largas.
- En vLLM XPU (`dspark`), la mejora a T=1.0, p=0.95 es de +0.18% (paridad estadística), no una ganancia significativa; el beneficio real se concentra en greedy (+10.17%).
- Concurrencia: con C=8 y `--slots 8 --context 4096`, activar el drafter reduce el throughput agregado de 150.91 a 53.04 tok/s; el autor recomienda `--drafter 0` para C ≥ 4 en 1× B70.
- Los benchmarks son de un único entorno (1× Intel Arc Pro B70, NEO 26.44.40734.8); no hay validación en otras GPUs ni en otros backends.
- Riesgo de alucinación: no evaluado de forma específica; el drafter hereda las características del modelo objetivo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso del drafter está condicionado a la licencia y disponibilidad del modelo objetivo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini-DBlaze-FT-V4
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Perfil del autor: https://huggingface.co/nxtlvltech
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
