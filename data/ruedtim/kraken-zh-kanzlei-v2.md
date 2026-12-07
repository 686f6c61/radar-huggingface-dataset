# ruedtim/kraken-zh-kanzlei-v2

## Resumen

kraken-zh-kanzlei-v2 es un modelo de reconocimiento de texto manuscrito (HTR) para manos de la cancillería de Zúrich del periodo aproximado 1450-1550, desarrollado por Tim Rüdiger en el Staatsarchiv des Kantons Zürich (Archivo Estatal del Cantón de Zúrich). El modelo está pensado especificamente para el volumen StAZH B VIII 87 (Abschiede, c. 1510-1530) y fondos documentales similares, y se distribuye como pesos compatibles con la herramienta kraken, no como un transformer generativo al uso.

Tecnicamente se trata de un ajuste fino del modelo PP-OCRv6 (variante medium) de Benjamin Kiessling (ALMAnaCH, Inria Paris), con arquitectura de reconocimiento de lineas a altura fija de 96 px y normalizacion NFD. El ajuste se hizo en dos rondas: la primera sobre datos de A 62, QZH, Rats- und Richtebücher y Ratsmanuale del siglo XVI, y la segunda incorporando pseudo-etiquetas generadas por el propio ensemble sobre B VIII 87. El resultado es un lector especializado que alcanza un CER (tasa de error de caracteres) del 3,3 % en modo indulgente sobre lineas aleatorias verificadas por una persona.

Su relevancia actual radica en que forma parte de un ensemble de dos lectores kraken (junto a kraken-zh-kanzlei-v3) orientado a la digitalizacion masiva de fondos archivisticos manuscritos alemanes de la Baja Edad Media y la primera Edad Moderna, un dominio donde los OCR genericos fallan y donde los modelos especializados con datos de archivo reales marcan la diferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-OCRv6 (medium), reconocimiento de lineas a 96 px de altura, motor kraken 7.1.1 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de reconocimiento de imagen a texto por lineas) |
| Tipos de cuantizacion | no disponible (pesos safetensors en binario) |
| Idiomas soportados | aleman (de), especificamente aleman historico de la cancilleria de Zúrich |
| Licencia | MIT para el repositorio (ajuste fino, model card, metadata.json); los pesos derivan de PP-OCRv6 con licencia Apache-2.0 |
| Formato de pesos | safetensors (kraken-zh-kanzlei-v2.safetensors, requiere kraken >= 7.1) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de lineas de texto manuscrito basado en PP-OCRv6 (medium), ejecutado dentro del motor kraken 7.1.1 mediante la clase PPOCRv6Model. La entrada es una imagen de linea a 96 px de altura con normalizacion Unicode NFD; la segmentacion de lineas la realiza kraken a partir de la pagina completa usando el modelo de segmentacion general para impresion y manuscrito (DOI 10.5281/zenodo.22879549, Apache-2.0). El reconocimiento se efectua a lo largo de la linea base detectada, que es como se midieron todas las cifras de evaluacion.

El entrenamiento se hizo en dos rondas. La ronda 2 partio del modelo kraken v1 del proyecto y duro 5 epocas con mezcla ponderada de fuentes: A 62 (284 lineas, peso x3), QZH con primera alineacion (3.962 lineas), Rats- und Richtebücher XV-XVI solo paginas con ground truth (4.245 lineas), Ratsmanuale del siglo XVI (3.582 lineas), SSRQ ZH Rechtsquellen 1425-1560 (15.364 lineas) y pseudo-etiquetas de B VIII 87 generadas en la ronda 1 (8.925 lineas). Las pseudo-etiquetas se aceptaron solo cuando TrOCR v1, kraken v1 y el modelo Bullinger se desviaban como maximo un 8 % de la lectura del ensemble. Se reservaron para test las 12 dobles paginas de referencia de B VIII 87 y las paginas de test del resto de fuentes. Los hiperparametros constan en la model card (tasa 1e-4, warmup 300, schedule cosine, batch 8 con acumulacion 2, resize union, NFD, 5 epocas); se conservaron los pesos de la epoca 4, con una precision de validacion del 93,27 % sobre 75 paginas reservadas. El entrenamiento se ejecuto el 2026-10-06 en una Apple M2 Max (GPU de 38 nucleos, 64 GB) en unas 12 horas.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imagenes de pagina completa, con segmentacion de lineas integrada mediante kraken.
- Lectura de manos de la cancilleria de Zúrich de c. 1450-1550, incluyendo convenciones paleograficas historicas (u/v, i/j, ß/sz, uͦ/uo, nn/n, ck/gk, diacriticos).
- Salida de transcripcion linea a linea alineada con la linea base detectada.
- Integracion en el ensemble del proyecto junto a kraken-zh-kanzlei-v3 para mejorar la robustez de la lectura.
- Capacidad de procesar documentos historicos digitalizados de archivo con maquetacion irregular.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto libre: es exclusivamente un modelo de imagen a texto.

## Casos de uso

- Digitalizacion masiva de los Abschiede de Zúrich (B VIII 87): el modelo esta ajustado especificamente sobre este volumen, con un CER indulgente del 3,3 % en lineas aleatorias verificadas, lo que permite transcribir series completas con revision humana ligera.
- Procesamiento de fondos de cancilleria de los siglos XV y XVI en archivos estatales: adecuado para Ratsmanuale, Rats- und Richtebücher y Rechtsquellen del area de Zúrich, con CER entre el 2,8 % y el 5,3 % segun el conjunto de test.
- Creacion de indices y buscadores sobre corpus manuscritos: la transcripcion linea a linea con alineacion a la linea base permite generar texto indexable y mapearlo despues a coordenadas de imagen para visores documentales.
- Investigacion paleografica y linguistica historica: el modelo preserva convenciones de escritura (u/v, i/j, diacriticos) en la salida estricta, lo que facilita estudios de variacion ortografica en aleman historico.
- Pipeline de archivo con ensemble: combinado con kraken-zh-kanzlei-v3 y otros lectores, sirve para votacion o comparacion de transcripciones y para detectar lineas problematicas que requieran revision manual.
- Formacion y asistencia a paleografos: al ofrecer una propuesta de lectura con CER bajo, acelera la transcripcion manual y sirve de punto de partida corregible en herramientas de anotacion.
- Integracion en flujos de preservacion digital: al requerir solo kraken >= 7.1 y pesos safetensors de 0,1 GB, puede desplegarse en estaciones de trabajo modestas para procesar lotes de imagenes de archivo.

## Benchmarks y rendimiento

Resultados de CER (character error rate) sobre lineas reservadas, en modo indulgente (normaliza convenciones de transcripcion) y estricto (NFC):

| Conjunto de test | Lineas | Indulgente | Estricto |
|---|---|---|---|
| B VIII 87, lineas aleatorias verificadas por persona | 121 | 3,3 % (2,6-4,0) | 4,2 % |
| B VIII 87, lecturas de referencia | 111 | 5,27 % | 11,24 % |
| A 62, paginas 2r y 5v | 73 | 2,77 % | 4,21 % |
| QZH, piezas 061, 084, 100 | 193 | 2,92 % | 6,17 % |
| SSRQ ZH, 11 documentos 1465-1530 | 527 | 4,91 % | 6,76 % |

Comparacion con el modelo base PP-OCRv6 (CER indulgente): 9,58 % en B VIII 87 referencia, 4,92 % en A 62, 6,05 % en QZH y 8,13 % en SSRQ. En lineas precortadas rectangulares kraken pierde precision (16,68 % indulgente en una muestra de Rats- und Richtebücher, frente a ~6 % de los modelos TrOCR), por lo que el uso previsto es sobre pagina completa con segmentacion de kraken.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio pesa 0,1 GB y el entrenamiento se hizo en una GPU de portatil (Apple M2 Max, 38 nucleos, 64 GB), lo que sugiere requisitos de inferencia modestos.
- GPU recomendadas: cualquier GPU consumer reciente es suficiente; el entrenamiento se completo en una Apple M2 Max en unas 12 horas, por lo que la inferencia es ligera.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual e incluso en CPU para lotes pequenos.
- Opciones de despliegue: kraken >= 7.1 (comando `kraken -i page.jpg page.txt segment -bl ocr -m <ruta del modelo>`), con descarga de pesos via huggingface_hub; el modelo de segmentacion general de kraken (DOI 10.5281/zenodo.22879549) se usa para localizar lineas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | CER indulgente (B VIII 87 ref.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kraken-zh-kanzlei-v2 | HTR kraken / PP-OCRv6 medium | no disponible | no aplica | 5,27 % | MIT (repo) + Apache-2.0 (base) | Hugging Face |
| kraken-zh-kanzlei-v3 | HTR kraken / PP-OCRv6 medium | no disponible | no aplica | no disponible en esta ficha | no disponible | Hugging Face |
| PP-OCRv6 (medium) | HTR/OCR base | no disponible | no aplica | 9,58 % | Apache-2.0 | Zenodo / Inria |
| TrOCR (referencia del proyecto) | HTR transformer | no disponible | no aplica | ~6 % en lineas precortadas (no comparable directamente) | no disponible | no disponible |

## Limitaciones y advertencias

- Las cifras de evaluacion son optimistas para el volumen completo: la persona que verifico las lineas aleatorias vio la propuesta del modelo y se omitieron 24 de las primeras 149 lineas (numeros aislados, recortes vacios, manos posteriores).
- Las lecturas de referencia de B VIII 87 tambien se usaron para seleccion de modelo, lo que puede inflar ligeramente los resultados.
- Los conjuntos QZH y SSRQ usan texto de edicion alineado a las lineas; las convenciones editoriales elevan las cifras estrictas (hasta 11,24 % en B VIII 87 referencia).
- El modelo pierde precision sobre lineas precortadas rectangulares (16,68 % indulgente frente a ~6 % de TrOCR); debe usarse con segmentacion de kraken sobre pagina completa.
- Dominio restringido: manos de la cancilleria de Zúrich c. 1450-1550; el rendimiento fuera de ese ambito geografico y temporal no esta caracterizado.
- Idioma limitado al aleman historico; no soporta otros idiomas ni texto moderno de forma fiable.
- No es un modelo generativo: no hace razonamiento, codigo, tool calling ni agentes.
- Riesgo de alucinacion en el sentido de lecturas plausibles pero incorrectas en lineas danadas, borrosas o con manos no vistas; se recomienda revision humana en produccion.
- Licencia: el repositorio es MIT, pero los pesos derivan de PP-OCRv6 (Apache-2.0) y sus terminos aplican a lo derivado; conviene revisar ambas licencias antes de uso comercial. Parte de los datos de entrenamiento (SSRQ ZH) es CC BY-NC-SA 4.0, lo que puede condicionar usos comerciales.
- No se han publicado datos de sesgo ni evaluaciones de robustez ante variaciones de digitalizacion (resolucion, contraste, ruido).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruedtim/kraken-zh-kanzlei-v3 (v3, lector complementario del ensemble)
- Modelo en Hugging Face (este): https://huggingface.co/ruedtim/kraken-zh-kanzlei-v2
- Dataset Ratsmanuale: https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines
- Dataset Rats- und Richtebücher: https://huggingface.co/datasets/dh-unibe/image-text_rats-und-richtebuecher_xv-xvi
- Modelo base PP-OCRv6 (Kiessling, ALMAnaCH, Inria Paris): https://doi.org/10.5281/zenodo.21788410
- Modelo de segmentacion general de kraken: https://doi.org/10.5281/zenodo.22879549
- Contacto del curador: tim.ruediger@zh.ch
