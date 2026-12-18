# sulabhkatiyar/indic-tiny-ocr

## Resumen

Indic Tiny OCR es un modelo de reconocimiento de texto en imágenes (OCR) desarrollado por sulabhkatiyar, distribuido en formato ONNX y diseñado para ejecutarse en CPU sin necesidad de GPU. El reconocedor de texto cuenta con aproximadamente 5,6 millones de parámetros y los dos archivos ONNX juntos ocupan unos 27 MB, lo que lo convierte en una opción muy ligera para despliegue en dispositivos con recursos limitados o incluso en el navegador.

El modelo cubre inglés y once idiomas de la India: hindi, marathi, bengalí, asamés, tamil, telugu, kannada, malayo, guyaratí, panyabí y odia. Está pensado para leer texto en fotografías y escaneos de páginas, carteles y señales, con detección de bloques de texto y salida en formato image-to-text.

Se trata de una versión beta: un checkpoint temprano de un modelo todavía en entrenamiento, según indica el propio autor en la model card. La licencia es Apache 2.0 y el repositorio tiene un tamaño de 0,0 GB según los metadatos de Hugging Face, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo OCR en formato ONNX; no se detalla la arquitectura interna) |
| Parametros totales | Aproximadamente 5,6 millones (reconocedor de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; no se especifican cuantizaciones) |
| Idiomas soportados | Inglés, hindi, marathi, bengalí, asamés, tamil, telugu, kannada, malayo, guyaratí, panyabí y odia |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (dos archivos, aproximadamente 27 MB en total) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención ni composición del dataset de entrenamiento). Lo que sí se indica es que el reconocedor de texto tiene aproximadamente 5,6 millones de parámetros y que el modelo se distribuye como dos archivos ONNX con un total de unos 27 MB, ejecutables mediante onnxruntime en CPU.

El modelo se encuentra en estado beta, descrito por el autor como un checkpoint temprano de un modelo en entrenamiento, con una versión completa y mejorada prevista. No se especifican datos sobre número de tokens de entrenamiento, composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas más allá del formato ONNX optimizado para CPU.

## Capacidades

- Reconocimiento de texto en imágenes (OCR) con salida image-to-text.
- Lectura de fotografías y escaneos de páginas, carteles y señales.
- Soporte de doce idiomas: inglés y once idiomas de la India (hindi, marathi, bengalí, asamés, tamil, telugu, kannada, malayo, guyaratí, panyabí y odia).
- Detección de bloques de texto con numeración de regiones en los ejemplos mostrados (los números y cajas son añadidos a la imagen, no parte de la salida).
- Modo de idioma automático en los ejemplos de la model card.
- Ejecución en CPU sin GPU y también en el navegador.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión general ni audio.

## Casos de uso

- Digitalización de carteles y avisos públicos en India: el modelo puede leer carteles multilingües (marathi, inglés, etc.) en fotografías, como se muestra en los ejemplos de la model card, y extraer el texto para su indexación o traducción posterior.
- Procesamiento de documentos escaneados en dispositivos sin GPU: al ejecutarse en CPU con ONNX y ocupar unos 27 MB, es adecuado para digitalizar páginas escaneadas en equipos de bajos recursos o en entornos de borde.
- OCR en el navegador: la ejecución en navegador permite integrar la lectura de texto en aplicaciones web sin enviar imágenes a servidores externos, útil para privacidad y latencia.
- Extracción de texto de señales y paneles informativos: los ejemplos incluyen paneles de información turística y avisos de visitantes, lo que lo hace apto para aplicaciones de accesibilidad o traducción en movilidad.
- Digitalización de avisos administrativos y normativos: puede procesar avisos con listas de normas en varios idiomas, como el ejemplo de las normas para visitantes del GMRT.
- Preprocesamiento para pipelines de NLP: el texto extraído puede alimentar sistemas de búsqueda, clasificación o traducción en aplicaciones que manejen contenido en idiomas índicos.
- Aplicaciones de bajo consumo en dispositivos móviles o embebidos: el tamaño reducido y la ejecución en CPU lo hacen viable en entornos con restricciones de memoria y cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU sin GPU.
- GPU recomendadas: no se requieren GPU; el modelo funciona en CPU.
- Cabe en consumer GPU: sí, aunque no es necesario; el modelo está optimizado para CPU.
- Opciones de despliegue: onnxruntime (librería declarada), ejecución en CPU y en navegador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia cualitativa, el modelo se posiciona como una alternativa ultraligera (aproximadamente 5,6 millones de parámetros, 27 MB en ONNX, ejecución en CPU) frente a sistemas OCR más pesados basados en GPU, pero no se dispone de métricas comparativas verificables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indic Tiny OCR | ~5,6 M (reconocedor) | No disponible | No disponible | Apache 2.0 | Hugging Face (ONNX) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una versión beta: checkpoint temprano de un modelo en entrenamiento, con una versión completa prevista.
- Los ejemplos de la model card contienen pequeños errores de reconocimiento, según admite el propio autor.
- No se documentan sesgos conocidos, pero al cubrir idiomas índicos y estar entrenado con datos limitados, es probable que el rendimiento varíe entre idiomas y scripts.
- Riesgo de alucinación en OCR: no se documenta, pero los errores de reconocimiento observados en los ejemplos indican imprecisiones en caracteres y palabras.
- No se especifican limitaciones de contexto ni de longitud de texto procesable.
- La licencia Apache 2.0 permite uso comercial, pero al ser una beta conviene validar el rendimiento antes de usarlo en producción.
- El repositorio muestra 0 descargas y 0 likes, y un tamaño de 0,0 GB en los metadatos, lo que sugiere que el modelo es reciente o poco validado por la comunidad.
- No se documentan requisitos de preprocesamiento de imagen ni formatos de entrada aceptados.

## Enlaces

- Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-ocr
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
