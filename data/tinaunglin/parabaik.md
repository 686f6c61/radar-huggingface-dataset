# tinaunglin/parabaik

## Resumen

Parabaik (ပုရပိုက်) es un adaptador LoRA en castellano para reconocimiento óptico de caracteres (OCR) de birmano, publicado por el usuario `tinaunglin` sobre el modelo base `opendatalab/MinerU2.5-Pro-2605-1.2B`, un modelo multimodal image-text-to-text de 1.200 millones de parámetros desarrollado por OpenDataLab. El adaptador cubre lectura de texto impreso y manuscrito, detección de partes de página (títulos, tablas, logos, firmas y sellos), reconocimiento de tablas celda a celda y lectura de páginas completas.

La relevancia actual del proyecto reside en que el modelo base no era capaz de leer birmano y, tras el ajuste con LoRA de rango 16 y 19 millones de parámetros entrenables, el adaptador reduce la tasa de error en caracteres manuscritos al 8,9% en su versión v5, frente al 33,5% de la versión v4. El entrenamiento de la v5 continuó desde la v4 durante 3.000 pasos sobre 48.000 ejemplos, con un coste computacional de 3 horas y 38 minutos en una única RTX 5080. El checkpoint publicado corresponde al paso 2.500, seleccionado por su mejor resultado en un conjunto de validación independiente de escritura manuscrita.

El modelo se distribuye como adaptador PEFT (safetensors) con licencia Apache 2.0, mantiene la ventana de contexto del modelo base (no detallada en la información disponible) y está orientado a despliegue local en GPU propia, de modo que los documentos no salen del entorno del usuario. El repositorio ocupa 0,2 GB e incluye los subdirectorios de versiones v3, v4 y v5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, 19M parámetros entrenables) sobre un modelo base multimodal image-text-to-text Qwen2-VL (MinerU2.5-Pro-2605-1.2B) |
| Parametros totales | 1.200 millones en el modelo base; el adaptador añade 19 millones de parámetros entrenables |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de la model card usa bfloat16) |
| Idiomas soportados | Birmano (`my`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); el modelo base se carga desde Hugging Face |
| Libreria | PEFT |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 0,2 GB |
| Subdirectorios de versiones | v3, v4, v5 |
| Revision del modelo base | bff20d4ae2bf202df9f45284b4d43681555a97ed |

## Arquitectura y entrenamiento

El adaptador se construye sobre `opendatalab/MinerU2.5-Pro-2605-1.2B`, un modelo multimodal de 1,2B parámetros con arquitectura Qwen2-VL (la model card muestra la carga mediante `Qwen2VLForConditionalGeneration`, `AutoProcessor` y `PeftModel`). Sobre esa base se aplica un LoRA de rango 16 con 19 millones de parámetros entrenables, lo que permite especializar el modelo en OCR de birmano sin reentrenar los pesos completos. El adaptador se publica como checkpoint PEFT en safetensors y se carga con `PeftModel.from_pretrained` indicando el subdirectorio correspondiente (`v5`, `v4` o `v3`).

El entrenamiento de la v5 continuó desde la v4 durante 3.000 pasos sobre 48.000 ejemplos, con un tiempo de cómputo de 3 horas y 38 minutos en una RTX 5080. El checkpoint publicado es el del paso 2.500, elegido por ser el mejor en un conjunto separado de escritura manuscrita. Los datos de entrenamiento proceden de varias fuentes: el Burmese Handwritten Sentence Dataset de Ah Maung Oo y DatarrX (CC BY 4.0), el dataset `alexbeatson/burmese_ocr_data` de Alexander Beatson (escaneos de la Burma Library, dominio público), texto de my.wikipedia.org (CC BY-SA 4.0), FineWeb-2 (ODC-By 1.0), y fuentes tipográficas con licencia SIL Open Font License 1.1 (Noto Sans Myanmar, Noto Serif Myanmar, Padauk, MasterpieceYayChanZin, MasterpieceUniHand, MasterpieceSpringRev y SM01 WaTokeLay). Para pruebas se utilizó `pndaza/surya-ocr-burmese-books` (CC BY-NC-SA 4.0), sin incluir páginas de ese dataset en el repositorio.

No se detalla en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de texto birmano impreso y manuscrito.
- Detección de partes de página mediante la instrucción `Layout Detection:`, con cajas en formato (izquierda, arriba, derecha, abajo) escaladas de 0 a 1000 y en orden de lectura; los logos se devuelven como `image`.
- Reconocimiento de tablas celda a celda mediante la instrucción `Table Recognition:`, con marcas `<fcel>` para celdas con contenido, `<ecel>` para celdas vacías y `<nl>` para fin de fila.
- Reconocimiento de texto mediante la instrucción `Text Recognition:`.
- Salida exclusivamente en Unicode (no genera Zawgyi).
- Capacidad de operar como modelo image-text-to-text sobre recortes de línea, párrafo, tabla o página completa.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision general más allá del OCR, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Digitalización de manuscritos birmanos: el adaptador reduce el error en caracteres manuscritos al 8,9% frente al 33,5% de la v4, por lo que resulta adecuado para transcribir colecciones escritas a mano donde las versiones anteriores no eran viables, verificando manualmente las transcripciones críticas.
- Procesamiento de escaneos de bibliotecas: con un error de 1,2% en caracteres sobre escaneos reales de biblioteca, es adecuado para ingerir fondos digitalizados procedentes de la Burma Library y otras colecciones en pipelines de digitalización masiva.
- Reconocimiento de formularios, recibos y comprobantes: permite localizar títulos, tablas, firmas y sellos mediante `Layout Detection:` y leer las tablas celda a celda mediante `Table Recognition:`, con la advertencia de que la detección de partes de página se evaluó con un 99,3% en páginas de prueba generadas por ordenador y no se ha probado todavía en recibos o facturas reales.
- Extracción de texto de libros impresos: con un 3,7% de error en caracteres sobre libros reales, es útil para convertir libros birmanos en texto digitalizados y editables.
- Lectura de texto generado por ordenador: con un error del 1,1% en texto empresarial generado por ordenador, es adecuado para procesar documentos digitales con formato birmano.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en GPU propia y no requerir servicios externos, permite procesar documentos sensibles sin enviarlos a terceros.
- Investigación en OCR birmano: el adaptador y sus subdirectorios v3, v4 y v5 permiten comparar versiones y reutilizar la técnica de ajuste LoRA sobre MinerU2.5-Pro como línea base para futuros trabajos.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan las versiones v4 y v5 del adaptador:

| Metrica | v4 | v5 |
|---|---|---|
| Manuscrito: caracteres mal leidos | 33,5% | 8,9% |
| Libros reales: caracteres mal leidos | 4,2% | 3,7% |
| Escaneos reales de biblioteca: caracteres mal leidos | 1,2% | 1,2% |
| Texto empresarial generado por ordenador: caracteres mal leidos | 0,6% | 1,1% |
| Recibos, comprobantes y formularios: partes de pagina localizadas | 86,7% | 99,3% |

La puntuación de manuscrito procede de 150 imágenes cuyos escritores y frases no aparecen en el entrenamiento. La métrica de localización de partes de página se midió sobre páginas de prueba generadas por ordenador, y la model card advierte de que no se han probado todavía recibos o facturas reales, por lo que se esperan puntuaciones inferiores en ese escenario.

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Modelo base de 1,2B parámetros en bfloat16; el adaptador añade 19 millones de parámetros entrenables, con un repositorio de 0,2 GB.
- El entrenamiento de 3.000 pasos sobre 48.000 ejemplos se realizó en 3 horas y 38 minutos con una única RTX 5080.
- El ejemplo de inferencia de la model card emplea `device_map="auto"` y `torch.bfloat16`, sin detallar la VRAM exacta necesaria; no se dispone de medición de VRAM para cuantizaciones concretas.
- Opciones de despliegue documentadas: librerías `transformers`, `peft`, `torch`, `torchvision`, `pillow` y `accelerate`. No se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parabaik v5 (adaptador sobre MinerU2.5-Pro-2605-1.2B) | 1,2B base + 19M adaptador | No disponible | OCR de birmano (impreso y manuscrito, tablas, layout) | Apache 2.0 | Hugging Face (`tinaunglin/parabaik`) |
| MinerU2.5-Pro-2605-1.2B | 1,2B | No disponible | OCR y comprension de documentos multimodal de uso general; no lee birmano | Apache 2.0 (segun la model card) | Hugging Face (`opendatalab/MinerU2.5-Pro-2605-1.2B`) |
| Parabaik v4 | 1,2B base + adaptador LoRA | No disponible | Version anterior de OCR de birmano | Apache 2.0 | Hugging Face (subdirectorio `v4`) |

No se dispone de datos de benchmark de modelos comparables en la información proporcionada. La comparativa se limita a la base y versiones anteriores del propio proyecto; no se conocen resultados de OCR birmano de terceros en la información disponible.

## Limitaciones y advertencias

- Aproximadamente 1 de cada 11 caracteres manuscritos sigue siendo incorrecto; conviene revisar manualmente cualquier transcripción crítica.
- Ocasionalmente inserta una palabra extranjera aislada dentro de texto birmano o entra en bucles de repetición.
- La localización de partes de página y la lectura de texto son pasos separados: el modelo no convierte una página completa en un documento estructurado por sí solo.
- Solo produce Unicode; no genera salida en Zawgyi.
- La detección de partes de página en recibos, comprobantes y formularios reales no ha sido probada; la puntuación del 99,3% corresponde a páginas de prueba generadas por ordenador.
- En texto empresarial generado por ordenador la v5 empeora ligeramente respecto a la v4 (1,1% frente a 0,6% de caracteres mal leídos).
- El repositorio no incluye páginas del dataset `surya-ocr-burmese-books` (CC BY-NC-SA 4.0), pero ese dataset se utilizó solo para pruebas; conviene revisar las licencias de las fuentes de entrenamiento (Wikipedia CC BY-SA 4.0, FineWeb-2 ODC-By 1.0 sujeta a los términos de Common Crawl, fuentes SIL OFL 1.1) si se redistribuyen datos derivados.
- La licencia del adaptador y del modelo base es Apache 2.0; las fuentes conservan sus propias licencias.
- No se proporcionan mediciones de sesgos, alucinación estructural ni rendimiento fuera del birmano; el modelo está entrenado solo para el idioma birmano y no se garantiza su comportamiento en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinaunglin/parabaik
- Modelo base: https://huggingface.co/opendatalab/MinerU2.5-Pro-2605-1.2B
- Dataset Burmese Handwritten Sentence Dataset: https://huggingface.co/datasets/DatarrX/Burmese-Handwritten-Sentence-Dataset
- Dataset Burmese OCR data: https://huggingface.co/datasets/alexbeatson/burmese_ocr_data
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset surya-ocr-burmese-books (solo pruebas): https://huggingface.co/datasets/pndaza/surya-ocr-burmese-books
- Imagen de referencia del Museo Metropolitano: https://www.metmuseum.org/art/collection/search/744940
