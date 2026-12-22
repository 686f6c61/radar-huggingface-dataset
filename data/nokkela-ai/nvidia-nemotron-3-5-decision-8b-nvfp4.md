# nokkela-ai/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-NVFP4 es un checkpoint cuantizado en precisión mixta del modelo de decisión NVIDIA Nemotron 3.5 Decision 8B, publicado por NVIDIA y redistribuido en Hugging Face por el usuario nokkela-ai. Se trata de un transformer denso de arquitectura Ministral 3 con atención bidireccional, orientado específicamente a tareas de decisión: clasificación, enrutado de modelos y herramientas, revisión de acciones propuestas, triaje de documentos y alertas, y evaluación mediante rúbricas o probabilidades sí/no.

Su relevancia actual radica en el enfoque: en lugar de competir como modelo generativo generalista, actúa como componente especializado dentro de sistemas de agentes, resolviendo con un único forward pass las decisiones que no requieren un modelo grande y reservando los modelos de mayor tamaño para los pasos que realmente lo necesitan. El checkpoint emplea cuantización NVFP4 (4 bits en coma flotante) y FP8 generada con NVIDIA ModelOpt, con embeddings, cabeza de salida y normalizaciones en BF16, lo que reduce el peso a aproximadamente 7,09 GB (6,60 GiB) y permite ejecución nativa en GPUs NVIDIA Blackwell.

El modelo soporta hasta 131.072 tokens de entrada (128K) por lectura, admite entradas de texto o JSON y devuelve decisiones JSON estructuradas, y se distribuye bajo licencia OpenMDW 1.1 con uso comercial permitido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral 3, transformer denso con atención bidireccional |
| Parametros totales | 8,49B (antes de cuantización) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) de entrada por lectura; los límites de serving pueden ser menores |
| Tipos de cuantizacion | Mixta: NVFP4 (pesos y activaciones en 139 proyecciones del decoder), FP8 (99 proyecciones), BF16 (embeddings, cabeza de salida y normalizaciones). Generada con ModelOpt mediante destilación con conciencia de cuantización |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (librería declarada: vllm) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Ministral 3, un transformer denso con atención bidireccional, lo que resulta adecuado para tareas de clasificación y decisión donde la representación debe atender conjuntamente al estado, las instrucciones y las opciones candidatas. El checkpoint base BF16 fue post-entrenado por NVIDIA como modelo de decisión; sobre él se aplicó una destilación con conciencia de cuantización mediante NVIDIA ModelOpt, que asigna NVFP4 a 139 proyecciones del decoder y FP8 a 99, manteniendo en BF16 los embeddings, la cabeza de salida y los pesos de normalización.

Una innovación operativa destacable es la doble disposición de atención: en modo precisión (por defecto) cada pregunta se procesa en su propia lectura, mientras que en modo rendimiento varias preguntas sobre el mismo estado se responden en un único forward pass, codificando el estado una sola vez. En este segundo modo el estado deja de atender a las preguntas, por lo que las predicciones pueden variar y la precisión puede degradarse según la tarea. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación y decisión estructurada: devuelve elecciones, probabilidades sí/no o puntuaciones de rúbrica en JSON que un agente puede consumir directamente.
- Enrutado de modelos y herramientas: selección de qué modelo o tool invocar en cada paso de un flujo agente.
- Revisión de acciones propuestas y gating: validación previa de acciones antes de ejecutarlas.
- Triaje de documentos, tickets y alertas, con decisión de escalado a un modelo mayor o a una persona.
- Entrada multimodal de formato: acepta texto o JSON como entrada, con hasta 128K tokens por lectura.
- Soporte multilingüe además del inglés.
- Inferencia en un único forward pass por lectura, con modo rendimiento para múltiples preguntas sobre el mismo estado.
- No se documenta soporte de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Enrutado de herramientas en agentes: el modelo recibe el estado de la conversación y la lista de herramientas disponibles en JSON y devuelve qué herramienta invocar; su ventana de 128K permite incluir historial extenso y descripciones detalladas de herramientas sin truncar.
- Triaje de tickets de soporte: clasifica cada ticket en categorías y decide si escala a un humano o a un modelo mayor, con probabilidades sí/no que permiten fijar umbrales de confianza en producción.
- Revisión previa de acciones (gating): antes de que un agente ejecute una acción sensible (envío de correo, modificación de datos), el modelo evalúa la acción propuesta contra políticas y devuelve una decisión estructurada.
- Selección de modelo en pipelines multi-modelo: decide si una consulta puede resolverse con un modelo pequeño o requiere uno grande, reduciendo coste y latencia en sistemas con varios modelos desplegados.
- Clasificación de alertas de seguridad o monitorización: procesa alertas con contexto largo (logs, fragmentos de eventos) y devuelve severidad y acción recomendada en JSON.
- Evaluación con rúbricas: puntúa respuestas o documentos según criterios definidos en la instrucción, útil en pipelines de evaluación automática de calidad.
- Moderación y filtrado de contenido: clasificación binaria o multicategoría con probabilidades, integrable como paso previo a la generación en un pipeline de atención al cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso del checkpoint: aproximadamente 7,09 GB (6,60 GiB), más el overhead de inferencia.
- Ejecución nativa NVFP4: requiere GPUs NVIDIA Blackwell; el autor indica despliegue en Blackwell para ejecución nativa de 4 bits en coma flotante.
- No se documenta compatibilidad con GPUs consumer (RTX 4090 u otras) ni con cuantizaciones GGUF para llama.cpp u Ollama.
- Opciones de despliegue documentadas: vLLM y SGLang (la librería declarada del repo es vllm).
- Latencia y throughput: no disponibles; el modo rendimiento (varias preguntas por forward pass) está pensado para aumentar throughput a costa de precisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-NVFP4 (este) | 8,49B (cuantizado NVFP4/FP8) | 128K | Modelo de decisión especializado | OpenMDW 1.1 | Hugging Face (repo de tercero) |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8,49B | 128K | Modelo de decisión especializado | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| Ministral 3 (familia base) | No disponible | No disponible | Transformer denso generalista | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- El modo rendimiento (varias preguntas en un solo forward pass) puede alterar las predicciones y reducir la precisión; debe validarse en la carga de trabajo concreta antes de usarlo en producción.
- El límite de 128K tokens es por lectura e incluye estado, instrucciones, opciones candidatas y tokens de plantilla; los límites reales de serving pueden ser inferiores.
- La cuantización NVFP4/FP8 puede introducir degradación de precisión frente al checkpoint BF16; el autor recomienda partir del BF16 para fine-tuning y cuantizar después.
- La ejecución nativa NVFP4 está ligada a GPUs NVIDIA Blackwell, lo que restringe el despliegue a ese hardware.
- Repositorio redistribuido por un tercero (nokkela-ai) con 0 descargas y 0 likes en el momento de la consulta; conviene verificar la integridad frente al checkpoint oficial de NVIDIA.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluación multilingüe detallada.
- La licencia OpenMDW 1.1 permite uso comercial según la model card, pero deben revisarse sus términos completos para obligaciones de atribución.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/nokkela-ai/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4
- Checkpoint BF16 oficial: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Checkpoint NVFP4 oficial: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4
- NVIDIA API Catalog: https://build.nvidia.com/nvidia/nemotron-3.5-decision-8b
- Página de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Receta de fine-tuning NeMo AutoModel Decision: https://docs.nvidia.com/nemo/automodel/recipes-e2e-examples/nemotron-3-5-decision
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia OpenMDW 1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
