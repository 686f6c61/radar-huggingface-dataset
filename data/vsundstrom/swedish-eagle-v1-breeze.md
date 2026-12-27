# vsundstrom/swedish-eagle-v1-breeze

## Resumen

Swedish Eagle V1 Breeze es un modelo de reconocimiento de texto manuscrito (HTR/OCR) especializado en documentos historicos en sueco, desarrollado por el usuario vsundstrom. Se presenta como la variante mas pequena y rapida de la familia Swedish Eagle V1, junto con Hurricane y Storm, y cubre el flujo completo de transcripcion: deteccion de lineas en la pagina escaneada, estimacion del orden de lectura y reconocimiento del texto.

El modelo cuenta con 6,62 millones de parametros, incluyendo el analisis de pagina, y se distribuye como un paquete ZIP de 12,6 MB con pesos y codigo Python para transcribir lineas sueltas, paginas completas y dobles paginas. Se ejecuta tanto en CPU como en GPU NVIDIA mediante PyTorch.

Su relevancia practica radica en el caso de uso: digitalizacion de archivos historicos suecos con un modelo ligero, rapido (123,1 lineas recortadas por segundo en una RTX 2080 Ti) y con una licencia permisiva (CC BY 4.0 para pesos y documentacion, Apache 2.0 para el codigo de inferencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (basada en Riksarkivet/swedish-lion-kraken-ppocrv6-small-handwritten, familia PP-OCRv6) |
| Parametros totales | 6,62 M (incluye analisis de pagina) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision a texto por lineas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sueco (sv) |
| Licencia | CC BY 4.0 (pesos y documentacion); Apache 2.0 (codigo de inferencia original) |
| Formato de pesos | PyTorch y ONNX (distribucion en ZIP de 12,6 MB) |

## Arquitectura y entrenamiento

Breeze es un modelo de vision a texto (pipeline `image-to-text`) afinado a partir de Riksarkivet/swedish-lion-kraken-ppocrv6-small-handwritten. Segun la model card, procesa trazos individuales de escritura en el contexto de la linea completa y suaviza los bordes de cada recorte para reducir la interferencia de lineas cercanas. El modelo integra ademas la deteccion de lineas en la pagina, la estimacion del orden de lectura y una comprobacion de texto potencialmente omitido.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otras tecnicas de alineacion. La model card indica que se usaron resultados previos sobre el conjunto de prueba de lineas suecas para mejorar la lectura de lineas largas, y advierte de que no se conoce con certeza que documentos aparecieron en los datos de entrenamiento de cada modelo upstream. Se evalua con metricas CER (tasa de error de caracter).

## Capacidades

- Reconocimiento de texto manuscrito en sueco sobre documentos historicos escaneados.
- Deteccion automatica de lineas de texto en la pagina completa.
- Estimacion del orden de lectura y comprobacion de texto potencialmente omitido.
- Transcripcion de lineas recortadas individuales (`--line`).
- Procesamiento de paginas completas y dobles paginas.
- Generacion de un fichero `review.html` que muestra el texto junto al escaneo para revisar nombres, fechas, notas marginales y orden de columnas.
- Exportacion en varios formatos y soporte de PDF (documentado en el repositorio GitHub).
- Inferencia en CPU o GPU NVIDIA mediante PyTorch, con soporte ONNX.
- No dispone de tool calling, agentes ni razonamiento multi-paso: es un modelo puro de OCR/HTR.

## Casos de uso

- Digitalizacion de archivos historicos suecos: el modelo detecta lineas y transcribe paginas completas de registros parroquiales o actas gestionadas por archivos como Riksarkivet, y el modo revisión permite validar manualmente nombres y fechas.
- Procesamiento masivo de expedientes judiciales en finlandes con escritura sueca: el benchmark de 13.344 lineas de registros judiciales finlandeses muestra un CER del 5,88%, adecuado para lotes de documentos homogeneos.
- Revision asistida de notas marginales y columnas: el fichero `review.html` superpone la transcripcion al escaneo original, lo que permite al archivista comprobar orden de lectura y omisiones en paginas con estructura compleja.
- Pipelines de microfilmado o escaneado de bajo presupuesto: con 6,62 M de parametros y 12,6 MB de distribucion, puede ejecutarse en CPU o en GPU consumer y procesar cientos de lineas por segundo en una RTX 2080 Ti.
- Extraccion de datos genealogicos: transcripcion de libros de nacimientos, matrimonios y defunciones para alimentar bases de datos genealogicas con revision manual.
- Investigacion en humanidades digitales: generacion de corpus de texto a partir de fuentes manuscritas suecas con licencia CC BY 4.0, apto para publicar resultados y redistribuir datos derivados.
- Integracion en un flujo de preprocesado con exportacion a multiples formatos: el paquete incluye codigo Python para leer lineas, paginas y dobles paginas y exportar resultados, lo que facilita la integracion en scripts de digitalizacion.

## Benchmarks y rendimiento

La model card reporta resultados de CER (menor es mejor) en pruebas de pagina completa y de lineas individuales:

| Prueba | Unidad | Errores | CER Breeze |
|---|---:|---:|---:|
| 200 paginas completas | Caracteres | 29.826 | 8,47% |
| 96 paginas completas | Caracteres | 14.303 | 8,37% |

| Coleccion de lineas | Lineas | CER Breeze | CER Swedish Lion Small |
|---|---:|---:|---:|
| Archivos suecos | 6.358 | 8,49% | 9,48% |
| Registros judiciales finlandeses | 13.344 | 5,88% | 5,58% |

El 200-page test compara los tres modelos Eagle; el 96-page test incluye tambien Swedish Lion Large. Ambas pruebas comparten 51 escaneos y cubren deteccion de lineas, orden de lectura y transcripcion. En la prueba sueca los dos modelos usaron el mismo escalado de imagen y ajustes de decodificacion. Breeze es mas grande que Swedish Lion Small y supera a este en la prueba sueca (8,49% frente a 9,48%) pero queda ligeramente por detras en la prueba finlandesa (5,88% frente a 5,58%).

Rendimiento medido: 123,1 lineas recortadas por segundo en una RTX 2080 Ti, con lotes de 16 tras calentamiento en la prueba de lineas suecas, excluyendo carga de imagen y deteccion de lineas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 6,62 M de parametros, el modelo es de tamano reducido y cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: el autor reporta pruebas en una RTX 2080 Ti; al ser un modelo pequeno es compatible con GPUs consumer como RTX 3060, RTX 4060 o superiores. Tambien puede ejecutarse en CPU.
- Ejecucion en consumer GPU: si, con margen amplio.
- Opciones de despliegue: paquete ZIP con codigo Python y PyTorch (CPU o GPU con build CUDA), soporte ONNX; la model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 123,1 lineas recortadas por segundo en una RTX 2080 Ti (lotes de 16, tras calentamiento, excluyendo carga de imagen y deteccion de lineas). No se reportan cifras de latencia por pagina ni rendimiento en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | CER sueco (lineas) | CER finlandes (lineas) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Swedish Eagle V1 Breeze | 6,62 M | HTR sueco con analisis de pagina | 8,49% | 5,88% | CC BY 4.0 (pesos) / Apache 2.0 (codigo) | HF + ZIP 12,6 MB |
| Swedish Lion Small (base) | No disponible | HTR sueco | 9,48% | 5,58% | No disponible | No disponible |
| Swedish Eagle V1 Storm / Hurricane | No disponible en la informacion | HTR sueco (variantes mayores) | No disponible | No disponible | No disponible | Coleccion HF de vsundstrom |
| Swedish Lion Large | No disponible | HTR sueco | No disponible (incluido en el 96-page test) | No disponible | No disponible | No disponible |

La model card indica que Breeze es la variante mas pequena y rapida de la familia Eagle V1; no se proporcionan tablas comparativas detalladas de Storm y Hurricane en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta sueco (sv) como idioma; no se ha evaluado en otros idiomas.
- El CER de pagina completa ronda el 8,4-8,5%, lo que implica errores frecuentes de caracteres en documentos complejos; la model card recomienda el modo revisión para validar nombres, fechas y notas marginales.
- El propio autor advierte de que no se conoce con certeza que documentos aparecieron en los datos de entrenamiento de los modelos upstream, lo que limita la fiabilidad de las comparativas y puede introducir solapamiento entre train y test.
- El modelo esta afinado sobre `Riksarkivet/swedish-lion-kraken-ppocrv6-small-handwritten`; las condiciones de licencia de ese modelo base pueden afectar al uso derivado, y el autor remite a NOTICE.md para la atribucion y terminos de terceros.
- El reconocimiento se limita a lineas manuscritas; no se describe soporte para texto impreso, tablas complejas, formulas, vision general ni audio.
- La interfaz de linea de comandos y la interfaz de revision estan en sueco, lo que puede suponer una barrera para usuarios no suecohablantes.
- La model card marca `inference: false`, por lo que no se puede usar el widget de inferencia de Hugging Face; es necesario descargar el ZIP y ejecutar el codigo localmente.
- El repositorio ocupa 0,0 GB segun los metadatos de Hugging Face; los pesos se distribuyen en un ZIP externo de 12,6 MB con verificacion SHA-256.
- No se han publicado datos sobre sesgos, robustez frente a escritura manuscrita con tinta degradada o papel deteriorado, ni sobre alucinaciones de texto (riesgo inherente en OCR).

## Enlaces

- Hugging Face: https://huggingface.co/vsundstrom/swedish-eagle-v1-breeze
- Descarga directa del ZIP: https://huggingface.co/vsundstrom/swedish-eagle-v1-breeze/resolve/main/Swedish-Eagle-V1-Breeze.zip?download=true
- Coleccion Swedish Eagle V1: https://huggingface.co/collections/vsundstrom/swedish-eagle-v1-6b3117cf4fdd601f517ac540
- Variante Hurricane: https://huggingface.co/vsundstrom/swedish-eagle-v1-hurricane
- Variante Storm: https://huggingface.co/vsundstrom/swedish-eagle-v1-storm
- Repositorio GitHub: https://github.com/vsundstrom/swedish-eagle
- Guia de ejecucion: https://github.com/vsundstrom/swedish-eagle/blob/main/RUNNING.md
- Benchmarks y metodos: https://github.com/vsundstrom/swedish-eagle/tree/main/benchmarks
- Modelo base: https://huggingface.co/Riksarkivet/swedish-lion-kraken-ppocrv6-small-handwritten
