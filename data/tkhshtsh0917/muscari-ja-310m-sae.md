# tkhshtsh0917/muscari-ja-310m-sae

## Resumen

muscari-ja-310m-sae es un modelo de recuperación dispersa (sparse retrieval) para japonés, desarrollado por tkhshtsh0917 y publicado bajo licencia Apache 2.0. Se construye sobre el encoder denso cl-nagoya/ruri-v3-pt-310m (315M parámetros) y lo transforma en un recuperador léxico aprendido: en lugar de producir un vector denso, genera un vector disperso cuyas dimensiones corresponden a los 65.536 latentes de un autoencoder disperso (SAE) entrenado sobre el propio encoder. El resultado se indexa directamente en un índice invertido, lo que permite búsquedas de baja latencia con motores de recuperación clásicos.

El modelo forma parte del toolkit muscari, una librería que implementa recuperación dispersa aprendida sobre Sentence Transformers. Existe un hermano gemelo, muscari-ja-310m-vocab, que usa dimensiones basadas en el vocabulario en lugar de latentes SAE; ambos se entrenaron con las mismas filas, pérdida, pasos y tasa de aprendizaje para permitir una comparación controlada entre ambos tipos de cabeza.

Es relevante porque cubre un hueco poco poblado: recuperadores dispersos de calidad para japonés, un idioma con tokenización costosa y donde los enfoques densos multilingües suelen rendir por debajo de lo deseable. Al reutilizar un encoder japonés ya validado (ruri-v3) y convertirlo en disperso, ofrece una vía práctica para desplegar búsqueda semántica-léxica en producción con índices invertidos estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) con cabeza de pooling SAE dispersa |
| Parametros totales | 314.611.968 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por defecto; configurable hasta 8.192 (`model.max_seq_length`); entrenado a 256 tokens por texto |
| Tipos de cuantizacion | no disponible (pesos safetensors; compatible con cuantización estándar de sentence-transformers, sin datos publicados) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder denso cl-nagoya/ruri-v3-pt-310m, de arquitectura ModernBERT con 315M parámetros. Sobre él se aplica una cabeza de pooling que proyecta la representación del texto a un espacio disperso de 65.536 dimensiones, correspondientes a los latentes de un autoencoder disperso (SAE) preentrenado (tkhshtsh0917/ruri-v3-pt-310m-sae-65k). De esas 65.536 dimensiones se excluyen 27, aquellas activas en más de la mitad de los documentos de entrenamiento, por ser demasiado frecuentes para discriminar. La similitud se calcula por producto escalar. El encoder SAE se almacena dentro del modelo en `1_SAEPooling/model.safetensors`, de modo que cargar el modelo no requiere descargar el SAE original, cuyo encoder queda intacto tras el entrenamiento.

El entrenamiento usó 352.000 filas de consulta, positivo y cuatro negativos, muestreadas por fuente con semilla 42: cuatro partes de Wikipedia con preguntas y respuestas, tres de FAQ web y tres de páginas web con consultas sintéticas. Tras el filtro de falsos negativos quedaron 330.078 filas (139.195, 86.488 y 104.395), leídas una vez y luego desde el inicio hasta 352.000 (11.000 pasos de 32). Los negativos de las filas de Wikipedia se tomaron de los siete disponibles por fila; para mqa-ja y JFWIR se minaron con cl-nagoya/ruri-v3-310m y se filtraron con el reranker cl-nagoya/ruri-v3-reranker-310m, descartando negativos que el profesor puntuaba igual o por encima del positivo. Se aplicaron los prompts `検索クエリ: ` y `検索文書: `, registrados como `query` y `document`, heredados de los modelos ruri-v3.

## Capacidades

- Generación de embeddings dispersos para consultas y documentos, orientados a indexación en motores de recuperación con índice invertido.
- Recuperación léxico-semántica en japonés: combina coincidencia de términos con señal semántica aprendida por el encoder subyacente.
- Recorte de dimensiones activas en tiempo de búsqueda (`max_active_dims`), por ejemplo 64 pesos por consulta y 256 por documento, para controlar coste y latencia.
- Soporte de prompts diferenciados para consulta y documento, lo que mejora la asimetría típica de la recuperación.
- Integración con Sentence Transformers mediante `SparseEncoder` y con la librería muscari mediante `load_model`.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No soporta tool calling, agentes, visión ni audio: es un modelo de extracción de características, no generativo.

## Casos de uso

- Motor de búsqueda interno en japonés: se indexan documentos con `encode_document` en un índice invertido y se consultan con `encode_query`; la dispersión permite usar motores como Lucene, Tantivy o similares sin infraestructura vectorial dedicada.
- Preguntas y respuestas sobre Wikipedia o bases de conocimiento: el modelo se entrenó con filas de auto-wiki-qa-nemotron, jsquad, jaquad y quiz-works, por lo que recupera pasajes relevantes para preguntas factuales en japonés.
- Atención al cliente sobre FAQ: las filas de mqa-ja (FAQ web) lo hacen adecuado para emparejar consultas de usuarios con respuestas frecuentes ya redactadas.
- Búsqueda en sitios web con consultas sintéticas: el entrenamiento con JFWIR (páginas web y consultas generadas por un modelo) lo orienta a recuperar páginas a partir de consultas cortas y coloquiales.
- Filtrado previo en pipelines RAG: al ser un recuperador de primera etapa rápido, puede alimentar a un reranker (por ejemplo ruri-v3-reranker-310m) en una arquitectura de dos fases.
- Deduplicación y similitud documental: el producto escalar sobre vectores dispersos permite detectar documentos cercanos sin mantener un índice denso completo.
- Recuperación en dominios con vocabulario técnico japonés: la señal léxica del índice invertido captura términos raros que los embeddings densos tienden a diluir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las tablas del repositorio recogen cifras a 64 pesos por consulta y 256 por documento, pero no se incluyen valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 314,6M parámetros; en fp16 ocupa aproximadamente 0,6 GB y en fp32 alrededor de 1,3 GB, más overhead de activaciones. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM sirve para inferencia; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas. Para alto throughput, A100/H100 o L4.
- Cabe en GPU consumer: sí, en todas las GPU modernas con 4 GB o más; también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: Sentence Transformers con `SparseEncoder`, la librería muscari (`load_model`), Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput: no disponible en la información proporcionada; al ser un encoder de 315M con contexto de 512 tokens, se espera una latencia por debajo de los 10 ms por lote pequeño en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muscari-ja-310m-sae | 314,6M | 512 (hasta 8.192) | Disperso (SAE) | Apache 2.0 | Hugging Face |
| muscari-ja-310m-vocab | no disponible | 512 (hasta 8.192) | Disperso (vocabulario) | Apache 2.0 | Hugging Face |
| cl-nagoya/ruri-v3-pt-310m | 315M | no disponible | Denso | Apache 2.0 | Hugging Face |
| cl-nagoya/ruri-v3-310m | no disponible | no disponible | Denso | Apache 2.0 | Hugging Face |

La comparación directa más relevante es con su hermano vocab, entrenado con las mismas filas y configuración, y con el encoder denso del que deriva. No se dispone de cifras de rendimiento comparadas en la información proporcionada.

## Limitaciones y advertencias

- Solo japonés: no se ha entrenado ni evaluado en otros idiomas, por lo que su uso multilingüe no está respaldado.
- Longitud de contexto efectiva: aunque admite hasta 8.192 tokens, el entrenamiento se hizo a 256 tokens por texto; los documentos largos pueden degradar la calidad de la representación.
- Riesgo de falsos negativos en el entrenamiento: se descartaron 21.922 filas (la mayoría de FAQ web) por no quedar cuatro negativos válidos, lo que puede sesgar la cobertura hacia dominios con más datos.
- Dependencia de la librería muscari: la carga sin `trust_remote_code` requiere instalar muscari; sin ella, Sentence Transformers rechaza la carpeta. Existe una revisión `muscari-0.1` para compatibilidad con versiones antiguas.
- Licencias de los datos de entrenamiento: aunque el modelo es Apache 2.0, las fuentes incluyen datasets con CC BY-SA 4.0, CC BY-SA 3.0 y ODC-By; las licencias de mqa-ja y JFWIR no son concesiones de los propietarios de las páginas originales, lo que conviene revisar antes de un uso comercial a gran escala.
- Naturaleza no generativa: no produce texto, por lo que no debe usarse para tareas de generación, razonamiento o agentes.
- Alucinación: al ser un recuperador, no genera contenido, pero puede devolver documentos poco relevantes si la consulta cae fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae
- Modelo hermano (dimensiones de vocabulario): https://huggingface.co/tkhshtsh0917/muscari-ja-310m-vocab
- Autoencoder disperso base: https://huggingface.co/tkhshtsh0917/ruri-v3-pt-310m-sae-65k
- Encoder base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- Toolkit muscari: https://github.com/tkhshtsh0917/muscari
- Documentación de muscari (guía de motor de búsqueda): https://tkhshtsh0917.github.io/muscari/guides/search-engine/
- Dataset ruri-v3-dataset-ft: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Dataset mqa-ja: https://huggingface.co/datasets/hpprc/mqa-ja
- Dataset JFWIR: https://huggingface.co/datasets/hotchpotch/JFWIR
