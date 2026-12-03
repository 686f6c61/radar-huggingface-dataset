# sebekblessing/holo-manga-translate

## Resumen

Holo Manga translation pack es un conjunto de modelos empaquetados por el desarrollador sebekblessing para la aplicación Holo Manga, una herramienta de traducción de manga en dispositivo. No es un modelo único de lenguaje, sino un pipeline de cuatro componentes especializados: un detector de viñetas y texto (`sorter`), un segmentador de letras (`tracer`) y dos lectores OCR de línea para japonés, chino y coreano. El paquete se distribuye en formato TensorFlow Lite float32 con tamaños de entrada fijos, pensado para ejecutarse en teléfono, y una variante ONNX para escritorio.

El objetivo del conjunto es localizar el texto en una página de manga y extraerlo en el dispositivo, de modo que solo las cadenas de texto resultantes se envíen al servicio de traducción que el usuario elija. Esto reduce la exposición de la imagen original y permite que la app funcione con distintos motores de traducción. La relevancia actual reside en que es un ejemplo práctico de OCR especializado en dominios difíciles (texto vertical japonés, tipografías de manga) empaquetado para inferencia en el borde.

El repositorio ocupa 0,3 GB y contiene pesos convertidos desde publicaciones originales de terceros, con licencias Apache-2.0 y MIT según el componente. No hay información sobre el número de parámetros de cada submodelo ni sobre el rendimiento en benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de deteccion y OCR (detector de texto/viñetas, segmentador de mascara de texto y reconocedores de linea tipo PP-OCR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | float32 (TFLite float32; ONNX sin cuantizar) |
| Idiomas soportados | japones, chino y coreano (OCR); la traduccion depende del servicio externo |
| Licencia | Apache-2.0 (global); `tracer` bajo MIT |
| Formato de pesos | TensorFlow Lite (`.tflite`) y ONNX (`.onnx` para escritorio) |

## Arquitectura y entrenamiento

El paquete agrupa cuatro modelos independientes con entradas de tamaño fijo. `sorter.tflite` procesa una pagina de 640x640 y detecta globos, texto dentro de globos y texto sobre el dibujo; deriva de `ogkalu/comic-text-and-bubble-detector` (variante float v4-s, commit `5084e7d`). `tracer.tflite` recibe un recorte de 384x384 y genera la mascara de las letras dentro de una caja de texto, a partir de `TareHimself/comic-text-mask` (licencia MIT). Los lectores `reader-ja`, `reader-zh` y `reader-ko` procesan una linea de 48x640 y provienen de la familia PP-OCR (PP-OCRv6 small para japones y chino, PP-OCRv5 mobile para coreano). Los archivos `.dict.txt` contienen las listas de caracteres de cada lector.

La conversion se realizo con la herramienta `tools/convert-translate` del repositorio de Holo Manga, fijando los tamanos de entrada y manteniendo precision float32. La version de escritorio reutiliza las publicaciones originales en ONNX sin modificaciones y se ejecuta sobre ONNX Runtime en CPU. No se dispone de informacion sobre los datos de entrenamiento originales de cada submodelo, el numero de tokens o imagenes, ni sobre procesos de ajuste fino o RLHF.

## Capacidades

- Deteccion de globos de dialogo, texto en globos y texto integrado en el dibujo sobre una pagina completa de 640x640.
- Segmentacion de letras dentro de una caja de texto mediante mascara binaria a partir de un recorte de 384x384.
- Reconocimiento OCR de lineas de texto en japones, chino y coreano con tamanos de entrada fijos de 48x640.
- Extraccion local del texto para enviar unicamente las cadenas al servicio de traduccion elegido por el usuario.
- Ejecucion en dispositivo mediante TensorFlow Lite (movil) y ONNX Runtime (escritorio).
- Verificacion de integridad de cada descarga mediante sumas SHA256 incluidas en `SHA256SUMS`.
- No incluye generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente.

## Casos de uso

- Traduccion de manga en el movil: la app ejecuta `sorter` sobre la pagina, `tracer` sobre cada caja detectada y el lector correspondiente al idioma para obtener el texto, que se envia al traductor externo. Adecuado por el tamano reducido de los modelos y el uso de TFLite.
- Lectura de manga japones con texto vertical: el lector `reader-ja` esta derivado de un modelo especifico de manga (`PP-OCRv6_small_rec_manga`), lo que mejora el reconocimiento frente a OCR generico en tipografias y orientaciones no convencionales.
- Localizacion de texto sobre el dibujo (no solo en globos): `sorter` distingue texto en globos y texto sobre el arte, util para carteles, onomatopeyas y anotaciones del autor.
- Procesamiento por lotes en escritorio: la variante ONNX permite ejecutar el mismo pipeline en Windows y Linux sobre CPU, sin GPU, para digitalizar capitulos completos.
- Integracion en visores o lectores de terceros: al ser modelos TFLite de entrada fija y licencia permisiva, se pueden incorporar en apps de lectura que necesiten extraer texto antes de traducir.
- Privacidad en la traduccion: al extraer el texto en el dispositivo, solo se transmiten cadenas de texto y no la imagen de la pagina, lo que reduce la exposicion de contenido.
- Verificacion de integridad en produccion: las sumas SHA256 permiten que la app valide cada descarga y detecte archivos corruptos o manipulados antes de ejecutarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en movil (TFLite en CPU/GPU integrada); en escritorio, los modelos ONNX se ejecutan en CPU segun la model card.
- GPU recomendadas: no se especifican; el diseno apunta a inferencia en dispositivo sin GPU dedicada.
- Cabe en GPU de consumo: no se indica; el enfoque es CPU y aceleradores moviles.
- Opciones de despliegue: TensorFlow Lite (movil) y ONNX Runtime (escritorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Idiomas OCR | Licencia | Formato |
|---|---|---|---|---|---|
| Holo Manga translation pack | Pipeline deteccion + OCR | 640x640, 384x384, 48x640 | ja, zh, ko | Apache-2.0 / MIT | TFLite, ONNX |
| ogkalu/comic-text-and-bubble-detector | Detector de texto y globos | no disponible | no disponible | Apache-2.0 | no disponible |
| TareHimself/comic-text-mask | Segmentador de mascara de texto | no disponible | no disponible | MIT | no disponible |
| PaddlePaddle PP-OCRv6 small | OCR de linea | no disponible | chino (base) | Apache-2.0 | ONNX |

Los tres primeros son componentes de origen del paquete; la comparativa se limita a ellos porque no se dispone de datos de rendimiento de alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de traduccion: solo extrae texto; la calidad de la traduccion depende del servicio externo que el usuario configure.
- Los tamanos de entrada son fijos (640x640, 384x384, 48x640), lo que puede degradar el OCR en lineas muy largas o en paginas con recortes no ajustados.
- Solo cubre OCR de japones, chino y coreano; no hay lectores para otros idiomas en el paquete.
- No se dispone de datos sobre sesgos, tasas de error ni robustez ante tipografias manuscritas o ruido.
- Riesgo de alucinacion del OCR: los reconocedores pueden producir caracteres incorrectos en texto de bajo contraste o con glifos poco frecuentes.
- Licencias mixtas: `tracer` es MIT y el resto Apache-2.0; conviene revisar la procedencia de cada archivo antes de redistribuirlo.
- El repositorio tiene un numero bajo de descargas (106) y ningun like, por lo que la validacion comunitaria es escasa.
- La fecha de creacion indicada (2026) no es verificable en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sebekblessing/holo-manga-translate
- Detector de origen: https://huggingface.co/ogkalu/comic-text-and-bubble-detector
- Segmentador de origen: https://huggingface.co/TareHimself/comic-text-mask
- Lector japones de origen: https://huggingface.co/fumetodev/PP-OCRv6_small_rec_manga
- Lector chino de origen: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- Lector coreano de origen: https://huggingface.co/PaddlePaddle/korean_PP-OCRv5_mobile_rec
