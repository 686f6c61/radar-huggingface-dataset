# off-grid-ai/all-MiniLM-L6-v2-Hexagon

## Resumen

all-MiniLM-L6-v2-Hexagon es una conversión cuantizada del modelo de embeddings de frases sentence-transformers/all-MiniLM-L6-v2, preparada por off-grid-ai para ejecutarse en la NPU Hexagon de Qualcomm mediante el proveedor QNN de ONNX Runtime en Android. El modelo original es un transformer encoder compacto de 6 capas y 384 dimensiones de embedding, ampliamente utilizado para similitud semántica, búsqueda y recuperación en inglés.

Esta versión se distribuye como un único contexto QNN (all-MiniLM-L6-v2-hexagon-v73.onnx) construido con QNN 2.39 sobre un Snapdragon 8s Gen 3 (Hexagon v73), con pesos de 8 bits y activaciones de 16 bits. Su relevancia radica en que permite ejecutar búsqueda semántica y recuperación local completamente en el dispositivo, sin conexión ni servidores, con una latencia medida de unos 16 ms por pasaje de 250 tokens en un OnePlus Nord 5.

La conversión mantiene la licencia Apache 2.0 del modelo original y el pipeline de sentence-similarity. No obstante, el archivo solo funciona en una NPU Hexagon, no en CPU ni GPU, lo que limita su portabilidad a dispositivos con dicho acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM, base de sentence-transformers/all-MiniLM-L6-v2) |
| Parametros totales | no disponible (modelo base all-MiniLM-L6-v2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (forma de entrada 1 x 256) |
| Tipos de cuantizacion | Pesos de 8 bits, activaciones de 16 bits (contexto QNN) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con contexto QNN (QNN 2.39, Hexagon v73) |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del sentence-transformer all-MiniLM-L6-v2, un transformer encoder de 6 capas que produce embeddings de 384 dimensiones. La conversión se ha realizado con QNN 2.39 sobre un dispositivo Snapdragon 8s Gen 3 con Hexagon v73, generando un único contexto QNN con pesos de 8 bits y activaciones de 16 bits.

No se dispone de información sobre el proceso de entrenamiento del modelo convertido, ya que se trata únicamente de una cuantización y empaquetado del modelo original. Tampoco se detallan datos de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO. La entrada esperada son input_ids, attention_mask y token_type_ids de tipo int32 con forma 1 x 256, y la salida es un vector de 384 números por token que debe promediarse sobre los tokens reales y normalizarse.

## Capacidades

- Generación de embeddings de frases para similitud semántica en inglés.
- Recuperación de pasajes y búsqueda semántica sobre corpus locales.
- Ejecución en la NPU Hexagon de Qualcomm mediante ONNX Runtime con proveedor QNN.
- Entrada de hasta 256 tokens por texto, con relleno (padding) a 0 para textos más cortos.
- Salida de vectores de 384 dimensiones por token, con promedio y normalización posterior para obtener el embedding de la frase.
- Inferencia offline en Android sin dependencia de servidores externos.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica local en aplicaciones Android: el modelo genera embeddings de consultas y pasajes en el dispositivo, permitiendo recuperar documentos relevantes sin conexión a internet gracias a su ventana de 256 tokens.
- Sistemas de preguntas y respuestas sobre documentos personales: con 600 pasajes y 100 preguntas de prueba, el pasaje correcto apareció en el top 5 para el 81% de las preguntas, lo que lo hace adecuado para recuperación local en asistentes móviles.
- Clasificación y agrupación de textos en el dispositivo: los embeddings de 384 dimensiones permiten clustering y deduplicación de notas, mensajes o titulares directamente en el teléfono.
- Detección de duplicados y similitud entre registros: útil en aplicaciones de gestión de contactos, correos o inventarios que necesitan comparar textos cortos localmente.
- Filtrado de contenido y moderación básica en el dispositivo: comparación de mensajes contra una lista de referencia mediante similitud coseno, evitando enviar datos a la nube.
- Indexación semántica de notas y registros de voz transcritos: al ejecutarse en la NPU con unos 16 ms por pasaje de 250 tokens, permite construir índices locales en tiempo real mientras el usuario escribe.
- Recomendación de contenido relacionado en aplicaciones móviles: comparación de embeddings de artículos o productos para sugerir elementos similares sin latencia de red.

## Benchmarks y rendimiento

| Metrica | all-MiniLM-L6-v2-Hexagon | all-MiniLM-L6-v2 (precision completa) |
|---|---|---|
| Recall@5 (600 pasajes, 100 preguntas, ejecucion en CPU) | 81% | 80% |
| Latencia por pasaje de ~250 tokens en OnePlus Nord 5 (NPU) | ~16 ms | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El archivo ONNX con contexto QNN solo se ejecuta en una NPU Hexagon (Qualcomm), no en CPU ni GPU.
- Compatible con dispositivos que monten Hexagon v73, como el Snapdragon 8s Gen 3; no se ha verificado en otros teléfonos.
- No cabe ni se ejecuta en GPU de consumo (RTX 4090, etc.) ni en CPU convencional en este formato.
- Despliegue mediante ONNX Runtime con el proveedor QNN en Android.
- Latencia medida: aproximadamente 16 ms por pasaje de 250 tokens en un OnePlus Nord 5.
- No se dispone de datos de throughput ni de consumo de memoria en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| all-MiniLM-L6-v2-Hexagon | no disponible (base all-MiniLM-L6-v2) | 256 tokens | Recall@5 del 81% (prueba propia) | Apache 2.0 | Hugging Face, solo NPU Hexagon |
| sentence-transformers/all-MiniLM-L6-v2 | no disponible | 256 tokens | Recall@5 del 80% (prueba propia del autor) | Apache 2.0 | Hugging Face, CPU/GPU |
| Otras variantes cuantizadas de all-MiniLM-L6-v2 | no disponible | 256 tokens | no disponible | Apache 2.0 (segun original) | Hugging Face |

## Limitaciones y advertencias

- El modelo solo funciona en una NPU Hexagon; no es ejecutable en CPU ni GPU en el formato distribuido.
- La longitud de contexto está limitada a 256 tokens, insuficiente para documentos largos sin troceado previo.
- Solo soporta inglés, lo que excluye su uso directo en español u otros idiomas.
- Al ser una cuantización (pesos de 8 bits, activaciones de 16 bits), puede perder precisión frente al modelo original en casos límite.
- La salida es por token; es obligatorio promediar los vectores de los tokens reales y normalizar para obtener un embedding de frase correcto.
- El rendimiento solo se ha verificado en un OnePlus Nord 5; no hay datos en otros dispositivos.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la similitud semántica puede producir falsos positivos en recuperación.
- Licencia Apache 2.0 heredada del modelo original; se permite uso comercial con las obligaciones de atribución correspondientes.
- El repositorio figura con 0 descargas y 0 likes, sin validación comunitaria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/off-grid-ai/all-MiniLM-L6-v2-Hexagon
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Sitio del autor: https://offgridmobileai.co/
