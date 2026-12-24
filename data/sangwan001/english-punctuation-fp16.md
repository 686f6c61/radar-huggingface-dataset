# sangwan001/english-punctuation-fp16

## Resumen

sangwan001/english-punctuation-fp16 es una conversión a ONNX en precisión FP16 del clasificador de restauración de puntuación y truecasing en inglés `1-800-BAD-CODE/punctuation_fullstop_truecase_english`. Lo publica el usuario sangwan001 como derivado del modelo original, con licencia Apache 2.0, y está orientado a tareas de post-procesado de texto: insertar signos de puntuación (punto, coma, etc.) y corregir mayúsculas y minúsculas en transcripciones o texto sin formato.

El problema que resuelve es habitual en pipelines de ASR (reconocimiento automático del habla) y en texto generado sin puntuación: devolver al texto una estructura legible mediante un clasificador token a token. La conversión a ONNX Runtime en FP16 reduce el tamaño del repositorio a unos 0,1 GB y facilita el despliegue en entornos con ONNX Runtime, manteniendo el tokenizador y la configuración de etiquetas del modelo original sin cambios.

Por su naturaleza, es un modelo pequeño y especializado, no un LLM generativo: no traduce ni transcribe audio, solo etiqueta tokens. Su relevancia es práctica para desarrolladores que necesitan un componente ligero de puntuación en inglés dentro de aplicaciones de subtitulado, dictado o limpieza de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de secuencias (modelo base `1-800-BAD-CODE/punctuation_fullstop_truecase_english`), convertido a grafo ONNX en FP16 |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (ONNX, con `keep_io_types` y `disable_shape_infer` activados) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP16) |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto que predice, para cada token, la etiqueta de puntuación y la capitalización correspondiente. Proviene del modelo de 1-800-BAD-CODE `punctuation_fullstop_truecase_english`, que combina restauración de puntuación (punto, coma y otros signos) con truecasing. La conversión realizada en este repositorio se limita a transformar el grafo original a ONNX Runtime en FP16, manteniendo el tokenizador y la configuración de etiquetas sin modificaciones; el autor incluye un `manifest.json` con tamaños de archivo y sumas SHA-256.

El texto de entrenamiento del modelo original es texto periodístico (news text). No se dispone de información sobre número de tokens, composición detallada del dataset, ni sobre si hubo ajuste con RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas de decodificación o atención.

## Capacidades

- Restauración de puntuación en inglés: predice signos como punto, coma y otros marcadores sobre texto sin puntuar.
- Truecasing: corrige mayúsculas y minúsculas (inicios de frase, nombres propios según el dominio de entrenamiento).
- Clasificación token a token, adecuada para post-procesado de salidas de ASR u OCR.
- Ejecución mediante ONNX Runtime sobre grafo convertido a FP16.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No tiene capacidades de visión, audio ni traducción.

## Casos de uso

- Post-procesado de transcripciones ASR: tras un motor de reconocimiento de voz que produce texto sin puntuar, el modelo añade puntuación y capitalización para generar subtítulos legibles en inglés.
- Limpieza de texto en pipelines de datos: normalización de corpus sin puntuar procedentes de OCR o exportaciones de chat antes de indexarlos en un buscador.
- Subtitulado automático: segmentación y puntuación de guiones o transcripciones para plataformas de vídeo en inglés, con un modelo ligero desplegable en CPU vía ONNX Runtime.
- Sistemas de dictado médico o legal en inglés: recuperación de mayúsculas en nombres y términos tras el reconocimiento de voz, verificando los resultados en el dominio concreto.
- Normalización de texto para modelos posteriores: preparar entradas con puntuación adecuada para tareas de análisis (NER, resumen) que se benefician de límites de frase.
- Integración en aplicaciones embebidas o edge: al tratarse de un grafo ONNX FP16 de ~0,1 GB, puede ejecutarse en dispositivos con recursos limitados usando ONNX Runtime sin necesidad de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa aproximadamente 0,1 GB en FP16, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no documentadas; por el tamaño del grafo puede ejecutarse en CPU con ONNX Runtime y, opcionalmente, en GPU consumer (RTX 4090, etc.) mediante proveedores CUDA de ONNX Runtime.
- Cabe en GPU consumer: sí, con amplia holgura, dado el tamaño del repositorio (~0,1 GB).
- Opciones de despliegue: ONNX Runtime (principal, al ser un grafo ONNX); inferencia en CPU o GPU según los execution providers disponibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia |
|---|---|---|---|---|
| sangwan001/english-punctuation-fp16 | Clasificador ONNX FP16 | en | ONNX | Apache 2.0 |
| 1-800-BAD-CODE/punctuation_fullstop_truecase_english | Modelo original (base) | en | No disponible en esta ficha | No disponible en esta ficha |
| Otros modelos de restauración de puntuación en inglés | No disponible | en | No disponible | No disponible |

El comparativo directo es con el modelo base del que deriva; el rendimiento comparado no está publicado en la información disponible.

## Limitaciones y advertencias

- Entrenado con texto periodístico: el rendimiento puede degradarse en dominios distintos (nombres, jerga técnica, texto conversacional).
- Riesgo de errores en nombres propios, puntuación dentro de números y palabras desconocidas; el autor recomienda validar en el dominio propio.
- Solo soporta inglés; no debe usarse con otros idiomas.
- No transcribe audio ni traduce: es exclusivamente un clasificador de puntuación y capitalización.
- Licencia Apache 2.0: permite uso comercial siempre que se respeten las condiciones de atribución y se conserve el NOTICE.
- Al ser una conversión FP16, la inferencia puede presentar pequeñas diferencias numéricas frente al modelo original; conviene verificar el grafo y los checksums del `manifest.json` antes de desplegar.
- Repositorio con 0 descargas y 1 like en el momento de la redacción: baja adopción verificada, lo que implica menor soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/sangwan001/english-punctuation-fp16
- Modelo base: https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_english
- Revisión concreta referenciada por el autor: https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_english/tree/b26fd1c40e88678859048898218ea4edcc24c84a
