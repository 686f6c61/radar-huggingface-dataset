# seudonym/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e-MLX

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-oQ6e-MLX es una reconstruccion cuantizada en 6 bits (receta `oQ6e`, precision mixta) del modelo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, publicada por el usuario `seudonym` en formato MLX para Apple Silicon. El modelo base es un MoE hibrido de NVIDIA con arquitectura Mamba-2 (`nemotron_h`), orientado a razonamiento, codigo agentico y uso de herramientas, con soporte de modo de pensamiento (etiquetas think).

Esta build concreta ocupa 26,2 GB en disco (24,42 GiB) y esta pensada para Macs con 48-128 GB de memoria unificada (ajuste estimado desde 36 GB). El autor aporta resultados de evaluacion propios en cuatro suites, una comparacion pareada de limites de tokens (16K/32K/64K) y una verificacion de divergencia KL frente a BF16, lo que la convierte en una referencia util para quienes despliegan el modelo en local sobre chips Apple M-series (probado en M5 Max).

Su relevancia radica en que permite ejecutar un MoE de 30B con 3B activos en hardware de consumo Apple con una fidelidad respecto a BF16 notablemente superior a la cuantizacion uniforme de 4 bits (KLD de 0,0198 frente a 0,2522 nats), manteniendo velocidades de 111-115 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida Mamba-2 (`nemotron_h`, transformer + state space) |
| Parametros totales | 30B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo base; no verificado) |
| Longitud de contexto | No disponible de forma explicita; evaluado con topes de 16K, 32K y 64K tokens |
| Tipos de cuantizacion | 6 bits precision mixta (`oQ6e`: 6-bit affine por defecto + 118 tensores Q8 protegidos + imatrix de 128 muestras + refinamiento Gram) |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm` / `omlx`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida `nemotron_h` que combina capas Mamba-2 (state space models) con capas de mezcla de expertos (MoE), de ahi la denominacion A3B (3B parametros activos sobre 30B totales). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion tecnica de esta build es la receta de cuantizacion `oQ6e`: cuantizacion affine de 6 bits con 118 tensores protegidos en Q8, calibracion mediante imatrix con 128 muestras y refinamiento Gram. El autor reporta que esta configuracion coincide en menos de 180 bytes con la override de `dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e`. La verificacion de fidelidad muestra una KLD en tokens de prompt de 0,0198 nats frente a BF16 (95,49% Top-1 en 466 posiciones), 12,7 veces menor que la cuantizacion uniforme de 4 bits de MLX (0,2522 nats, 77,04% Top-1), sin necesidad de tensores MTP.

## Capacidades

- Generacion de texto conversacional y razonamiento matemático de competicion.
- Modo de pensamiento (etiquetas think) activable con `enable_thinking=True`.
- Generacion de codigo y resolucion de problemas de programacion.
- Soporte de tool calling y function calling, segun las etiquetas del modelo (`tool-use`).
- Orientado a flujos agenticos y codigo agentico (`agentic-coding`), con razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Razonamiento matematico de competicion en local: el modelo obtiene 90% en AIME 2026 y 98% en MATH-500 con tope de 64K tokens, por lo que es adecuado para resolver problemas complejos paso a paso en Macs de 48 GB o mas sin depender de la nube.
- Asistente de programacion agentico: con soporte de tool calling y modo de pensamiento, puede integrarse en editores o pipelines para generar y depurar codigo, con 96,95% en HumanEval y 90,24% en HumanEval+.
- Evaluacion de modelos en Apple Silicon: la build incluye `model-index` y resultados reproducibles, util para investigadores que comparan cuantizaciones y miden fidelidad frente a BF16.
- Prototipado de agentes multi-paso en estaciones de trabajo Mac: el contexto de hasta 64K tokens (evaluado) permite mantener estado de conversacion y herramientas en tareas largas.
- Docencia e investigacion sin GPU NVIDIA: un MoE de 30B/3B activos ejecutable a 111-115 tok/s en M5 Max facilita experimentos de razonamiento y codigo en entornos academicos con hardware Apple.
- Inferencia offline con requisitos de privacidad: el despliegue local en MLX evita enviar prompts y datos sensibles a servicios externos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Resultado |
|---|---|---|
| AIME 2026 (MathArena, 30 problemas) | Pass@1 (%, tope 64K) | 90,0 |
| MATH-500 (500 problemas) | Pass@1 (%, tope 64K) | 98,0 |
| LiveCodeBench v6 (175 problemas) | Pass@1 (%, tope 64K) | 70,86 |
| HumanEval (EvalPlus v0.1.10, 164 problemas) | Pass@1 (%, tope 16K) | 96,95 |
| HumanEval+ (EvalPlus v0.1.10, 164 problemas) | Pass@1 (%, tope 16K) | 90,24 |

Datos adicionales reportados en la model card:

| Metrica | oQ6e (esta build) | MLX-4bit uniforme | BF16 |
|---|---|---|---|
| KLD de prompt (nats) | 0,0198 | 0,2522 | referencia |
| Top-1 (%) en 466 posiciones | 95,49 | 77,04 | referencia |
| Velocidad en M5 Max | 111-115 tok/s | 163-170 tok/s | 63,7 tok/s |
| Memoria residente | 24,37 GiB | 16,61 GiB | 61,20 GiB (pico) |

Nota del autor: en AIME 2026 con tope de 32K, oQ6e resolvio 21/21 problemas finalizados; subir el tope a 64K recupero 6 problemas truncados (70,0% a 90,0%). La comparacion pareada 32K frente a 4-bit (21/30 frente a 15/30) tiene p exacto de McNemar de 0,109, no significativa al 5%.

## Requisitos de hardware

- Memoria unificada estimada: 36 GB (ajuste estimado con limite wired de `sysctl` y margen de prefill limitado); probado en M5 Max de 128 GB con 24,37 GiB residentes y 24,84 GiB calculados para 64K totales (pesos + KV + Mamba).
- GPU recomendadas: Apple Silicon M-series; el autor lo prueba en Apple M5 Max. No se reportan datos para GPU NVIDIA o AMD.
- Cabida en GPU de consumo: si, en Macs de 48-128 GB; para Macs de 32 GB el autor sugiere `oQ4e` (no probado) o MLX-4bit uniforme, que fallo el umbral interno de KLD BF16.
- Opciones de despliegue: `mlx-lm` y `omlx` 0.8.9+ (perfil de modelo en `~/.omlx/model_profiles.json`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 111-115 tok/s en M5 Max frente a 163-170 tok/s de 4-bit y 63,7 tok/s de BF16. Descarga de 24,42 GiB / 26,22 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-oQ6e-MLX (esta build) | 30B / 3B activos | Evaluado hasta 64K | AIME 2026 90%, MATH-500 98%, LiveCodeBench v6 70,86%, HumanEval+ 90,24%; KLD 0,0198 | openmdw-1.1 | MLX, Apple Silicon |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (BF16) | 30B / 3B activos | Evaluado hasta 64K | Referencia de precision; 63,7 tok/s en M5 Max | openmdw-1.1 | Pesos BF16, 58,82 GiB |
| Community oQ4e (dsif2012) | 30B / 3B activos | No disponible | No probado en esta evaluacion; ~17,59 GiB | No disponible | MLX, 32 GB |
| MLX-4bit uniforme (mlx-community) | 30B / 3B activos | No disponible | KLD 0,2522; AIME 2026 15/30 a 32K; 163-170 tok/s | No disponible | MLX, 16,55 GiB |

## Limitaciones y advertencias

- No se especifican sesgos conocidos ni composicion del dataset de entrenamiento del modelo base.
- Riesgo de alucinacion inherente a modelos de generacion de texto; en matematicas y codigo conviene validar con ejecucion o comprobacion externa.
- El modelo requiere topes de generacion amplios (32K-64K tokens) para problemas complejos: con topes de 16K-32K se truncan problemas y baja la precision (70,0% frente a 90,0% en AIME 2026).
- Idiomas soportados no disponibles; no asumir multilingue sin evaluacion previa.
- Licencia openmdw-1.1: revisar terminos antes de uso comercial o redistribucion.
- Solo soporta MLX/Apple Silicon; no hay pesos GGUF ni soporte declarado para vLLM o llama.cpp.
- En Macs de 36-48 GB el ajuste es estimado: hay que configurar `iogpu.wired_limit_mb` (se reinicia tras reboot) y el margen de prefill es reducido.
- Los benchmarks publicados son n=1 y no verificados por un tercero; la comparacion 32K frente a 4-bit no es estadisticamente significativa.
- El autor indica que la build es una reconstruccion independiente de una receta existente, no una publicacion oficial de NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seudonym/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e-MLX
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Bibliografia de la build (dsif2012): https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Benchmark de Apple Silicon: https://huggingface.co/spaces/seudonym/apple-silicon-bench
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- No se proporcionan papers, blogs ni repositorios adicionales en la informacion disponible.
