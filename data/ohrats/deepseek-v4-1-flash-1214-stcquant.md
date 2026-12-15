# OhRats/DeepSeek-V4.1-Flash-1214-STCQuant

## Resumen

OhRats/DeepSeek-V4.1-Flash-1214-STCQuant es un conjunto de tres checkpoints cuantizados del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por OhRats. La cuantización emplea una técnica propia denominada STCQuant (Spherical Tail-Biting Trellis Quantization), con verificación formal en Lean 4 (334 teoremas), orientada a reducir el peso del modelo manteniendo la reconstrucción de pesos medible y controlada.

El modelo base tiene aproximadamente 762,7B parámetros totales, distribuidos en 543,58B de expertos enrutados (MoE), 8,54B de tronco denso, 13,59B de DSpark y 196,61B de Engram. Los tres checkpoints cubren la frontera de Pareto tasa-distorsión-complejidad: stc2-2.19 (2,1875 bpw fijo, 217,66 GB), stc-1.5 (1,8438 bpw empaquetado, 189,31 GB) y stc-1.0 (1,1250 bpw empaquetado, 139,26 GB), con compresiones de 2,34x, 2,70x y 3,66x respecto al modelo base en MXFP4/FP8.

La relevancia radica en que el checkpoint stc-1.0 cabe en 24 GB de VRAM más 64 GB de RAM sin swap NVMe para expertos enrutados, lo que permite ejecutar un modelo de más de 700B parámetros en hardware de consumo. No obstante, los pesos usan un formato safetensors específico de STCQuant, no GGUF estándar, y requieren kernels de referencia propios (C++/CUDA SWAR-DP4A, CPU SSSE3, GGML_TYPE_STC2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes DSpark y Engram (detalles de capas no disponibles) |
| Parametros totales | ~762,7B (543,58B MoE enrutado + 8,54B tronco denso + 13,59B DSpark + 196,61B Engram) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STCQuant: 2,1875 bpw fijo (stc2-2.19), 1,8438 bpw rANS (stc-1.5), 1,1250 bpw rANS (stc-1.0); tronco denso a 2,50 bpw; tablas Engram a 54,08 GB compartidas |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors con formato STCQuant (no GGUF estándar); integración GGML_TYPE_STC2 disponible en el repositorio del autor |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de ~762,7B parámetros con tres componentes diferenciados: un tronco denso de 8,54B parámetros, 543,58B parámetros en expertos enrutados y dos bloques adicionales denominados DSpark (13,59B) y Engram (196,61B). La model card no detalla la arquitectura interna de DSpark ni Engram, ni los datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

La cuantización STCQuant se basa en trellis tail-biting esféricos con transformada FWHT-128 y codificación rANS de tasa variable. El checkpoint stc2-2.19 usa un layout fijo de 35 B por cada 128 pesos, con desempaquetado a nivel de registro mediante SWAR-DP4A en GPU y SSSE3 en CPU. Los checkpoints stc-1.5 y stc-1.0 usan rANS con Gibbs y D=256, con tablas Engram cuantizadas a 54,08 GB en layout contiguo por filas con mmap O(1), compartidas entre ambos. La reconstrucción de pesos medida en la capa 0 (384 expertos enrutados, 13,59B parámetros) reporta NMSE medio de muestra de 0,082938 (stc2-2.19), 0,145189 (stc-1.5) y 0,361314 (stc-1.0).

## Capacidades

- Generación de texto (pipeline text-generation).
- Razonamiento y matemáticas: capacidades presumibles del modelo base, no verificadas en la información disponible.
- Generación de código: presumible del modelo base, no verificada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no listados).
- Capacidades especiales (visión, audio, modo thinking): no disponible.
- Ejecución híbrida GPU/CPU: los checkpoints stc-1.5 y stc-1.0 están diseñados para ejecución híbrida con tronco denso en VRAM (~2,85 GB) y expertos enrutados en RAM.

## Casos de uso

- Inferencia de un modelo de más de 700B parámetros en hardware de consumo: el checkpoint stc-1.0 (85,18 GB con DSpark, 139,26 GB total con Engram) cabe en 24 GB de VRAM más 64 GB de RAM sin swap NVMe para expertos enrutados, lo que permite desplegar un modelo de escala frontera en estaciones de trabajo con una RTX 4090 o similar.
- Servidores con presupuesto de memoria limitado: stc-1.5 (189,31 GB totales) y stc-1.0 (139,26 GB) reducen el footprint frente a los 510,30 GB del modelo base en MXFP4/FP8, facilitando el despliegue en nodos con menos memoria.
- Investigación en cuantización extrema: los tres checkpoints permiten estudiar la relación entre tasa de bits por peso (2,19, 1,84 y 1,13 bpw) y distorsión de reconstrucción (NMSE 0,083, 0,145 y 0,361), con verificación formal de los teoremas en Lean 4.
- Evaluación de kernels de desempaquetado: el layout fijo de stc2-2.19 (35 B / 128 pesos) está pensado para desempaquetado a nivel de registro con SWAR-DP4A en GPU y SSSE3 en CPU, útil para benchmarking de kernels de cuantización.
- Integración con llama.cpp/GGML: el repositorio del autor incluye cabeceras de integración GGML_TYPE_STC2 (block_stc2), lo que permite experimentar con el formato en el ecosistema GGML.
- Experimentos de ejecución híbrida VRAM/RAM: stc-1.5 y stc-1.0 separan tronco denso (~2,85 GB) y expertos enrutados, permitiendo medir latencia y throughput según la distribución de memoria entre GPU y CPU.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de razonamiento o generación (MMLU, HumanEval, GSM8K, etc.). Indica explícitamente que la divergencia KL de extremo a extremo, el acuerdo Top-1 / Top-5 / Top-p y los benchmarks de razonamiento posteriores se añadirán cuando se midan.

Los únicos datos medidos son de reconstrucción de pesos en la capa 0 (384 expertos enrutados, 13,59B parámetros):

| Build | Tamano de shard (vs. 7,415 GB MXFP4) | bpw empaquetado | NMSE medio de muestra |
|---|---|---|---|
| stc2-2.19 (D=128, ancho fijo) | 3,912 GB (1,90x) | 2,1875 | 0,082938 |
| stc-1.5 (D=256, Gibbs-rANS) | 3,227 GB (2,30x) | 1,8438 | 0,145189 |
| stc-1.0 (D=256, Gibbs-rANS) | 2,006 GB (3,70x) | 1,1250 | 0,361314 |

## Requisitos de hardware

- VRAM estimada para stc-1.0: 24 GB de VRAM más 64 GB de RAM, sin swap NVMe para expertos enrutados (según la model card).
- Tronco denso en stc-1.5 y stc-1.0: ~2,85 GB, apto para ejecución híbrida en GPUs de 4-8 GB de VRAM.
- stc2-2.19: 217,66 GB totales (Core 159,16 GB + DSpark 4,43 GB + Engram 54,08 GB); requiere hardware de servidor con memoria suficiente.
- stc-1.5: 189,31 GB totales (Core 131,74 GB + DSpark 3,49 GB + Engram compartido 54,08 GB).
- stc-1.0: 139,26 GB totales (Core 82,90 GB + DSpark 2,27 GB + Engram compartido 54,08 GB).
- GPUs recomendadas: no especificadas en la información disponible; los kernels SWAR-DP4A están orientados a GPU y SSSE3 a CPU.
- Opciones de despliegue: kernels de referencia C++/CUDA y CPU en el repositorio OhRats-Technologies/stcquant; integración GGML_TYPE_STC2 (block_stc2) para el ecosistema GGML. No se menciona soporte en vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone / Core | Tablas Engram | Tamano total | bpw | Licencia |
|---|---|---|---|---|---|
| Base DeepSeek-V4.1-Flash-1214 (MXFP4/FP8) | 307,22 GB | 203,07 GB (FP8) | 510,30 GB | no disponible | MIT |
| ISTA-DASLab GSQ-RCO IQ1_M (V4.1-1017) | 120,72 GB | 110,60 GB (IQ4_NL) | 231,32 GB | 1,75 | no disponible |
| OhRats STCQuant stc2-2.19 | 163,59 GB | 54,08 GB (STC2 mmap) | 217,66 GB | 2,19 fijo | MIT |
| OhRats STCQuant stc-1.5 | 135,23 GB | 54,08 GB (STC2 mmap) | 189,31 GB | 1,84 rANS | MIT |
| OhRats STCQuant stc-1.0 | 85,18 GB | 54,08 GB (STC2 mmap) | 139,26 GB | 1,13 rANS | MIT |

La ventaja principal de STCQuant frente a GSQ-RCO IQ1_M es la reducción de las tablas Engram (54,08 GB frente a 110,60 GB) y del total (139,26 GB frente a 231,32 GB en stc-1.0). No hay datos de benchmarks de calidad que permitan comparar el rendimiento downstream entre estas variantes.

## Limitaciones y advertencias

- No se han publicado benchmarks de calidad downstream (KL, acuerdo Top-1/Top-5/Top-p, MMLU, HumanEval, GSM8K); no es posible evaluar la pérdida de calidad frente al modelo base.
- El NMSE de stc-1.0 es 0,361314, sustancialmente mayor que el de stc2-2.19 (0,082938), lo que sugiere mayor distorsión de pesos en la variante más comprimida.
- Los pesos usan el formato safetensors STCQuant, no GGUF estándar; requieren kernels de referencia propios (SWAR-DP4A, SSSE3, GGML_TYPE_STC2) y no son compatibles directamente con runtimes estándar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-14; no hay evidencia de validación comunitaria.
- Los idiomas soportados no están listados; no se puede confirmar cobertura multilingüe.
- No se detallan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto del modelo base.
- La licencia MIT se hereda del modelo base; no se especifican restricciones adicionales, pero conviene verificar los términos del modelo base antes de uso comercial.
- El tamaño del repo es de 435,8 GB, lo que implica requisitos de almacenamiento considerables para descargar los tres checkpoints.
- La model card advierte de que los benchmarks de razonamiento y la divergencia KL están pendientes de medición.

## Enlaces

- Hugging Face: https://huggingface.co/OhRats/DeepSeek-V4.1-Flash-1214-STCQuant
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio GitHub: https://github.com/OhRats-Technologies/stcquant
- Repositorio Lean 4 (teoremas): https://github.com/OhRats-Technologies/stcquant
