# UyghurReferenceTexts/uyghur-indra-ocr

## Resumen

uyghur-indra-ocr es un modelo de OCR especializado en texto uigur impreso en alfabeto arabe (escritura ئۇيغۇر), desarrollado por el proyecto independiente UyghurReferenceTexts mediante ajuste fino (fine-tuning) de Datalab Indra OCR. Su objetivo es leer libros uigures de forma fuera de linea en una CPU convencional, un escenario historicamente con muy pocas herramientas disponibles para una de las lenguas de bajos recursos mas relevantes del alfabeto arabe.

El modelo parte de los pesos de Indra OCR v1.2.0 y reentrena el lector de lineas en escritura arabe (`rec_rtl.onnx`) con 4.078 imagenes de lineas procedentes de 60 paginas del diccionario explicativo uigur de 2011, todas revisadas manualmente. Ademas incorpora un pequeno modelo de lenguaje de secuencias de letras (`lm_rtl.npz`) construido a partir de texto digitalizado de dos diccionarios, que actua como correccion linguistica durante la decodificacion.

La relevancia del proyecto radica en la mejora medida: en 8 paginas de prueba no vistas durante el entrenamiento, la tasa de letras erroneas cae del 0,83 % al 0,04 % y los errores en entradas de diccionario pasan de 28 de 107 a 0 de 107. Se distribuye en formato ONNX Runner para ejecutarse sin GPU y sin la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OCR basado en el lector de lineas de Indra OCR (reconocedor + modelo de lenguaje de secuencias de letras); no disponible la arquitectura interna detallada del reconocedor |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (procesa por lineas de texto, no por ventana de tokens generativa) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos ONNX |
| Idiomas soportados | Uigur (ug), alfabeto arabe |
| Licencia | Datalab OpenRAIL-M modificada (`datalab-openrail-m`) para los pesos; scripts en `tools` bajo Apache 2.0 |
| Formato de pesos | ONNX (`rec_rtl.onnx` modificado, resto de `.onnx` originales de Datalab) y `lm_rtl.npz` / `lm.npz` en NumPy |

## Arquitectura y entrenamiento

El modelo se compone de dos elementos. Por un lado, el lector de lineas en escritura arabe de Indra OCR, que se continuo entrenando durante 30 epocas sobre 4.078 imagenes de linea extraidas de 60 paginas del diccionario explicativo uigur de 2011. Cada linea fue verificada manualmente contra la pagina; algunas aparecen duplicadas, una desde la pagina tal cual se escaneo y otra desde la pagina previamente enderezada. El archivo resultante es `rec_rtl.onnx`.

Por otro lado, se incorpora un modelo de lenguaje de secuencias de letras de hasta 5 caracteres (`lm_rtl.npz`), entrenado con texto digitalizado propio procedente del diccionario ortografico de 2009 y del diccionario explicativo de 2011. Sus parametros se integran en `meta.json` bajo la clave `lm_params`. El resto de archivos `.onnx` y `lm.npz` provienen sin cambios de los pesos originales de Indra OCR v1.2.0. No se incluyen las imagenes de pagina ni las etiquetas de linea por estar las obras bajo derechos de autor. Los scripts auxiliares (`indra_book.py`, `straighten.py`) son aportaciones propias del proyecto.

## Capacidades

- Reconocimiento optico de caracteres sobre texto uigur impreso en alfabeto arabe, linea a linea.
- Lectura de libros completos mediante procesado por lotes de imagenes de pagina, escribiendo un archivo de texto con una linea por linea impresa.
- Soporte de listas de palabras mixtas uigur-chino o uigur-ingles con la opcion `--mixed`, separando columnas mediante tabulaciones.
- Enderezado previo de paginas con curvatura cerca del lomo mediante `tools/straighten.py`.
- Correccion linguistica integrada mediante el modelo de secuencias de letras (`lm_rtl.npz`).
- Conversion de numeros circulados ① ② ③ de vuelta a su simbolo original en el flujo de `indra_book.py`.
- Ejecucion fuera de linea en CPU sin necesidad de GPU ni de la libreria `transformers` (requiere el paquete `indra-ocr`, probado con la version 1.3.1).
- No dispone de generacion de texto generativa, vision general, tool calling ni capacidades de agente.

## Casos de uso

- Digitalizacion de diccionarios uigures: el modelo lee paginas del diccionario explicativo de 2011 con un 0,04 % de letras erroneas en las pruebas, lo que permite reconstruir el contenido estructurado de entradas y definiciones con fiabilidad alta.
- Preservacion de patrimonio linguistico en bibliotecas: escaneo y transcripcion de libros impresos antiguos en alfabeto arabe uigur en maquinas sin GPU, gracias a que los pesos ONNX se ejecutan en CPU convencional.
- Integracion en flujos de publicacion de textos: `indra_book.py` procesa una carpeta de imagenes y genera un `.txt` con una linea por linea impresa, listo para revision editorial o para alimentar un indice de busqueda.
- Creacion de corpus paralelos: con la opcion `--mixed` el modelo separa por tabulaciones columnas bilingues uigur-chino o uigur-ingles, util para construir conjuntos de datos de traduccion o terminologia.
- Procesamiento de libros encuadernados con paginas curvadas: la utilidad `straighten.py` permite enderezar las imagenes antes del OCR y la model card reporta que la tasa de error de palabras en un libro de historia baja del 0,3 % al 0,03 % con esta correccion.
- Investigacion sobre OCR de lenguas de bajos recursos: el proyecto publica scripts de entrenamiento y resultados completos en GitHub y Zenodo (DOI 10.5281/zenodo.25554930), lo que facilita reproducir y extender la tecnica a otros alfabetos.
- Indexacion y busqueda en archivos de referencia: la combinacion del lector de lineas y el modelo linguistico reduce drasticamente los errores en entradas, util para generar listas de palabras y vocabularios a partir de diccionarios impresos.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card. En las metricas de letras solo se cuentan letras; espacios, puntuacion y numeros de acepcion no se incluyen. Ninguna de las paginas de prueba se uso en entrenamiento.

| Prueba | Indra OCR 1.3.1 original | uyghur-indra-ocr |
|---|---|---|
| Diccionario explicativo uigur 2011, 8 paginas: letras erroneas | 0,83 % | **0,04 %** |
| Mismas paginas: entradas de diccionario erroneas | 28 de 107 | **0 de 107** |
| Mismas paginas: numeros de acepcion, * y ← erroneos | 75 de 109 | **3 de 109** |
| Libro de historia, 17 paginas: palabras erroneas | 2,6 % | **0,3 %** (0,03 % con la correccion de lineas de corte) |

La puntuacion del diccionario corresponde al libro usado en el entrenamiento; el libro de historia ilustra el rendimiento esperable en otro libro con impresion limpia. No se han medido otras tipografias ni escaneos de baja calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el proyecto esta disenado para ejecutarse en CPU convencional.
- GPU recomendadas: no disponibles; el modelo esta pensado para CPU sin GPU.
- Compatibilidad con GPU de consumo: no aplica como requisito; funciona en CPU. No se indican modelos concretos.
- Opciones de despliegue: paquete `indra-ocr` (probado con 1.3.1) sobre `onnxruntime`, con las herramientas `tools/indra_book.py` y `tools/straighten.py`. Tambien funciona el comando estandar `indra-ocr page.png --model-dir . --format text --no-math`.
- Latencia y throughput: no disponibles. La model card no publica tiempos de ejecucion.
- Requisitos de software: Python 3.10 o superior y el archivo `requirements.txt` del repositorio.

## Comparativa con modelos similares

| Modelo | Uso | Idiomas | Contexto / enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uyghur-indra-ocr | OCR de linea, ONNX Runner, CPU | Uigur | Por linea de texto; no generativo | Datalab OpenRAIL-M (pesos) + Apache 2.0 (scripts) | Hugging Face y GitHub |
| Datalab Indra OCR (1.3.1) | OCR polivalente, incluido arabe | Multiples, incluido arabe | Por linea; no generativo | Datalab OpenRAIL-M | Hugging Face (`datalab-to/indra-ocr`) |
| Gheyret UyghurOCR (`github.com/gheyret/UyghurOCR`) | OCR uigur | Uigur | No disponible en la informacion proporcionada | No disponible | GitHub |

No se dispone de datos de benchmarks para comparar con esos modelos mas alla de la propia comparacion con Indra OCR incluida en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo de lenguaje se construyo solo con ortografia posterior a 2009, por lo que en libros antiguos puede inclinarse hacia la grafia moderna.
- Riesgo de alucinacion: el modelo copia el texto tal como aparece impreso, incluidos errores tipograficos de la obra; no interpreta ni corrige el contenido de fondo.
- Puntos debiles documentados por el autor: palabras latinas y formulas dentro de frases uigures, marcas de tono en pinyin, transcripciones foneticas entre corchetes, texto chino sin la opcion `--mixed`, espacios alrededor de guiones y longitud de las rayas.
- Numeros circulados: el modelo reconoce ① ② ③ como ١ ٢ ٣; la conversion de vuelta se realiza en `indra_book.py`, por lo que un uso directo sin ese script devolveria los digitos arabes.
- Limitaciones de evaluacion: solo se han medido otras tipografias y escaneos de baja calidad en las pruebas publicadas; el rendimiento en libros muy deteriorados no esta cuantificado.
- Restricciones de licencia: los pesos estan bajo la licencia Datalab OpenRAIL-M modificada, con restricciones de uso en el Anexo A que limitan el uso comercial por parte de empresas grandes y de competidores de Datalab, ademas de condiciones sobre el texto producido (secciones 6 a 8). Los scripts `tools` son Apache 2.0.
- No es un modelo `transformers`: requiere el paquete `indra-ocr` y no funciona con las herramientas habituales de Hugging Face para modelos generativos.
- El proyecto es independiente y no esta avalado por Datalab; el contenido de los libros usados no se distribuye por derechos de autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UyghurReferenceTexts/uyghur-indra-ocr
- Repositorio GitHub del proyecto: https://github.com/UyghurReferenceTexts/uyghur-indra-ocr
- Resultados detallados: https://github.com/UyghurReferenceTexts/uyghur-indra-ocr/blob/main/docs/results.md
- DOI Zenodo: https://doi.org/10.5281/zenodo.25554930
- Modelo base Indra OCR: https://huggingface.co/datalab-to/indra-ocr
- Repositorio Indra OCR de Datalab: https://github.com/datalab-to/indra
- Web de Datalab: https://www.datalab.to
- UyghurOCR de Gheyret: https://github.com/gheyret/UyghurOCR
- WarisWorks (OCR uigur): https://github.com/WarisWorks
- Conjunto de datos relacionado (listas de entradas de diccionario): https://huggingface.co/datasets/UyghurReferenceTexts/uyghur-headword-lists
