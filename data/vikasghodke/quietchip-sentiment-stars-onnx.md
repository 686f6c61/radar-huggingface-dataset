# vikasghodke/quietchip-sentiment-stars-onnx

## Resumen

`vikasghodke/quietchip-sentiment-stars-onnx` es una versión cuantizada a 4 bits en formato ONNX del modelo `nlptown/bert-base-multilingual-uncased-sentiment` (MIT, de NLP Town), una red BERT base multilingüe entrenada para clasificar reseñas en una escala de 1 a 5 estrellas. El modelo original predice la valoración en estrellas a partir de texto en inglés, neerlandés, alemán, francés, italiano y español.

El autor, vikasghodke, ha empaquetado los pesos y la tabla de vocabulario en 4 bits con tamaño de bloque 64, partiendo del ONNX en precisión completa de `Xenova/bert-base-multilingual-uncased-sentiment`. No se ha reentrenado ni eliminado nada del modelo original: es una conversión de cuantización orientada a inferencia en navegador mediante Transformers.js.

Su relevancia radica en el tamaño reducido (98 MB frente a 670 MB en precisión completa) con una precisión prácticamente idéntica (72,2 % de acierto frente a 72,2 % del modelo completo y 72,7 % del de 8 bits), lo que lo hace útil para análisis de sentimiento en cliente sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder, uncased) |
| Parametros totales | no disponible (modelo base BERT base, ~110 M en el original; no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERT base original: 512 tokens; no confirmado en la ficha) |
| Tipos de cuantizacion | 4 bits con tamano de bloque 64 (ONNX); el autor compara tambien con 8 bits |
| Idiomas soportados | en, nl, de, fr, it, es |
| Licencia | MIT |
| Formato de pesos | ONNX (cuantizado a 4 bits) |

## Arquitectura y entrenamiento

El modelo subyacente es un BERT base multilingüe sin distinción de mayúsculas, con una cabeza de clasificación para predicción de valoración en estrellas (5 clases). La ficha no detalla el proceso de entrenamiento del modelo base ni el número de tokens utilizados; únicamente indica que la conversión a 4 bits se realizó a partir del ONNX en precisión completa de `Xenova/bert-base-multilingual-uncased-sentiment` sin reentrenamiento ni eliminación de componentes.

La innovación técnica de esta variante es la cuantización de pesos y tabla de vocabulario a 4 bits con bloque de 64, que reduce el tamaño de 670 MB a 98 MB manteniendo la precisión en la tarea de clasificación de sentimiento. El autor reporta que en idiomas no previstos (japonés, chino, ruso, árabe, hindi) el rendimiento cae unos 2 puntos respecto al archivo de 8 bits.

## Capacidades

- Clasificación de sentimiento en escala de 1 a 5 estrellas a partir de reseñas de texto.
- Clasificación multilingüe en inglés, neerlandés, alemán, francés, italiano y español.
- Devuelve las 5 etiquetas con sus puntuaciones (`top_k: 5`), lo que permite obtener la distribución completa de estrellas.
- Ejecución en navegador mediante Transformers.js y ONNX Runtime Web.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Análisis de sentimiento en cliente web: el modelo puede ejecutarse directamente en el navegador con Transformers.js (98 MB), lo que permite analizar reseñas de usuarios sin enviar datos a un servidor y sin coste de inferencia en la nube.
- Moderación y priorización de reseñas en comercio electrónico: clasificar automáticamente reseñas de Amazon, Yelp o tiendas propias en 1-5 estrellas para detectar opiniones negativas y enrutarlas a atención al cliente.
- Procesamiento por lotes de encuestas de satisfacción: puntuar respuestas abiertas en seis idiomas europeos y agregar resultados por producto o región.
- Análisis de opiniones en redes sociales: extraer la distribución de estrellas de tuits o comentarios para monitorizar la percepción de una marca en tiempo casi real.
- Enriquecimiento de datasets para entrenamiento: etiquetar automáticamente grandes volúmenes de texto con valoraciones aproximadas antes de un etiquetado humano fino.
- Aplicaciones de escritorio o extensiones de navegador: al ser un ONNX de 98 MB, cabe en extensiones y apps locales donde no se puede desplegar un servidor de inferencia.
- Filtrado previo en pipelines de análisis: usar la puntuación de estrellas como señal barata para decidir qué textos requieren un modelo más grande o revisión humana.

## Benchmarks y rendimiento

El autor reporta la proporción de textos con la etiqueta correcta (positivo, neutro, negativo) sobre 4.502 textos públicos en los seis idiomas (reseñas de Amazon, Yelp y libros, MTEB, tuits):

| Archivo | Tamano | Acierto |
|---|---|---|
| Precision completa | 670 MB | 72,2 % |
| 8 bits | 169 MB | 72,7 % |
| Este archivo (4 bits) | 98 MB | 72,2 % |

En idiomas no previstos (japonés, chino, ruso, árabe, hindi) el rendimiento es aproximadamente 2 puntos inferior al archivo de 8 bits. No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un ONNX de 98 MB cuantizado a 4 bits, la huella en memoria es muy reducida (del orden de cientos de MB incluyendo el runtime de ONNX), aunque la ficha no proporciona cifras exactas.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU y en navegador con ONNX Runtime Web. En GPU, cualquier tarjeta consumer es sobrada.
- Cabe en cualquier GPU consumer (incluso integradas) y en dispositivos móviles.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers` con `dtype: 'q4'`), ONNX Runtime (Web, Python, C++), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (4 bits ONNX) | ~110 M (BERT base, no confirmado) | no disponible | en, nl, de, fr, it, es | MIT | ONNX 4 bits (98 MB) |
| nlptown/bert-base-multilingual-uncased-sentiment | ~110 M (BERT base) | no disponible | en, nl, de, fr, it, es | MIT | safetensors / PyTorch |
| Xenova/bert-base-multilingual-uncased-sentiment (ONNX) | ~110 M (BERT base) | no disponible | en, nl, de, fr, it, es | MIT | ONNX (precisión completa, 670 MB) |

La ventaja de esta variante es el tamaño (98 MB frente a 670 MB) con precisión equivalente (72,2 % en ambos casos). No se dispone de datos comparativos frente a otros modelos de análisis de sentimiento multilingüe en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado para reseñas y puede degradarse en textos fuera de ese dominio (noticias, documentación técnica, conversación informal).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en textos ambiguos, sarcásticos o con sentimiento mixto.
- En idiomas no soportados (japonés, chino, ruso, árabe, hindi) el rendimiento cae aproximadamente 2 puntos respecto al archivo de 8 bits.
- La cuantización a 4 bits puede introducir pequeñas diferencias numéricas respecto al modelo en precisión completa; el autor reporta precisión equivalente en la tarea evaluada.
- La licencia MIT del modelo base permite uso comercial, pero conviene verificar los términos del modelo original `nlptown/bert-base-multilingual-uncased-sentiment`.
- No es un modelo generativo: no produce texto, solo etiquetas y puntuaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/vikasghodke/quietchip-sentiment-stars-onnx
- Modelo base: https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment
- ONNX de referencia: https://huggingface.co/Xenova/bert-base-multilingual-uncased-sentiment
- Demo en navegador: https://quietchip.com/sentiment-analyzer/
