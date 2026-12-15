# parasite6/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4-GGUF

## Resumen

NVIDIA Nemotron 3.5 Decision 8B es un modelo de decisión compacto de 8.490 millones de parámetros desarrollado por NVIDIA Corporation, diseñado para que agentes de IA tomen decisiones rápidas y precisas (selección de herramientas, triaje, enrutado, evaluación de acciones propuestas) sin necesidad de invocar modelos de mayor tamaño. Se basa en una arquitectura Ministral 3, un transformer denso con atención bidireccional, y se distribuye en una versión cuantizada mixta NVFP4/FP8 generada con NVIDIA Model Optimizer (ModelOpt).

El repositorio reseñado aquí, `parasite6/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4-GGUF`, es una conversión a formato GGUF realizada con llama.cpp (build b13335) del checkpoint oficial `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4`. No es un fine-tune ni una nueva cuantización, sino un empaquetado alternativo para poder ejecutar el modelo con herramientas basadas en GGUF. El modelo base sin cuantizar es `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`.

Su relevancia radica en su especialización: en lugar de generar texto libre, el modelo lee evidencia suministrada (estado, instrucciones, opciones candidatas) y devuelve decisiones estructuradas en JSON, probabilidades sí/no o puntuaciones de rúbrica, con una ventana de entrada de 131.072 tokens y una sola pasada forward por lectura. Está publicado bajo licencia OpenMDW 1.1 y NVIDIA lo declara listo para uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral 3, transformer denso con atención bidireccional |
| Parametros totales | 8.489.554.396 (8,49 B) antes de cuantización |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) de entrada máxima por lectura; los límites de servicio pueden ser menores |
| Tipos de cuantizacion | NVFP4 (139 proyecciones del decoder) + FP8 (99 proyecciones) + BF16 en embeddings, cabeza de salida y normalización; este repo: GGUF convertido desde NVFP4 |
| Idiomas soportados | Inglés (`en`) y multilingüe |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | GGUF (repositorio); safetensors/PyTorch en el checkpoint oficial NVIDIA |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Ministral 3 de tipo transformer denso con atención bidireccional, orientada a tareas de lectura y decisión en una única pasada forward: cada pregunta o lectura recibe su propia pasada por defecto. Los pesos se exportan en precisión mixta mediante cuantización con conciencia de destilación (quantization-aware distillation) de NVIDIA ModelOpt: 139 proyecciones del decoder en NVFP4, 99 en FP8, y embeddings, cabeza de salida y pesos de normalización en BF16. El checkpoint NVFP4 del que deriva este GGUF parte del modelo BF16 oficial.

No se dispone en la información proporcionada de datos sobre volumen de tokens de entrenamiento, composición del dataset ni del uso de RLHF, DPO u otras técnicas de alineación. La model card indica que el modelo es post-entrenable y remite a la receta NeMo AutoModel Decision fine-tuning para adaptarlo a flujos de trabajo propios; el proceso recomendado es partir del BF16, ajustar y después cuantizar a NVFP4 si se necesita despliegue en ese formato. La conversión a GGUF se realizó con llama.cpp build b13335.

## Capacidades

- Toma de decisiones estructuradas: devuelve decisiones en JSON, probabilidades sí/no o puntuaciones de rúbrica a partir de evidencia textual o JSON.
- Clasificación y triaje de documentos, tickets y alertas.
- Selección de modelos y herramientas dentro de un agente, y enrutado condicional (gating).
- Revisión de acciones propuestas y decisión de escalado a un modelo mayor o a una persona.
- Salida estructurada compatible con endpoints y con integración en pipelines de agentes.
- Procesamiento de entradas largas: hasta 131.072 tokens por lectura, incluyendo estado, instrucciones, opciones candidatas y tokens de plantilla.
- Capacidades multilingües según los metadatos del repositorio (idiomas declarados: inglés y multilingüe).
- No se documenta en la información disponible soporte de tool calling nativo, razonamiento multi-paso, visión, audio ni modo de pensamiento con etiquetas think.

## Casos de uso

- Triaje de tickets de soporte: el modelo lee el ticket completo más el estado del sistema y devuelve una categoría y prioridad en JSON, aprovechando la ventana de 128K para incluir historial largo sin truncar.
- Enrutado de consultas en un sistema multi-agente: dada la pregunta del usuario y la lista de modelos o herramientas disponibles, devuelve la opción más adecuada, reduciendo el coste frente a invocar un modelo mayor solo para decidir.
- Revisión de acciones propuestas por un agente: antes de ejecutar una acción (envío de correo, cambio en base de datos), el modelo evalúa la propuesta contra políticas y devuelve aprobación o rechazo con probabilidad.
- Decisión de escalado: en un pipeline de atención, el modelo determina si una conversación debe escalarse a un modelo más grande o a un operador humano, con salida booleana y puntuación de confianza.
- Clasificación de alertas de seguridad o monitorización: procesa alertas con contexto extenso (logs, estado) y las etiqueta con severidad y categoría para alimentar sistemas de respuesta.
- Puntuación con rúbricas en evaluación de agentes: dadas una respuesta candidata y una rúbrica, devuelve puntuaciones estructuradas utilizables como señal de calidad en pipelines de evaluación automática.
- Filtro previo en pipelines de generación: descarta o acepta peticiones antes de llegar a modelos generativos caros, con una sola pasada forward por lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Peso del checkpoint NVFP4 oficial: aproximadamente 7,09 GB (6,60 GiB) más sobrecarga de inferencia; el repositorio GGUF ocupa 7,1 GB.
- GPU recomendadas por NVIDIA: Blackwell para ejecución nativa FP4 (NVFP4). El checkpoint GGUF puede ejecutarse con llama.cpp en GPUs compatibles con GGUF, aunque el rendimiento no está documentado.
- No se confirma en la información disponible si cabe en GPUs de consumo; por tamaño de pesos (≈7 GB) sería viable en GPUs con 8-12 GB de VRAM en formatos GGUF, pero no hay datos oficiales al respecto.
- Opciones de despliegue documentadas: vLLM y SGLang para el checkpoint NVFP4 oficial; llama.cpp para este GGUF (conversión realizada con build b13335). No se mencionan Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que el modelo está optimizado para decisiones rápidas con una pasada forward por lectura, pero sin cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el propio ecosistema ofrece el checkpoint BF16 (`nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`) como alternativa de mayor precisión para fine-tuning e inferencia en Transformers, y el NVFP4 oficial (`nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4`) como versión optimizada para Blackwell.

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Nemotron 3.5 Decision 8B NVFP4 GGUF (este repo) | 8,49 B | 131.072 | GGUF | OpenMDW 1.1 |
| Nemotron 3.5 Decision 8B NVFP4 (oficial) | 8,49 B | 131.072 | NVFP4/FP8/BF16 | OpenMDW 1.1 |
| Nemotron 3.5 Decision 8B BF16 (oficial) | 8,49 B | 131.072 | BF16 | OpenMDW 1.1 |

## Limitaciones y advertencias

- Es un modelo de decisión especializado, no un modelo generativo general: no está pensado para redactar texto libre ni para conversación abierta.
- Los resultados de benchmarks no están publicados en la información disponible; la idoneidad para un flujo concreto debe evaluarse empíricamente con datos propios.
- La cuantización NVFP4/FP8 puede introducir degradación de precisión frente al BF16; para fine-tuning se recomienda partir del checkpoint BF16.
- La ejecución nativa FP4 requiere GPUs Blackwell; en otras GPUs el comportamiento del GGUF no está documentado oficialmente.
- El límite de 128K tokens es de entrada por lectura; los límites reales de servicio pueden ser inferiores.
- Riesgo de sesgos y alucinación: no hay información publicada sobre evaluación de sesgos ni tasas de error; en decisiones críticas conviene combinar con verificación externa.
- Licencia OpenMDW 1.1: NVIDIA declara el modelo listo para uso comercial y no comercial, pero deben revisarse los términos completos de la licencia antes de su adopción.
- Este repositorio es una conversión de terceros (autor `parasite6`, 0 descargas y 0 likes en el momento de la consulta); para producción conviene contrastar con el checkpoint oficial de NVIDIA.

## Enlaces

- Repositorio GGUF: https://huggingface.co/parasite6/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4-GGUF
- Checkpoint oficial NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4
- Checkpoint oficial BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- NVIDIA API Catalog: https://build.nvidia.com/nvidia/nemotron-3.5-decision-8b
- Página de desarrolladores Nemotron: https://developer.nvidia.com/nemotron
- Receta de fine-tuning NeMo AutoModel Decision: https://docs.nvidia.com/nemo/automodel/recipes-e2e-examples/nemotron-3-5-decision
- Licencia OpenMDW 1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
