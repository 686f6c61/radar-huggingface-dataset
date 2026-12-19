# qualcomm/Electra-Bert-Base-Discrim-Google

## Resumen

Electra-Bert-Base-Discrim-Google es una exportación optimizada del discriminador ELECTRA-base original de Google, publicada por Qualcomm dentro de su catálogo Qualcomm AI Hub Models. El modelo mantiene la arquitectura transformer encoder de BERT-base (12 capas, 109 millones de parámetros) y está pensado para ejecutarse en dispositivos con NPU Hexagon de Qualcomm, incluyendo smartphones Snapdragon y plataformas Dragonwing.

Aunque la model card lo etiqueta como `text-generation`, se trata en realidad de un backbone de representaciones de texto: el checkpoint `google/electra-base-discriminator` se entrenó con el objetivo de detección de tokens sustituidos (replaced token detection), no como modelo generativo autorregresivo. Su uso típico es la clasificación de texto, la detección de texto manipulado o artificial y el fine-tuning como encoder para tareas NLP.

La relevancia de esta ficha radica en que Qualcomm distribuye artefactos ya compilados (ONNX, QNN_DLC y TFLITE) con métricas de latencia y memoria medidas sobre NPU en más de una docena de chipsets, lo que facilita el despliegue en producción en el borde sin necesidad de recompilar el grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base, 12 capas) con objetivo de discriminador ELECTRA |
| Parametros totales | 109 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens (resolución de entrada 1x384 en la exportación) |
| Tipos de cuantizacion | Float (los artefactos publicados son float; no se listan variantes cuantizadas) |
| Idiomas soportados | No disponible en la model card (el checkpoint base de Google es principalmente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLITE (artefactos pre-exportados) |

## Arquitectura y entrenamiento

El modelo es el discriminador de ELECTRA-base, un transformer encoder de 12 capas y 109 millones de parámetros con dimensión oculta de 768. ELECTRA introduce un esquema de preentrenamiento con dos redes: un generador pequeño que sustituye tokens y un discriminador (este modelo) que debe identificar qué tokens han sido reemplazados, en lugar del enmascaramiento clásico de BERT. Este objetivo de replaced token detection proporciona señal de supervisión en todas las posiciones de la secuencia y suele mejorar la eficiencia de entrenamiento frente a MLM.

La model card de Qualcomm no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; estos datos corresponden al trabajo original de Google Research sobre ELECTRA (arXiv:2003.10555) y no se reproducen aquí. La aportación de esta publicación es la exportación y compilación para NPU de Qualcomm mediante Qualcomm AI Hub Workbench, con soporte para reexportar con formas de entrada y checkpoints personalizados a través de la librería `ai-hub-models`.

## Capacidades

- Codificación de texto para tareas de clasificación, extracción de características y fine-tuning como backbone.
- Detección de tokens sustituidos o texto artificialmente modificado, que es el objetivo original del discriminador ELECTRA.
- Clasificación de secuencias (sentimiento, toxicidad, spam, etc.) tras añadir una cabeza de clasificación.
- Etiquetado de tokens (NER, POS) mediante fine-tuning.
- Extracción de embeddings contextuales de hasta 384 tokens por secuencia.
- Ejecución en NPU Hexagon de Qualcomm con latencias de milisegundos de un dígito en chipsets de gama alta.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación autorregresiva real, pese a la etiqueta `text-generation` del pipeline.

## Casos de uso

- Detección de texto manipulado en el dispositivo: el modelo puede puntuar cada token de una entrada de hasta 384 tokens para señalar fragmentos sustituidos o generados artificialmente, ejecutándose en la NPU sin salir del terminal.
- Moderación de contenido en el borde: fine-tuning con una cabeza de clasificación binaria o multietiqueta permite filtrar comentarios tóxicos localmente con latencias de 5 a 25 ms según el chipset.
- Clasificación de intenciones en asistentes de voz o chatbots on-device: el encoder produce representaciones de la consulta del usuario que alimentan un clasificador de intenciones o un enrutador de skills.
- Extracción de entidades en documentos móviles: NER sobre notas, correos o formularios capturados en el dispositivo, aprovechando la ventana de 384 tokens para párrafos cortos.
- Enrutamiento y preprocesado en pipelines móviles de IA: usar el modelo como filtro previo (por ejemplo, decidir si una consulta requiere un LLM mayor) antes de invocar modelos más costosos.
- Detección de spam y phishing en mensajería: clasificación de SMS o notificaciones en el propio dispositivo con el modelo compilado en QNN_DLC o TFLITE.
- Investigación en eficiencia de despliegue: servir como referencia para medir el rendimiento de NPUs Qualcomm con un encoder estándar y comparar configuraciones de runtime (ONNX frente a QNN_DLC).

## Benchmarks y rendimiento

La model card no publica métricas de calidad (GLUE, MMLU, etc.) para este checkpoint. Sí incluye métricas de inferencia medidas sobre NPU con runtime ONNX en precisión float:

| Chipset | Runtime | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | 5,252 | 0 - 267 |
| Snapdragon 8 Elite Gen 5 for Galaxy Mobile | ONNX | 5,961 | 0 - 269 |
| Snapdragon X2 Elite | ONNX | 6,698 | 1 - 1 |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | 7,053 | 0 - 223 |
| Snapdragon 8 Elite for Galaxy Mobile | ONNX | 8,044 | 0 - 267 |
| Dragonwing Q-8750 | ONNX | 8,044 | 0 - 267 |
| Dragonwing QCS8550 (proxy) | ONNX | 17,168 | 0 - 226 |
| Snapdragon X Elite | ONNX | 17,958 | 213 - 213 |
| Dragonwing IQ-9075 | ONNX | 21,402 | 0 - 4 |
| Dragonwing IQ-8275 | ONNX | 22,476 | 0 - 4 |
| Snapdragon 8 Gen 1 Mobile | ONNX | 24,724 | 0 - 361 |
| QCS8450 | ONNX | 24,724 | 0 - 361 |

Con runtime QNN_DLC los tiempos son muy similares (por ejemplo, 5,963 ms en Snapdragon 8 Elite Gen 5 for Galaxy y 24,678 ms en Snapdragon 8 Gen 1 Mobile). No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- Tamaño del checkpoint en float: 417 MB; el repositorio completo ocupa 2,6 GB por incluir los artefactos exportados.
- VRAM/RAM estimada para inferencia en float: en torno a 0,5 GB, coherente con los rangos de memoria pico medidos (hasta 361 MB en los chipsets listados).
- GPU recomendadas: no aplica; el modelo está optimizado para NPU Hexagon de Qualcomm. Puede ejecutarse en CPU o GPU genérica a través del checkpoint PyTorch original, pero no se publican métricas para esas plataformas.
- Cabe en cualquier dispositivo móvil moderno con NPU Qualcomm; no requiere GPU de escritorio.
- Opciones de despliegue: ONNX Runtime (versión 1.30.0 en los artefactos), Qualcomm QAIRT 2.51 con QNN_DLC, TensorFlow Lite, y el checkpoint PyTorch original vía `transformers`. No se mencionan vLLM, llama.cpp ni Ollama, que no son adecuados para un encoder de este tipo.
- Latencia estimada: entre 5 y 25 ms por inferencia de 384 tokens según chipset; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Electra-Bert-Base-Discrim-Google (esta ficha) | 109 M | 384 tokens (exportación) | Apache 2.0 | Hugging Face + Qualcomm AI Hub | Artefactos ONNX/QNN_DLC/TFLITE para NPU |
| google/electra-base-discriminator | 109 M | 512 tokens | Apache 2.0 | Hugging Face | Checkpoint original PyTorch, sin optimización para NPU |
| bert-base-uncased | 110 M | 512 tokens | Apache 2.0 | Hugging Face | Encoder BERT clásico, ampliamente soportado |
| distilbert-base-uncased | 66 M | 512 tokens | Apache 2.0 | Hugging Face | Más pequeño y rápido, menor calidad en algunas tareas |

No se dispone de comparativas de rendimiento publicadas entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La etiqueta `text-generation` del pipeline es engañosa: el modelo es un encoder discriminador, no un generador de texto. No debe usarse para completar texto de forma autorregresiva.
- La ventana de contexto de la exportación es de 384 tokens, inferior a los 512 tokens del checkpoint original; secuencias más largas requieren reexportar con otra forma de entrada.
- No se documentan los idiomas soportados; el checkpoint base de Google está entrenado principalmente en inglés y su rendimiento en castellano no está garantizado.
- No se publican benchmarks de calidad (GLUE, SQuAD, etc.) para esta exportación; el rendimiento en tareas downstream depende del fine-tuning.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas en dominios alejados de los datos de preentrenamiento.
- Los artefactos están atados a versiones concretas de QAIRT (2.51) y ONNX Runtime (1.30.0); versiones distintas pueden requerir recompilación.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base de Google puede tener consideraciones adicionales de uso responsable que conviene revisar antes de producción.
- El repositorio tiene muy pocas descargas (10) y ningún like en el momento de la consulta, lo que sugiere poca validación comunitaria de estos artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Electra-Bert-Base-Discrim-Google
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/electra_bert_base_discrim_google
- Repositorio ai-hub-models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/electra_bert_base_discrim_google
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación original de ELECTRA: https://github.com/google-research/electra/
- Paper ELECTRA (arXiv:2003.10555): https://arxiv.org/abs/2003.10555
- Checkpoint base: https://huggingface.co/google/electra-base-discriminator
