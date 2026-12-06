# nokkela-ai/Qwen3.8-Flash-Next-NVFP4

## Resumen

Qwen3.8-Flash-Next-NVFP4 es la versión cuantizada en FP4 del modelo multimodal Qwen3.8-Flash-Next de Alibaba, publicada por NVIDIA mediante su toolkit Model Optimizer. El modelo original es un transformer autorregresivo con codificador visual, atención híbrida (Gated DeltaNet y Qwen Sparse Attention), mezcla de expertos (MoE), flujos residuales con compuerta y embeddings de n-gramas. Esta variante NVFP4 reduce la huella de memoria para facilitar el despliegue en sistemas de agentes, chatbots y pipelines RAG.

La relevancia de esta ficha radica en que la cuantización NVFP4 está diseñada específicamente para las arquitecturas Blackwell de NVIDIA (B200 y B300), lo que la hace poco útil en GPUs consumer. El modelo declara 125B parámetros totales con 6B activos, más 51B en embeddings de n-gramas y 4B en módulos MTP (multi-token prediction). El repositorio, de 132,7 GB, es un fork independiente de nokkela-ai sobre la publicación original de NVIDIA.

El contexto nativo alcanza 262K tokens y es extensible hasta 1.000.000, lo que lo sitúa en la liga de modelos de contexto largo con capacidades de visión y vídeo. La licencia es la NVIDIA Open Model License, con la Qwen Community License 1.0 como término adicional del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con atencion hibrida (Gated DeltaNet y Qwen Sparse Attention), MoE, flujos residuales con compuerta y embeddings de n-gramas (`Qwen4ExpForConditionalGeneration`) |
| Parametros totales | 125B en el modelo base (179.999.981.459 en safetensors del repo, incluyendo embeddings) |
| Parametros activos | 6B (MoE), mas 51B de embeddings de n-gramas y 4B de MTP |
| Longitud de contexto | 262K tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | NVFP4 (4 bits en formato NVIDIA), con baseline FP8 de referencia |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License, con Qwen Community License 1.0 adicional |
| Formato de pesos | safetensors (cuantizado con Model Optimizer) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next combina atención híbrida: capas con Gated DeltaNet (atención lineal con estado recurrente) y capas con Qwen Sparse Attention, lo que reduce el coste computacional en contextos largos frente a atención densa. Sobre esta columna vertebral se añade una mezcla de expertos con 6B parámetros activos de un total de 125B, embeddings de n-gramas de 51B y módulos de predicción multi-token (MTP) de 4B que aceleran la decodificación especulativa. El codificador visual permite entrada de texto, imagen (RGB) y vídeo (MP4/WebM).

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La cuantización NVFP4 se realizó con NVIDIA Model Optimizer v0.46.0 sobre Transformers v5.16.0 o superior, y el modelo está pensado para ejecutarse en vLLM sobre hardware Blackwell. La model card indica que el benchmark se ejecutó con `temperature=1.0`, `top_p=0.95`, `max_new_tokens=131072` y `reasoning_effort=xhigh`.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de razonamiento configurable (`reasoning_effort`).
- Comprensión de imagen y vídeo como entrada, con salida exclusivamente textual.
- Razonamiento científico y matemático (evaluado en GPQA Diamond, HLE y SciCode).
- Generación de código y uso de terminal (Terminal-Bench 2.1, SciCode).
- Soporte de tool calling y function calling implícito en su uso para agentes (la model card menciona sistemas de agentes como caso de uso principal).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Contexto largo de hasta 262K tokens nativos y 1M extensible, adecuado para RAG y documentos extensos.
- Seguimiento de instrucciones evaluado en IFBench.
- Decodificación especulativa mediante módulos MTP.

## Casos de uso

- Sistemas de agentes autónomos: el modelo está pensado para integrarse en arquitecturas de agentes con tool calling y razonamiento multi-paso, aprovechando el modo `reasoning_effort` y los 6B parámetros activos para mantener latencia baja en cada paso.
- Atención al cliente automatizada: con 262K tokens de contexto nativo puede gestionar conversaciones multi-turno con historial extenso y documentación adjunta sin truncar.
- RAG sobre corpus documentales grandes: la ventana de 1M tokens extensible permite inyectar múltiples documentos completos y reducir la dependencia de recuperación fragmentada.
- Análisis de documentos con imágenes y vídeo: al aceptar RGB y MP4/WebM, puede procesar informes escaneados, capturas de pantalla o grabaciones para extraer información textual.
- Asistentes de código en producción: los resultados en Terminal-Bench 2.1 y SciCode indican capacidad para tareas de terminal y generación de código científico, integrable en pipelines de CI/CD mediante tool calling.
- Evaluación de razonamiento científico: útil en investigación para tareas de GPQA y HLE, con la ventaja de un contexto largo para concatenar material de referencia.
- Despliegue en clústeres Blackwell: al estar cuantizado en NVFP4 y validado en B200/B300, encaja en infraestructuras que ya operan con estas GPUs y buscan reducir VRAM frente a FP8.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando NVFP4 frente al baseline FP8 de Qwen3.8-Flash-Next:

| Benchmark | FP8 | NVFP4 |
|---|---|---|
| GPQA Diamond | 92.0 | 91.5 |
| HLE | 34.7 | 35.4 |
| τ²-Bench Telecom | 90.8 | 90.1 |
| MMMU Pro | 77.1 | 78.3 |
| SciCode | 16.3 | 18.8 |
| AA-LCR | 71.9 | 74.1 |
| IFBench | 80.5 | 81.0 |
| Omniscience | 28.1 | 27.6 |
| Terminal-Bench 2.1 | 83.3 | 82.9 |

La degradación por cuantización es mínima: las diferencias no superan 2,5 puntos en ningún benchmark, y en varios casos (HLE, MMMU Pro, SciCode, AA-LCR, IFBench) NVFP4 supera ligeramente a FP8. No se han publicado comparaciones con otros modelos de la misma categoría en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 132,7 GB en safetensors; en NVFP4 se requiere al menos esa cantidad más overhead de activaciones y caché KV, por lo que en la práctica se necesitan múltiples GPUs.
- GPUs compatibles declaradas: NVIDIA Blackwell B200 y B300 exclusivamente. No hay soporte indicado para arquitecturas anteriores (Hopper, Ada) ni consumer.
- No cabe en GPUs consumer (RTX 4090, 5090, etc.) por tamaño y por requisito de microarquitectura Blackwell.
- Motor de inferencia soportado: vLLM. Requiere Transformers v5.16.0 o superior para soporte de Qwen4-Exp.
- Sistema operativo: Linux.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-NVFP4 (esta ficha) | 125B totales / 6B activos | 262K (1M extensible) | NVFP4 | NVIDIA Open Model License + Qwen Community License 1.0 | Hugging Face (fork nokkela-ai y original NVIDIA) |
| Qwen3.8-Flash-Next (FP8) | 125B totales / 6B activos | 262K (1M extensible) | FP8 | Qwen Community License 1.0 | Hugging Face (Qwen) |
| Qwen3.8-Flash-Next (base) | 125B totales / 6B activos | 262K (1M extensible) | BF16/FP16 (no especificado) | Qwen Community License 1.0 | Hugging Face (Qwen) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Restricción de hardware severa: solo funciona en NVIDIA Blackwell B200 y B300; no es desplegable en GPUs anteriores ni consumer.
- Licencia dual: se aplican simultáneamente la NVIDIA Open Model License y la Qwen Community License 1.0, lo que exige revisar ambas para uso comercial.
- Es un fork independiente de nokkela-ai; la autoría técnica y el soporte corresponden a NVIDIA y Alibaba, no al publicador del fork.
- Riesgo de alucinación inherente a los modelos generativos, agravado en tareas de razonamiento científico (HLE en torno a 35 puntos) y código científico (SciCode por debajo de 19).
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe sin evaluación propia.
- La model card advierte de que la integración en sistemas productivos requiere pruebas específicas del caso de uso siguiendo la metodología V-model.
- El rendimiento en benchmarks se midió con `max_new_tokens=131072` y `reasoning_effort=xhigh`, configuración que puede no reflejar escenarios de producción con menor presupuesto de cómputo.
- Sin datos de latencia ni throughput publicados, lo que dificulta la planificación de capacidad.

## Enlaces

- Repositorio del fork: https://huggingface.co/nokkela-ai/Qwen3.8-Flash-Next-NVFP4
- Modelo original NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Baseline FP8: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Licencia Qwen Community License 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Transformers v5.16.0: https://github.com/huggingface/transformers/releases/tag/v5.16.0
