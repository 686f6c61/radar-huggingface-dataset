# netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba Group. Este repositorio concreto, publicado por NetProjects, es una cuantizacion LayerFit en 6 bits optimizada para Apple Silicon mediante el framework MLX. El modelo base declara 35B parametros con 3B activos por token, e incorpora ademas una tabla de embeddings n-gram de 20B parametros y una cabeza MTP (multi-token prediction) nativa.

La relevancia de esta build radica en que permite ejecutar un modelo MoE de vision-lenguaje de gran tamano en Macs con Apple Silicon, manteniendo una fidelidad alta respecto a los pesos BF16 originales: un 92,9% de acuerdo top-1 en texto y codigo y un 94,5% en respuestas de chat, con una divergencia KL media de 0,022 y 0,043 respectivamente. El paquete pesa 48,7 GB repartidos en 10 shards y conserva las capacidades de entrada de imagen, tool calling y la cabeza MTP.

La cuantizacion LayerFit asigna los bits de forma selectiva: las rutas siempre activas (proyecciones de atencion, expertos compartidos, mezcladores de hiperconexion, tabla de embeddings y cabeza de salida) se mantienen en 8 bits, mientras que los expertos enrutados se cuantizan a 6 bits con grupo 64. El resultado es un compromiso entre calidad y huella de memoria pensado para inferencia local en hardware de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y linear-attention, hiperconexiones y cabeza MTP; vision-lenguaje |
| Parametros totales | 56.823.261.843 (incluye tabla n-gram de 20B) |
| Parametros activos | 3B (8 de 256 expertos enrutados por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit 6-bit (rutas siempre activas a 8-bit, expertos enrutados a 6-bit grupo 64, tabla n-gram affine 6-bit grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 10 shards, 48,7 GB |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Revision upstream | 849378c8db0d4537b7c6731738147378729d8920 |
| Herramienta de cuantizacion | oMLX 0.8.5 (oq, modo enhanced, calibracion en streaming) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 35B parametros y 3B activos, que combina capas de atencion clasica con capas de linear-attention, e incorpora mezcladores de hiperconexion entre capas. Ademas de los expertos enrutados, mantiene expertos compartidos siempre activos y una cabeza de prediccion multi-token (MTP). La parte de vision se integra mediante un proyector de imagenes incluido en el paquete.

Esta build no reentrena el modelo: parte de los pesos BF16 del repositorio oficial (revision 849378c8...) y aplica una cuantizacion post-entrenamiento con LayerFit. El proceso de calibracion usa 1.024 muestras de 512 tokens recogidas sobre los pesos BF16 originales, capa a capa, y redondeo guiado por matriz de importancia. La tabla n-gram de 17,9 GB se cuantiza de forma affine 6-bit con grupo 32 y puede mapearse en memoria. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Entrada de imagenes (image-text-to-text) mediante proyector de vision incluido.
- Tool calling / function calling estructurado; el paquete fue validado con una llamada estructurada y el uso del resultado de la herramienta.
- Razonamiento y codigo (evaluados en el conjunto de fidelidad de texto y codigo).
- Cabeza MTP (multi-token prediction) incluida en los pesos.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac: ejecutar un modelo de vision-lenguaje de 35B en un Mac con Apple Silicon mediante oMLX, sin depender de la nube, gracias a la cuantizacion 6-bit y al soporte de offload.
- Analisis de imagenes con preguntas en lenguaje natural: el modelo acepta una imagen y responde a preguntas sobre ella (por ejemplo, identificar una forma o un objeto), util para prototipos de inspeccion visual.
- Agentes con tool calling: integrar el modelo en flujos que requieran llamadas estructuradas a funciones y uso del resultado devuelto, validado en el paquete.
- Generacion de codigo en local: usar el runner offline incluido para tareas de autocompletado y generacion de codigo con decodificacion greedy en un solo request.
- Evaluacion e investigacion de cuantizacion: comparar la fidelidad de distintas builds LayerFit (2,5, 3, 4, 5, 6 y 8 bits) frente al BF16 original usando las metricas de acuerdo top-1 y KL publicadas.
- Despliegue en Macs con memoria limitada: activar el offload de la tabla n-gram a SSD y de expertos MoE (fraccion residente configurable) para reducir el pico de memoria a costa de velocidad.
- Prototipado de pipelines multimodales: servir el modelo con oMLX como backend local para pruebas de integracion antes de migrar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente aporta metricas de fidelidad frente al modelo BF16 original:

| Test set | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo (24 ventanas) | 7.488 | 92,9% | 0,022 |
| Respuestas de chat (12 prompts) | 451 | 94,5% | 0,043 |

Ademas, se reporta que en la build hermana de 3 bits, con limite de memoria MLX de 10 GB y una fraccion residente de expertos del 25%, el pico de memoria fue de 6,8 GB sin cambios de calidad; la build de 6 bits requiere mas memoria.

## Requisitos de hardware

- Peso de los pesos: 48,7 GB en 10 shards; requiere memoria unificada de Apple Silicon suficiente para cargar el modelo completo o usar offload.
- Hardware objetivo: Apple Silicon (MLX). Probado en un M5 Max segun la model card.
- Offload para Macs pequenos: `qwen4_ple_ssd_offload: true` mantiene la tabla n-gram de 17,9 GB en SSD y `moe_expert_offload_enabled: true` con `moe_expert_offload_resident_fraction: 0.25` mantiene solo parte de los expertos en memoria; el intercambio es velocidad, no calidad.
- Despliegue: oMLX 0.8.5 (instalacion via Homebrew) o el runner offline incluido `run_qwen4.py` (decodificacion greedy, un request a la vez).
- Dependencias del runner: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0, torchvision 0.29.2.
- Nota: el soporte de Qwen4 no esta todavia en `mlx-lm` / `mlx-vlm` estandar; se requiere el runtime de oMLX 0.8.5.
- VRAM/GPU dedicada: no aplica; el modelo esta empaquetado para MLX. Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (LayerFit MLX 6-bit) | 56,8B totales / 3B activos | no disponible | safetensors MLX | Apache 2.0 | Fidelidad 92,9% / 94,5% vs BF16 |
| Qwen4-35B-A3B-LayerFit-MLX-8bit | mismo base | no disponible | safetensors MLX | Apache 2.0 | Mayor calidad, mayor tamano |
| Qwen4-35B-A3B-LayerFit-MLX-4bit | mismo base | no disponible | safetensors MLX | Apache 2.0 | Menor tamano, menor fidelidad |
| Qwen4-35B-A3B-GGUF | mismo base | no disponible | GGUF (IQ2_M a Q8_0) | Apache 2.0 | Para llama.cpp, incluye proyector de imagen |

Las builds de 2,5, 3, 4, 5 y 8 bits del mismo autor permiten ajustar el compromiso tamano/calidad. No se dispone de datos de rendimiento comparativo frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo cuantizado: no es identico al BF16 original; el acuerdo top-1 es del 92,9% en texto y codigo y del 94,5% en chat, con divergencia KL no nula.
- El soporte de Qwen4 no esta en `mlx-lm` / `mlx-vlm` estandar; depende del runtime de oMLX 0.8.5, lo que limita la portabilidad.
- El runner offline incluido usa decodificacion greedy y procesa un solo request a la vez; no es adecuado para servir cargas concurrentes.
- El offload de expertos y de la tabla n-gram reduce memoria pero penaliza la velocidad.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan datos especificos.
- Idiomas soportados y longitud de contexto: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Group ni al equipo Qwen; conviene verificar la licencia del modelo base para produccion.
- Fecha de creacion del repositorio: 4 de diciembre de 2026; actualizado el 7 de diciembre de 2026.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Build 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
