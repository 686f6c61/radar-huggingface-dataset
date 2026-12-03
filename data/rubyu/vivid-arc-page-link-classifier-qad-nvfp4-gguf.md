# rubyu/Vivid-Arc-Page-Link-Classifier-QAD-NVFP4-GGUF

## Resumen

Vivid-Arc-Page-Link-Classifier-QAD-NVFP4-GGUF es un modelo derivado de Qwen/Qwen3.5-9B, publicado por el usuario rubyu, especializado en la clasificación de páginas web y destinos de enlaces. No es un modelo conversacional de propósito general: parte de los pesos de un transformer de aproximadamente 8.950 millones de parámetros y se somete a un ajuste supervisado para emitir predicciones de clasificación sobre contenido de páginas y URLs. El resultado se distribuye en formato GGUF con cuantización NVFP4, obtenida mediante destilación consciente de cuantización (QAD) a partir del modelo BF16 como profesor.

El interés del modelo reside en su enfoque de compresión: en lugar de cuantizar a posteriori, se ajustan los pesos seleccionados para la cuantización durante 1.024 pasos para acercar las predicciones del modelo NVFP4 a las del profesor BF16. Según la model card, la precisión se mantiene prácticamente idéntica al modelo BF16 en clasificación de páginas (92,36% frente a 91,67%) y cae ligeramente en clasificación de enlaces (79,56% frente a 80,44% en la versión GGUF).

El modelo está etiquetado con idioma japonés (ja) y licencia Apache-2.0, lo que permite uso comercial. El repositorio ocupa 10,3 GB y acumula 452 descargas en el momento de la consulta. Su utilidad práctica se limita a tareas de clasificación web, no a generación abierta, pese a que la pipeline declarada sea text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-9B), ajustado para clasificación |
| Parametros totales | 8.953.803.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (destilación consciente de cuantización), formato GGUF |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (NVFP4) |

## Arquitectura y entrenamiento

El modelo parte del componente de texto de Qwen3.5-9B, un transformer de 8.950 millones de parámetros. Sobre esa base se aplicó un ajuste supervisado con 24.826 ejemplos (4.736 páginas y 20.090 enlaces), actualizando todos los pesos durante una época (1.552 pasos). Posteriormente se realizó una destilación consciente de cuantización: el modelo BF16 actuó como profesor sobre un subconjunto de 4.096 ejemplos (1.602 páginas y 2.494 enlaces), se fijaron los rangos de cuantización con 32 ejemplos separados y se actualizaron los pesos seleccionados para cuantizar durante 1.024 pasos. Los pesos destilados se convirtieron a GGUF sin entrenamiento adicional.

La innovación principal es el uso de QAD para preservar la calidad predictiva tras la cuantización a NVFP4, un formato de 4 bits con escalas por bloque. La model card no detalla la composición completa del dataset, la longitud de contexto efectiva ni si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificación de páginas web: predice categorías o etiquetas sobre el contenido textual de una página.
- Clasificación de destinos de enlaces: clasifica URLs o enlaces según su destino.
- Salida de clasificación con puntuaciones de probabilidad (la evaluación reporta NLL, lo que implica distribución sobre clases).
- Entrada en japonés, según la etiqueta de idioma del repositorio.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta generación abierta de texto más allá de la tarea de clasificación, pese a la pipeline declarada.

## Casos de uso

- Moderación y filtrado de enlaces: clasificar URLs entrantes en un foro o red social para separar enlaces legítimos de spam o contenido no deseado, usando la salida de clasificación del modelo sobre cada enlace.
- Categorización de resultados de búsqueda: etiquetar páginas web recuperadas por un motor de búsqueda para agrupar resultados por tipo de contenido antes de presentarlos al usuario.
- Enrutamiento de contenido en un agregador: decidir a qué sección de un portal pertenece una página nueva a partir de su texto, con el modelo como clasificador en un pipeline de ingesta.
- Detección de enlaces engañosos: puntuar destinos de enlaces en correos o mensajes para marcar aquellos con alta probabilidad de ser fraudulentos, complementando listas de bloqueo.
- Etiquetado de datasets web: clasificar grandes lotes de páginas y enlaces para construir corpus etiquetados de forma automática, aprovechando la licencia Apache-2.0.
- Despliegue en local con llama.cpp u Ollama: al estar en GGUF NVFP4 y ocupar 10,3 GB, puede ejecutarse en estaciones de trabajo con GPU de consumo para clasificación por lotes sin depender de servicios en la nube.

## Benchmarks y rendimiento

Evaluación sobre 594 casos (144 de páginas, 450 de enlaces), según la model card:

| Modelo | Clasificación de páginas | Clasificación de enlaces |
|---|---:|---:|
| Vivid-Arc-Page-Link-Classifier-BF16 | 91,67% (132/144) | 80,44% (362/450) |
| Vivid-Arc-Page-Link-Classifier-QAD-NVFP4 | 92,36% (133/144) | 80,44% (362/450) |
| Vivid-Arc-Page-Link-Classifier-QAD-NVFP4-GGUF | 92,36% (133/144) | 79,56% (358/450) |
| deepseek-ai/DeepSeek-V4-Flash-0731 | 65,97% (95/144) | 46,22% (208/450) |
| nvidia/GLM-5.3-Flash-FP4-Local | 82,64% (119/144) | 47,56% (214/450) |

NLL medio:

| Modelo | Páginas | Enlaces |
|---|---:|---:|
| BF16 | 0,243594 | 0,681092 |
| QAD-NVFP4 | 0,251590 | 0,677045 |
| QAD-NVFP4-GGUF | 0,272109 | 0,695882 |
| DeepSeek-V4-Flash-0731 | 1,218198 | 1,318459 |
| GLM-5.3-Flash-FP4-Local | 1,341353 | 3,830291 |

## Requisitos de hardware

- Peso del repositorio: 10,3 GB en GGUF NVFP4, por lo que la inferencia requiere al menos esa cantidad de memoria, más overhead de contexto y runtime.
- GPU recomendadas: tarjetas con 16 GB o más de VRAM para margen cómodo (RTX 4080/4090, RTX A5000, L4). En GPUs de 12 GB puede requerir gestión cuidadosa del contexto.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más de VRAM; en 12 GB es ajustado.
- Opciones de despliegue: llama.cpp y entornos compatibles con GGUF (Ollama, LM Studio). No se documenta soporte para vLLM o TGI con este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión enlaces | Licencia | Formato |
|---|---|---|---|---|---|
| Vivid-Arc-QAD-NVFP4-GGUF | 8,95 B | no disponible | 79,56% | Apache-2.0 | GGUF NVFP4 |
| Vivid-Arc-BF16 | 8,95 B | no disponible | 80,44% | Apache-2.0 | BF16 |
| DeepSeek-V4-Flash-0731 | no disponible | no disponible | 46,22% | no disponible | no disponible |
| GLM-5.3-Flash-FP4-Local | no disponible | no disponible | 47,56% | no disponible | FP4 |

La comparación se limita a los datos de la model card; no se dispone de información sobre contexto, licencia ni formato de los modelos alternativos.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado principalmente en japonés; su rendimiento en castellano u otros idiomas no está documentado.
- La evaluación se basa en 594 casos, un conjunto pequeño que limita la fiabilidad de las cifras de precisión.
- Es un clasificador especializado, no un modelo de generación general; usarlo para generación abierta puede producir salidas de baja calidad.
- Riesgo de alucinación y de clasificaciones erróneas en páginas o enlaces con formatos alejados de la distribución de entrenamiento.
- La model card no documenta sesgos, composición completa del dataset ni procesos de mitigación.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen3.5-9B antes de uso comercial.
- El formato GGUF NVFP4 puede no ser compatible con todos los runtimes; verificar soporte en la versión de llama.cpp utilizada.
- No se documenta longitud de contexto, lo que dificulta planificar el truncado de páginas largas en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rubyu/Vivid-Arc-Page-Link-Classifier-QAD-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://huggingface.co/rubyu/Vivid-Arc-Page-Link-Classifier-QAD-NVFP4-GGUF/blob/main/LICENSE
