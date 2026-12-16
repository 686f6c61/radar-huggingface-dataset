# treoa/turkic-ocr-page-pipeline

## Resumen

`treoa/turkic-ocr-page-pipeline` es un pipeline de OCR de pagina completa para lenguas turquicas, publicado por el usuario treoa y vinculado a un informe de proyecto de la Universidad Nazarbayev (2026). No es un modelo de pesos, sino un repositorio de codigo (`infer.py`) que orquesta dos etapas: un detector de lineas YOLO11s (`treoa/turkic-line-detector-yolo11s`) que localiza las cajas de texto y un lector de lineas que el usuario debe aportar por separado. El lector propio del proyecto es un PaddleOCR-VL-1.6 afinado con 905.601.648 parametros (0,91 mil millones), alojado en el repositorio con acceso restringido `treoa/turkic-ocr-paddleocr-vl-1.6` y limitado a investigacion no comercial.

El pipeline cubre nueve lenguas turquicas en escritura latina y cirilica: kazajo (kk), kirguis (ky), uzbeko (uz), turco (tr), azeri (az), tatar (tt), baskir (ba), turcomano (tk) y sajá (sah). Su interes practico reside en que aborda texto manuscrito sobre fotografias de documentos, un escenario donde los OCR genericos fallan con frecuencia, y lo hace con un diseno modular que separa deteccion de lineas y reconocimiento, permitiendo sustituir el lector sin reentrenar el detector.

La relevancia actual es limitada pero especifica: el proyecto es de codigo abierto bajo AGPL-3.0, tiene cero descargas y cero likes en el momento de la consulta, y su lector principal esta tras un gate. Es una pieza de investigacion academica mas que un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector de lineas YOLO11s + lector de lineas (PaddleOCR-VL-1.6 afinado, en repositorio aparte) |
| Parametros totales | No disponible para el pipeline (es codigo). El lector de referencia tiene 905.601.648 parametros (0,91 B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible. El lector limita cada caja a un maximo de 192 tokens nuevos de salida |
| Tipos de cuantizacion | No disponible (el lector se ejecuta en `bfloat16` segun el ejemplo de uso) |
| Idiomas soportados | kk, ky, uz, tr, az, tt, ba, tk, sah (escritura latina y cirilica) |
| Licencia | AGPL-3.0 para `infer.py`; el lector que se aporte conserva sus propios terminos |
| Formato de pesos | No disponible para el pipeline (solo codigo). El lector requiere una carpeta `model/` junto a su `infer.py` |

## Arquitectura y entrenamiento

El pipeline es un orquestador determinista sin parametros entrenables propios. `infer.py` invoca al detector YOLO11s para obtener las cajas de linea y, a continuacion, recorta cada caja y la envia al lector en lotes (`reader.read(crops, "line", batch_size)`), recibiendo un diccionario con la clave `text` por recorte. El orden de lectura se reconstruye agrupando las cajas en filas de 15 px sobre una pagina cuyo lado largo mide 1280 px (la altura de fila escala con la imagen) y ordenando despues de izquierda a derecha. Cada caja se expande un 1 % de su anchura mas 2 px por lado y un 10 % de su altura mas 1 px arriba y abajo; los recortes menores de 4 px en cualquier direccion se descartan y las lecturas vacias se omiten del texto de pagina.

El lector de referencia es un PaddleOCR-VL-1.6 afinado, con 905.601.648 parametros, que se ejecuta en `bfloat16` con un numero de hilos configurable. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El informe del proyecto describe el detector y el lector como componentes separados y cuantifica el coste de la deteccion: con cajas de linea perfectas el lector alcanza 19,6 % de CER de pagina, frente a 30,9 % con el detector real, lo que atribuye 11,2 puntos de error a la etapa de deteccion.

Una innovacion operativa destacable es la opcion `--hires-tsv`, que recorta los crops desde el fichero a resolucion completa mientras la deteccion se ejecuta sobre una copia reducida, util para fotografias de gran tamano. El pipeline requiere dos entornos de Python distintos porque el detector y el lector tienen dependencias incompatibles.

## Capacidades

- OCR de pagina completa sobre imagenes de documentos, incluyendo texto manuscrito.
- Deteccion de lineas de texto mediante YOLO11s y reconocimiento de cada linea por separado.
- Soporte de escritura latina y cirilica en nueve lenguas turquicas (kk, ky, uz, tr, az, tt, ba, tk, sah).
- Salida estructurada en TSV: `pages.tsv` con una fila por pagina (`id`, `n_lines`, `text`) y `lines.tsv` con una fila por recorte (`id`, `line`, `x0`, `y0`, `x1`, `y1`, `score`, `text`).
- Reconstruccion de orden de lectura por reglas geometricas (filas de 15 px a 1280 px de lado largo).
- Modo de alta resolucion para recorte (`--hires-tsv`) con deteccion sobre copia reducida.
- Interfaz de lector intercambiable: cualquier lector que exponga `Reader(model_dir, device, "bfloat16", threads)` y `read(crops, "line", batch_size)` puede conectarse.
- No dispone de tool calling, modo de razonamiento, vision general, audio ni capacidades de agente.

## Casos de uso

- Digitalizacion de cuadernos escolares manuscritos: el pipeline esta evaluado precisamente sobre las 150 fotos de validacion de School Notebooks RU, con 30,9 % de CER de pagina sin orden y 26,3 % en orden de lectura. Es adecuado para proyectos de investigacion en reconocimiento de manuscrito donde se tolere ese nivel de error y se pueda revisar manualmente.
- Archivo de documentos en lenguas turquicas minoritarias: permite procesar paginas en kazajo, kirguis, tatar, baskir, turcomano o sajá con un unico pipeline, algo que los OCR comerciales rara vez cubren.
- Etiquetado asistido para construir corpus de entrenamiento: la salida `lines.tsv` incluye coordenadas y puntuacion por linea, lo que facilita la revision humana y la correccion selectiva de los recortes con menor `score`.
- Investigacion comparativa de detectores: al estar el lector desacoplado, se puede fijar el lector y variar el detector para medir el impacto de la deteccion en el CER final, como hace el propio informe (19,6 % frente a 30,9 %).
- Procesado por lotes de fotografias de alta resolucion: con `--hires-tsv` se detecta sobre una copia reducida y se recorta a resolucion completa, lo que reduce el coste de deteccion en imagenes grandes.
- Integracion en un pipeline documental propio con lector alternativo: si se dispone de un lector con licencia comercial, el pipeline AGPL se puede sustituir por otro lector pasando `--reader-dir`, aunque la licencia AGPL de `infer.py` sigue aplicando al orquestador.

## Benchmarks y rendimiento

Los resultados publicados corresponden al detector y al lector del proyecto (lector en repositorio con acceso restringido), no al pipeline de forma aislada:

| Conjunto | Metrica | Resultado |
|---|---|---|
| School Notebooks RU, 150 fotos de validacion | CER de pagina sin orden | 30,9 % |
| School Notebooks RU, 150 fotos de validacion | CER de pagina en orden de lectura | 26,3 % |
| School Notebooks RU, 150 fotos de validacion | CER de pagina con cajas de linea perfectas | 19,6 % |
| TurkishOCR-Bench, 50 paginas manuscritas en turco | CER de pagina en orden de lectura | 49,8 % |

El test de TurkishOCR-Bench se describe como descriptivo y se midio con el detector anterior del informe, no con el detector actual. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no se trata de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El lector de 0,91 B parametros en `bfloat16` ocupa aproximadamente 1,8 GB solo en pesos, mas activaciones y el detector YOLO11s, que es ligero.
- GPU recomendadas: no disponible. El proyecto no publica recomendaciones de GPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del lector (0,91 B) y del detector YOLO11s, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: ejecucion directa con `python infer.py`, con dos entornos de Python separados (detector y lector). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota importante: `infer.py` solo se verifico en CPU; la ruta de GPU no se ejecuto en las comprobaciones de la release.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| treoa/turkic-ocr-page-pipeline | Pipeline OCR (detector + lector externo) | No aplica (codigo); lector de referencia 0,91 B | No disponible (192 tokens nuevos por caja) | AGPL-3.0 | Publico, sin descargas ni likes |
| treoa/turkic-line-detector-yolo11s | Detector de lineas YOLO11s | No disponible | No aplica | No disponible | Publico (dependencia del pipeline) |
| treoa/turkic-ocr-paddleocr-vl-1.6 | Lector OCR afinado | 905.601.648 (0,91 B) | No disponible | Uso no comercial (repositorio con acceso restringido) | Gate |
| PaddleOCR-VL-1.6 base | Modelo OCR multimodal | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos comparativos de rendimiento frente a alternativas como Tesseract, EasyOCR o PaddleOCR estandar en la informacion proporcionada.

## Limitaciones y advertencias

- El pipeline no incluye lector: hay que descargarlo del repositorio con acceso restringido `treoa/turkic-ocr-paddleocr-vl-1.6`, que esta limitado a investigacion no comercial.
- La regla de orden de lectura por filas falla en documentos con varias columnas, lineas rotadas o curvas, y tablas.
- Cada caja se lee como una sola linea con un maximo de 192 tokens nuevos; las lineas muy largas pueden truncarse.
- Las cajas sobre sellos, diagramas o lineas de pauta pueden producir texto espurio.
- `infer.py` solo se comprobo en CPU; la ruta de GPU no se ejecuto en las verificaciones de la release.
- La licencia AGPL-3.0 de `infer.py` es copyleft y afecta al pipeline completo; el lector que se aporte mantiene sus propios terminos, por lo que hay que revisar la compatibilidad si se combina un lector propietario con el orquestador AGPL.
- Los errores de reconocimiento son altos: 26,3 % de CER en orden de lectura en School Notebooks RU y 49,8 % en TurkishOCR-Bench, por lo que el uso en produccion sin revision humana no es recomendable.
- El proyecto tiene cero descargas y cero likes, y procede de un informe de proyecto academico de 2026, sin senales de mantenimiento continuado.
- Riesgo de alucinacion: no aplica en el sentido de un LLM, pero el lector puede generar texto plausible en recortes que no contienen texto real (sellos, diagramas).
- No se dispone de informacion sobre sesgos por lengua o escritura dentro del conjunto de nueve idiomas.

## Enlaces

- Repositorio del pipeline: https://huggingface.co/treoa/turkic-ocr-page-pipeline
- Detector de lineas YOLO11s: https://huggingface.co/treoa/turkic-line-detector-yolo11s
- Lector PaddleOCR-VL-1.6 afinado (acceso restringido): https://huggingface.co/treoa/turkic-ocr-paddleocr-vl-1.6
- Codigo del lector del proyecto: https://huggingface.co/treoa/turkic-ocr-code
- Informe del proyecto: A Handwriting Recognition Model for Turkic Languages in Latin and Cyrillic Script, Project report, Nazarbayev University, 2026 (no se proporciona URL directa)
