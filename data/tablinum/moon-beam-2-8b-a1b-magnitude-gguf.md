# tablinum/Moon-Beam-2-8B-A1B-Magnitude-GGUF

## Resumen

Moon-Beam 2 · 8B-A1B · Magnitude GGUF es una cuantizacion en un unico archivo de 4,92 GB del modelo Moon-Beam 2 (8B-A1B), desarrollado por el usuario tablinum. Se trata de un modelo de mezcla de expertos (MoE, arquitectura BailingMoE3) con 7.898.504.608 parametros totales y aproximadamente 1B activos por token, capacitado para generacion de texto con una ventana de contexto de 3.145.728 tokens (extendida mediante YaRN).

El modelo base no es el original en safetensors, sino una version especializada para el motor de inferencia Magnitude, que lee un formato de tensores distinto al estandar GGUF (dos tipos de tensor cambian de forma). La relevancia de este build radica en que empaqueta el modelo en Q4_K_M dentro de un solo archivo pensado para el motor Magnitude, cuyo soporte para la arquitectura BailingMoE3 sigue en desarrollo.

Es importante senalar que este archivo no puede cargarse con llama.cpp, LM Studio ni terrabeam, y que ninguna version publicada de Magnitude (hasta la 0.3.53 del 25 de diciembre de 2026) lo soporta todavia. Para uso practico inmediato el autor recomienda el build GGUF estandar de Moon-Beam 2 o la version Moon-Beam 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoE3 (mezcla de expertos, transformer MoE) |
| Parametros totales | 7.898.504.608 (8B) |
| Parametros activos | ~1B por token |
| Longitud de contexto | 3.145.728 tokens (YaRN, long-context) |
| Tipos de cuantizacion | Q4_K_M (imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF especializado para el motor Magnitude (un solo archivo de 4,92 GB) |

## Arquitectura y entrenamiento

Moon-Beam 2 emplea la arquitectura BailingMoE3, un diseno de mezcla de expertos con 8B parametros totales y aproximadamente 1B activos por token, lo que reduce el coste computacional de cada inferencia. El modelo incorpora extension de contexto mediante YaRN, alcanzando una ventana de 3.145.728 tokens, y se apoya en tags que indican capacidades de razonamiento tipo long-context, yarn y magnitud (Magnitude).

El entrenamiento del modelo base Moon-Beam 2 no esta detallado en la informacion disponible: no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El autor si menciona que existe un paper y un dataset denominado Staircase, pero sin aportar cifras de entrenamiento. Como innovacion destacable, el modelo se disena para funcionar junto a un "session ledger" del motor terrabeam, que en la evaluacion del autor eleva la resolucion de tareas Staircase de 8/100 (modelo solo) a 77/100 (con ledger); ademas, el dato de 27,3% a 89,6% en WorkBench (432 tareas de oficina, contextos de 8K a 256K tokens) muestra una mejora sustancial atribuida al ledger, no al modelo en si. Este build Magnitude pierde los archivos de dos pasadas (`-LOOP`) y solo ejecuta una pasada.

## Capacidades

- Generacion de texto y conversacion multilingue limitada al ingles (tag de idioma: en), aunque en la evaluacion interna se probaron prompts en ingles, chino, codigo y aritmetica.
- Razonamiento de larga duracion con contexto de hasta 3.145.728 tokens (yarn / long-context).
- Capacidad de lectura y recuperacion de informacion en contextos extensos: el modelo resuelve 99/100 tareas cuando se le pasa el pasaje correcto, aunque por si solo solo resuelve 8/100 tareas Staircase.
- Ejecucion en una sola pasada (single-pass); no soporta los archivos de dos pasadas `-LOOP`.
- Tareas de oficina y conversaciones empresariales en contextos de 8K a 256K tokens (benchmark WorkBench).
- Modo thinking opcional (etiquetas think), segun la evaluacion del autor que incluyo un prompt con thinking activado.
- Ejecucion en CPU (unica via probada: Windows ARM64, decodificacion greedy, contexto de 256 tokens).

## Casos de uso

- Recuperacion de informacion en contextos muy largos: el modelo puede ingestar documentos o historiales de conversacion de millones de tokens gracias a su ventana de 3.145.728 tokens; el autor recomienda usarlo junto a un ledger de sesion, ya que sin el la tasa de acierto en tareas Staircase cae drasticamente.
- Analisis de conversaciones empresariales extensas: Staircase evalua conversaciones de negocio que crecen y cambian; con el ledger, el modelo resuelve 77 de 100 tareas, por lo que resulta adecuado para seguimiento documental de gran volumen si se dispone del harness adecuado.
- Tareas de oficina y gestion documental: en WorkBench (432 tareas de oficina, 8K a 256K tokens) el ledger lleva al modelo del 27,3% al 89,6%, lo que lo hace viable para automatizacion de back office asistida por ledger.
- Procesamiento en CPU y ARM64: el unico entorno probado (Windows ARM64, greedy, 256 tokens) permite usar el modelo en equipos sin GPU cuando el contexto es corto, aunque el motor Magnitude todavia no ejecuta esta arquitectura en Metal, CUDA ni Vulkan.
- Investigacion de cuantizacion y comparacion de backends: el autor publica una verificacion de fidelidad del Q4_K_M (98 de 100 coincidencias de token top respecto a una implementacion NumPy), lo que lo hace util como referencia para validar cuantizaciones de MoE.
- Generacion de codigo y aritmetica basica: se probaron prompts en codigo y aritmetica en la evaluacion interna, aunque solo en un contexto de 256 tokens y sin datos de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta exclusivamente datos de tareas internas:

| Evaluacion | Condicion | Resultado |
|---|---|---|
| Staircase (100 tareas, 8K a 3M tokens) | Modelo solo | 8/100 |
| Staircase (100 tareas, 8K a 3M tokens) | Con session ledger de terrabeam | 77/100 |
| Staircase (pasaje dado directamente) | Modelo solo | 99/100 |
| WorkBench (432 tareas, 8K a 256K tokens) | Sin ledger | 27,3% |
| WorkBench (432 tareas, 8K a 256K tokens) | Con ledger | 89,6% |
| Fidelidad de cuantizacion Q4_K_M | 5 prompts, comparacion NumPy, 100 tokens | 98/100 coincidencias de top token (diferencia max. 0,094 logits) |
| Conversaciones de desarrollo a 8K tokens | Modelo solo | 45% como maximo (vs. 90% de Moon-Beam 1) |

## Requisitos de hardware

- VRAM para inferencia: no disponible. El archivo pesa 4,92 GB en Q4_K_M, pero el motor Magnitude no tiene backend GPU funcional para esta arquitectura; la evaluacion se realizo en CPU Windows ARM64.
- GPU recomendadas: no disponible (Metal, CUDA y Vulkan no estan soportados por el motor Magnitude para esta arquitectura).
- Cabe en GPU de consumo: no verificable con la informacion disponible; el peso del archivo (4,92 GB) lo permitiria teoricamente, pero el soporte de backend GPU no existe todavia.
- Opciones de despliegue: exclusivamente Magnitude (en desarrollo; no funciona en ninguna version publicada hasta la 0.3.53) y en CPU. No es compatible con llama.cpp, LM Studio ni terrabeam.
- Latencia y throughput estimados: no disponibles (el autor no ha medido velocidad, muestreo ni GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion disponible | Licencia | Despliegue |
|---|---|---|---|---|---|
| Moon-Beam 2 · 8B-A1B · Magnitude GGUF | 8B totales, ~1B activos (MoE) | 3.145.728 tokens | 8/100 Staircase solo; 77/100 con ledger | MIT | Solo Magnitude (dev build) en CPU |
| Moon-Beam 2 · 8B-A1B (GGUF estandar) | 8B totales, ~1B activos | 3.145.728 tokens | Mismas tablas en su model card | MIT | terrabeam, llama.cpp-compatible (segun el autor, no usar Magnitude) |
| Moon-Beam 1 · 8B-A1B (GGUF) | 8B totales, ~1B activos | no detallado en la informacion | 90% en conversaciones de desarrollo a 8K tokens | MIT | terrabeam |
| Moon-Beam 1.5 · 8B-A1B (Preview) | no disponible | no disponible | 31% thinking mas corto y GGUFs 1-bit reparados (Lite-Beam v3) | no disponible | GGUF; actualizacion con RalphLoop |

## Limitaciones y advertencias

- No es ejecutable en ninguna version publicada de Magnitude: la verificacion de fidelidad se hizo en un build de desarrollo y BailingMoE3 no esta implementado hasta la 0.3.53.
- Solo CPU: los backends Metal, CUDA y Vulkan de Magnitude no ejecutan todavia esta arquitectura.
- Una sola pasada: no funciona con los archivos de dos pasadas `-LOOP`, que si estan disponibles en el build GGUF estandar de Moon-Beam 2.
- No es compatible con llama.cpp, LM Studio ni terrabeam: este archivo modifica la forma de dos tipos de tensor.
- Rendimiento muy debil sin ledger: en conversaciones de desarrollo a 8K tokens el modelo solo alcanza un 45% como maximo, frente al 90% de Moon-Beam 1; el autor recomienda directamente Moon-Beam 1 en ausencia de ledger.
- Debilidad en lectura simultanea de multiples documentos (segun la propia model card).
- Contexto largo sin verificar en este build: la evaluacion utilizo prompts cortos (256 tokens) y no se probaron muestreo, benchmarks ni velocidad.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible.
- Idioma: solo ingles declarado; aunque se probaron prompts en chino, no hay soporte multilingue documentado.
- Licencia MIT: permite uso comercial, pero el soporte real del motor Magnitude para esta arquitectura y su rendimiento en produccion son incertidumbres abiertas.
- El codigo de instalacion de terrabeam se distribuye como script remoto de `curl | sh`, lo que requiere cautela en entornos de produccion.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Magnitude-GGUF
- Modelo base (pesos completos): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Build GGUF estandar de Moon-Beam 2: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Moon-Beam 1.5 · 8B-A1B (Preview): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-GGUF
- Moon-Beam 1 · 8B-A1B GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Paper: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- Dataset Staircase: https://huggingface.co/datasets/tablinum/staircase
- Motor Magnitude: https://github.com/magnitudedev/magnitude
- Motor terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
- Enlace de todos los formatos de Moon-Beam 1.5: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B#available-formats
- Seccion de ficheros y mediciones del GGUF estandar: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF#files-and-measurements
