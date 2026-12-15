# SII-YmMao/SpillKV

## Resumen

SpillKV es un conjunto de adaptadores y routers de memoria de tipo plug-in que se aplican sobre modelos híbridos recurrentes-atencion ya preentrenados, en concreto Qwen3.5-9B y Qwen3.6-35B-A3B. Lo desarrolla un equipo de la Xi'an Jiaotong University y el Shanghai Innovation Institute (Yingming Mao y Siyuan Feng) y propone una arquitectura de memoria jerárquica de cuatro niveles (L0-L3) que permite contexto efectivo no acotado con memoria GPU O(1), manteniendo una cache KV acotada (por ejemplo, KV ≤ 768 o 2048 tokens).

La idea central es que "olvidar es asequible cuando la informacion es recuperable": el modelo descarta tokens antiguos de la cache KV pero conserva rutas de pagina (page routers) que permiten re-leer selectivamente la informacion relevante cuando hace falta. Los artefactos publicados son pesos compactos (adaptadores GDN, routers de 8 tokens y LoRA de politica con r=16) que se aplican sobre los pesos originales sin necesidad de preentrenamiento completo, con ratios de parametros que van del 0.002% al 0.32%.

Es relevante ahora porque aborda el cuello de botella de memoria en contextos de millones de tokens: los autores reportan recall selectivo a 4M de tokens con una compresion GQA de 5.461x y un consumo de 17.08 GiB en el modelo de 9B, frente a enfoques como YaRN 16x que obtienen 0/3 en la misma prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre backbone hibrido recurrente-atencion (Gated DeltaNet + atencion); memoria jerarquica L0-L3 |
| Parametros totales | No disponible (los adaptadores suman ~74.6 MB en Qwen3.5-9B y ~32.6 MB en Qwen3.6-35B-A3B; el backbone no se incluye en el repo) |
| Parametros activos | No disponible (el backbone Qwen3.6-35B-A3B es MoE, pero el repo no detalla sus parametros activos) |
| Longitud de contexto | Contexto efectivo no acotado segun los autores; evaluado hasta 4.194.304 tokens con KV ≤ 768 |
| Tipos de cuantizacion | No disponible (artefactos en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (sujeta a las licencias de los modelos base Qwen3.5 / Qwen3.6) |
| Formato de pesos | No disponible explicitamente; los artefactos son adaptadores/LoRA (tipicamente safetensors, no confirmado en la informacion) |

## Arquitectura y entrenamiento

SpillKV no es un modelo completo sino un sistema de adaptadores sobre backbones hibridos recurrentes-atencion. La memoria se organiza en cuatro niveles: L0 corresponde a la cache KV acotada; L1 es un adaptador "GDN Awakening" de doble modo (~16 MB en 9B, ~15.8 MB en 35B-A3B); L2 es un router de paginas compartido de 8 tokens (731 KB en 9B, 469 KB en 35B-A3B) que guia la re-lectura de informacion descartada; y L3 es una LoRA de politica con rango 16 entrenada con RL sobre prefill congelado (58.3 MB en 9B, 16.8 MB en 35B-A3B). El sistema re-indexa tokens antes de RoPE para permitir recall selectivo sin expandir la cache.

El entrenamiento combina adaptadores ligeros y una LoRA de politica optimizada mediante refuerzo (frozen-prefill RL) para decidir cuando y donde re-leer paginas descartadas. Los autores reportan que el sistema preserva capacidades generales: en Qwen3.5-9B el modo dual completo alcanza 84.38% frente a 82.50% del modelo original en 5 benchmarks (n=64 por tarea), y con KV acotada a 2048 obtiene 80.31%. En Qwen3.6-35B-A3B, el modo dual completo logra 83.13% frente a 80.94% del original, y con KV=2048 obtiene 80.63% (-0.31 puntos). No se detallan el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento general en ingles, con conservacion de capacidades del backbone (los benchmarks generales no degradan e incluso mejoran ligeramente).
- Recall selectivo en contextos muy largos: 3/3 en recall de subcadenas (2/3 en limites numericos) a 4.194.304 tokens en el modelo de 9B, y 3/3 entre 1M y 4M en el de 35B-A3B.
- Memoria jerarquica con recuperacion externa: 100% en pruebas Hot, Cold y Overwrite a 1M de tokens con KV ≤ 768 en ambos backbones.
- Razonamiento multi-paso con re-lectura guiada por politica RL: en el diagrama de fases a 1M de tokens, L1+L2 sostiene 100% hasta K=10 sin lookups (0.26-0.48 s), y L0-L3 completo con RL sostiene 100% hasta K=10.000 (auditoria token-aligned 16/16).
- Capacidades de codigo y depuracion en contexto largo: 66.7% (2/3) en LongBench-v2 CodeRepo en 9B (frente a 0/3 del baseline), 37.5% (3/8) en InfinityBench Code.Debug (+12.5 puntos) y 16.7 en AA-LCR (+7.4 puntos).
- Memoria conversacional de largo plazo: 45.0 en LongMemEval en 9B (+19.0 puntos frente a zero-shot 26.0) y 45.3 en 35B-A3B (+24.8 puntos frente a sliding-window congelado 20.5).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes: no documentadas explicitamente; la politica RL de re-lectura sugiere comportamiento multi-paso, pero no se detalla soporte de agentes.
- Capacidades multilingues: limitadas al ingles segun la metadata.
- Modo "thinking": no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Analisis de repositorios de codigo de gran extension: el modelo puede mantener contexto efectivo de millones de tokens con KV acotada, lo que permite cargar un repositorio completo y depurar errores; los resultados en LongBench-v2 CodeRepo (66.7% en 9B frente a 0/3 del baseline) respaldan este uso.
- Asistentes de memoria conversacional a largo plazo: con 45.0 en LongMemEval en 9B y 45.3 en 35B-A3B, el sistema es adecuado para agentes que deben recordar interacciones pasadas sin almacenar toda la cache KV en GPU.
- Procesamiento de documentos extensos y auditoria legal: la recuperacion selectiva a 4M de tokens permite localizar pasajes concretos en corpus muy largos con un consumo de memoria acotado (17.08 GiB en 9B, 34.17 GiB en 35B-A3B).
- Servicios de inferencia con memoria GPU limitada: al mantener KV ≤ 768 o 2048, el sistema permite servir contextos largos en GPUs con menos VRAM que los enfoques basados en expansion de contexto por YaRN.
- Investigacion en arquitecturas hibridas recurrentes-atencion: los adaptadores publicados (GDN awakening, routers, LoRA de politica) sirven como base para experimentar con jerarquias de memoria sobre backbones Qwen3.5/Qwen3.6.
- Monitorizacion de flujos de datos o logs en tiempo real: la recuperacion externa al 100% en escenarios Hot/Cold/Overwrite sugiere utilidad en pipelines donde la informacion se sobrescribe o actualiza constantemente.
- Evaluacion de agentes con razonamiento multi-paso: la politica RL de re-lectura hasta K=10.000 permite escenarios donde el agente debe decidir cuando volver a consultar informacion descartada.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-9B SpillKV | Qwen3.5-9B baseline | Qwen3.6-35B-A3B SpillKV | Qwen3.6-35B-A3B baseline |
|---|---|---|---|---|
| Capacidades generales (5 benchmarks, n=64) | 84.38% (dual-mode full) / 80.31% (KV=2048) | 82.50% | 83.13% (dual-mode full) / 80.63% (KV=2048) | 80.94% |
| LongBench-v2 CodeRepo | 66.7% (2/3) | 0/3 | 29.2% (All) / 33.3% (CodeRepo) | No disponible |
| InfinityBench Code.Debug | 37.5% (3/8) | +12.5 puntos menos | 12.5 | No disponible |
| AA-LCR | 16.7 | +7.4 puntos menos | 13.4 | +2.9 puntos frente a sliding-window |
| LongMemEval | 45.0 | 26.0 (zero-shot) / 46.1 (sliding-window congelado) | 45.3 | 38.3 (zero-shot) / 20.5 (sliding-window congelado) |
| Recall selectivo a 4M tokens | 3/3 subcadena, 2/3 limite numerico | 0/3 (YaRN 16x) | 3/3 (100%) entre 1M y 4M | No disponible |
| Recuperacion externa Hot/Cold/Overwrite (KV≤768) | 100% / 100% / 100% | No disponible | 100% / 100% / 100% | No disponible |

Rendimiento del sistema: 19.2K tok/s en 9B con 17.08 GiB, y 10.1K tok/s en 35B-A3B con 34.17 GiB por dispositivo, en el escenario de recall a 4M de tokens.

## Requisitos de hardware

- VRAM estimada: los adaptadores suman ~74.6 MB en Qwen3.5-9B y ~32.6 MB en Qwen3.6-35B-A3B en BF16, pero el backbone completo requiere memoria adicional. En el escenario de 4M de tokens con KV ≤ 768, los autores reportan 17.08 GiB en 9B y 34.17 GiB por dispositivo en 35B-A3B.
- GPU recomendadas: no se especifican modelos concretos en la informacion. Por los consumos reportados, 9B encaja en GPUs de 24 GB (RTX 4090, A10) y 35B-A3B requiere GPUs de 40-80 GB (A100 40GB/80GB, H100) o multi-GPU.
- Cabe en consumer GPU: el modelo de 9B con KV acotada es viable en RTX 4090 (24 GB) segun el consumo de 17.08 GiB reportado; el de 35B-A3B no cabe en una consumer GPU de 24 GB.
- Opciones de despliegue: no se detallan en la informacion (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: 19.2K tok/s en 9B y 10.1K tok/s en 35B-A3B en el escenario de recall a 4M de tokens; en la jerarquia L1+L2 a 1M de tokens, 0.26-0.48 s sin lookups.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpillKV sobre Qwen3.5-9B | Adaptadores ~74.6 MB + backbone 9B | Efectivo no acotado (evaluado a 4M) | 84.38% general; 66.7% LongBench-v2 CodeRepo; 45.0 LongMemEval | Apache-2.0 (sujeta a Qwen) | En Hugging Face (artefactos en subida) |
| SpillKV sobre Qwen3.6-35B-A3B | Adaptadores ~32.6 MB + backbone MoE 35B | Efectivo no acotado (evaluado a 4M) | 83.13% general; 45.3 LongMemEval; 13.4 AA-LCR | Apache-2.0 (sujeta a Qwen) | En Hugging Face (artefactos en subida) |
| Qwen3.5-9B (stock) | 9B | No disponible | 82.50% general; 0/3 LongBench-v2 CodeRepo; 26.0 LongMemEval zero-shot | Apache-2.0 | Disponible en Hugging Face |
| Qwen3.6-35B-A3B (stock) | 35B MoE | No disponible | 80.94% general; 38.3 LongMemEval zero-shot | Apache-2.0 | Disponible en Hugging Face |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y un tamano de 0.0 GB; la model card indica que los artefactos estan "uploading soon" (subida en 48 h), por lo que los pesos pueden no estar disponibles todavia.
- Los artefactos son adaptadores y LoRA, no un modelo autocontenido: requieren descargar y aplicar los pesos base Qwen3.5-9B o Qwen3.6-35B-A3B, con sus propios requisitos de licencia.
- El modelo solo declara soporte de ingles; no hay evidencia de rendimiento multilingue.
- El paper esta anunciado como preprint de arXiv pero el enlace no estaba disponible en la informacion proporcionada, lo que limita la verificacion independiente de los resultados.
- Los benchmarks generales se reportan con n=64 por tarea, una muestra pequena que puede tener alta varianza.
- El rendimiento en tareas de codigo (LongBench-v2 CodeRepo 66.7% y 33.3% en 35B-A3B) y en AA-LCR (16.7 y 13.4) es bajo en terminos absolutos, aunque mejore sobre los baselines.
- El sistema depende de una politica RL de re-lectura; no se detallan riesgos de comportamiento erratico en dominios fuera de distribucion.
- No hay informacion sobre sesgos, tasas de alucinacion ni restricciones adicionales de uso comercial mas alla de la licencia Apache-2.0 y las licencias de los modelos base.
- La fecha de creacion (2026-12-15) y el numero de descargas (0) indican que es un lanzamiento muy reciente sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SII-YmMao/SpillKV
- Codigo y documentacion: https://github.com/Yingming-Mao/SpillKV
- Paper: arXiv preprint (enlace no disponible en la informacion proporcionada)
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Qwen3.6-35B-A3B: no disponible (referenciado en la metadata como Qwen/Qwen3.6-35B-A3B)
