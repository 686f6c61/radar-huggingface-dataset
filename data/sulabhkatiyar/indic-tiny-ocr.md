# sulabhkatiyar/indic-tiny-ocr

## Resumen

Indic Tiny OCR (beta) es un modelo de reconocimiento de texto en imágenes (OCR) desarrollado por el usuario de Hugging Face sulabhkatiyar, orientado a la lectura de texto en inglés y en 11 lenguas de la India: hindi, maratí, bengalí, asamés, tamil, telugu, canarés, malabar, guyaratí, panyabí y oriya. El reconocedor de texto tiene aproximadamente 5,6 millones de parámetros y se distribuye en dos ficheros ONNX que suman unos 27 MB, lo que permite ejecutarlo en CPU convencional sin GPU y también en el navegador.

El modelo resuelve la extracción de texto en fotografías y escaneos de páginas, carteles y señales, con soporte de escrituras índicas que habitualmente quedan fuera de los OCR genéricos entrenados solo en alfabeto latino. Su relevancia radica en el tamaño reducido, la licencia Apache 2.0 y la ejecución en el borde (edge) mediante ONNX Runtime, lo que facilita desplegarlo en dispositivos con recursos limitados.

Se trata de un checkpoint temprano de un modelo todavía en entrenamiento; el autor anuncia una versión completa con un modelo mejorado. El pipeline declarado es image-to-text y la librería asociada es onnxruntime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (reconocedor de texto en dos ficheros ONNX; arquitectura interna no detallada) |
| Parametros totales | ~5,6 millones (reconocedor de texto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ya en formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés, hindi, maratí, bengalí, asamés, tamil, telugu, canarés, malabar, guyaratí, panyabí, oriya |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (dos ficheros, ~27 MB en total) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del reconocedor: solo indica que es un modelo de reconocimiento de texto de unos 5,6 millones de parámetros, empaquetado en dos ficheros ONNX y ejecutable con ONNX Runtime en CPU o en navegador. No se especifica si emplea un backbone convolucional, un encoder tipo transformer o una combinación detector-reconocedor; el pipeline declarado es image-to-text y los ejemplos muestran bloques de texto numerados sobre la imagen, lo que sugiere una etapa de detección de regiones de texto además del reconocedor.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El autor indica explícitamente que se trata de una beta, un checkpoint temprano de un modelo aún en entrenamiento, y que habrá una versión completa con un modelo mejorado.

## Capacidades

- Reconocimiento de texto en imágenes (OCR) sobre fotografías y escaneos de páginas, carteles y señales.
- Soporte multilingüe de 12 idiomas: inglés y 11 lenguas índicas en sus escrituras nativas (devanagari, bengalí, tamil, telugu, canarés, malabar, guyaratí, gurmuji, oriya).
- Modo de idioma automático, según los ejemplos de la model card, que procesan imágenes con texto mixto en maratí e inglés.
- Salida de bloques de texto segmentados por región de la imagen (en los ejemplos aparecen bloques numerados; los números y cajas son anotaciones añadidas a la imagen, no parte de la salida).
- Ejecución en CPU sin GPU y en el navegador mediante ONNX Runtime.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.

## Casos de uso

- Digitalización de carteles y avisos públicos en la India: el modelo lee fotografías de señales y paneles con texto mixto en inglés y lenguas índicas, útil para inventariar normativa o información en espacios públicos sin necesidad de GPU.
- Extracción de texto de documentos escaneados en escrituras índicas: permite convertir escaneos de formularios, folletos o páginas impresas en texto plano para posterior indexación o búsqueda.
- Procesamiento en el borde y en navegador: al ejecutarse con ONNX Runtime en CPU, puede integrarse en aplicaciones web o móviles que necesiten OCR sin enviar imágenes a un servidor.
- Accesibilidad: lectura en voz alta de carteles y avisos para personas con discapacidad visual, con soporte de múltiples escrituras índicas en un modelo de 27 MB.
- Automatización de inventario y logística: lectura de etiquetas y rótulos en almacenes o comercios donde conviven inglés y lenguas regionales, con latencia baja en CPU.
- Extracción de datos de señalética para sistemas de información geográfica o auditoría de espacios públicos: el modelo puede procesar lotes de fotografías de carteles para generar registros textuales geolocalizables.
- Preprocesado para pipelines de traducción o análisis: el texto extraído en lenguas índicas puede alimentar etapas posteriores de traducción automática o clasificación documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo está pensado para ejecutarse en CPU con ONNX Runtime (dos ficheros ONNX de ~27 MB en total).
- GPU recomendadas: no se requiere GPU; no se documentan requisitos de GPU.
- Cabe en cualquier equipo consumer: sí, por el tamaño reducido (~27 MB) y la ejecución en CPU; también en navegador.
- Opciones de despliegue: ONNX Runtime (CPU), ejecución en navegador; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia cualitativa, los OCR genéricos habituales (por ejemplo, Tesseract o modelos de visión-lenguaje grandes) cubren principalmente alfabeto latino o requieren mucho más cómputo, mientras que Indic Tiny OCR se distingue por su tamaño de ~5,6 millones de parámetros, su soporte de 11 lenguas índicas y su ejecución en CPU; no obstante, no hay cifras de precisión disponibles para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Indic Tiny OCR (beta) | ~5,6 M (reconocedor) | no disponible | Apache 2.0 | Hugging Face (ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una beta: checkpoint temprano de un modelo aún en entrenamiento; el autor advierte de que la salida contiene pequeños errores, visibles en los propios ejemplos de la model card.
- Riesgo de errores de reconocimiento en texto denso, manuscrito o con baja resolución; los ejemplos muestran confusiones en caracteres y palabras.
- No se documentan sesgos específicos, pero al estar entrenado sobre imágenes de carteles y páginas reales puede heredar sesgos de esos datos.
- Cobertura lingüística limitada a inglés y 11 lenguas índicas; no se documenta soporte de otras lenguas ni de escrituras no índicas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser una beta conviene validar el rendimiento antes de usarlo en producción.
- No se documentan límites de longitud de contexto ni de tamaño de imagen; el rendimiento en imágenes de alta resolución o con muchas regiones de texto no está cuantificado.
- No hay benchmarks publicados que permitan estimar la precisión frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-ocr
- Demo en el navegador (Space): https://huggingface.co/spaces/sulabhkatiyar/indic-tiny-ocr
