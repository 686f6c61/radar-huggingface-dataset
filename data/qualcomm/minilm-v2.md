# qualcomm/MiniLM-v2

## Resumen

MiniLM-v2 es la exportación optimizada para dispositivos Qualcomm del modelo `sentence-transformers/all-MiniLM-L6-v2`, un transformer encoder de 22,7 millones de parámetros que proyecta frases a un espacio vectorial denso de 384 dimensiones. Lo publica Qualcomm dentro de su catálogo Qualcomm AI Hub Models, con artefactos precompilados para ejecutar en NPU de chipsets Snapdragon y Dragonwing mediante QAIRT, ONNX Runtime y TFLite.

El modelo original se entrenó sobre más de 1.000 millones de pares de frases y está pensado para búsqueda semántica, clustering y similitud entre frases, con un tamaño en coma flotante de 86,7 MB que permite inferencia en tiempo real en móvil. Aunque la etiqueta de pipeline del repositorio es `text-generation`, la model card describe explícitamente un modelo de embeddings de frases, no un generador autoregresivo; conviene tenerlo en cuenta al integrarlo.

Su relevancia actual radica en que ofrece una vía reproducible para desplegar embeddings de calidad en NPU con latencias inferiores al milisegundo en chipsets de gama alta, algo útil para búsqueda local, RAG en dispositivo y filtrado semántico sin salir del terminal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM, destilación de BERT) |
| Parametros totales | 22,7 M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens de entrada |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC y TFLITE (artefactos preexportados); checkpoint base en PyTorch |
| Dimension de embedding | 384 |
| Tamano en float | 86,7 MB |
| Checkpoint base | sentence-transformers/all-MiniLM-L6-v2 |

## Arquitectura y entrenamiento

El modelo es un transformer encoder derivado de MiniLM, una técnica de destilación que comprime representaciones de un transformer grande (BERT) en una red mucho más pequeña manteniendo la calidad de las representaciones. El checkpoint base, `all-MiniLM-L6-v2`, se entrenó con más de 1.000 millones de pares de frases y produce embeddings de 384 dimensiones; la model card no detalla la composición exacta del dataset, el número de tokens ni si hubo fases de ajuste con RLHF o DPO.

La aportación de este repositorio no es el entrenamiento, sino la exportación: Qualcomm compila el checkpoint a ONNX, QNN_DLC y TFLite con precisión float y w8a16, y lo perfila en NPU de chipsets Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, X Elite, X2 Elite y Dragonwing IQ-8275, IQ-9075, QCS8550, QCS8450, entre otros. La librería `ai-hub-models` permite reexportar con pesos personalizados y formas de entrada propias.

## Capacidades

- Generación de embeddings de frases de 384 dimensiones para similitud semántica y búsqueda vectorial.
- Clustering y deduplicación de textos mediante distancia coseno o producto escalar.
- Recuperación semántica en pipelines de RAG y motores de búsqueda locales.
- Clasificación zero-shot por similitud con prototipos textuales.
- Inferencia en tiempo real sobre NPU de Qualcomm con latencias sub-milisegundo en chipsets de gama alta.
- Ejecución en Android y en plataformas embebidas con QAIRT, ONNX Runtime o TFLite.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidades multilingües no documentadas en la información proporcionada.

## Casos de uso

- Búsqueda semántica en dispositivo: indexar documentos locales y recuperar los más relevantes por similitud coseno con embeddings de 384 dimensiones, sin enviar datos a la nube.
- RAG en móvil o embebido: usar el modelo como recuperador en un pipeline donde el generador corre en local o remoto, aprovechando la latencia inferior a 1 ms en NPU para no penalizar la experiencia.
- Deduplicación de contenidos: agrupar noticias, tickets o mensajes casi idénticos mediante clustering sobre los embeddings generados.
- Filtrado de spam y moderación ligera: clasificar mensajes por similitud con prototipos de spam o contenido no deseado en el propio terminal.
- Recomendación de contenido: calcular similitud entre la consulta o el historial del usuario y un catálogo de ítems preindexados.
- Clasificación zero-shot en pipelines de etiquetado: asignar categorías comparando el embedding del texto con embeddings de descripciones de clase.
- Enrutamiento de consultas en asistentes: decidir a qué módulo o herramienta enviar una petición según su similitud con ejemplos de cada intención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, MTEB u otros) en la información disponible. La model card sí incluye métricas de rendimiento en NPU:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,389 | 60 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 0,448 | 65 |
| Snapdragon X2 Elite | ONNX | float | 0,471 | 1 |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 0,541 | 64 |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 0,743 | 104 |
| Snapdragon X Elite | ONNX | float | 1,239 | 44 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 1,938 | 107 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 0,435 | 61 |
| Snapdragon X2 Elite | ONNX | w8a16 | 0,438 | 1 |
| Snapdragon X Elite | ONNX | w8a16 | 0,915 | 34 |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 1,121 | 89 |
| Dragonwing QCS6490 | ONNX | w8a16 | 2,454 | 3 |
| Dragonwing Q-6690 | ONNX | w8a16 | 4,634 | 70 |

## Requisitos de hardware

- VRAM estimada: 86,7 MB en float para los pesos; el pico de memoria medido en NPU oscila entre 1 MB y 188 MB según el chipset.
- GPU recomendadas: no aplica como requisito principal; el modelo está optimizado para NPU de Qualcomm. Puede ejecutarse en CPU o GPU convencional a través del checkpoint original de sentence-transformers.
- Cabe en cualquier GPU de consumo, incluso integradas, y en móviles de gama media; el límite práctico es el soporte de runtime (QAIRT, ONNX Runtime o TFLite) en el dispositivo.
- Opciones de despliegue: QAIRT 2.51 con QNN_DLC, ONNX Runtime 1.30.0 con artefactos ONNX, TFLite, o la librería `ai-hub-models` para reexportar. En servidor, el checkpoint original se usa con sentence-transformers.
- Latencia: entre 0,389 ms y 4,634 ms por inferencia en NPU según chipset y precisión; el throughput no se reporta en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Notas |
|---|---|---|---|---|---|
| MiniLM-v2 (Qualcomm) | 22,7 M | 128 tokens | 384 | Apache 2.0 | Exportación optimizada para NPU Qualcomm |
| all-MiniLM-L6-v2 (original) | 22,7 M | 128 tokens | 384 | Apache 2.0 | Checkpoint base en PyTorch/sentence-transformers |
| all-mpnet-base-v2 | 109 M | 384 tokens | 768 | Apache 2.0 | Mayor calidad, mayor coste; no disponible en este repositorio |
| BGE-small-en-v1.5 | 33 M | 512 tokens | 384 | MIT | Alternativa común en recuperación; no disponible en este repositorio |

## Limitaciones y advertencias

- La etiqueta de pipeline `text-generation` no se corresponde con la función real del modelo: es un encoder de embeddings, no un generador de texto.
- Ventana de entrada limitada a 128 tokens; textos más largos deben truncarse o dividirse en fragmentos.
- Los idiomas soportados no están documentados en la información proporcionada; el checkpoint base está orientado principalmente a inglés.
- Riesgo de alucinación no aplica en sentido estricto, pero la similitud semántica puede producir recuperaciones irrelevantes en dominios muy especializados.
- Sesgos heredados del corpus de entrenamiento de all-MiniLM-L6-v2, no auditados en esta ficha.
- Licencia Apache 2.0 permisiva para uso comercial, con obligación de conservar avisos de licencia.
- Los artefactos preexportados están atados a versiones concretas de QAIRT (2.51) y ONNX Runtime (1.30.0); cambios de versión pueden requerir reexportación.
- El rendimiento reportado corresponde a NPU Qualcomm; en CPU o GPU convencional la latencia será mayor y no está documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/MiniLM-v2
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/minilm_v2
- Librería Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/minilm_v2
- Workbench de Qualcomm AI Hub: https://workbench.aihub.qualcomm.com
- Implementación base en sentence-transformers: https://github.com/UKPLab/sentence-transformers
- Paper MiniLM (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
