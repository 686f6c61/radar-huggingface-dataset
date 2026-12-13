# SwordShadow/tarteeli-command-model-onnx

## Resumen

tarteeli-command-model-onnx es un modelo de clasificación de tokens (token classification) derivado por fine-tuning de sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2, desarrollado por el usuario SwordShadow para la aplicación Android tarteeli, una herramienta de memorización del Corán. Su función es interpretar un único comando corto en árabe (tunecino o árabe estándar) dictado a un asistente de voz offline, devolviendo el tipo de comando (11 clases) y una etiqueta semántica por palabra (17 etiquetas: página, sura, aleya, hizb, juz, parte de wird, destino, etc.).

El modelo no es un generador de texto ni un LLM conversacional: es un componente de comprensión de lenguaje natural de tamaño reducido, pensado para ejecutarse íntegramente en el dispositivo mediante ONNX Runtime, sin conexión a red. Se distribuye en formato ONNX cuantizado a INT8 por canal, con un peso de aproximadamente 26 MB, y un vocabulario recortado a 9.968 piezas compuestas por letras árabes, dígitos occidentales y el marcador de espacio.

Su relevancia radica en el despliegue on-device: demuestra cómo adaptar un encoder multilingüe pequeño a una tarea de extracción de intenciones y etiquetado de secuencia en un dominio muy restringido, con un coste computacional mínimo y una licencia permisiva (Apache 2.0) que facilita su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM-L12, base de paraphrase-multilingual-MiniLM-L12-v2) con dos cabezas de clasificación |
| Parametros totales | no disponible (el repositorio ocupa 0.0 GB; el artefacto ONNX INT8 pesa 26.172.547 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 48 tokens de entrada (n ≤ 48) |
| Tipos de cuantizacion | INT8 por canal (exportación ONNX cuantizada) |
| Idiomas soportados | árabe (tunecino y árabe estándar) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (tagger.small.int8.onnx), más vocab.json y meta.json |

## Arquitectura y entrenamiento

El modelo parte del encoder multilingüe paraphrase-multilingual-MiniLM-L12-v2 (revisión e8f8c21), un transformer de 12 capas orientado a embeddings de frases. Sobre él se añaden dos cabezas: una de clasificación de intención con 11 clases de comando y otra de etiquetado por token con 17 etiquetas. La entrada son los tensores `input_ids` y `attention_mask` en int64 con forma 1 × n, y la salida son `intent` (1 × 11) y `tags` (1 × n × 17). El vocabulario se recortó a 9.968 piezas (SentencePiece unigram) limitadas a letras árabes, dígitos occidentales y el marcador «▁».

El entrenamiento se realizó con 16.150 frases de comando generadas automáticamente con semilla fija y una tabla de palabras congelada; según la model card, no se utilizó la voz ni frases de ninguna persona. El modelo se exportó a ONNX y se cuantizó a INT8 por canal. La aplicación descarga los ficheros una vez, verifica tamaño y MD5 de cada uno y los ejecuta con ONNX Runtime en el teléfono.

## Capacidades

- Clasificación de intención de un comando corto en árabe entre 11 tipos de comando.
- Etiquetado por token de 17 roles semánticos (página, sura, aleya, hizb, juz, parte de wird, destino, etc.).
- Comprensión de árabe tunecino y árabe estándar en el dominio restringido de navegación del Corán.
- Ejecución on-device offline mediante ONNX Runtime, sin dependencia de servidor.
- Entrada limitada a secuencias de hasta 48 tokens.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Asistente de voz offline en la app tarteeli: el modelo recibe la transcripción de un comando corto y devuelve la intención y los roles de cada palabra para que el código fijo de la app extraiga números y nombres y navegue a la página, sura o aleya indicada.
- Navegación por voz en dispositivos sin conectividad: al ejecutarse con ONNX Runtime en el teléfono, permite consultar el Corán en entornos sin red, algo habitual en contextos de estudio o viaje.
- Extracción de entidades numéricas y nominales en árabe: el etiquetado por token identifica qué palabra corresponde a un número de página, de sura o de aleya, que el código de la aplicación valida después.
- Componente de preprocesado en pipelines de voz a intención: puede integrarse como etapa de clasificación y etiquetado antes de un motor de diálogo o de una capa de validación.
- Prototipado de asistentes de dominio restringido: sirve como ejemplo de adaptación de un encoder MiniLM a una tarea de intención y slot filling con pocos recursos y licencia permisiva.
- Despliegue en Android con verificación de integridad: el patrón de descarga única con comprobación de tamaño y MD5 y ejecución local es reutilizable en aplicaciones que requieran modelos pequeños y auditables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal (ejecución en CPU del dispositivo); el artefacto ONNX INT8 ocupa 26.172.547 bytes, por lo que la huella de memoria es del orden de decenas de MB.
- GPU recomendadas: no disponibles; el modelo está diseñado para CPU móvil con ONNX Runtime.
- Cabe en GPU de consumo: sí, cualquier GPU moderna podría ejecutarlo, aunque no es su objetivo.
- Opciones de despliegue: ONNX Runtime (Android y otros), dado que la librería declarada es onnxruntime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tarteeli-command-model-onnx | no disponible (ONNX INT8 de 26 MB) | 48 tokens | Clasificación de intención y etiquetado de tokens en árabe | Apache 2.0 | Hugging Face (SwordShadow) |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | no disponible en la información | no disponible | Embeddings de frases multilingües | Apache 2.0 | Hugging Face |
| Alternativas de clasificación de intención en árabe | no disponible | no disponible | Clasificación de intención | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo interpreta comandos cortos de navegación del Corán; no es un modelo de propósito general.
- Longitud de entrada máxima de 48 tokens, insuficiente para textos largos o conversaciones multi-turno.
- Entrenado con 16.150 frases generadas automáticamente; puede no generalizar a variaciones lingüísticas, dialectos o errores de transcripción no cubiertos.
- Solo admite árabe (tunecino y estándar); no soporta otros idiomas.
- Riesgo de errores en la extracción de números o nombres; la model card indica que el código de la app valida cada campo y que nada se guarda sin la confirmación del usuario («تأكيد»).
- No se han publicado evaluaciones de sesgo, alucinación ni robustez.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; debe conservarse el aviso de licencia y el NOTICE.md.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0.0 GB, lo que sugiere que los artefactos podrían no estar disponibles o ser de muy reciente publicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SwordShadow/tarteeli-command-model-onnx
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Referencia de licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- ONNX Runtime: https://onnxruntime.ai/
