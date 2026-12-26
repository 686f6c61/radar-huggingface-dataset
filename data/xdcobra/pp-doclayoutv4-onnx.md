# XDcobra/PP-DocLayoutV4-ONNX

## Resumen

PP-DocLayoutV4-ONNX es una exportacion a ONNX Runtime del modelo PaddlePaddle/PP-DocLayoutV4, un detector de layout de documentos orientado a analisis de documentos y OCR. Localiza bloques de una pagina (titulos, encabezados de seccion, texto, tablas, formulas, imagenes, graficos, codigo, notas al pie, bibliografia, indice, cabeceras y pies de pagina, numeros de pagina y sellos) y devuelve sus cuatro esquinas junto con el orden de lectura. No realiza reconocimiento de texto: solo segmenta la pagina y ordena sus regiones, para que otro modelo OCR lea cada bloque o para recortar partes concretas de la pagina.

El paquete lo publica el usuario XDcobra y deriva del modelo original de PaddlePaddle, con cuantizacion a int8 y fp16. El repositorio ocupa aproximadamente 0,1 GB y contiene dos variantes: `onnx/int8` (pesos de 8 bits con el resto en float16, 45 MB de `layout.onnx`) para CPU, y `onnx/fp16` (almacenado en float16, calcula en float32, 77 MB) para Core ML y CPU. La exportacion esta pensada para movil y escritorio, en particular para la familia `layout` de react-native-sherpa-onnx.

Su relevancia actual radica en su coste reducido: el archivo original pesa 137 MB, mientras que las variantes cuantizadas mantienen practicamente la misma calidad de deteccion y orden de lectura, con una reduccion de aproximadamente un cuarto de tiempo y un quinto de memoria en CPU de telefono y soporte de paginas giradas, inclinadas o fotografiadas con perspectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos/segmentador de layout exportado a ONNX; por los campos de incrustacion y sus entradas, tipo transformer de deteccion, sin detalles publicados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision sobre una imagen de 800x800) |
| Tipos de cuantizacion | int8 (int8/fp16 mixto, 45 MB) y fp16 (almacenado en fp16, calculo en fp32, 77 MB); el modelo original pesa 137 MB |
| Idiomas soportados | no disponible (el modelo no lee texto, es independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`layout.onnx`) con manifiesto `ocr_manifest.json`, `LICENSE` y `NOTICE` en cada carpeta |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada de la arquitectura interna. Por las entradas y salidas del grafo ONNX, se trata de un deteccion de objetos con incrustacion de caracteristicas: la entrada `page_image` tiene forma `[1, 3, 800, 800]` (pagina estirada a cuadrado, RGB, valores entre 0 y 1), y las salidas son `class_logits` de forma `[1, 300, 25]` (300 candidatos, 25 clases, con sigmoide para obtener la puntuacion), `boxes` de forma `[1, 300, 8]` (cuatro esquinas en sentido horario desde la esquina superior izquierda, normalizadas entre 0 y 1), `reading_order` de forma `[1, 300, 300]` (si es mayor que 0, el bloque de la fila precede al de la columna) y `page_turn` de forma `[1, 1]` (grados de giro horario del texto respecto a la horizontal, 0 si el modelo no esta seguro).

Los datos de entrenamiento del modelo original no estan documentados: PaddlePaddle no indica que paginas se usaron, por lo que las paginas de evaluacion de OmniDocBench podrian estar entre ellas; el autor complementa con 61 paginas nuevas (articulos y avisos oficiales de diciembre de 2026) sin bloques etiquetados, evaluadas mediante la capa de texto del PDF. No se menciona el uso de RLHF ni DPO. Esta version solo aplica cuantizacion a los pesos del modelo base.

## Capacidades

- Deteccion de bloques de pagina con 25 clases del modelo, agrupadas en 16 tipos en la libreria: `title`, `sectionHeader`, `text`, `table`, `formula`, `picture`, `chart`, `caption`, `code`, `footnote`, `bibliography`, `tableOfContents`, `pageHeader`, `pageFooter`, `pageNumber` y `stamp`. Se excluyen `inline_formula` y `reference` porque los textos o entradas circundantes ya constituyen bloques.
- Orden de lectura proporcionado por el propio modelo, tambien en paginas a varias columnas.
- Deteccion de poligonos de cuatro esquinas que siguen la orientacion de la pagina, lo que permite tratar paginas giradas o inclinadas.
- Robustez frente a paginas rotadas 90, 180 o 270 grados, inclinadas entre 3 y 15 grados, fotografias de telefono con perspectiva y luz desigual, y escaneos grises con ruido.
- Salida `page_turn` con la inclinacion del texto en grados.
- No reconoce texto (OCR): solo delimita regiones. Se puede combinar con un modelo OCR (por ejemplo `ppocrv6-tiny`) como proveedor de layout.
- Integracion nativa con ONNX Runtime y con react-native-sherpa-onnx; no se describe soporte de tool calling ni de agentes.

## Casos de uso

- Segmentacion previa a OCR en aplicaciones moviles: el modelo aislador de bloques permite pasar cada region al modelo de reconocimiento de texto, de modo que se preserva el orden de columnas y tablas y se hace legible texto pequeno.
- Extraccion de partes concretas de una pagina: localizar las tablas o formulas de un documento para cruzarlas con modelos especializados o para presentar solo la region relevante al usuario.
- Lectura selectiva en Lectores de PDF: usando `page_turn` y los poligonos, la aplicacion puede recortar el bloque que pulsa el usuario y leer solo ese contenido, sin procesar la pagina completa.
- Digitalizacion masiva de documentos escaneados: clasificar cabeceras, pies, numeros de pagina y notas al pie para limpiar el cuerpo del texto antes de indexar en un buscador.
- Analisis de periodicos, revistas y actas antiguas: la robustez frente a rotaciones y escaneos ruidosos permite separar articulos, imagenes y leyendas en material de archivo heterogeneo.
- Agilizar el proceso de un documento tipo examen o apuntes: detectar preguntas, formulas y codigo para reorganizar la informacion en orden de lectura, incluso con dos columnas.
- Preprocesado para bases de conocimiento en dispositivos con recursos limitados: la variante int8 exige alrededor de un quinto de memoria de la fp16 en CPU de telefono, lo que permite ejecutar el detector en dispositivos sin GPU.
- Integrabilidad en React Native: mediante la API `createOcr` con `modelType: 'layout'` o como `layoutSource` de un modelo OCR, lo que simplifica su incorporacion a aplicaciones y sistemas de escritorio multiplataforma.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 180 paginas de OmniDocBench (articulos, libros, examenes, periodicos, revistas, diapositivas, apuntes y documentos antiguos), con bloques y orden marcados por anotadores humanos. La variante "Original" es el archivo ONNX de PaddlePaddle con el postprocesado de PaddleX.

| 180 paginas | Original | fp16 | int8 |
|---|---|---|---|
| Bloques marcados encontrados | 96,0 % | 96,0 % | 96,2 % |
| ... con el tipo correcto | 87,6 % | 88,2 % | 88,7 % |
| F1 con solapamiento del 50 % | 75,7 | 74,9 | 75,0 |
| Vecinos en el orden correcto | 98,5 % | 98,5 % | 98,6 % |

El F1 es menor que la proporcion de bloques encontrados porque anotadores y modelo dividen la pagina de forma diferente (el modelo marca cada parrafo, un anotador marca un bloque).

Sobre 61 paginas nuevas (articulos y avisos oficiales de diciembre de 2026), usando la capa de texto del PDF como referencia:

| 61 paginas nuevas | Original | fp16 | int8 |
|---|---|---|---|
| Palabras dentro de un bloque | 99,1 % | 99,1 % | 99,1 % |
| Pasos entre bloques avanzando en el texto | 96,1 % | 95,6 % | 95,9 % |

Pruebas de robustez con int8: de los bloques detectados en 20 paginas rectas, encuentra de nuevo el 96-97 % al inclinar la pagina 3-15 grados y el 91-95 % al girarla 90, 180 o 270 grados; sobre 24 paginas, el 96 % en fotos de telefono con perspectiva y luz desigual, y el 94 % en escaneos grises con ruido. Core ML ejecuta el grafo de fp16 igual que la CPU y no admite los operadores de 8 bits de int8.

## Requisitos de hardware

- VRAM/RAM: `int8` ocupa 45 MB de pesos en disco y necesita aproximadamente un quinto menos de memoria que `fp16` en CPU de telefono; `fp16` ocupa 77 MB de pesos. La memoria de trabajo real del grafo depende de la implementacion, no se disponen datos publicados.
- GPU recomendadas: no se especifican; el paquete esta orientado a CPU y Core ML en Apple. Cualquier GPU compatible con ONNX Runtime (CUDA, DirectML, Core ML) puede ejecutar el grafo fp16.
- Cabe en hardware de consumo y movil: disenado explicitamente para telefonos y escritorio.
- Opciones de despliegue: ONNX Runtime directo (entrada `page_image` `[1,3,800,800]`, salidas `class_logits`, `boxes`, `reading_order`, `page_turn`), react-native-sherpa-onnx (`modelType: 'layout'`, tambien como `layoutSource` de un modelo OCR), Core ML via fp16; no se mencionan vLLM, llama.cpp ni Ollama (no son aplicables a este formato).
- Latencia y throughput: int8 requiere aproximadamente un cuarto menos de tiempo que fp16 en CPU de telefono; no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-DocLayoutV4 (original) | no disponible | no aplica (imagen 800x800) | 180 paginas OmniDocBench: 96,0 % bloques, F1 75,7, 98,5 % orden | Apache-2.0 (el repositorio base no aporta la ficha detallada en la informacion manejada) | ONNX Runtime/PaddleX, 137 MB |
| PP-DocLayoutV4-ONNX fp16 | no disponible | no aplica | 96,0 %, F1 74,9, orden 98,5 %; 61 paginas nuevas: 99,1 % palabras, 95,6 % pasos | Apache-2.0 | ONNX Runtime/RN, 77 MB |
| PP-DocLayoutV4-ONNX int8 | no disponible | no aplica | 96,2 %, F1 75,0, orden 98,6 %; 61 paginas nuevas: 99,1 %, 95,9 % | Apache-2.0 | ONNX Runtime/RN, 45 MB |

No se dispone de comparacion con otros detectores de layout (por ejemplo, los del ecosistema PP-Structure o alternativas generales) en la informacion proporcionada.

## Limitaciones y advertencias

- No reconoce texto: solo devuelve regiones; cualquier tarea de extraccion necesita un modelo OCR adicional.
- El F1 de deteccion (alrededor de 75) refleja diferencias de segmentacion entre anotadores y modelo; en produccion, el limite de solapamiento y puntuacion debe ajustarse segun el caso (valores actuales en `ocr_manifest.json`: puntuacion 0,3 y solapamiento 0,6 entre bloques del mismo tipo; `inference.yml` del modelo base indica 0,5 para dibujo).
- Riesgo de que las paginas de OmniDocBench esten incluidas en el entrenamiento del modelo original, por lo que las cifras de esa tabla podrian estar sobreestimadas; las 61 paginas nuevas mitigan parcialmente ese riesgo.
- `int8` no puede ejecutarse en Core ML por los operadores de 8 bits; en ese entorno hay que usar `fp16`.
- Es una version modificada, no una distribucion oficial de PaddlePaddle; conviene validar la salida frente al modelo original antes de desplegar.
- Algunas clases del modelo (25) se agrupan en 16 tipos en la libreria y las clases `inline_formula` y `reference` quedan excluidas; los consumidores deben asumir esa agrupacion.
- No se especifican sesgos ni limitaciones linguisticas del modelo (es independiente del idioma al no leer texto), ni restricciones de uso comercial mas alla de la licencia Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XDcobra/PP-DocLayoutV4-ONNX
- Modelo base: https://huggingface.co/PaddlePaddle/PP-DocLayoutV4
- Libreria react-native-sherpa-onnx: https://github.com/XDcobra/react-native-sherpa-onnx
