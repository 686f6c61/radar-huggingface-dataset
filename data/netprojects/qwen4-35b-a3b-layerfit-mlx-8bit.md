# netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit

## Resumen

Qwen4-35B-A3B-LayerFit-MLX-8bit es una cuantización de 8 bits del modelo Qwen4-35B-A3B del equipo Qwen (Alibaba Group), empaquetada y calibrada por NetProjects para su ejecución en Apple Silicon mediante el framework MLX. El modelo original es un transformer de tipo mezcla de expertos (MoE) con capacidades de visión y lenguaje, orientado a tareas de codificación, agentes de largo recorrido y razonamiento ajustable, con soporte nativo de tool calling y una cabeza MTP (multi-token prediction) para decodificación especulativa.

El modelo base declara 35B de parámetros con 3B activos por token, pero el recuento real de pesos en safetensors asciende a 56.823.261.843 parámetros (56,8B), diferencia explicada por la inclusión de una tabla de embeddings n-gram de 20B y la cabeza MTP. Esta build de 8 bits ocupa 62,1 GB en 13 shards y mantiene todos los pesos a 8 bits, incluida la tabla n-gram de 23,0 GB, que es mapeable en memoria.

La relevancia de esta ficha radica en que es la variante LayerFit más próxima al modelo BF16 original, pensada para Macs con memoria suficiente (típicamente configuraciones de 96 GB o 128 GB de memoria unificada). Su fidelidad medida frente al BF16 es alta: 92,9% de acuerdo top-1 en texto y código y 94,9% en respuestas de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal, hiper-conexiones, embeddings n-gram y cabeza MTP (multi-token prediction) |
| Parametros totales | 56.823.261.843 (recuento real en safetensors; el nombre comercial indica 35B) |
| Parametros activos | 3B (según denominación del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (LayerFit), calibración con matriz de importancia; tabla n-gram affine 8-bit grupo 32; existen builds hermanas de 2.5, 3, 4, 5 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13 shards, 62,1 GB), librería MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B de parámetros totales y 3B activos, que incorpora atención lineal en parte de sus capas, mezcladores de hiper-conexión, una tabla de embeddings n-gram de 20B (23,0 GB en 8 bits) y una cabeza MTP nativa para decodificación especulativa. Está diseñado como modelo visión-lenguaje, con proyector de imagen incluido, y soporta razonamiento ajustable y uso de herramientas.

Esta build concreta no reentrena el modelo: cuantiza los pesos BF16 del upstream (revisión `849378c8db0d4537b7c6731738147378729d8920`) mediante LayerFit 8-bit con redondeo basado en matriz de importancia, calibrado con 1.024 muestras de 512 tokens recogidas capa a capa sobre los pesos BF16 originales. Se construyó con oMLX 0.8.5 (modo `oq` mejorado, calibración en streaming) y actualizó la cabeza MTP a los nuevos pesos publicados por Qwen el 7 de diciembre de 2026 (commit `e45bb95`), sin modificar los pesos principales. No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento ajustable (etiquetas think).
- Generación y comprensión de código, orientada a tareas de codificación de largo recorrido.
- Capacidades visión-lenguaje: entrada de imagen y texto (pipeline `image-text-to-text`) con proyector de imagen incluido.
- Tool calling y function calling estructurado (probado con xgrammar para llamadas estructuradas).
- Razonamiento agéntico multi-paso y tareas de horizonte largo.
- Decodificación especulativa mediante cabeza MTP nativa.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de codificación en local para desarrolladores con Mac de gama alta: el modelo puede generar y revisar código con 92,9% de acuerdo top-1 respecto al BF16, adecuado para autocompletado y refactorización sin depender de la nube.
- Agentes autónomos de largo recorrido: gracias a su naturaleza MoE (3B activos) y a la cabeza MTP, puede encadenar pasos de razonamiento y tool calling en pipelines agénticos con latencia contenida.
- Análisis de imágenes con preguntas en lenguaje natural: el proyector de imagen permite consultas tipo "¿qué forma es azul?" directamente sobre archivos locales, útil en herramientas de accesibilidad o inspección visual.
- Automatización de atención al cliente en local: el soporte de conversación multi-turno y tool calling permite integrar el modelo en flujos de soporte con acceso a APIs internas, manteniendo los datos en el dispositivo.
- Procesamiento de documentos con componentes visuales: extracción de información de capturas, diagramas o formularios combinando entrada de imagen y generación de texto estructurado.
- Desarrollo y evaluación de pipelines MLX: sirve como referencia de fidelidad para comparar cuantizaciones LayerFit de menor tamaño (2.5 a 6 bits) en la misma máquina antes de desplegar una build más ligera.
- Inferencia offline en entornos sin conectividad: el runner `run_qwen4.py` incluido permite ejecución greedy de una petición a la vez sin acceso a Hugging Face (`HF_HUB_OFFLINE=1`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad frente al BF16 original:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL medio (top-64) |
|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 92,9% | 0,020 |
| Respuestas de chat (12 prompts) | 451 | 94,9% | 0,037 |

## Requisitos de hardware

- Memoria: los pesos ocupan 62,1 GB; se recomienda un Mac con memoria unificada de 96 GB o 128 GB para mantener el modelo completo residente.
- La tabla n-gram de 23,0 GB puede mapearse en memoria o mantenerse en SSD con `qwen4_ple_ssd_offload: true`.
- Para Macs con menos memoria, oMLX 0.8.5 permite offload parcial de expertos MoE (`moe_expert_offload_enabled: true`, `moe_expert_offload_resident_fraction: 0.25`); en la build de 3 bits con 25% de residencia se midió un pico de 6,8 GB en un M5 Max, pero esta build de 8 bits requiere más memoria.
- GPU: exclusivamente Apple Silicon (MLX). No aplica a A100, H100 ni RTX 4090 en este formato; para CUDA existe la variante GGUF del mismo autor.
- Despliegue: runtime Qwen4 incluido en la instalación Homebrew de oMLX 0.8.5, o el runner offline `run_qwen4.py`. No es compatible con `mlx-lm` / `mlx-vlm` estándar todavía.
- Dependencias del procesador: `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-8bit (esta ficha) | 56,8B reales (3B activos) | no disponible | Apache 2.0 | safetensors MLX, Apple Silicon |
| Qwen4-35B-A3B-LayerFit-MLX-4bit | mismo base | no disponible | Apache 2.0 | safetensors MLX, menor huella |
| Qwen4-35B-A3B-LayerFit-MLX-6bit | mismo base | no disponible | Apache 2.0 | safetensors MLX, compromiso tamaño/fidelidad |
| Qwen4-35B-A3B-GGUF (NetProjects) | mismo base | no disponible | Apache 2.0 | GGUF, llama.cpp, 9 tamaños IQ2_M a Q8_0 |
| Qwen4-35B-A3B BF16 (upstream) | mismo base | no disponible | Apache 2.0 | safetensors BF16, referencia de fidelidad |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El recuento real de parámetros (56,8B) difiere del nombre comercial (35B) por la tabla n-gram y la cabeza MTP; conviene dimensionar el hardware sobre el tamaño real del repo (73,2 GB) y no sobre la etiqueta.
- La cuantización introduce desviación respecto al BF16: 92,9% de acuerdo top-1 en texto/código implica aproximadamente un 7% de discrepancias en la siguiente token, con KL medio de 0,020.
- Requiere el runtime Qwen4 de oMLX 0.8.5; no funciona con `mlx-lm` ni `mlx-vlm` estándar, lo que limita la portabilidad y la integración con herramientas existentes.
- El runner offline incluido solo hace decodificación greedy y procesa una petición a la vez; no es adecuado para servir concurrencia en producción.
- El offload de expertos y de la tabla n-gram degrada la velocidad aunque mantenga la calidad; el rendimiento en Macs de menos de 96 GB no está cuantificado para esta build.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específicos del modelo base en la documentación consultada.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Group ni al equipo Qwen; la atribución debe mantenerse según el BibTeX incluido.
- La cabeza MTP se actualizó el 8 de diciembre de 2026; verificar la revisión usada si se compara con otras builds.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de pesos MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb952
- Build de 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Build de 5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Build de 2.5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
- Artículo sobre las builds LayerFit MLX: https://netprojects.com/insights/alibaba-qwen4-35b-a3b-layerfit-mlx
- Ficha en LM Studio: https://lmstudio.ai/models/qwen/qwen4-35b-a3b
- Ficha en Ollama: https://ollama.com/library/qwen4:35b-a3b-bf16
- Blog de AMD sobre Qwen4 35B A3B: https://www.amd.com/en/blogs/2026/run-qwen4-35b-a3b-on-amd-ryzen-ai-max-agentic-and-pcs-radeon-gpus.html
