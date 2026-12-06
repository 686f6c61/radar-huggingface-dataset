# Yongxuan-Gloria/debate-arena-detector

## Resumen

Debate Arena detector es un modelo de clasificación de tokens (token classification) obtenido por fine-tuning de `answerdotai/ModernBERT-base` sobre el conjunto de datos RAGTruth, orientado a la detección de alucinaciones en texto generado. Lo desarrollan Ying Lu y Yongxuan Li en el marco del proyecto final de la asignatura CS 6120 (Natural Language Processing) de la Northeastern University, y se publica bajo el identificador `Yongxuan-Gloria/debate-arena-detector`.

El modelo recibe una oración y un conjunto de segmentos de evidencia con el formato `[CLS] sentence [SEP] evidence [SEP]` y asigna a cada token de la oración una probabilidad de no estar respaldado por la evidencia. La etiqueta binaria resultante (0 = respaldado, 1 = no respaldado) cubre los cuatro tipos de alucinación definidos en RAGTruth. El umbral de decisión está fijado en 0,15 y se almacena en `config.json` bajo la clave `detector_threshold`.

Se trata de un artefacto de investigación académica con 149,6 millones de parámetros, ventana de 1024 tokens y licencia no especificada. Su relevancia es limitada fuera del contexto del curso: el propio autor advierte que no está pensado para uso externo y que la transferencia a dominios conversacionales es deficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base, fine-tuning para token classification) |
| Parametros totales | 149.606.402 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (oración + evidencia concatenadas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Modelo base | answerdotai/ModernBERT-base |
| Dataset de entrenamiento | ParticleMedia/RAGTruth (QA y Summary) |
| Umbral de decisión | 0,15 (`detector_threshold` en `config.json`) |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un encoder transformer con atención de contexto largo, y se ajusta mediante fine-tuning supervisado para clasificación de tokens. La entrada se construye concatenando la oración objetivo y la evidencia separadas por tokens `[SEP]`, con los segmentos de evidencia unidos por líneas en blanco; solo se etiquetan los tokens de la oración. Las etiquetas son binarias: 0 para tokens respaldados y 1 para no respaldados, agregando los cuatro tipos de alucinación de RAGTruth en una sola clase.

El entrenamiento se realizó sobre RAGTruth (subconjuntos de QA y Summary) con un preprocesado específico para aproximar la distribución de entrada de la aplicación del curso: en la mitad de las filas se barajan segmentos de unas 100 palabras y se añaden uno o dos segmentos similares de otras fuentes, y en el 30 % se antepone un prefijo de postura o atribución (por ejemplo, "I think" o "Chen argues that") etiquetado como respaldado. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un encoder de clasificación).

## Capacidades

- Detección de alucinaciones a nivel de token: asigna a cada token de una oración una probabilidad de no estar respaldado por la evidencia proporcionada.
- Clasificación binaria a nivel de oración: agrega las puntuaciones de token en una decisión `supported` / `unsupported` con una puntuación de oración.
- Localización de spans: el wrapper del proyecto convierte las puntuaciones de token en intervalos de caracteres (`start`, `end`, `score`).
- Cobertura de los cuatro tipos de alucinación de RAGTruth (agregados en una única etiqueta binaria).
- Procesamiento de entradas de hasta 1024 tokens combinando oración y evidencia.
- Manejo de prefijos de postura o atribución ("I think", "Chen argues that") tratados como respaldados.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Verificación de respuestas en sistemas RAG: dado un fragmento generado y los pasajes recuperados, el modelo señala qué tokens de la respuesta no están respaldados por las fuentes, lo que permite filtrar o marcar afirmaciones antes de mostrarlas al usuario.
- Auditoría de resúmenes automáticos: en pipelines de summarization sobre noticias o documentación, se compara cada oración del resumen con el texto original y se detectan frases sin soporte factual.
- Control de calidad en generación de respuestas extractivas: integrado como paso posterior a un LLM, marca oraciones con alta puntuación de no respaldo para revisión humana o regeneración.
- Análisis de debates y discursos: el modelo se entrenó con entradas que imitan intervenciones con prefijos de atribución, por lo que puede emplearse para comprobar si una afirmación atribuida a un participante está respaldada por la transcripción disponible (con las reservas de rendimiento indicadas en la sección de benchmarks).
- Investigación académica sobre detección de alucinaciones: sirve como línea base reproducible de token classification sobre RAGTruth para comparar con aproximaciones NLI o con modelos generativos.
- Etiquetado asistido de datos: las puntuaciones por token pueden usarse para preanotar corpus de verificación factual y reducir el esfuerzo de anotación manual, con revisión posterior.
- Filtrado previo en bases de conocimiento: descartar fragmentos de texto que no estén sustentados por las fuentes citadas antes de indexarlos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de RAGTruth en formato original (8.346 oraciones que caben en 1024 tokens):

| Umbral | Token F1 | Sentence F1 |
|---|---|---|
| 0,5 | 0,564 | 0,568 |
| 0,15 | 0,589 | 0,560 |

Resultados sobre el conjunto de test in-domain del curso (170 oraciones de debate generadas por la aplicación y etiquetadas por los dos miembros del equipo):

| Metrica | Valor |
|---|---|
| Sentence F1 | 0,269 |
| Word F1 | 0,209 |
| Sentence precision | 1,00 |
| Sentence F1 de la línea base NLI | 0,80 |

El modelo marca pocas oraciones, pero cuando lo hace acierta (precisión de oración 1,00 en el conjunto in-domain). La transferencia desde texto de noticias y QA hacia oraciones de debate hablado es deficiente, y una línea base NLI supera ampliamente al modelo en ese dominio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos, más activaciones; en la práctica cabe en cualquier GPU consumer con 2 GB o más.
- Inferencia en CPU viable: la model card muestra el uso del wrapper con `device="cpu"`, adecuado para volúmenes moderados de oraciones.
- GPU recomendadas: no requiere GPU dedicada; funciona en RTX 3060, RTX 4090, A100 o H100 sin problemas de memoria. Para lotes grandes, cualquier GPU con 4 GB o más es suficiente.
- Despliegue: compatible con la librería `transformers` (pipeline `token-classification`); el autor proporciona un wrapper propio (`detector/detector.py`). No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, y al ser un encoder de clasificación no encaja en los flujos habituales de servidores de generación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Debate Arena detector | 149,6 M | 1024 | Token classification (alucinaciones) | no disponible | Hugging Face |
| ModernBERT-base (base) | ~149 M | 8192 | Encoder de propósito general | Apache 2.0 (según el modelo base) | Hugging Face |
| Línea base NLI del proyecto | no disponible | no disponible | Clasificación de respaldo textual | no disponible | No publicada |

La model card únicamente compara con la línea base NLI interna del proyecto, que obtiene un Sentence F1 de 0,80 frente a 0,269 del detector en el conjunto in-domain de debate. No se dispone de comparaciones con otros detectores de alucinaciones publicados en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con noticias en inglés y QA web (RAGTruth); no está diseñado para usarse fuera del proyecto del curso, según advierte el propio autor.
- Transferencia deficiente a dominios conversacionales o de debate hablado: Sentence F1 de 0,269 y Word F1 de 0,209 en el conjunto in-domain, frente a 0,80 de la línea base NLI.
- Alta precisión pero baja cobertura en dominio: marca pocas oraciones (precisión 1,00), por lo que puede dejar pasar muchas alucinaciones.
- Limitación de contexto: las entradas que superan los 1024 tokens quedan fuera; el conjunto de test de RAGTruth se restringió a las 8.346 oraciones que caben en esa ventana.
- Solo inglés; no se documenta soporte multilingüe.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. El modelo base ModernBERT-base se distribuye bajo Apache 2.0, pero la licencia del fine-tuning no se especifica.
- Riesgo de alucinación del propio detector: al ser un clasificador, puede producir falsos negativos y falsos positivos; el umbral de 0,15 está ajustado para el dominio de entrenamiento y puede no ser óptimo en otros contextos.
- Sesgos: no se documentan análisis de sesgo; al entrenarse sobre noticias y QA web, puede heredar sesgos de esas fuentes.
- Sin garantías de producción: es un proyecto académico sin mantenimiento ni versionado documentado; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- No soporta tool calling, agentes ni razonamiento multi-paso; su uso se limita a la clasificación de respaldo textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yongxuan-Gloria/debate-arena-detector
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset RAGTruth: https://huggingface.co/datasets/ParticleMedia/RAGTruth
