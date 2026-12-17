# Pegasus881/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-NVFP4 es un checkpoint cuantizado del modelo de decisión Nemotron 3.5 Decision 8B de NVIDIA, exportado por el usuario Pegasus881 mediante ModelOpt. Se trata de un transformer denso de arquitectura Ministral 3 con atención bidireccional, diseñado específicamente para tomar decisiones estructuradas dentro de flujos de agentes: selección de herramientas y modelos, revisión de acciones propuestas, triaje de documentos, tickets y alertas, o determinación de cuándo escalar a un modelo mayor o a una persona.

El modelo recibe texto o JSON como entrada y devuelve decisiones JSON estructuradas, probabilidades sí/no o puntuaciones de rúbrica. Su innovación principal es el rol: no es un modelo generativo generalista, sino un componente de decisión rápido que permite reservar los modelos grandes para los pasos que realmente los requieren. La ventana de contexto alcanza 131.072 tokens por lectura, cubriendo estado, instrucciones, opciones candidatas y tokens de plantilla.

La versión NVFP4 es una exportación de precisión mixta del checkpoint BF16: 139 proyecciones del decoder en NVFP4 (4 bits) y 99 en FP8, con embeddings, cabeza de salida y normalizaciones en BF16. Ocupa aproximadamente 7,09 GB (6,60 GiB) de pesos, lo que permite desplegarlo en GPUs NVIDIA Blackwell con ejecución nativa FP4. Está publicado con licencia OpenMDW 1.1 y es apto para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral 3 dense Transformer con atención bidireccional |
| Parametros totales | 8,49B antes de cuantización |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) por lectura; los límites de serving pueden ser menores |
| Tipos de cuantizacion | NVFP4 (4 bits) y FP8 en proyecciones del decoder; BF16 en embeddings, cabeza de salida y normalizaciones |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (librería vLLM; compatible con SGLang) |

## Arquitectura y entrenamiento

El modelo es un transformer denso basado en Ministral 3 con atención bidireccional. A diferencia de los modelos causales habituales, cada pregunta se procesa en su propia lectura ("read") mediante un único forward pass, lo que permite evaluar el estado y las opciones candidatas de forma conjunta. Existe además un modo de throughput que responde varias preguntas sobre el mismo estado en una sola pasada, aunque el propio autor advierte que en ese modo el estado deja de atender a las preguntas y la precisión puede degradarse según la tarea.

La cuantización se realizó con NVIDIA Model Optimizer (ModelOpt) mediante destilación con conciencia de cuantización (quantization-aware distillation). Las 139 proyecciones del decoder usan NVFP4 y 99 usan FP8; los embeddings, la cabeza de salida y las normalizaciones se mantienen en BF16. El modelo parte del checkpoint BF16 de NVIDIA (`nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`), y la model card recomienda partir de ese BF16 para fine-tuning con la receta NeMo AutoModel Decision y exportar después a NVFP4 si se necesita despliegue cuantizado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Toma de decisiones estructuradas: devuelve decisiones en JSON, probabilidades sí/no o puntuaciones de rúbrica a partir de evidencia suministrada.
- Clasificación y triaje: clasificación de documentos, tickets y alertas.
- Selección de modelos y herramientas dentro de pipelines de agentes.
- Revisión de acciones propuestas y gating (control de paso) en flujos multi-paso.
- Decisión de escalado: determinar cuándo derivar a un modelo mayor o a una persona.
- Entrada de texto o JSON y salida estructurada JSON.
- Ventana de contexto de 131.072 tokens por lectura, que cubre estado, instrucciones, opciones candidatas y tokens de plantilla.
- Soporte multilingüe (inglés y multilingüe según los metadatos).
- Modos de operación: modo precisión (por defecto, una lectura por pregunta) y modo throughput (varias preguntas sobre el mismo estado en una pasada).
- Post-entrenamiento abierto: recetas públicas para adaptar el modelo a flujos de trabajo propios.
- No se mencionan capacidades de visión, audio, tool calling generativo ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Triaje de tickets de soporte: el modelo clasifica y prioriza tickets entrantes devolviendo decisiones JSON estructuradas, aprovechando la ventana de 128K para incluir el historial completo del ticket y las reglas de negocio en una sola lectura.
- Enrutado de modelos en sistemas de agentes: actúa como gatekeeper que decide si una consulta requiere un modelo grande o puede resolverse con uno pequeño, reduciendo coste y latencia en pipelines multi-modelo.
- Selección de herramientas (tool selection): dado el estado de la conversación y el catálogo de herramientas disponibles, devuelve qué herramienta invocar o si no debe invocarse ninguna, con probabilidades sí/no accionables.
- Revisión de acciones propuestas: antes de ejecutar una acción generada por un agente (por ejemplo, un cambio en producción o un envío de correo), el modelo evalúa la acción contra políticas y devuelve una puntuación de rúbrica o una decisión de aprobar/rechazar.
- Triaje de alertas de seguridad o monitorización: clasifica alertas entrantes por severidad y decide cuáles escalar a un analista humano, usando el modo throughput para evaluar varias alertas sobre el mismo estado en una pasada.
- Gating en flujos de escalado humano: decide cuándo una conversación de atención al cliente debe derivarse a un agente humano, con umbrales calibrados sobre las probabilidades devueltas.
- Clasificación documental a gran escala: procesa documentos largos (hasta 128K tokens) y devuelve etiquetas estructuradas, adecuado para volúmenes altos gracias a su tamaño compacto y cuantización NVFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,09 GB (6,60 GiB) de pesos, más el overhead de inferencia (KV cache y buffers de activación).
- GPU recomendadas: NVIDIA Blackwell para ejecución nativa FP4 (requisito indicado en la model card para el formato NVFP4).
- Compatibilidad con GPU consumer: no disponible en la información proporcionada; la model card solo menciona GPUs NVIDIA Blackwell con memoria suficiente para pesos y carga de inferencia.
- Opciones de despliegue: vLLM y SGLang (ambos etiquetados en el repositorio y con instrucciones de serving en la model card).
- Latencia y throughput: no disponibles. La model card menciona dos modos (precisión y throughput) y un único forward pass por lectura, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-NVFP4 (este) | 8,49B | 131.072 tokens | NVFP4 + FP8 + BF16 | OpenMDW 1.1 | Hugging Face (Pegasus881) |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8,49B | 131.072 tokens | BF16 | OpenMDW 1.1 | Hugging Face (nvidia) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo identificado en la información disponible es el checkpoint BF16 del que deriva este modelo, con los mismos parámetros y contexto pero sin cuantización. No se dispone de datos de otros modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- El modo throughput puede degradar la precisión: al codificar el estado una sola vez, el estado deja de atender a las preguntas; la model card recomienda comparar ambos modos en la carga de trabajo propia.
- Requiere GPU NVIDIA Blackwell para la ejecución nativa FP4; en hardware anterior el despliegue NVFP4 no es el camino previsto.
- Los límites de contexto en serving pueden ser inferiores a los 131.072 tokens nominales.
- Para fine-tuning se recomienda partir del checkpoint BF16 y re-cuantizar después; el checkpoint NVFP4 no es el punto de partida previsto para adaptación.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible, pero al ser un modelo de decisión sus salidas deben calibrarse y evaluarse sobre la carga de trabajo propia antes de usarse en producción.
- Restricciones de licencia: OpenMDW 1.1 permite uso comercial y no comercial según la model card, pero conviene revisar los términos completos de la licencia.
- Es un modelo especializado en decisiones estructuradas, no un modelo generativo generalista; no debe esperarse de él generación de texto libre de alta calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y está publicado por un usuario tercero (Pegasus881), no por la cuenta oficial de NVIDIA; conviene verificar la integridad del checkpoint frente al original de NVIDIA.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/Pegasus881/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Checkpoint NVFP4 oficial de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4
- NVIDIA API Catalog: https://build.nvidia.com/nvidia/nemotron-3.5-decision-8b
- Página de desarrolladores Nemotron: https://developer.nvidia.com/nemotron
- Receta de fine-tuning NeMo AutoModel Decision: https://docs.nvidia.com/nemo/automodel/recipes-e2e-examples/nemotron-3-5-decision
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia OpenMDW 1.1 en GitHub: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
