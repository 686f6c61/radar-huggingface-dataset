# thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T1

## Resumen

Swift-Qwen4-35B-A3B-WSQ-T1 es una cuantización de tipo WSQ (tier T1) del modelo ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario thelogicalgate. Se trata de un modelo de generación de texto basado en una arquitectura MoE (mixture of experts) de la familia Qwen4, optimizado específicamente para ejecutarse en Macs con Apple Silicon mediante la librería MLX y el servidor MLX-Serve. El objetivo del autor es reducir el peso en disco y la RAM activa del modelo base para que quepa en equipos de consumo con 24 GB de memoria unificada, manteniendo una calidad cercana a la cuantización de 8 bits.

La particularidad principal es el esquema de cuantización WSQ, que combina capas densas en 8 bits (grupo 64), embeddings, routers y normas en BF16 exactos, y una compresión agresiva de los 120 bancos de expertos MoE enrutados a 2,65 bits. El resultado es un tronco efectivo de 3,59 bits por peso y un tamaño en disco de 28,6 GB, con un consumo de RAM activa estimado de 18,7 GiB a 64K de contexto. Incluye además una cabeza de borrador MTP nativa para decodificación especulativa exacta en MLX-Serve.

El modelo es relevante para desarrolladores que quieran ejecutar un MoE de gran tamaño en hardware Apple sin recurrir a servidores o GPUs dedicadas, a costa de depender de un plugin nativo cerrado (wsq.dylib) que debe instalarse manualmente. La licencia es Apache-2.0, aunque la model card advierte de que el plugin es un binario precompilado de código cerrado que se ejecuta en proceso con MLX-Serve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención densa, GDN y expertos enrutados; incluye cabeza MTP nativa |
| Parametros totales | 6.829.705.243 (según safetensors); el nombre comercial indica 35B-A3B del modelo base |
| Parametros activos | No disponible con precisión; el nombre A3B sugiere ~3B activos, pero no se confirma en la información |
| Longitud de contexto | 64K (medido en RAM activa); no se especifica máximo oficial |
| Tipos de cuantizacion | WSQ-T1: MoE expertos a 2,65 bits, densas/atención/MTP a 8 bits g64, embeddings/routers/normas BF16, n-gram table 4 bits g32; tronco efectivo 3,59 bpw |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), requiere plugin wsq.dylib para decodificar los bancos MoE |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas qwen4_moe y la mención a capas densas de atención, GDN (probablemente gated delta network o similar), expertos compartidos y 120 bancos de expertos MoE enrutados. El modelo base es ukisai/Swift-Qwen4-35B-A3B, de tipo text-only (language_model_only: true), pero no se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento.

La innovación técnica destacable de esta publicación no está en el entrenamiento sino en la cuantización: el esquema WSQ mantiene en alta precisión las capas sensibles (atención densa, GDN, expertos compartidos, lm_head y la cabeza MTP de borrador) y comprime solo los expertos enrutados. Además, incorpora una tabla n-gram de 4 bits (12,8 GB) mapeada en CPU bajo demanda, que por defecto no consume VRAM de GPU salvo que se active la opción de PLE en GPU. La cabeza MTP nativa permite decodificación especulativa exacta en MLX-Serve.

## Capacidades

- Generación de texto autoregresiva en modo texto únicamente (el modelo base es text-only).
- Razonamiento y conversación multi-turno, con ventana de contexto de hasta 64K tokens según las mediciones del autor.
- Generación de código, mencionada explícitamente en las pruebas de throughput con GPU PLE (204–243 tok/s en código).
- Decodificación especulativa mediante cabeza MTP nativa incluida en el paquete.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles; los idiomas no se especifican.
- Capacidades especiales: modo thinking, visión o audio no disponibles en la información.

## Casos de uso

- Asistente de código en local para Mac: el modelo puede generar y completar código con un throughput medido de 204–243 tok/s en un M5 Max con GPU PLE, lo que lo hace adecuado para autocompletado interactivo en editores sobre Apple Silicon.
- Chat multi-turno con contexto largo: gracias a los 64K tokens de contexto y 18,7 GiB de RAM activa, puede mantener conversaciones extensas con documentos largos en un Mac de 24 GB.
- Procesamiento por lotes de texto en estación de trabajo Apple: con 2.861 t/s de prefill a 16K, es viable para tareas de resumen o extracción sobre lotes de documentos sin GPU dedicada.
- Prototipado de aplicaciones LLM en MLX: al estar empaquetado para MLX-Serve, sirve para probar integraciones con la API de MLX-Serve antes de desplegar en hardware mayor.
- Análisis de documentación técnica y generación de informes: el contexto de 64K permite ingerir manuales o especificaciones completas y producir resúmenes estructurados.
- Evaluación de esquemas de cuantización: útil para investigadores que quieran comparar la calidad retenida (98,9% frente a MLX 8-bit en 376 ítems) y el rendimiento de WSQ-T1 frente a T0 y T2 en el mismo hardware.
- Despliegue de un MoE de gran tamaño en equipos de 24 GB: permite ejecutar un modelo de la familia Qwen4 en Macs que no podrían cargar la versión de 8 bits, a costa de instalar el plugin nativo.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información son mediciones del autor sobre hardware Apple Silicon, no benchmarks académicos estándar:

| Metrica | Valor |
|---|---|
| Calidad retenida (376 ítems, vs MLX 8-bit) | 98,9% (-1,0 pp) |
| Decodificación 1 slot (M5 Max 40-GPU, CPU-PLE) | 154 tok/s |
| Decodificación con código y GPU PLE | 204–243 tok/s |
| Prefill a 16K | 2.861 t/s |
| RAM activa a 64K de contexto | 18,7 GiB (GPU) + tabla n-gram en CPU |
| Tamano en disco | 28,6 GB (15,8 GB tronco GPU + 12,8 GB tabla n-gram 4-bit) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM activa estimada: 18,7 GiB de GPU a 64K de contexto para el tier T1; la tabla n-gram de 12,8 GB se mapea en CPU por defecto (0 VRAM adicional salvo que se active GPU PLE).
- Hardware recomendado por el autor: Macs de 24 GB de memoria unificada (punto óptimo calidad/RAM); también cabe en 32 GB o más.
- No está pensado para GPUs NVIDIA ni para CUDA; requiere Apple Silicon y MLX.
- Despliegue: MLX-Serve v26.12.2 en macOS arm64, con el plugin nativo wsq.dylib instalado y habilitado en Ajustes → Plugins.
- Alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato WSQ; el paquete está atado a MLX-Serve.
- Latencia y throughput: 154 tok/s en decodificación de 1 slot (CPU-PLE), 204–243 tok/s con GPU PLE en código, 2.861 t/s de prefill a 16K, medidos en un M5 Max de 40 GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs MLX 8-bit | RAM activa @ 64K | Disco | Licencia |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-WSQ-T1 (este) | 6,83B en safetensors (nombre 35B-A3B) | 64K | 98,9% | 18,7 GiB | 28,6 GB | Apache-2.0 |
| Swift-Qwen4-35B-A3B-WSQ-T2 | Igual | 64K | 100,1% | 19,5 GiB | 30,6 GB | Apache-2.0 |
| Swift-Qwen4-35B-A3B-WSQ-T0 | Igual | 64K | 98,9% | 15,4 GiB | 26,5 GB | Apache-2.0 |
| ukisai/Swift-Qwen4-35B-A3B (base) | No disponible | No disponible | Referencia (sin cuantizar) | No disponible | No disponible | Apache-2.0 |

No se dispone de datos de otros modelos comparables fuera de la familia WSQ en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de un plugin de código cerrado: wsq.dylib es un binario nativo precompilado que se ejecuta en proceso con MLX-Serve bajo los permisos del usuario; el autor recomienda verificar SHA-256, bibliotecas enlazadas y símbolos importados antes de habilitarlo, y advierte de que se instala bajo propio riesgo.
- Sin el plugin habilitado, MLX-Serve no puede decodificar los bancos de expertos WSQ y el modelo no carga.
- Solo funciona en macOS arm64 con MLX-Serve v26.12.2; no hay soporte para CUDA, ROCm ni otras plataformas.
- El modelo base es text-only; no hay capacidades de visión, audio ni otras modalidades.
- Idiomas soportados no especificados; no se puede garantizar calidad multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser una cuantización de un modelo base sin datos de alineamiento publicados, no se pueden evaluar.
- La calidad retenida del 98,9% se midió sobre 376 ítems, una muestra limitada que no cubre todos los dominios.
- El nombre comercial indica 35B-A3B, pero el recuento real de safetensors es de 6,83B parámetros; conviene verificar la correspondencia antes de asumir el tamaño del modelo base.
- La licencia Apache-2.0 cubre los pesos, pero no aclara la situación del plugin cerrado, que puede tener sus propias restricciones.
- No se han publicado benchmarks estándar, por lo que la comparación con otros modelos de la misma categoría es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T1
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Repositorio del plugin wsq-mlx-serve: https://github.com/thelogicalgate/wsq-mlx-serve
- Release del plugin v1.0.0-mlx-serve-26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.0-mlx-serve-26.12.2
- Guía de instalación para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Variante T0: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T0
- Variante T2: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T2
- Verificación VirusTotal del binario: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
