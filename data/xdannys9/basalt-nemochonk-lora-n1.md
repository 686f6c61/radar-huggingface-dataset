# xdannys9/basalt-nemochonk-lora-n1

## Resumen

`xdannys9/basalt-nemochonk-lora-n1` es un adaptador LoRA en formato PEFT y safetensors publicado por el usuario xdannys9 sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Con apenas 7,05 MiB en BF16 y unos 3,69 millones de parametros entrenables (el 0,0039 % del modelo de 95B), el adaptador está diseñado para ejecutarse en el runtime nativo de Basalt con decodificacion especulativa multi-token (`--spec 4`) y una cache KV FP8 de 1M de tokens.

El objetivo del adaptador es mejorar el razonamiento y la resolucion de tareas de código en repositorios reales sin penalizar el rendimiento del drafter especulativo congelado del modelo base. Para ello se entrenó sin limitar la longitud de las trazas de razonamiento sobre trayectorias multi-turno verificadas por ejecucion, cubriendo C, C++, Go, JavaScript, Python, Rust y TypeScript, además de problemas de matemáticas.

El adaptador es relevante porque muestra una tendencia práctica: mejoras de comportamiento obtenidas con adaptadores de muy bajo coste de almacenamiento y VRAM sobre modelos MoE grandes, con resultados medidos frente al modelo base en bancos de pruebas de código y en despliegues con GPU consumer (RTX 5090).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (RSLoRA) sobre transformer MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview` |
| Parametros totales | 3,69M parametros entrenables en el adaptador (0,0039 % del modelo base de 95B) |
| Parametros activos | No disponible en el adaptador (el modelo base es A7B, 7B activos) |
| Longitud de contexto | No disponible (el autor menciona una cache KV FP8 de 1M en Basalt, no una longitud de contexto oficial) |
| Tipos de cuantizacion | No disponible (adaptador en BF16; cuantizacion del modelo base no especificada) |
| Idiomas soportados | Ingles y código; el resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT / LoRA adapter) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de tipo RSLoRA que se monta sobre el modelo MoE `NemoChonk-Nano-95B-A7B-Preview` de Mistral AI. El autor indica que el adaptador toca 29 proyecciones tardias y congela los bloques NeMo 42..43. El entrenamiento se organizó en cinco oleadas (Round 5 `r5d-arch3-sft`) sobre trayectorias multi-turno verificadas por ejecucion en repositorios, con 1.852 trazas repartidas entre C, C++, Go, JavaScript, Python, Rust y TypeScript, además de trazas de código y matemáticas.

Los conjuntos de datos declarados en la model card son KodCode/KodCode-V1-SFT-R1, nvidia/OpenCodeReasoning, SWE-bench/SWE-smith-trajectories y open-r1/OpenR1-Math-220k. A diferencia de adaptadores concisos previos, el entrenamiento no recortó las trazas de razonamiento, pero sí ancló el estado oculto final (`h_last_cos = 0.9604`) para que el drafter MTP congelado de `--spec 4` mantuviera su velocidad de decodificacion especulativa. Se mencionan además variantes previas (Round 4 `W2-E` y entre medias R5a, R5b, R5c y R5d-DPO) como pasos de iteración, no como adaptadores independientes publicados en el repositorio principal. No se detallan hiperparámetros de entrenamiento (learning rate, epochs, rango LoRA, alpha) ni el uso de RLHF o DPO en el adaptador final.

## Capacidades

- Generacion de texto y razonamiento de tipo "thinking" sin recorte forzado de longitud, con reduccion medida de la cola de trazas muy largas en Python.
- Resolucion de tareas de código en repositorios reales: generacion de parches y correcciones en C, C++, Go, JavaScript, Python, Rust y TypeScript.
- Razonamiento matemático (entrenado sobre OpenR1-Math-220k).
- Soporte de uso de herramientas y flujos multi-turno en el runtime Basalt, con seguimiento de llamadas a herramientas durante las trayectorias de agente.
- Compatibilidad con decodificacion especulativa multi-token (`--spec 4`) del drafter MTP congelado del modelo base.
- Soporte de cache KV en FP8 en el runtime Basalt.
- Compatibilidad con PEFT / HF Transformers (librería `peft`), sin prometer compatibilidad con otros runtimes.

## Casos de uso

- Arreglo de bugs en repositorios desconocidos: en pruebas del autor, el adaptador resolvió `OpenMathLib/OpenBLAS-4419` (C) y `giuspen/cherrytree` (C++) donde el modelo base agotaba el limite de turnos; encaja en pipelines de agentes que trabajan sobre código ajeno con pocas pistas.
- Reduccion de tiempo de ejecución en pruebas de Python: en `gen0_dev_32` (32 tareas), el adaptador a escala 0,85 terminó en 262 s frente a 358 s del base (-26,8 %), util para suites CI de agentes de programación.
- Control del coste de razonamiento: redujo el maximo de tokens de "thinking" de 32,8k a 13,2k (-59,6 %) a escala 0,85, interesante para entornos con presupuesto de tokens ajustado.
- Despliegue en GPU consumer de gama alta: en una RTX 5090 con 4 slots, el adaptador a escala 1,0 mantuvo 204,1 tok/s por slot (frente a 198,5 del base), apto para servir varios agentes en una sola tarjeta.
- Evaluación comparativa de adaptadores: permite montar `r5d-arch3-sft` y `w2e-r4` en aliases distintos (~7 MiB de VRAM cada uno) para comparar comportamiento en vivo sin duplicar el modelo base.
- Generación de parches en varios lenguajes: el entrenamiento sobre repositorios multi-lenguaje lo hace adecuado para tareas de mantenimiento en proyectos poliglotas.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor; no son cifras verificadas de forma independiente. El entorno es un servidor Blackwell SM120 con los 14.848/14.848 expertos en GPU, routing sin pérdidas, `--spec 4`, KV FP8 y `reasoning_effort="high"`.

| Prueba | Base | Adaptador (scale 0.85) | Adaptador (scale 1.0) |
|---|---|---|---|
| 128-Test Coding Gauntlet | 127/128 | 128/128 (100 %) | 127/128 a 151,7 tok/s (+11,6 %) |
| Python no visto (`gen0_dev_32`, 32 tareas) | - | 21/32 (0 regresiones), -26,8 % tiempo | 22/32 (+1 acierto, 0 regresiones), -26,0 % tiempo |
| Python no visto, max thinking | 32,8k tokens | 13,2k tokens (-59,6 %) | 17,4k tokens (-46,8 %) |
| Repos no vistos, 7 lenguajes (`dev_48`, 28 repos) | - | +1 PR en C (`OpenBLAS-4419`), 0 regresiones | +1 PR en C++ (`cherrytree`), 0 regresiones |
| RTX 5090 en vivo (`C13 + #5179`, 4 slots) | 198,5 tok/s/slot | 127/128 a 197,9 tok/s/slot (-0,3 %) | 127/128 a 204,1 tok/s/slot (+2,8 %) |
| Tamaño en disco | - | 7,05 MiB BF16 | Mismos pesos, cambia solo la escala en runtime |

A escala 0,85 el autor reporta 445,5 tok/s totales frente a 416,7 del base (+6,9 %) en una prueba en RTX 5090. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 7,05 MiB en BF16 y unos 7 MiB de VRAM por alias escalado; el coste real se debe al modelo base de 95B, no al adaptador.
- **GPU recomendadas:** el autor reporta ejecuciones en RTX 5090 con los 14.848 expertos cargados en GPU; no se aportan datos para A100, H100 ni otras tarjetas.
- **Consumer GPU:** sí cabe en RTX 5090 según las pruebas del autor; no se documenta rendimiento en RTX 4090 ni inferiores.
- **Despliegue:** el adaptador está pensado para el runtime Basalt configurado en `basalt_config_multi.json` con `--spec 4` y `--kv fp8`; también sigue el formato PEFT estándar (config + safetensors), aunque no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput reportados:** 197,9-204,1 tok/s por slot (4 slots) en RTX 5090, y 151,7 tok/s en la prueba de 128 tests a escala 1,0; en la suite Python no vista se pasa de 358 s a 262 s (-26,8 %).

## Comparativa con modelos similares

No se dispone de comparativas externas en la información proporcionada; la única comparación pública es la del propio autor con la variante previa `w2e-r4`.

| Adaptador | Tamaño | Escala recomendada | Comportamiento | Notas |
|---|---|---|---|---|
| `r5d-arch3-sft` (Round 5, por defecto) | 7,05 MiB | 0,85 o 1,0 | 128/128 en gauntlet; resuelve repos no vistos en C y C++; 197,9-204,1 tok/s/slot en RTX 5090 | Trazas de razonamiento sin recortar |
| `w2e-r4` (Round 4 conciso, `v1-w2e-r4`) | 3,96 MiB (banco 4,02 MiB) | 1,0 | 128/128 en 128-test con -33 % de tokens de salida; 147,8 tok/s en RTX 5090; 1.170 llamadas a herramientas | Trazas más cortas, velocidad menor |
| Modelo base (`NemoChonk-Nano-95B-A7B-Preview`) | - | - | 127/128 en gauntlet; 198,5 tok/s/slot en RTX 5090; sin resolver `OpenBLAS-4419` ni `cherrytree` | - |

No hay datos públicos en la información proporcionada para comparar con otros adaptadores o modelos de código de tamaño similar.

## Limitaciones y advertencias

- El adaptador solo se ha validado en el runtime Basalt y sobre un único modelo base; no hay evidencia de que transfiera a otros modelos.
- Las cifras de rendimiento (gauntlet, `gen0_dev_32`, `dev_48`, RTX 5090) son del autor y no están verificadas de forma independiente; además se apoyan en configuraciones concretas (`--spec 4`, `--kv fp8`, `reasoning_effort="high"`), por lo que pueden no reproducirse en otros entornos.
- El entrenamiento sin recorte de razonamiento no elimina por completo las trazas largas: a escala 1,0 se reporta un p90 de "thinking" hasta +124 % en el conjunto `dev_48`.
- Los idiomas declarados son inglés y código; no hay evidencia de soporte multilingüe natural más allá del inglés.
- Riesgo de alucinación estándar en modelos de código: los parches pueden compilar y fallar en pruebas, aunque el adaptador se entrenó con trayectorias verificadas por ejecución.
- La licencia Apache-2.0 del adaptador permite uso comercial, pero se debe revisar la licencia del modelo base `NemoChonk-Nano-95B-A7B-Preview` (no disponible en la información proporcionada) antes de producción.
- Existen dos versiones coexistiendo en el repositorio (`main` y `v1-w2e-r4`); conviene fijar la revisión al descargar para evitar cambios de comportamiento.
- No se documentan hiperparámetros de entrenamiento ni rangos LoRA en la model card; la reproducibilidad del entrenamiento no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xdannys9/basalt-nemochonk-lora-n1
- Variante Round 4 (`v1-w2e-r4`): https://huggingface.co/xdannys9/basalt-nemochonk-lora-n1/tree/v1-w2e-r4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Dataset KodCode/KodCode-V1-SFT-R1: https://huggingface.co/datasets/KodCode/KodCode-V1-SFT-R1
- Dataset nvidia/OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset SWE-bench/SWE-smith-trajectories: https://huggingface.co/datasets/SWE-bench/SWE-smith-trajectories
- Dataset open-r1/OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
