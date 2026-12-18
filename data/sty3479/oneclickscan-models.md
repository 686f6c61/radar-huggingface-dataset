# sty3479/OneClickScan-Models

## Resumen

OneClickScan-Models es un paquete de artefactos de inferencia en formato ONNX y GGUF publicado por el usuario sty3479 para la aplicacion OneClickScan, orientada al procesamiento de documentos y OCR en coreano. No es un unico modelo entrenado por el autor, sino una coleccion curada de modelos de terceros empaquetados para ejecucion en CPU: deteccion de candidatos de pagina (libros y manos), analisis de layout, deteccion de texto, reconocimiento de texto e inpainting para restauracion.

El repositorio agrupa pesos de RF-DETR Small, PP-DocLayoutV4, PP-OCRv6 y Qota OCR, ademas de una referencia a OpenCV LaMa para restauracion de imagenes. La aplicacion anfitriona aporta el runtime, y el repositorio incluye un manifest.json con tamanos y hashes SHA-256 para verificar la integridad de cada archivo antes de instalarlo en la estructura de directorios esperada.

Su relevancia actual es limitada pero concreta: ofrece un pipeline OCR completo y autocontenido, ejecutable sin GPU, para digitalizacion de documentos en coreano. El numero de descargas (26) y de likes (0) indica un proyecto incipiente y de nicho, sin validacion comunitaria significativa ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de modelos: RF-DETR Small (deteccion), PP-DocLayoutV4 (layout), PP-OCRv6 small (deteccion de texto), Qota OCR (reconocimiento de texto) y OpenCV LaMa (inpainting) |
| Parametros totales | 1.720.574.976 (suma de pesos en metadatos del Hub; repartidos entre los distintos componentes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los artefactos se distribuyen en ONNX y GGUF; no se detallan niveles de cuantizacion) |
| Idiomas soportados | Coreano (ko) |
| Licencia | No disponible en los metadatos del repositorio; la model card indica que cada componente conserva la licencia de su repositorio de origen |
| Formato de pesos | ONNX y GGUF; incluye manifest.json con tamanos y SHA-256 |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: es un ensamblaje de modelos especializados que cubren las etapas de un pipeline de digitalizacion documental. La deteccion de candidatos de pagina (libros y manos) usa RF-DETR Small en ONNX; el analisis de layout emplea PP-DocLayoutV4; la deteccion de lineas de texto usa PP-OCRv6 small (detector.onnx mas detector.yml); y el reconocimiento de caracteres usa Qota OCR (recognizer.onnx mas preprocessor_config.json). La restauracion de regiones dañadas se delega a OpenCV LaMa, descargado directamente del repositorio upstream indicado en manifest.json.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de ajuste (RLHF, DPO u otros) para ninguno de los componentes en la informacion proporcionada. El autor tampoco documenta innovaciones tecnicas propias; el valor anadido es la integracion y el empaquetado para CPU con verificacion de integridad mediante hashes.

## Capacidades

- Deteccion de candidatos de pagina: localiza libros y manos en la imagen para recortar la pagina antes del OCR.
- Analisis de layout documental: identifica regiones y bloques de contenido mediante PP-DocLayoutV4.
- Deteccion de texto: localiza lineas y regiones de texto con PP-OCRv6 small.
- Reconocimiento de texto (OCR): extrae el contenido textual con Qota OCR, orientado a coreano.
- Restauracion de imagen: inpainting de regiones dañadas con OpenCV LaMa.
- Ejecucion en CPU: todos los artefactos estan en ONNX o GGUF y el runtime lo aporta la aplicacion anfitriona.
- Verificacion de integridad: manifest.json con tamanos y SHA-256 por archivo.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision generativa o modo de razonamiento: no disponible (no son capacidades de este paquete).
- Capacidades multilingues: limitadas al coreano (ko) segun los metadatos.

## Casos de uso

- Digitalizacion de libros en coreano: el pipeline detecta la pagina (incluida la presencia de manos), analiza el layout, localiza lineas de texto y reconoce caracteres; al ejecutarse en CPU, puede desplegarse en equipos sin GPU para escaneo domestico o de biblioteca.
- Escaneo movil de documentos: la deteccion de candidatos de pagina con RF-DETR Small permite corregir encuadres capturados con camara de telefono antes de aplicar OCR, reduciendo errores por perspectiva.
- Extraccion de texto de PDFs escaneados: PP-DocLayoutV4 separa bloques (parrafos, titulos, tablas) y PP-OCRv6/Qota OCR extraen el texto por region, lo que facilita generar salidas estructuradas en lugar de texto plano.
- Restauracion de documentos deteriorados: OpenCV LaMa rellena manchas, sellos o zonas dañadas antes del reconocimiento, mejorando la tasa de acierto en documentos antiguos.
- Procesamiento por lotes en servidor sin GPU: al ser artefactos ONNX/GGUF para CPU, el paquete encaja en contenedores o servidores de bajo coste para digitalizar archivos historicos en coreano.
- Integracion en aplicaciones de escritorio: la aplicacion anfitriona aporta el runtime y el repositorio solo distribuye pesos, lo que simplifica el empaquetado de un instalador con verificacion SHA-256 en el arranque.
- Verificacion de integridad en despliegues: manifest.json permite comprobar tamanos y hashes antes de instalar los archivos en la estructura de directorios esperada, util en entornos con distribucion automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo previsto; el autor indica que son activos para CPU ("CPU model assets"). No se especifica RAM necesaria.
- GPU recomendadas: no disponible; no se documenta uso en GPU.
- Compatibilidad con GPU de consumo: no disponible; el diseno declarado es para CPU.
- Opciones de despliegue: runtime propio de la aplicacion OneClickScan; los artefactos ONNX pueden ejecutarse con ONNX Runtime y los GGUF con llama.cpp u Ollama, aunque el autor no documenta estas rutas.
- Latencia y throughput: no disponible.
- Tamano en disco: 2,6 GB para el repositorio completo; los pesos suman 1.720.574.976 parametros segun los metadatos del Hub.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneClickScan-Models | Paquete OCR/documentos (ONNX/GGUF, CPU) | 1.720.574.976 (suma de componentes) | No disponible | No disponible (por componente) | Hugging Face, 26 descargas |
| PP-OCRv6 small (PaddlePaddle) | Deteccion de texto | No disponible | No aplica | No disponible en la informacion | Hugging Face (upstream citado) |
| Qota OCR (atonlee) | Reconocimiento de texto | No disponible | No aplica | No disponible en la informacion | Hugging Face (upstream citado) |
| PP-DocLayoutV4 (PaddlePaddle) | Analisis de layout | No disponible | No aplica | No disponible en la informacion | Hugging Face (upstream citado) |

Los tres modelos upstream son los componentes que OneClickScan-Models empaqueta; la comparativa con alternativas independientes (por ejemplo, Tesseract o PaddleOCR completo) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; solo ejecuta tareas de vision y OCR.
- Cobertura linguistica limitada al coreano (ko) segun los metadatos; el rendimiento en otros idiomas no esta documentado.
- Licencia no disponible en el repositorio; cada componente conserva la licencia de su upstream, por lo que el uso comercial exige revisar las licencias de RF-DETR, PP-DocLayoutV4, PP-OCRv6, Qota OCR y OpenCV LaMa individualmente.
- Sin benchmarks publicados: no hay datos de precision, latencia ni throughput que permitan evaluar su calidad frente a alternativas.
- Proyecto sin validacion comunitaria: 26 descargas y 0 likes; no hay evidencia de uso en produccion ni mantenimiento continuado.
- Dependencia de la aplicacion anfitriona: el runtime no se incluye y la instalacion requiere respetar rutas relativas y verificar hashes con manifest.json.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el OCR puede producir transcripciones erroneas en documentos deteriorados o con tipografias inusuales; no se documentan tasas de error.
- No se detallan niveles de cuantizacion ni requisitos de RAM, lo que dificulta planificar despliegues en equipos con memoria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sty3479/OneClickScan-Models
- RF-DETR Small (ONNX): https://huggingface.co/PierreMarieCurie/rf-detr-onnx
- PP-DocLayoutV4 (ONNX): https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_onnx
- PP-OCRv6 small (det ONNX): https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
- Qota OCR: https://huggingface.co/atonlee/Qota-OCR
- OpenCV LaMa (inpainting): https://huggingface.co/opencv/inpainting_lama
