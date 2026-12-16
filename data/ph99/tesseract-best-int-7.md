# ph99/tesseract-best-int-7

## Resumen

`ph99/tesseract-best-int-7` no es un modelo de lenguaje ni una red neuronal entrenada por el autor: es un espejo no oficial de siete ficheros de datos de idioma de Tesseract OCR, en su variante `4.0.0_best_int`, empaquetados en gzip y publicados en el repositorio de Hugging Face para su uso por parte de MarginGloss. Los ficheros provienen del paquete npm `@tesseract.js-data` y se copian sin modificacion, con extension `.gz` obligatoria y sumas de verificacion SHA256 incluidas en el repositorio.

El interes practico es acotado pero real: Tesseract es el motor OCR open source de referencia (mantenido historicamente por Google y la comunidad), y estos `traineddata` de tipo LSTM "best" en version entera permiten reconocer texto en chino tradicional, japones, coreano, aleman, frances, espanol y ruso dentro de flujos de extraccion de texto sobre imagenes y PDF escaneados, tanto en servidor como en navegador mediante Tesseract.js.

El repositorio tiene un tamano declarado de 0,0 GB, cero descargas y cero likes en el momento de la consulta, y no incluye pipeline, idiomas declarados ni ficha tecnica de modelo. Debe tratarse, por tanto, como un artefacto de distribucion de datos de OCR y no como un modelo evaluable con benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor OCR Tesseract (redes LSTM incluidas en los ficheros `traineddata`); no es un transformer ni un LLM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; variante `best_int` (modelos LSTM de precision entera) |
| Idiomas soportados | chino tradicional (`chi_tra`), japones (`jpn`), coreano (`kor`), aleman (`deu`), frances (`fra`), espanol (`spa`), ruso (`rus`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ficheros `traineddata` comprimidos en gzip (`.traineddata.gz`), siete en total |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |
| Version de datos | `4.0.0_best_int` |
| Integridad | `SHA256SUMS.txt` incluido en el repositorio |
| Fecha de creacion | 2026-12-16 |

## Arquitectura y entrenamiento

Los ficheros son modelos de reconocimiento de texto de Tesseract en su formato `traineddata`, que combina redes neuronales recurrentes de tipo LSTM con los datos auxiliares del motor (unicharset, diccionarios, tablas de caracteres). La variante `best_int` corresponde a los modelos LSTM de mayor calidad de la rama `tesseract.js-data`, almacenados con precision entera para reducir el tamano del fichero a cambio de una pequena perdida de exactitud frente a los modelos en coma flotante.

El autor no ha entrenado ni ajustado nada: el README indica explicitamente que los ficheros se copian sin modificacion desde el CDN de `@tesseract.js-data` (version 4.0.0_best_int) y que los creditos corresponden a los contribuyentes de Tesseract OCR y a los mantenedores de Tesseract.js. No hay informacion sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO, porque no aplica a este tipo de artefacto. La unica innovacion relevante es de empaquetado: servir los datos de idioma desde Hugging Face como alternativa al CDN de npm para consumidores como MarginGloss.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes y PDF rasterizados en siete idiomas: chino tradicional, japones, coreano, aleman, frances, espanol y ruso.
- Deteccion de lineas y palabras, segmentacion de pagina y salida de texto plano, hOCR, TSV y ALTO mediante el motor Tesseract.
- Uso en navegador a traves de Tesseract.js, que carga los `.traineddata.gz` directamente.
- Uso en servidor con la CLI `tesseract` o con bindings como `pytesseract` y `tesseract-ocr` (C++).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision semantica, tool calling, soporte de agentes, modo de razonamiento ni capacidades de audio.
- No hay capacidades multilingues en el sentido de traduccion: cada fichero cubre un idioma y el multilenguaje se obtiene combinando varios ficheros en el parametro de idiomas del motor.

## Casos de uso

- Digitalizacion de archivo administrativo en espanol: cargar `spa.traineddata.gz` en Tesseract y extraer texto de expedientes escaneados en PDF para indexarlos en un buscador interno, con la ventaja de que el modelo `best_int` prioriza exactitud sobre velocidad.
- Procesamiento de facturas y formularios en aleman y frances: usar `deu` y `fra` en un pipeline de extraccion de campos con `pytesseract` y reglas posteriores, aprovechando que los modelos LSTM de Tesseract funcionan bien en tipografias de imprenta.
- OCR en el navegador sin backend: Tesseract.js descarga `spa.traineddata.gz` o `fra.traineddata.gz` desde un CDN propio o desde este repositorio y procesa imagenes localmente, lo que evita enviar documentos sensibles a un servidor.
- Extraccion de texto de documentos japoneses, coreanos y chinos tradicionales en un mismo flujo: combinar `jpn`, `kor` y `chi_tra` en la llamada al motor para digitalizar documentacion comercial de Asia oriental.
- Digitalizacion de documentacion tecnica y cientifica en ruso: `rus.traineddata.gz` permite pasar articulos escaneados a texto para busqueda o traduccion posterior.
- Verificacion de integridad en despliegues reproducibles: descargar los siete `.gz` desde este repositorio y comprobar su hash con `SHA256SUMS.txt` antes de incorporarlos a una imagen de contenedor, lo que da trazabilidad frente a descargas directas del CDN de npm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de exactitud (CER/WER), comparativas frente a otros modelos de Tesseract ni resultados de evaluacion por idioma. Tampoco la busqueda web proporcionada aporta datos tecnicos: el unico resultado obtenido es una pagina de decoracion navidena sin relacion con el modelo.

## Requisitos de hardware

- VRAM: no aplica; Tesseract es un motor OCR de CPU y no requiere GPU para funcionar.
- CPU: cualquier procesador moderno x86-64 o ARM; el rendimiento depende del numero de nucleos asignados al motor.
- GPU: no es necesaria ni esta soportada de forma nativa por Tesseract; no hay kernels CUDA.
- Memoria RAM: no disponible en la informacion proporcionada; depende del tamano de las imagenes y de cuantos ficheros de idioma se carguen simultaneamente.
- Almacenamiento: el repositorio completo ocupa 0,0 GB segun los metadatos, por lo que los siete ficheros comprimidos son muy ligeros; el tamano exacto por fichero no esta disponible.
- Opciones de despliegue: CLI `tesseract`, `pytesseract`, bindings de C++/Java/Node, y Tesseract.js en navegador o en Node con los ficheros `.traineddata.gz`.
- Latencia y throughput: no disponibles. Dependen de la resolucion de la imagen, del numero de idiomas cargados y de la variante `best_int` frente a `fast_int`.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas incluidos | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ph99/tesseract-best-int-7` (este repo) | Espejo de datos Tesseract `4.0.0_best_int` | 7 (chi_tra, jpn, kor, deu, fra, spa, rus) | Apache 2.0 | Hugging Face, 0 descargas |
| `@tesseract.js-data` en npm | Paquete original de datos Tesseract.js | Por paquete e idioma | Apache 2.0 | npm / jsDelivr |
| Repositorio `tesseract-ocr/tessdata_best` | Modelos oficiales Tesseract LSTM en coma flotante | Mas de 100 idiomas | Apache 2.0 | GitHub |
| Repositorio `tesseract-ocr/tessdata_fast` | Modelos oficiales Tesseract LSTM ligeros | Mas de 100 idiomas | Apache 2.0 | GitHub |

La diferencia principal frente a `tessdata_best` es la precision numerica: este espejo usa la variante entera de Tesseract.js, mas ligera que los modelos en coma flotante oficiales. Frente a `tessdata_fast`, la variante `best_int` prioriza exactitud sobre velocidad.

## Limitaciones y advertencias

- No es un modelo entrenado ni evaluado por el autor: cualquier problema de exactitud proviene de Tesseract y de los datos originales de `@tesseract.js-data`.
- El repositorio no declara idiomas en los metadatos de Hugging Face, por lo que las herramientas que filtran por ese campo no lo encontraran.
- Solo cubre siete idiomas; no incluye espanol peninsular diferenciado, catalan, gallego, euskera ni otros idiomas habituales en Espana.
- Los ficheros deben conservar la extension `.gz`; renombrarlos o descomprimirlos sin ajustar la configuracion de Tesseract.js provoca fallos de carga.
- La licencia Apache 2.0 cubre el empaquetado, pero el README remite a `LICENSE-data.txt` para los datos originales; conviene revisarlo antes de un uso comercial.
- El repositorio no incluye informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto porque no aplican a un motor OCR; el riesgo real es de errores de reconocimiento en imagenes de baja calidad, tipografias manuscritas o rotaciones.
- El origen de los ficheros es un CDN de npm de terceros: para produccion conviene fijar la version `4.0.0_best_int` y verificar los hashes con `SHA256SUMS.txt`.
- No hay garantia de mantenimiento: el repositorio tiene cero descargas y cero likes, y su ultima actualizacion es del mismo dia de creacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ph99/tesseract-best-int-7
- MarginGloss (consumidor declarado): https://margingloss.com/
- Fichero de origen `chi_tra.traineddata.gz`: https://cdn.jsdelivr.net/npm/@tesseract.js-data/chi_tra/4.0.0_best_int/chi_tra.traineddata.gz
- Fichero de origen `jpn.traineddata.gz`: https://cdn.jsdelivr.net/npm/@tesseract.js-data/jpn/4.0.0_best_int/jpn.traineddata.gz
- Fichero de origen `kor.traineddata.gz`: https://cdn.jsdelivr.net/npm/@tesseract.js-data/kor/4.0.0_best_int/kor.traineddata.gz
- Fichero de origen `deu.traineddata.gz`: https://cdn.jsdelivr.net/npm/@tesseract.js-data/deu/4.0.0_best_int/deu.traineddata.gz
- Fichero de origen `fra.traineddata.gz`: https://cdn.jsdelivr.net/npm/@tesseract.js-data/fra/4.0.0_best_int/fra.traineddata.gz
- Fichero de origen `spa.traineddata.gz`: https://cdn.jsdelivr.net/npm/@tesseract.js-data/spa/4.0.0_best_int/spa.traineddata.gz
- Fichero de origen `rus.traineddata.gz`: https://cdn.jsdelivr.net/npm/@tesseract.js-data/rus/4.0.0_best_int/rus.traineddata.gz
