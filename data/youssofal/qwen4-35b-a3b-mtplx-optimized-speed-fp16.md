# Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16

## Resumen

Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16 es una cuantización de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada y calibrada por el usuario Youssofal para su ejecución local en Macs con Apple Silicon mediante la aplicación y CLI MTPLX 3.0. El modelo base es un Mixture-of-Experts híbrido de 35 mil millones de parámetros totales con 3 mil millones activos por token, orientado a programación, agentes y comprensión de imágenes, con una ventana de contexto de 1 millón de tokens y una tabla de memoria n-gram de 20B parámetros.

La aportación de este paquete es una receta de cuantización GPTQ de 4 bits calibrada a 64K de contexto, con rotación Hadamard de bloque 32 y codebook no uniforme, que mantiene en 8 bits y FP16 nativo las capas más sensibles a la divergencia KL. Está pensado específicamente para GPUs Apple M1 y M2, que carecen de unidades de cómputo BF16 por hardware, de modo que almacena todas las escalas, hiperconexiones, normas y el tower de visión completo en FP16 nativo para eliminar la sobrecarga de conversión software.

El resultado son 25,49 GB de pesos (38,29 GB de descarga total incluyendo la tabla n-gram de 12,80 GB), con una divergencia KL de 0,0339 a 12K de contexto y 0,0158 en sesiones reales de programación, y una tasa de coincidencia Top-1 del 94,0 %. Es relevante porque permite ejecutar un MoE de 35B con visión y contexto largo en Macs de 64 a 192 GB de memoria unificada, un nicho que hasta ahora dependía de cuantizaciones más agresivas o de renunciar a la torre de visión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts híbrido (Qwen4 MoE) con Gated DeltaNet, Qwen Sparse Attention y cabeza de draft especulativa DFlash2 |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens (modelo base); calibración GPTQ a 64K |
| Tipos de cuantizacion | GPTQ 4 bits (expertos MoE enrutados) con rotación Hadamard bloque 32 y codebook LUT no uniforme; capas sensibles en 8 bits afín (grupo 64, escalas FP16); visión y normas en FP16 nativo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mtplx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts con 35B parámetros totales y 3B activos por token, que combina capas de atención dispersa (Qwen Sparse Attention) con capas Gated DeltaNet, además de una tabla de memoria n-gram de 20B parámetros y una cabeza de predicción multi-token (MTP) que actúa como draft especulativo para decodificación DFlash2. La ventana de contexto alcanza 1M de tokens.

Sobre esa base, el autor aplica una receta de cuantización propia: los 101 tensores de expertos MoE enrutados se cuantizan a 4 bits con pre-rotación Hadamard de bloque 32 y un codebook de tabla de búsqueda de 4 bits no uniforme (grupo 32, escalas FP16), refinado mediante calibración GPTQ consciente del Hessiano sobre 64K de contexto con código y prosa reales. Las 19 capas `down_proj` enrutadas más sensibles a KL, los 40 MLPs de expertos compartidos (59 tensores `down_proj` y 80 `gate_proj`/`up_proj`), todas las capas Gated DeltaNet y Qwen Sparse Attention, los routers, los embeddings de tokens y `lm_head` se mantienen en 8 bits afín (grupo 64, escalas FP16). La torre de visión completa permanece en FP16. No se dispone de información sobre el dataset de entrenamiento original del modelo base ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1M de tokens en el modelo base.
- Generación de código y asistencia de programación en sesiones de agente reales (Claude Code, Codex, OpenCode, Pi, Hermes).
- Comprensión de imágenes (pipeline image-text-to-text) con la torre de visión completa en FP16.
- Decodificación especulativa nativa mediante cabeza de predicción multi-token (MTP) y DFlash2, con verificación nativa del 99,3 % al 99,7 % según el autor.
- Tabla de memoria n-gram de 20B parámetros para recuperación de secuencias largas.
- Modo S-Mode opcional (activación manual) para optimización de velocidad.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Asistencia de programación en local sobre Mac: el paquete está optimizado para ejecutarse en MTPLX 3.0 con harnesses como Claude Code, Codex u OpenCode, aprovechando la calibración GPTQ sobre sesiones reales de código para minimizar la deriva de cuantización en tareas de edición multi-turno.
- Desarrollo de agentes autónomos en estaciones de trabajo Apple: la cabeza MTP y DFlash2 permiten decodificación especulativa con verificación nativa, lo que acelera bucles de razonamiento multi-paso sin salir del equipo.
- Análisis de repositorios grandes: con contexto de hasta 1M de tokens en el modelo base y calibración a 64K, puede procesar árboles de código extensos o documentación técnica completa en una sola pasada.
- Procesamiento de documentos con imágenes: al conservar la torre de visión en FP16 nativo, es adecuado para extraer información de capturas, diagramas o PDFs escaneados junto con texto.
- Prototipado de IA local sin dependencia de la nube: para equipos que necesitan confidencialidad de datos, el modelo corre íntegramente en Macs de 64 a 192 GB de memoria unificada.
- Evaluación de cuantizaciones: útil para investigadores que quieran medir la divergencia KL de una receta GPTQ 4 bits frente al BF16 original en tareas de código y contexto largo, con métricas publicadas de referencia.
- Chat conversacional de contexto largo: la tabla n-gram de 20B y la ventana extendida permiten mantener conversaciones con historial muy extenso sin truncamiento.

## Benchmarks y rendimiento

Calidad frente al modelo base BF16 (menor KL es mejor; mayor Top-1 es mejor):

| Paquete | Pesos / descarga | KL 12K Lossless (Top-1) | KL 12K S-Mode | KL 40 chats de código (Lossless / S-Mode) | Visión |
|---|---:|---:|---:|---:|---|
| Upstream BF16 | 113,65 GB | 0,0000 (100,0 %) | 0,0000 | 0,0000 | BF16 completo |
| Optimized Speed FP16 (este paquete) | 25,49 / 38,29 GB | 0,0339 (94,0 %) | 0,0349 (93,7 %) | 0,0158 / 0,0167 | FP16 completo |

Velocidad en MTPLX 3.0 (hardware de referencia M5 Max y M5 Ultra; el autor indica que las velocidades en M1 y M2 escalan con el ancho de banda y los núcleos GPU):

| Modo | Decode M5 Max | Prefill 4K M5 Max (TTFT) | Decode M5 Ultra | Código 4K M5 Ultra | Prefill 4K M5 Ultra (TTFT) |
|---|---:|---:|---:|---:|---:|
| Default (Lossless DFlash2) | 200,3 tok/s | 5.592 tok/s | 271,1 tok/s | 236,8 tok/s | 9.320 tok/s (0,53 s) |
| S-Mode (opt-in) | 221,7 tok/s | 5.418 tok/s | 224,3 tok/s | 232,4 tok/s | 9.235 tok/s (0,53 s) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos: 25,49 GB; descarga total 38,29 GB incluyendo la tabla n-gram de 12,80 GB.
- Memoria unificada recomendada: de 64 a 192 GB en Macs M1 y M2 según el autor; usa casi 14 GB menos de memoria residente que la variante Optimized Quality FP16.
- GPU Apple soportadas: M1, M1 Max, M1 Ultra, M2, M2 Max, M2 Ultra (etiquetas del modelo). Para M3, M4 o M5 el autor recomienda la build BF16 equivalente.
- No está pensado para GPUs NVIDIA ni para CUDA; el motor es Metal puro (MTPLX 3.0).
- Despliegue: exclusivamente mediante la app y CLI MTPLX 3.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput de referencia: 271,1 tok/s en decode con M5 Ultra y 200,3 tok/s en M5 Max (modo Default), con TTFT de 0,53 s para prefill de 4K en M5 Ultra. Las cifras en M1 y M2 no se publican.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Optimized Speed FP16 (este paquete) | 35B totales / 3B activos | 1M (base); calibrado a 64K | GPTQ 4 bits + capas 8 bits + FP16 | Apache 2.0 | Apple Silicon M1/M2 vía MTPLX |
| Optimized Speed (BF16) | 35B totales / 3B activos | 1M (base) | GPTQ 4 bits + BF16 | Apache 2.0 | Apple Silicon M3/M4/M5 |
| Optimized Quality FP16 | 35B totales / 3B activos | 1M (base) | 8 bits en capas sensibles, mayor huella | Apache 2.0 | Apple Silicon M1/M2 con 64 GB+ |
| Bare Speed FP16 | 35B totales / 3B activos | 1M (base) | Cuantización más agresiva, menor huella | Apache 2.0 | Apple Silicon M1/M2 |
| Qwen4-35B-A3B (upstream) | 35B totales / 3B activos | 1M | BF16 sin cuantizar (113,65 GB) | Apache 2.0 | Multiplataforma |

## Limitaciones y advertencias

- La cuantización introduce deriva medible: KL de 0,0339 a 12K y Top-1 del 94,0 % frente al BF16 original, con pérdida adicional en modo S-Mode (93,7 %).
- El paquete está diseñado para M1 y M2; en M3, M4 o M5 el autor recomienda la build BF16 para aprovechar las unidades de cómputo nativas.
- Dependencia total del runtime propietario MTPLX 3.0: no hay soporte documentado para llama.cpp, vLLM, Ollama u otros motores.
- Requiere memoria unificada alta (64-192 GB); no cabe en Macs de gama baja ni en GPUs de consumo convencionales.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en la información disponible.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- Idiomas soportados: no disponible; la model card no detalla cobertura lingüística.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del runtime MTPLX para uso comercial en producción.
- El recuento de parámetros indicado por Hugging Face está sin verificar; no debe inferirse el tamaño en VRAM a partir de él.
- Las métricas de velocidad publicadas corresponden a M5 Max y M5 Ultra, no al hardware objetivo M1/M2; el rendimiento real en esos chips no se cuantifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build BF16 para M3/M4/M5: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed
- Build Bare Speed FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16
- Build Optimized Quality FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16
- Sitio de MTPLX: https://mtplx.com
