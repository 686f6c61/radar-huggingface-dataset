# paulpall/rapido-ner-entity-onnx

## Resumen

Rapido NER — FP32 ONNX es una conversión al formato ONNX del modelo de reconocimiento de entidades nombradas (NER) Rapido NER + Entity Embedding de Pierre Tassel, publicada por el usuario paulpall. El objetivo es ofrecer una versión lista para ejecutarse en el navegador mediante transformers.js, de modo que el modelo pueda desplegarse en aplicaciones web sin necesidad de un servidor de inferencia dedicado. La conversión no introduce entrenamiento ni cuantización: se mantiene en FP32 y conserva los pesos y las restricciones originales.

El modelo subyacente parte de Alibaba-NLP/gte-multilingual-mlm-base y añade una cabeza de clasificación de tokens con una capa CRF (conditional random field) que modela las transiciones entre etiquetas BIO. Esta conversión expone únicamente los logits de clasificación de tokens; las puntuaciones de transición aprendidas y las restricciones BIO se conservan aparte en `crf.json`, por lo que es imprescindible decodificar con esa CRF para reproducir el comportamiento del modelo original.

El modelo está orientado al ruso (`ru`) y se publica bajo licencia Apache 2.0. Su relevancia actual radica en que permite integrar NER en entornos cliente (navegador) con un grafo ONNX de aproximadamente 1,2 GB de repositorio, algo útil para aplicaciones que requieren privacidad de datos o funcionamiento sin backend. No se dispone de datos publicados sobre arquitectura exacta, número de parámetros ni longitud de contexto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base: Alibaba-NLP/gte-multilingual-mlm-base) con cabeza de clasificación de tokens y CRF |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (sin cuantización; el autor indica que no se realizó ninguna) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo `model.onnx` más `model.onnx_data`); CRF en `crf.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder derivado de Alibaba-NLP/gte-multilingual-mlm-base, sobre el que se añade una cabeza de token classification con una capa CRF que modela las transiciones entre etiquetas y aplica restricciones BIO. La conversión a ONNX se realizó sobre la revisión `f25efde` del modelo original de Pierre Tassel y emite logits de clasificación de tokens. No se realizó entrenamiento ni cuantización durante la conversión.

Una particularidad técnica relevante es que el grafo convertido no expone la cabeza de entity embedding del modelo original. Las puntuaciones de transición aprendidas y las restricciones BIO se preservan en `crf.json`, y el autor advierte explícitamente que la decodificación mediante argmax independiente por token del pipeline genérico de token-classification no es equivalente al comportamiento original: es necesario aplicar la CRF. El autor verificó que el grafo y la CRF entrenada coinciden exactamente con las rutas de etiquetas del modelo PyTorch original en tres casos de prueba en ruso, si bien señala que se trata de una comprobación de conversión y no de un benchmark de precisión. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en ruso mediante token classification.
- Decodificación con CRF que respeta las transiciones aprendidas y las restricciones BIO.
- Ejecución en navegador mediante transformers.js con grafo ONNX en FP32.
- Inferencia en cliente sin backend de servidor (adecuado para privacidad de datos).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del ruso.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Extracción de entidades en aplicaciones web de análisis de texto en ruso: el modelo puede ejecutarse directamente en el navegador con transformers.js, permitiendo resaltar nombres de personas, organizaciones y lugares sin enviar el texto a un servidor.
- Procesamiento de documentos con requisitos de privacidad: al correr en cliente, los datos no abandonan el dispositivo del usuario, lo que encaja en sectores como salud o legal donde el texto en ruso no debe salir del entorno local.
- Anonimización previa a almacenamiento: usar el NER para detectar entidades personales en textos rusos antes de guardarlos o compartirlos, reduciendo el riesgo de exposición de datos.
- Enriquecimiento de contenidos editoriales en ruso: identificar automáticamente entidades en artículos para generar metadatos, etiquetas o índices temáticos.
- Búsqueda y filtrado semántico: indexar entidades extraídas de corpus rusos para mejorar la recuperación de información por nombre de persona u organización.
- Aplicaciones offline o de baja conectividad: al no requerir backend, el modelo puede integrarse en herramientas de escritorio o PWA que procesen texto en ruso sin conexión.
- Prototipado rápido de pipelines NER: la conversión ONNX permite validar flujos de token classification en JavaScript antes de escalar a un despliegue servidor con el modelo PyTorch original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una comprobación de conversión: el grafo y la CRF coincidieron exactamente con las rutas de etiquetas del modelo PyTorch original en tres casos de prueba en ruso, lo que no constituye una evaluación de precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,2 GB y los pesos están en FP32, por lo que se requiere memoria suficiente para el grafo completo más `model.onnx_data`.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No hay datos publicados; el tamaño del repositorio (1,2 GB) sugiere que podría ejecutarse en GPUs de consumo con memoria suficiente, pero no se confirma.
- Opciones de despliegue: transformers.js (navegador); el autor lo probó con el motor TEAVE FP32. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| paulpall/rapido-ner-entity-onnx | no disponible | no disponible | ru | Apache 2.0 | ONNX (FP32) | Conversión navegador con CRF en `crf.json` |
| pierre-tassel/rapido-ner-entity | no disponible | no disponible | ru | no disponible en la información | PyTorch | Modelo original con cabeza de entity embedding |
| Alibaba-NLP/gte-multilingual-mlm-base | no disponible | no disponible | multilingüe | no disponible en la información | no disponible | Modelo base del que deriva la arquitectura |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El grafo ONNX no expone la cabeza de entity embedding del modelo original; solo emite logits de token classification.
- Es imprescindible decodificar con la CRF de `crf.json`; el argmax independiente por token del pipeline genérico no reproduce el comportamiento original.
- Hay que mantener `onnx/model.onnx_data` junto al grafo para que la inferencia funcione.
- El modelo solo está documentado para ruso; no se garantiza su comportamiento en otros idiomas.
- No se han publicado métricas de precisión, recall o F1; la única validación es una comprobación de conversión con tres casos.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución al modelo original y respetarse las condiciones de la licencia.
- Al ser una conversión FP32, el tamaño es elevado para despliegues en navegador con recursos limitados; no se ofrece versión cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paulpall/rapido-ner-entity-onnx
- Modelo original: https://huggingface.co/pierre-tassel/rapido-ner-entity
- Revisión concreta del modelo original: https://huggingface.co/pierre-tassel/rapido-ner-entity/tree/f25efde00c476f568b4177da1ed1ad0a81189136
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-mlm-base
- Motor TEAVE FP32 (PR de prueba): https://github.com/Rahvusarhiiv/TEAVE/pull/5
