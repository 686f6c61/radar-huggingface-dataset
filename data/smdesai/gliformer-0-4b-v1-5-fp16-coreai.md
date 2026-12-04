# smdesai/GLiFormer-0.4B-v1.5-FP16-CoreAI

## Resumen

GLiFormer 0.4B v1.5 en formato Core AI es una adaptación del modelo original de Knowledgator para su ejecución local en dispositivos Apple (iOS 27+ y macOS 27+). El modelo base es un encoder DeBERTa-v3-large de aproximadamente 400 millones de parámetros con cabezas de tarea ligeras que cubren extracción de entidades, clasificación de texto, extracción de relaciones, estructuración de registros, cálculo de campos derivados, edición de texto y generación de embeddings. Esta variante concreta, publicada por el usuario smdesai, exporta los pesos en FP16 al formato `.aimodel` de Core AI, manteniendo los pesos aprendidos sin cambios salvo el casteo a FP16.

La relevancia de esta ficha radica en que demuestra un patrón de despliegue on-device para tareas de NLP estructurado sin depender de la nube: un único modelo cubre 42 funciones que comparten un mismo conjunto de pesos, con el encoder segmentado en trozos de 128 tokens y una función de atención específica por longitud de secuencia. El resultado es un paquete de 3,4 GB que incluye el asset principal de 1,66 GB, doce assets de atención sin pesos, un BiLSTM de palabras para CPU y los ficheros de tokenización y configuración.

El modelo está licenciado bajo Apache 2.0 y solo soporta inglés. Su pipeline declarado es `token-classification`, aunque en la práctica abarca varias tareas de extracción estructurada. No se trata de un modelo generativo: es un encoder discriminativo con cabezas especializadas, por lo que su uso previsto es la extracción y clasificación, no la conversación ni la generación libre de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-large (encoder) con cabezas de tarea ligeras; exportado a Core AI con encoder segmentado en trozos de 128 tokens y atención por longitud |
| Parámetros totales | Aproximadamente 0,4B (303M en pesos de capas del encoder según la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 4096 tokens (longitudes de atención disponibles: 128, 256, 384, 512, 768, 1024, 1536, 2048, 2560, 3072, 3584 y 4096) |
| Tipos de cuantización | FP16 (esta variante); existe una variante con cabezas de tarea en int8 (`smdesai/GLiFormer-0.4B-v1.5-H8-CoreAI`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Core AI), FP16; tokenizer en JSON (SentencePiece Unigram, vocabulario de 128k más tokens de tarea); BiLSTM en FP32 para CPU |

## Arquitectura y entrenamiento

El modelo base es un encoder DeBERTa-v3-large con atención desenredada (disentangled self-attention) y cabezas de tarea especializadas que comparten los pesos del encoder. La exportación a Core AI reescribe únicamente la estructura del grafo: buckets de posición relativa constantes, desplazamiento relativo sin gather, SDPA fusionada, proyecciones QKV fusionadas y proyecciones de clave/query relativas plegadas y preescaladas en tablas constantes. El encoder se reagrupa en segmentos de 128 tokens (`seg_0` a `seg_24`) para que los pesos se almacenen una sola vez y sirvan a cualquier longitud de texto, mientras que la atención se ejecuta sobre la fila completa mediante funciones `mix_<L>` sin pesos, una por longitud disponible.

El BiLSTM de palabras se despliega en un paso de 32 palabras con estado arrastrado, ya que no existe una bajada de LSTM en el compilador. Las funciones auxiliares del modelo original que ramifican según valores de tensor se sustituyen por código de forma fija bajo precondiciones garantizadas por el host. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO; la model card proporcionada no incluye esos datos.

## Capacidades

- Extracción de entidades nombradas, planas o anidadas, con grupos de etiquetas y prompts de tarea.
- Clasificación de texto de una y varias etiquetas, con varios grupos de etiquetas.
- Extracción conjunta de entidades y relaciones (hasta 256 pares de entidades × 16 tipos de relación).
- Estructuración de registros: campos de texto, clase y enumerado, objetos anidados y listas, números, fechas y horas leídas como valores.
- Cálculo de campos derivados mediante `$calculate` (sumas, diferencias y ratios sobre números presentes en el texto).
- Edición de texto: ortografía, gramática y reescrituras guiadas por instrucción.
- Generación de embeddings de texto (feature extraction).
- Ejecución de varias tareas en una sola pasada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un encoder discriminativo, no un modelo generativo.
- Capacidad multilingüe: no disponible (solo inglés).
- Capacidades especiales: despliegue on-device en Apple Core AI; sin modo thinking, visión ni audio.

## Casos de uso

- Extracción de entidades en aplicaciones iOS: el asset FP16 puede integrarse en una app nativa para reconocer entidades en notas o correos del usuario sin enviar datos a la nube, gracias a su tamaño de 1,66 GB y a la atención por longitud que cubre textos de hasta 4096 tokens.
- Clasificación de documentos en macOS: un único modelo con la función `cls` permite etiquetar correos, tickets o informes con hasta 64 etiquetas, ejecutándose localmente y sin coste de inferencia por petición.
- Estructuración de registros a partir de texto libre: la función `records_w4096` extrae campos de esquema (hasta 32 campos) con objetos anidados y listas, útil para convertir facturas o formularios en JSON estructurado.
- Extracción de relaciones en pipelines de conocimiento: `relspan` y `relpair` permiten construir grafos de entidades y relaciones (hasta 16 tipos) a partir de párrafos, con procesamiento local en dispositivos Apple.
- Cálculo de campos derivados: `calcq_w4096`, `calcscore_w128` y `calcp_w<W>` permiten sumar, restar o calcular ratios sobre números del texto, por ejemplo para totales de gastos en una app de finanzas personales.
- Corrección y edición de texto: las funciones de edición permiten corregir ortografía y gramática o aplicar reescrituras guiadas por instrucción en un editor de texto on-device.
- Generación de embeddings para búsqueda semántica: la función de embeddings permite indexar documentos localmente en macOS para búsqueda por similitud sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el asset principal FP16 ocupa 1,66 GB; el repositorio completo son 3,4 GB. Al ejecutarse en Core AI sobre Apple Silicon, la memoria unificada del dispositivo aloja los pesos, por lo que se recomienda al menos 4 GB de memoria disponible.
- GPU recomendadas: hardware Apple con soporte de Core AI (iOS 27+ y macOS 27+), es decir, chips de la familia Apple Silicon (M-series y A-series compatibles).
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no está pensado para GPU NVIDIA.
- Opciones de despliegue: Core AI (coreai-torch 0.4.3, coreai-core 1.0.0b3, Torch 2.9.0, Transformers 5.12.1); el BiLSTM se ejecuta en CPU (asset de 25 MB en FP32); los assets `mix_<L>` son sin pesos y ocupan entre 20 y 80 KB cada uno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLiFormer 0.4B v1.5 Core AI FP16 (este) | ~0,4B | Hasta 4096 | Apache 2.0 | Hugging Face, formato `.aimodel` | On-device Apple, FP16, 42 funciones |
| GLiFormer 0.4B v1.5 H8 Core AI | ~0,4B | Hasta 4096 | Apache 2.0 | Hugging Face | Variante con cabezas int8, menor tamaño |
| knowledgator/gliformer-0.4b-v1.5 (base) | ~0,4B | No disponible | Apache 2.0 | Hugging Face | Modelo original en formato Transformers |

No se dispone de datos de rendimiento comparado con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- Es un encoder discriminativo: no genera texto libre, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinación en las tareas de estructuración y cálculo: los campos derivados y las lecturas de números, fechas y horas pueden producir valores incorrectos si el texto de entrada es ambiguo.
- Los sesgos conocidos del modelo base no se detallan en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribución a Knowledgator.
- Requiere iOS 27+ o macOS 27+ y hardware Apple compatible con Core AI; no es desplegable en otras plataformas sin reexportación.
- El export depende de versiones concretas de coreai-torch, coreai-core, Torch y Transformers; cambios de versión pueden alterar el grafo.
- El modelo base se encuentra en la revisión `f76390db3cc8b7c7ee990f2f67bb97384b2f90d5` y el código upstream en el commit `e63a2c5`; no se garantiza compatibilidad con revisiones posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smdesai/GLiFormer-0.4B-v1.5-FP16-CoreAI
- Modelo base: https://huggingface.co/knowledgator/gliformer-0.4b-v1.5
- Variante int8: https://huggingface.co/smdesai/GLiFormer-0.4B-v1.5-H8-CoreAI
- Repositorio de código upstream: https://github.com/Knowledgator/GLiFormer
- Web de Knowledgator: https://knowledgator.com
