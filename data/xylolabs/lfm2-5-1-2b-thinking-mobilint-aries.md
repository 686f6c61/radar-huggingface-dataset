# Xylolabs/LFM2.5-1.2B-Thinking-Mobilint-ARIES

## Resumen

LFM2.5-1.2B-Thinking-Mobilint-ARIES es una compilación cuantizada del modelo de razonamiento LiquidAI/LFM2.5-1.2B-Thinking, empaquetada por Xylolabs en formato `.mxqpack` para la NPU Mobilint ARIES (MLA100). El objetivo es ejecutar un modelo de razonamiento de 1,17B de parámetros directamente sobre hardware NPU de borde, con un consumo de memoria DRAM de 1,10 GiB y sin depender de GPU. Es una bifurcación comunitaria (no oficial de Mobilint ni de Liquid AI) pensada para desarrolladores que despliegan modelos en dispositivos o servidores con NPU ARIES.

El modelo hereda la arquitectura híbrida de LFM2.5, basada en bloques de convolución doblemente compuerta (shortconv) y atención, diseñada por Liquid AI para inferencia rápida en dispositivos. La versión que nos ocupa aplica cuantización W8A16/O16 con esquema Global8 (8 núcleos de prefill batcheado) y se construyó con el compilador `aries-open-compiler` sobre el checkpoint BF16 original (`fa4681e33c`).

Su relevancia radica en que es una de las pocas opciones de razonamiento de tamaño reducido que se puede ejecutar a 45,34 tok/s en una NPU dedicada, con TTFT de 98,5 ms a 128 tokens, manteniendo una calidad cercana al FP32 (KL de 0,0073 en WikiText-2). La licencia es LFM Open License v1.0, con restricciones comerciales a partir de 10 millones de dólares de ingresos anuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (bloques double-gated convolution shortconv + atención), 16 capas |
| Parametros totales | 1,17B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16/O16 (Global8) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | `.mxqpack` (bundle propietario para NPU Mobilint ARIES) |

## Arquitectura y entrenamiento

El modelo base, LiquidAI/LFM2.5-1.2B-Thinking, es un transformer híbrido de 16 capas que combina 10 bloques de convolución doblemente compuerta (double-gated convolution) con bloques de atención. Esta arquitectura está orientada a la inferencia en el borde: reduce el coste computacional y de memoria respecto a un transformer estándar del mismo tamaño, manteniendo una ventana de contexto razonable. El entrenamiento original partió de 10T a 28T tokens en pre-training y se completó con una fase de refuerzo a gran escala (multi-stage RL) para dotar al modelo de capacidades de razonamiento y pensamiento guiado (thinking mode, con etiquetas think).

La versión empaquetada por Xylolabs no ha sido reentrenada: se parte del checkpoint BF16 (`fa4681e33c`) y se cuantiza a W8A16/O16 mediante el pipeline `tensix-bfp-gptq` y el compilador `aries-open-compiler` (`aa00f0a`), generando un bundle `.mxqpack` ejecutable con `aries-open-runtime` (>= `ac6bfd3`) y `aries-open-driver`. El paquete final ocupa 1,46 GB en disco y 1,10 GiB de DRAM de NPU. La calidad medida frente a FP32 es de KL 0,0073 en WikiText-2 (96,48% top-1) y KL 0,0026 en prompts de chat EN+KO (97,27% top-1).

## Capacidades

- Generación de texto y razonamiento multi-paso (thinking mode con etiquetas think).
- Capacidades de código, matemáticas y resolución de problemas, heredadas del modelo base.
- Instrucciones y chat multilingüe en inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Razonamiento extendido mediante etiquetas think, aunque el bundle cuantizado está optimizado para inferencia greedy.
- Inferencia sobre NPU Mobilint ARIES (MLA100) mediante `aries-rt` (v0.2.1 o superior).
- No soporta vision ni audio: es un modelo estrictamente de texto.

## Casos de uso

- **Razonamiento en dispositivo con NPU ARIES**: desplegar un asistente de razón en un servidor o dispositivo con tarjeta MLA100, sin GPU, usando `aries-rt pack-llm` con `--chat` y `--max-tokens 1024`. Es adecuado porque el bundle está compilado y cuantizado específicamente para esa NPU, con 45,34 tok/s y 1,10 GiB de DRAM.
- **Agentes de automatización de bajo consumo**: integrar el modelo en flujos con `aries-open-runtime` para tareas de razonamiento encadenado (calcular, comparar, decidir) en entornos donde la GPU no está disponible.
- **Asistente interno de soporte técnico en varios idiomas**: atender consultas en inglés, español, coreano, japonés, chino, árabe, francés y alemán con un único modelo de 1,17B y footprint inferior a 1,5 GB.
- **Chat batch en prefill de 8 núcleos**: aprovechar el esquema Global8 con `M=64` para servir múltiples peticiones simultáneas con TTFT bajo (98,5 ms a 128 tokens) en un servidor con CPU Ryzen 5 9600X y 64 GB DDR5.
- **Evaluación reproducible en CI**: el bundle incluye `MANIFEST`, `BENCHMARKS.md` y hashes SHA-256, lo que permite fijar versiones y comparar latencia/calidad en pipelines de integración continua sobre la NPU.
- **Generación de código y resolución de problemas matemáticos step-by-step**: usar el modo razonamiento para consultas como "Calculate 37 * 24 + 19 step by step" en un backend local sin enviar datos a la nube.
- **Prototipado de modelos Liquid AI en hardware NPU**: punto de partida para evaluar la familia LFM2.5 en plataformas MLI100 antes de migrar a versiones no cuantizadas o a otros runtimes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión | W8A16 (Global8) |
| Tamano del bundle | 1,46 GB |
| DRAM NPU | 1,10 GiB |
| WikiText-2 KL (vs FP32) | 0,0073 (96,48% top-1) |
| Chat EN+KO KL (vs FP32) | 0,0026 (97,27% top-1) |
| Throughput decode | 45,34 tok/s (`tg128`) |
| TTFT@128 | 98,5 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores se midieron en un Mobilint MLA100 (PCIe 4.0 x8, fw 1.2.8), Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, con decodificación greedy y prefill batcheado Global8 (M=64).

## Requisitos de hardware

- **Hardware objetivo**: NPU Mobilint ARIES (MLA100). No es un modelo pensado para GPU: el formato `.mxqpack` solo se ejecuta sobre esa NPU.
- **Memoria de NPU**: 1,10 GiB de DRAM.
- **Almacenamiento**: 1,46 GB para el bundle `.mxqpack`; repo total de 1,5 GB.
- **CPU/host**: probado con Ryzen 5 9600X y 64 GB DDR5; PCIe 4.0 x8 para la NPU; firmware 1.2.8; Ubuntu 26.04.1 LTS.
- **Opciones de despliegue**: `aries-rt` v0.2.1 o superior, con `aries-open-driver` y `aries-open-runtime` en `/dev/aries0`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en esta compilación concreta (el modelo original sí los soporta).
- **Rendimiento**: 45,34 tok/s en decodificación (`tg128`) y TTFT de 98,5 ms a 128 tokens sobre MLA100.
- **Consumer GPU**: no aplica; el bundle no es compatible con CUDA ni Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking-Mobilint-ARIES | 1,17B (W8A16) | No disponible | `.mxqpack` (NPU ARIES) | LFM Open License v1.0 | HF, 21-12-2026 |
| LiquidAI/LFM2.5-1.2B-Thinking | 1,17B (BF16) | No disponible | safetensors | LFM Open License v1.0 | HF (oficial) |
| LFM2.5-1.2B-Instruct | 1,17B | No disponible | safetensors | LFM Open License v1.0 | HF (oficial) |
| LFM2.5-1.2B-Base | 1,17B | No disponible | safetensors | LFM Open License v1.0 | HF (oficial) |

Frente al modelo original, la versión ARIES sacrifica universalidad (no se ejecuta en GPU/CPU convencional) a cambio de un bundle listo para NPU MLA100 con calidad casi idéntica al FP32. No se dispone de comparativas numéricas con otros modelos de 1-2B en la información proporcionada.

## Limitaciones y advertencias

- **Restricción de licencia comercial**: la LFM Open License v1.0 exige una licencia separada de Liquid AI, Inc. para entidades con ingresos anuales iguales o superiores a 10 millones de dólares.
- **Proyecto comunitario**: no está afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- **Dependencia de hardware concreto**: el bundle `.mxqpack` solo funciona en NPU ARIES (MLA100) con firmware 1.2.8 y versiones específicas de `aries-open-runtime`/`aries-open-driver`; no es portable a GPU, CPU ni a otras NPUs.
- **Cuantización agresiva**: W8A16 puede degradar ligeramente tareas sensibles; la métrica oficial reporta 96,48% top-1 en WikiText-2, por lo que conviene validar en el dominio de uso.
- **Sesgo y alucinación**: no se publican análisis de sesgos ni tasas de alucinación; el modelo hereda los del base LFM2.5-1.2B-Thinking (no disponibles).
- **Multilingüe limitado**: el modelo base está soportado en 8 idiomas, pero el bundle ARIES solo se ha evaluado con prompts EN+KO; otros idiomas como español o árabe no tienen métricas de calidad publicadas.
- **Longitud de contexto no especificada** en la documentación del bundle; conviene consultar la model card del modelo base antes de usarlo en tareas de contexto largo.
- **Fecha de publicación reciente** (21-12-2026): el uso en producción debería considerar la ausencia de un historial amplio de pruebas comunitarias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Thinking-Mobilint-ARIES
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks del paquete: https://github.com/XylolabsInc/npu-benchmarks
- Pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Artículo de Liquid AI sobre LFM2.5-1.2B-Thinking: https://www.liquid.ai/blog/lfm2-5-1-2b-thinking-on-device-reasoning-under-1gb
- Playground Liquid AI: https://playground.liquid.ai/
- Documentación LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Paper referencia arXiv (según tags): https://arxiv.org/abs/2511.23404
