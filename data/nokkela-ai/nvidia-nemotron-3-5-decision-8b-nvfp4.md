# nokkela-ai/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-NVFP4 es una exportacion cuantizada en precision mixta del modelo de decision NVIDIA Nemotron 3.5 Decision 8B (BF16), un transformer denso de 8.490 millones de parametros construido sobre la arquitectura Ministral 3 con atencion bidireccional. Lo desarrolla NVIDIA Corporation y esta replicado en Hugging Face por la cuenta nokkela-ai como copia independiente del checkpoint oficial. El modelo esta disenado para tomar decisiones estructuradas: recibe texto o JSON como evidencia y devuelve decisiones JSON, probabilidades si/no o puntuaciones de rubrica que un agente puede consumir directamente.

La cuantizacion emplea Model Optimizer (ModelOpt) con destilacion cuantizacion-aware: pesos y activaciones en NVFP4 para 139 proyecciones del decoder y FP8 para 99, mientras las embeddings, la cabeza de salida y los pesos de normalizacion permanecen en BF16. El resultado ocupa aproximadamente 7,09 GB (6,60 GiB) de pesos, lo que permite ejecutarlo en una sola GPU NVIDIA Blackwell con ejecucion nativa FP4.

Su relevancia actual radica en el patron de orquestacion de agentes: un modelo compacto especializado en decidir seleccion de modelo, seleccion de herramienta, revision de acciones propuestas, triaje de documentos, tickets y alertas, o escalado a un modelo mayor o a una persona, evitando que los modelos grandes consuman ciclos en pasos rutinarios de decision. Incluye un contexto maximo de 131.072 tokens por lectura y licencia OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Ministral 3 con atencion bidireccional |
| Parametros totales | 8,49 mil millones (antes de cuantizacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) por lectura, incluidos estado, instrucciones, opciones candidatas y tokens de plantilla |
| Tipos de cuantizacion | Precision mixta NVFP4 (139 proyecciones del decoder) y FP8 (99 proyecciones), con embeddings, cabeza de salida y normalizacion en BF16; etiqueta de repositorio "8-bit" |
| Idiomas soportados | Ingles y multilingue |
| Licencia | OpenMDW 1.1 (uso comercial y no comercial permitido) |
| Formato de pesos | safetensors (biblioteca vllm) |
| Tamano del repositorio | 7,1 GB |
| Entrada / salida | Texto o JSON como entrada; decisiones JSON estructuradas como salida |
| Inferencia | Un forward pass por lectura; por defecto cada pregunta tiene su propia lectura |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 8,49 mil millones de parametros basado en Ministral 3 con atencion bidireccional. Todos los disenos de atencion comparten una longitud maxima de entrada de 131.072 tokens por lectura, contando estado, instrucciones, opciones candidatas y tokens de plantilla. El checkpoint es una exportacion de precision mixta generada con NVIDIA Model Optimizer mediante destilacion cuantizacion-aware: 139 proyecciones del decoder usan NVFP4 (pesos y activaciones) y 99 usan FP8, mientras las embeddings, la cabeza de salida y las normalizaciones se mantienen en BF16 para preservar precision.

No se ha detallado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La model card indica que el modelo es post-entrenable y que, para ajuste fino, se debe partir del checkpoint BF16 y despues cuantizar y exportar si se necesita despliegue NVFP4, mediante la receta NeMo AutoModel Decision fine-tuning.

## Capacidades

- Clasificacion y decision estructurada: devuelve decisiones en JSON, probabilidades si/no y puntuaciones de rubrica.
- Seleccion de modelo y de herramienta dentro de flujos de agentes.
- Revision y validacion de acciones propuestas antes de su ejecucion.
- Triaje de documentos, tickets y alertas.
- Decisiones de escalado: cuando derivar a un modelo mayor o a una persona.
- Procesamiento de entradas en texto o JSON con formato de salida controlado.
- Capacidad multilingue.
- Ejecucion de una sola pasada por consulta, con una lectura independiente por pregunta por defecto.
- Compatible con despliegue en vLLM y SGLang segun las etiquetas del repositorio.

## Casos de uso

- Enrutador de modelos en pipelines de agentes: el modelo recibe el estado de la conversacion y la lista de modelos candidatos y decide cual es el mas adecuado, evitando invocar modelos grandes para decisiones rutinarias.
- Seleccion de herramientas en sistemas function calling: dado el contexto y el catalogo de herramientas disponibles, devuelve la eleccion en JSON estructurado que el orquestador puede ejecutar directamente.
- Revision de acciones antes de su ejecucion: un agente puede enviar la accion propuesta y el contexto como evidencia y obtener una decision (aprobar, rechazar, escalar) con probabilidad asociada.
- Triaje de tickets de soporte: clasificacion de incidencias en categorias predefinidas y asignacion de prioridad, con la salida JSON lista para alimentar un sistema de gestion.
- Triaje de alertas de infraestructura: evaluacion automatizada de alertas operativas para determinar severidad y si requieren intervencion humana.
- Clasificacion de documentos en volumen: analisis de documentos largos gracias a la ventana de 131.072 tokens y devolucion de etiquetas o puntuaciones de rubrica para clasificacion.
- Control de escalado en atencion al cliente: decidir cuando una conversacion debe pasar a un modelo mayor o a un agente humano en funcion de la evidencia suministrada.
- Ajuste fino sobre datos propios: partiendo del checkpoint BF16, adaptar el modelo a flujos de trabajo especificos mediante las recetas abiertas de NVIDIA y reexportar a NVFP4 para despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,09 GB (6,60 GiB) de pesos mas el overhead de inferencia.
- GPU recomendadas: NVIDIA Blackwell para ejecucion nativa en FP4, tal como indica la model card.
- Cabe en GPU consumer: no disponible; la informacion solo confirma compatibilidad con Blackwell y no detalla modelos consumer concretos.
- Opciones de despliegue: vLLM y SGLang (etiquetas del repositorio), NVIDIA API Catalog, ejecucion local o en la nube sobre GPUs bajo control.
- Latencia y throughput: no disponibles; la model card solo indica que se realiza un forward pass por lectura y que cada pregunta tiene su propia lectura por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Decision 8B NVFP4 (este) | 8,49B antes de cuantizacion | 131.072 tokens | OpenMDW 1.1 | Hugging Face y NVIDIA API Catalog |
| NVIDIA Nemotron 3.5 Decision 8B BF16 | 8,49B | 131.072 tokens | OpenMDW 1.1 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en decisiones y clasificacion: no es un modelo generalista de generacion de texto abierta; su salida esperada es JSON estructurado.
- Riesgo de alucinacion en la interpretacion de la evidencia suministrada; se recomienda validar la salida estructurada y las decisiones de escalado.
- Sesgos: no se ha publicado informacion sobre sesgos en la documentacion disponible.
- La cuantizacion NVFP4/FP8 puede reducir la precision respecto al checkpoint BF16; para ajuste fino NVIDIA recomienda partir del BF16 y reexportar.
- Restriccion de hardware: la ejecucion nativa en 4 bits requiere GPUs NVIDIA Blackwell; en hardware anterior la precision puede verse o no estar soportada.
- Los limites de servicio pueden ser inferiores a los 131.072 tokens de entrada del modelo.
- El recuento de parametros del repositorio no esta verificado; no debe usarse para estimar la VRAM.
- Es una copia independiente (fork) alojada por nokkela-ai, con 35 descargas y 0 likes en el momento de la consulta; el checkpoint de referencia es el de NVIDIA.
- Para uso comercial, revisar los terminos de la licencia OpenMDW 1.1.

## Enlaces

- Hugging Face (esta copia): https://huggingface.co/nokkela-ai/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4
- Checkpoint NVFP4 oficial: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4
- Checkpoint BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- NVIDIA API Catalog: https://build.nvidia.com/nvidia/nemotron-3.5-decision-8b
- Pagina del desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Receta de ajuste fino NeMo AutoModel Decision: https://docs.nvidia.com/nemo/automodel/recipes-e2e-examples/nemotron-3-5-decision
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia OpenMDW 1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
