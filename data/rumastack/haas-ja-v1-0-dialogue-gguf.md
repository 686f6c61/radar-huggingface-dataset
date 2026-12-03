# RumaStack/Haas-ja-v1.0-dialogue-GGUF

## Resumen

Haas-ja-v1.0-dialogue en formato GGUF es una conversión y cuantización del modelo original de reconocimiento automático del habla (ASR) para japonés desarrollado por DeNA y Third Intelligence. Se trata de un modelo especializado en transcripción de diálogo en japonés, con 615.797.792 parámetros (aproximadamente 616M), distribuido en tres variantes de precisión: F16, Q8_0 y Q4_K. Esta ficha describe específicamente los artefactos publicados por RumaStack, que no constituyen un nuevo entrenamiento sino una conversión de los pesos originales al formato GGUF para su uso con la herramienta speech.cpp.

La relevancia de esta publicación radica en que facilita el despliegue del modelo en entornos con recursos limitados mediante cuantización, manteniendo la licencia Apache-2.0 del modelo fuente. El modelo base está orientado a la transcripción de conversaciones en japonés, un caso de uso con demanda creciente en aplicaciones de atención al cliente, subtitulado y análisis de reuniones.

Es importante subrayar que el autor de la conversión no ha ejecutado benchmarks de precisión sobre estas variantes; la validación se limita a comprobaciones de integridad de formato y una inferencia sobre un segundo de silencio sintético. Por tanto, el rendimiento real de reconocimiento debe contrastarse con el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR original basado en NeMo; arquitectura interna no detallada en la información proporcionada) |
| Parametros totales | 615.797.792 (aproximadamente 616M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (layout 4 de speech.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base dena-ai/Haas-ja-v1.0-dialogue. Se sabe que el checkpoint original está en formato NeMo y que fue convertido a GGUF mediante speech.cpp 0.10.1 (commit fijado 03555100287c118b41d1b475044e5ab1e07baa8c). El proceso de conversión consistió en transformar el checkpoint NeMo a un GGUF F32 con layout 4, y a partir de esos pesos F32 se generaron de forma independiente las variantes F16, Q8_0 y Q4_K. El intermedio F32 no se distribuye.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo está etiquetado como especializado en diálogo en japonés, lo que sugiere un entrenamiento orientado a conversaciones, pero los detalles concretos no están disponibles en la información proporcionada. La tarea declarada en el pipeline es automatic-speech-recognition.

## Capacidades

- Reconocimiento automático del habla en japonés, con orientación específica a diálogo conversacional.
- Transcripción de audio a texto en japonés.
- Soporte de cuantizaciones que permiten ejecución en CPU y entornos de baja memoria mediante speech.cpp.
- Compatibilidad con la herramienta speech.cpp (comando `speech info --json`, layout 4, tarea recognition).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo thinking.
- Capacidad multilingüe limitada al japonés según la etiqueta de idioma.

## Casos de uso

- Transcripción de reuniones en japonés: el modelo puede convertir grabaciones de conversaciones multi-participante en texto para actas y búsqueda posterior, aprovechando su especialización en diálogo.
- Subtitulado automático de contenido audiovisual en japonés: integrable en pipelines de postproducción para generar subtítulos preliminares que un humano revisa después.
- Análisis de llamadas de atención al cliente: transcripción de conversaciones telefónicas para extraer métricas de calidad y detección de incidencias, con la ventaja de ejecución local gracias a las cuantizaciones Q8_0 y Q4_K.
- Asistentes de voz en dispositivos con recursos limitados: la variante Q4_K (351.901.216 bytes) permite desplegar el modelo en entornos con poca memoria, como sistemas embebidos o portátiles sin GPU dedicada.
- Investigación en ASR para japonés: la disponibilidad de tres precisiones (F16, Q8_0, Q4_K) facilita estudios comparativos de degradación por cuantización sobre el mismo modelo base.
- Generación de transcripciones para minería de datos conversacionales: procesamiento por lotes de archivos de audio en japonés para construir corpus anotados o sistemas de búsqueda sobre audio.
- Prototipado rápido con speech.cpp: la validación documentada con `speech info --json` y la inferencia sobre audio sintético permiten verificar la integración antes de desplegar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor de la conversión indica explícitamente que no se han ejecutado benchmarks de precisión de reconocimiento sobre estas variantes, y que los resultados del modelo original no establecen el rendimiento de los archivos convertidos. La única validación documentada es una inferencia sobre un segundo de silencio sintético a 16 kHz mono, que no produjo texto, junto con comprobaciones de layout, origen y tipo de pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño de los artefactos, la variante Q4_K ocupa 351.901.216 bytes (aproximadamente 336 MiB), Q8_0 ocupa 656.381.472 bytes (aproximadamente 626 MiB) y F16 ocupa 1.233.128.832 bytes (aproximadamente 1,15 GiB). La memoria necesaria será algo superior al tamaño del archivo por los buffers de inferencia.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño del modelo, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores; la ejecución en CPU también es viable con speech.cpp.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 GB de memoria libre para F16 y menos de 1 GB para Q4_K, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: speech.cpp (versión 0.10.1 con commit fijado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo ASR y no un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. La validación se realizó con una compilación CPU fijada, pero no se publican cifras de velocidad.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo original third-intelligence/Haas-ja-v1.0 es el predecesor directo, pero no se ofrecen datos comparativos de rendimiento ni especificaciones detalladas para establecer una comparación cuantitativa. Otros modelos ASR para japonés como Whisper (OpenAI) podrían ser alternativas, pero no se aportan métricas en la información disponible para comparar parámetros, contexto o rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Haas-ja-v1.0-dialogue (GGUF) | 616M | no disponible | Apache-2.0 | GGUF | Esta ficha |
| dena-ai/Haas-ja-v1.0-dialogue | 616M | no disponible | Apache-2.0 | NeMo | Modelo fuente |
| third-intelligence/Haas-ja-v1.0 | no disponible | no disponible | no disponible | no disponible | Base original |

## Limitaciones y advertencias

- No se han ejecutado benchmarks de precisión sobre estas variantes GGUF; el rendimiento de reconocimiento no está validado más allá de una prueba con silencio sintético.
- Las transcripciones pueden contener errores y deben ser revisadas por una persona en contextos de alto riesgo (médico, legal, financiero).
- El modelo está limitado al japonés; no se documenta soporte para otros idiomas.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento con acentos, dialectos o ruido de fondo.
- Riesgo de alucinación en ASR: posible generación de texto no presente en el audio, especialmente en segmentos ambiguos o con ruido.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo fuente y citar adecuadamente a los autores originales (DeNA y Third Intelligence).
- Esta conversión no es una release oficial de los autores originales; el crédito de los pesos y el entrenamiento corresponde a DeNA y Third Intelligence.
- El intermedio F32 no se distribuye, lo que limita la reproducibilidad exacta del proceso de cuantización a partir de los artefactos publicados.
- No se documentan requisitos oficiales de hardware ni cifras de latencia, lo que dificulta la planificación de capacidad en producción.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/RumaStack/Haas-ja-v1.0-dialogue-GGUF
- Modelo fuente: https://huggingface.co/dena-ai/Haas-ja-v1.0-dialogue/tree/8722f3f855b2d6a1327d46c2d8d3dfaa842b5890
- Modelo base original: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Herramienta speech.cpp (commit fijado): https://github.com/nyosegawa/speech.cpp/tree/03555100287c118b41d1b475044e5ab1e07baa8c
