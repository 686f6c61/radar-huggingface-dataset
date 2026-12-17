# punal100/MiniCPM5-15B-A2.5B-Jetson-Looped-Adapters

## Resumen

MiniCPM5-15B-A2.5B-Jetson-Looped-Adapters es un conjunto de adaptadores binarios ligeros (unos 24 MB en total) publicados por el usuario punal100 que transforman el modelo base openbmb/MiniCPM5-15B-A2.5B (un MoE de 15B parametros totales y 2.5B activos) en un transformer "looped" de 34 capas efectivas en tiempo de carga, sin modificar los pesos GGUF oficiales en disco. El objetivo es mejorar el rendimiento del modelo base en hardware de borde con poca memoria, como NVIDIA Jetson Orin Nano Super (8 GB), iPhone 17 Pro Max, MacBook Air M1 o GPUs consumer de 8 GB.

El repositorio es un archivo de investigacion heredado (v1.1) con licencia mixta Apache-2.0 y CC-BY-NC-4.0: el adaptador principal de investigacion es solo para uso no comercial, mientras que algunos artefactos auxiliares (overlay de precision, delta anti-repeticion, lista de expertos calientes) son Apache-2.0. El autor indica que las versiones nuevas y aptas para uso comercial se han movido a otros repositorios (punalmanalan/MiniCPM5-Looped-15B-A2.5B y el repositorio GitHub punal100/MiniCPM5-Looped-512K).

La relevancia actual radica en que propone una tecnica de "weight-space programming" y adaptadores looped que permiten aumentar la profundidad efectiva del modelo en inferencia sin reentrenar el base ni duplicar pesos, algo interesante para despliegues en edge AI con ventanas de contexto de hasta 512k tokens y compresion de KV-cache.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base MiniCPM5-15B-A2.5B) con adaptadores looped que lo convierten en 34 capas efectivas en carga |
| Parametros totales | 15B (modelo base) |
| Parametros activos | 2.5B (modelo base, MoE) |
| Longitud de contexto | Hasta 512k tokens (segun tags del repositorio) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q4_K_M-LCO, Q8_0-LCO (mencionados en la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | Mixta Apache-2.0 y CC-BY-NC-4.0 (adaptador principal de investigacion solo no comercial) |
| Formato de pesos | GGUF (modelo base) y artefactos binarios propietarios .loopbin, .f16ovl, .wspbin |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 15B parametros totales con 2.5B activos por token, disenado para caber en 8 GB de RAM en cuantizacion de 4 bits (aproximadamente 6.7 GiB segun la tabla comparativa de la model card). Sobre ese base, este repositorio aporta adaptadores "looped" de rango 16 que se aplican en tiempo de carga para simular 34 capas efectivas mediante reutilizacion de bloques, sin mutar los pesos GGUF originales.

El adaptador principal (minicpm5_loop_rc1_opsd_r16_s400.loopbin, 5.46 MiB) fue entrenado con RL (RLVR) y self-distillation on-policy, y segun el autor supera al modelo stock de 4 bits en 4 de 7 pruebas con limite de 4K tokens. El adaptador comercial-safe (minicpm5_loop_12_18_t2_spsa_v1.loopbin, 421 KB) usa SPSA y no tiene linaje de datos no comerciales. Se incluyen tambien un overlay de precision 16-bit para expertos compartidos en capas 20-27 (17 MB), un delta anti-repeticion para checkpoints Q8_0 y una lista de expertos calientes para precalentamiento en frio (+55.8% de velocidad en el primer turno en Jetson).

## Capacidades

- Generacion de texto en ingles con razonamiento avanzado (matematicas, logica, codigo).
- Soporte de modo "thinking" sin restricciones segun los benchmarks publicados del base (AIME, HMMT, GPQA, LiveCodeBench).
- Razonamiento multi-paso y resolucion de problemas competitivos de matematicas y programacion.
- Inferencia en hardware de borde con 8 GB de RAM mediante cuantizacion 4-bit y adaptadores looped.
- Contexto extendido de hasta 512k tokens con compresion de KV-cache (segun tags).
- Compatibilidad con llama.cpp para despliegue en Jetson, iPhone, Mac y GPUs consumer.
- No se menciona soporte explicito de tool calling, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia en Jetson Orin Nano Super (8 GB): el modelo base en Q4_K_M ocupa unos 6.7 GiB, y los adaptadores looped anaden solo ~24 MB, permitiendo ejecutar un MoE de 15B/2.5B activos en un dispositivo embebido con 8 GB de RAM compartida.
- Asistentes locales en movil (iPhone 17 Pro Max, 12 GB): el autor verifica ejecucion en iOS con llama.cpp, util para asistentes offline sin conexion a la nube.
- Razonamiento matematico en el borde: con AIME '25 de 97.3 y HMMT Feb '26 de 90.0 en el base, el modelo es adecuado para tutoria o resolucion de problemas en dispositivos sin GPU dedicada.
- Generacion de codigo asistida en portatiles con 8 GB (MacBook Air M1): LiveCodeBench v6 de 82.1 en el base lo hace viable para autocompletado y explicacion de codigo en local.
- Investigacion en tecnicas de looped transformers y weight-space programming: los adaptadores .loopbin y el recetario de entrenamiento reproducible (docs/PHASE11_TRAINING_RECIPE.md) sirven como base para experimentos academicos.
- Despliegue con contexto largo en edge (hasta 512k tokens): util para analisis de documentos extensos o registros en dispositivos con memoria limitada gracias a la compresion de KV-cache.
- Precalentamiento de expertos en produccion: la lista hot_experts_minicpm5.txt permite reducir la latencia del primer turno en un 55.8% en Jetson, relevante para servicios interactivos en el borde.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa del modelo base (MiniCPM5-15B-A2.5B) en BF16 con thinking sin restricciones:

| Modelo | Parametros (Total / Activo) | BF16 (4-bit est.) | Cabe en 8 GB | AIME '25 / '26 | HMMT Feb '26 | LiveCodeBench v6 | GPQA Diamond | MMLU-Pro | 36-Bench Avg |
|---|---|---|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (base) | 15B / 2.5B MoE | 28.0 GiB (8.5 GiB) | Si (6.7 GiB) | 97.3 / 95.8 | 90.0 | 82.1 | 84.4 | 83.5 | 64.4 |
| Qwen3.5-9B | 9B Dense | ~18 GiB (~5.5 GiB) | Si | 86.3 / 87.9 | 71.6 | 65.1 | 80.6 | 81.6 | 53.7 |
| Gemma 4 12B | 12B Dense | ~24 GiB (~7.5 GiB) | Ajustado | 81.9 / 82.1 | 63.8 | 72.0 | 75.3 | 77.2 | 51.9 |
| Gemma 4 26B-A4B | 26B / 3.8B MoE | 48.1 GiB (~15 GiB) | No | 88.3 / 87.5 | 76.0 | 76.0 | 79.2 | 83.9 | 55.1 |
| Qwen3-30B-A3B (Thinking-2507) | 30B / 3B MoE | ~60 GiB (~18 GiB) | No | 85.0 / — | — | 66.0 | 73.4 | 80.9 | — |
| Qwen3.5-35B-A3B | 35B / 3B MoE | ~70 GiB (~20 GiB) | No | 91.9 / 91.7 | 78.0 | 74.5 | 84.5 | 85.0 | 58.7 |
| Qwen3.6-35B-A3B | 35B / 3B MoE | ~70 GiB (~20 GiB) | No | 92.3 / 89.2 | 80.9 | 73.0 | 84.1 | 84.7 | — |

Nota: estos resultados corresponden al modelo base sin los adaptadores looped de este repositorio. Para los adaptadores, la model card solo indica comparaciones relativas ("supera al stock 4-bit en 4 de 7 pruebas con limite de 4K", "41/42 en Jetson, iPhone 17 Pro Max y Mac M1" para el adaptador ultra-compacto) sin detallar los benchmarks concretos.

## Requisitos de hardware

- VRAM/RAM estimada: ~6.7 GiB en cuantizacion 4-bit (Q4_K_M) para el base; los adaptadores looped anaden ~24 MB en total.
- GPU/dispositivos verificados por el autor: NVIDIA Jetson Orin Nano Super (8 GB), Apple iPhone 17 Pro Max (12 GB), Apple MacBook Air M1 (8 GB), AMD Ryzen 3400GE + Vega 11 (16 GB), NVIDIA RTX 3060 Ti (8 GB), NVIDIA Tesla T4 (16 GB), NVIDIA RTX 3090 Ti (24 GB).
- Cabe en GPU consumer de 8 GB como la RTX 3060 Ti y en Apple Silicon de 8 GB.
- Opciones de despliegue: llama.cpp (libreria declarada, GGUF), con parches de motor y scripts en el repositorio GitHub punal100/MiniCPM5-Looped-512K. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: la model card solo reporta una mejora del +55.8% en velocidad del primer turno en Jetson gracias al precalentamiento de expertos calientes; no hay cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Punto fuerte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B + adaptadores looped (este repo) | 15B / 2.5B MoE | 512k (segun tags) | Razonamiento en 8 GB | Mixta Apache-2.0 / CC-BY-NC-4.0 | Hugging Face (archivo heredado) |
| Qwen3.5-9B | 9B Dense | no disponible | Denso, facil de desplegar | no disponible en la info | Hugging Face |
| Gemma 4 12B | 12B Dense | no disponible | Ecosistema Google | no disponible en la info | Hugging Face |
| Gemma 4 26B-A4B | 26B / 3.8B MoE | no disponible | Mas capacidad, requiere 16+ GB | no disponible en la info | Hugging Face |
| Qwen3-30B-A3B | 30B / 3B MoE | no disponible | Razonamiento MoE | no disponible en la info | Hugging Face |

El base MiniCPM5-15B-A2.5B lidera la comparativa en AIME, HMMT, LiveCodeBench, GPQA y MMLU-Pro dentro del grupo que cabe en 8 GB, con una ventaja notable sobre Qwen3.5-9B y Gemma 4 12B en tareas de razonamiento.

## Limitaciones y advertencias

- El adaptador principal de investigacion (minicpm5_loop_rc1_opsd_r16_s400.loopbin) tiene licencia CC-BY-NC-4.0: prohibido su uso comercial.
- El repositorio se declara "legacy research archive": para produccion y uso comercial el autor redirige a otros repositorios (punalmanalan/MiniCPM5-Looped-15B-A2.5B, 100% Apache-2.0).
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Los adaptadores requieren parches de motor especificos (llama.cpp modificado) y no funcionan con un llama.cpp estandar sin aplicar los cambios del repositorio GitHub.
- El repositorio tiene 0 descargas y 4 likes: es un proyecto de investigacion con poca validacion externa.
- Los artefactos .loopbin, .f16ovl y .wspbin son formatos binarios propietarios del autor, no estandarizados.
- Los benchmarks publicados corresponden al modelo base, no a los adaptadores; las mejoras de los adaptadores solo se reportan de forma relativa y sin detalle.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El delta anti-repeticion (wsp_03_shexp65.wspbin) solo aplica a checkpoints Q8_0-LCO; usarlo con otras cuantizaciones puede no ser valido.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/punal100/MiniCPM5-15B-A2.5B-Jetson-Looped-Adapters
- Repositorio principal Apache-2.0: https://huggingface.co/punalmanalan/MiniCPM5-Looped-15B-A2.5B
- Repositorio GitHub principal: https://github.com/punal100/MiniCPM5-Looped-512K
- Repositorio GitHub de despliegue en Jetson: https://github.com/punal100/MiniCPM5-Jetson-Orin-Looped-512K
- Pesos base oficiales (Apache-2.0): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Q4_K_M-LCO-GGUF
- Guia de entrenamiento y evaluacion: https://github.com/punal100/MiniCPM5-Looped-512K/blob/main/docs/PHASE11_TRAINING_RECIPE.md
