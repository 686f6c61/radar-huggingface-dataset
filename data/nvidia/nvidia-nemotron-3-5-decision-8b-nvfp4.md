# nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-NVFP4 es un modelo de decisión compacto de 8.49B parámetros desarrollado por NVIDIA, diseñado para que agentes de IA tomen decisiones rápidas y precisas (selección de modelos, herramientas, triaje de documentos, alertas o tickets) y escalen a modelos mayores solo cuando sea necesario. Se trata de un export cuantizado en precisión mixta NVFP4/FP8 del checkpoint BF16 `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`, pensado para despliegue en GPUs NVIDIA Blackwell con ejecución nativa en FP4.

El modelo emplea una arquitectura Ministral 3 dense Transformer con atención bidireccional, una longitud máxima de entrada de 131.072 tokens (128K) y devuelve decisiones estructuradas en JSON, probabilidades sí/no o puntuaciones de rúbrica. Su relevancia actual radica en que permite post-entrenar el modelo con recetas abiertas sobre flujos de trabajo propios y desplegarlo como componente de enrutamiento o gating dentro de sistemas agénticos más grandes, reduciendo el coste de invocar modelos de mayor tamaño en cada paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral 3 dense Transformer con atención bidireccional |
| Parametros totales | 8,49B (antes de cuantización) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) de entrada máxima por lectura |
| Tipos de cuantizacion | NVFP4 (139 proyecciones del decoder), FP8 (99 proyecciones), BF16 en embeddings, output head y normalización |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | OpenMDW License Agreement, versión 1.1 |
| Formato de pesos | safetensors (repo de 7,1 GB; pesos ~7,09 GB / 6,60 GiB) |

## Arquitectura y entrenamiento

El modelo se basa en un Transformer denso Ministral 3 con atención bidireccional, lo que permite que el estado y las preguntas se codifiquen conjuntamente en una sola pasada hacia adelante. La cuantización se realizó mediante destilación con conciencia de cuantización (quantization-aware distillation) de NVIDIA ModelOpt: los pesos y activaciones de 139 proyecciones del decoder usan NVFP4 y 99 proyecciones usan FP8, mientras que embeddings, output head y pesos de normalización permanecen en BF16.

El checkpoint es un export de precisión mixta del modelo base BF16, por lo que el ajuste fino debe partir del checkpoint BF16 (con la receta NeMo AutoModel Decision) y, si se necesita despliegue NVFP4, cuantizar y exportar posteriormente el modelo BF16 adaptado. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Toma de decisiones estructuradas: devuelve decisiones en JSON, probabilidades sí/no o puntuaciones de rúbrica a partir de evidencia suministrada.
- Clasificación y triaje: documentos, tickets y alertas.
- Selección de modelos y herramientas (model/tool selection) dentro de agentes.
- Revisión de acciones propuestas y gating de flujos agénticos.
- Decisión de escalado a un modelo mayor o a una persona.
- Modos de operación: modo precisión (cada pregunta se lee por separado) y modo throughput (varias preguntas sobre el mismo estado en una pasada).
- Capacidades multilingües (inglés y multilingüe).
- Post-entrenamiento abierto sobre ejemplos de flujos de trabajo propios.
- No se mencionan capacidades de visión, audio ni tool calling conversacional en la información disponible.

## Casos de uso

- Enrutamiento de modelos en un sistema agéntico: el modelo evalúa la petición y decide si debe responder un modelo pequeño o escalar a uno mayor, aprovechando sus 128K tokens de contexto para incluir el estado completo y las opciones candidatas.
- Selección de herramientas en agentes: dado el estado y el catálogo de herramientas, el modelo devuelve en JSON qué herramienta invocar, reduciendo la latencia frente a usar un LLM generalista.
- Triaje de tickets de soporte: clasifica y prioriza incidencias con puntuaciones de rúbrica, integrable en pipelines de atención al cliente para derivar solo los casos críticos.
- Revisión de acciones propuestas (guardrails): actúa como gating que valida o rechaza acciones sugeridas por otros modelos antes de ejecutarlas en producción.
- Clasificación de alertas en operaciones o seguridad: procesa alertas con contexto largo y decide si escalar a un analista humano.
- Enrutamiento de documentación: clasifica documentos extensos (hasta 128K tokens) en categorías o decide si requieren revisión humana.
- Componente de evaluación en pipelines de post-entrenamiento: sirve como modelo de decisión ajustable con recetas abiertas para evaluar salidas de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,09 GB (6,60 GiB) de pesos más el overhead de inferencia; el repo ocupa 7,1 GB.
- GPU recomendadas: NVIDIA Blackwell para ejecución nativa en FP4; el modelo está pensado para GPUs NVIDIA bajo control propio, en local o en la nube.
- No se confirma compatibilidad con GPUs consumer en la información disponible; la ejecución nativa NVFP4 requiere Blackwell.
- Opciones de despliegue: vLLM y SGLang (librería declarada: vllm).
- Latencia y throughput: no disponibles; el modo throughput permite responder varias preguntas sobre el mismo estado en una sola pasada, a costa de posible pérdida de precisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-NVFP4 | 8,49B | 128K | NVFP4/FP8/BF16 mixta | OpenMDW 1.1 | Hugging Face |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8,49B | 128K | BF16 | OpenMDW 1.1 | Hugging Face |
| Otros modelos de decisión de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modo throughput puede degradar la precisión porque el estado deja de atender a las preguntas; se recomienda comparar ambos modos en la carga de trabajo propia.
- Los límites de servicio pueden ser inferiores a la longitud máxima de entrada de 128K tokens.
- El modelo está orientado a decisiones estructuradas, no a generación de texto abierta; su uso fuera de ese ámbito no está respaldado por la documentación.
- No se dispone de información sobre sesgos, riesgo de alucinación ni evaluación de idiomas distintos del inglés.
- La licencia OpenMDW 1.1 permite uso comercial y no comercial según la model card, pero conviene revisar los términos completos del acuerdo.
- Para ajuste fino debe partirse del checkpoint BF16 y volver a cuantizar para NVFP4; no se debe ajustar directamente el checkpoint cuantizado.
- La ejecución nativa en FP4 requiere GPUs NVIDIA Blackwell; en otras GPUs el rendimiento y la compatibilidad no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- NVIDIA API Catalog: https://build.nvidia.com/nvidia/nemotron-3.5-decision-8b
- Página de desarrolladores Nemotron: https://developer.nvidia.com/nemotron
- Receta de fine-tuning NeMo AutoModel Decision: https://docs.nvidia.com/nemo/automodel/recipes-e2e-examples/nemotron-3-5-decision
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio OpenMDW: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
