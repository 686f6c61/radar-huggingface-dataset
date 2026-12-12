# Steven10429/qts-query-text-spotting

## Resumen

QTS (query-conditioned text spotting) es un modelo de vision por computador especializado en localizar una cadena de texto concreta dentro de fotogramas de video. A diferencia de un OCR clasico, que transcribe todo el texto visible, QTS recibe un fotograma y una consulta (por ejemplo, el nombre de un jugador o un subtitulo) y devuelve las coordenadas de cada aparicion de esa cadena en pantalla, junto con una puntuacion de confianza y un seguimiento por fotograma. Lo desarrolla Steven10429 y se distribuye con licencia MIT.

El modelo esta pensado para dos tareas concretas: enmascarar una cadena determinada (nombres de jugadores, palabras prohibidas) en grabaciones de videojuegos fotograma a fotograma, y sustituir subtitulos animados (rotados, escalados, con desvanecido) por una traduccion pegada sobre las esquinas detectadas. Es una red entrenada de cero, sin pesos preentrenados externos, principalmente sobre datos sinteticos: texto renderizado sobre fondos de video de juegos y degradado con H.264. Las grabaciones reales se reservan para evaluacion.

La relevancia actual reside en su enfoque query-conditioned y en su exportacion a Core ML, que permite ejecutarlo en el Neural Engine de un Mac mini M4 a 43 fps en 720p con una consulta. El checkpoint final corresponde al paso 180k de la ejecucion `runs/qts_s3`, con pesos EMA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal end-to-end query-conditioned (detalle no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; consultas limitadas a 64 caracteres |
| Tipos de cuantizacion | fp16 en el grafo Core ML; resto no disponible |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | MIT (las fuentes de `fonts/` conservan sus licencias: SIL OFL 1.1 para Noto, Bitstream Vera para DejaVu) |
| Formato de pesos | `final.pt` (PyTorch); exportacion Core ML |

## Arquitectura y entrenamiento

QTS es una red end-to-end entrenada desde cero, sin pesos preentrenados externos. La model card no detalla la topologia interna (tipo de backbone, mecanismo de atencion ni numero de capas), por lo que ese dato queda como no disponible. La innovacion principal es el condicionamiento por consulta: los glifos de la cadena buscada se renderizan con una pila de fuentes fija (Noto Sans CJK SC, Noto Sans y simbolos, rutas `fonts-noto-*` de Debian/Ubuntu) y el checkpoint registra la huella de esa pila, avisando si las fuentes locales difieren.

El entrenamiento se apoya mayoritariamente en datos sinteticos: texto renderizado sobre fondos de video de juegos y posteriormente degradado con H.264. Las grabaciones reales solo se emplean en evaluacion. La exportacion a Core ML compila la lista completa de consultas en un unico grafo (codificador de fotograma una vez y cada cabeza de consulta en el Neural Engine), fijando en tiempo de exportacion la longitud de la consulta y las posiciones de los espacios. La semantica de emparejamiento es de subcadena sensible a mayusculas, con tolerancia difusa de un solo error (sustitucion, caracter similar, intercambio adyacente, insercion o borrado) cuando la cadena en pantalla tiene 6 o mas caracteres entintados.

## Capacidades

- Localizacion de una cadena consultada en un fotograma, devolviendo caja de cuatro esquinas en orden de lectura (TL, TR, BR, BL) y puntuacion.
- Seguimiento por fotograma a traves del tracker, con esquema de salida `qts.spot/1`.
- Emparejamiento difuso de un error para cadenas de 6 o mas caracteres entintados.
- Coincidencia en lineas partidas, truncamiento con puntos suspensivos (60 % o mas visible) y oclusion (60 % o mas visible).
- Enmascaramiento de cadenas (estilo mosaico) sobre video.
- Sustitucion de subtitulos animados por traduccion pegada en las esquinas rastreadas.
- Soporte de consultas de hasta 64 caracteres.
- Idiomas de entrenamiento: chino e ingles.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo de vision, no un LLM.

## Casos de uso

- Moderacion de nombres de jugador en grabaciones: se pasa la lista de nombres o palabras prohibidas como consultas y el modelo devuelve las cajas por fotograma para aplicar mosaico, adecuado porque su recall en nombres de jugador es 0.996 y la precision 1.000 en el conjunto de evaluacion.
- Censura de palabras prohibidas en directos grabados: el enmascaramiento con margen por defecto cubre el 100 % de las instancias objetivo al 90 % o mas, lo que evita fugas visuales del texto sensible.
- Traduccion de subtitulos animados: el tracker sigue subtitulos rotados, escalados o con desvanecido y pega la traduccion sobre las esquinas, con un AP@IoU0.7 de 0.999 frente a 0.114 de una linea base OCR.
- Busqueda de menciones concretas en archivos de video largos: permite localizar en que fotogramas aparece un nombre o termino sin transcribir todo el metraje, reduciendo coste frente a un OCR completo.
- Despliegue en Mac sin GPU dedicada: mediante Core ML y el Neural Engine, con 22,5 ms por fotograma para una consulta en 1280x736, util para edicion local de clips.
- Procesamiento por lotes de varias consultas: el grafo Core ML compila la lista de consultas de una vez (45 consultas a 210 ms por fotograma), apropiado para listas de nombres o terminos moderados.
- Extraccion de datos de HUD de videojuegos: localizar valores o etiquetas de interfaz concretas en grabaciones de partidas para analitica, siempre que el texto sea de interfaz y no de escena callejera.

## Benchmarks y rendimiento

Resultados con los pesos finales y umbral 0.5:

| Metrica | Objetivo | Nombres de jugador (280 instancias) | Subtitulos animados (1090 instancias) |
|---|---|---|---|
| Error de esquina medio / P90 (x altura de texto) | ≤0.10 / ≤0.20 | 0.098 / 0.149 | 0.089 / 0.151 |
| F1@IoU0.5 − F1@IoU0.7 | ≤0.05 | 0.004 | 0.000 |
| Cobertura ≥90 %: sin margen / +1 px / +2 px | +1 px ≥99 % | 77.1 % / 98.6 % / 99.6 % | 99.6 % / 99.8 % / 99.9 % |
| Precision / recall | — | 1.000 / 0.996 | 0.963 / 0.999 |

Otros datos reportados:

| Metrica | QTS | Linea base OCR |
|---|---|---|
| Variantes con un error de los nombres objetivo (hit) | 93.3 % | 75.4 % |
| AP@IoU0.7 estricto en subtitulos | 0.999 | 0.114 |
| Latencia por fotograma (GPU) | no disponible | ~150 ms |

Latencia en Mac mini M4 con Neural Engine (Core ML fp16, un fotograma, una consulta, solo deteccion): 1280x736 entre 13.9 y 14.3 ms; 1120x640 entre 10.3 y 10.5 ms; 960x544 7.3 ms.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el repositorio ocupa 4.6 GB, lo que da una cota superior del peso de los artefactos.
- GPU recomendadas: no se especifican modelos concretos; la referencia de latencia en GPU es de aproximadamente 150 ms por fotograma para la linea base OCR, no para QTS.
- Cabe en GPU de consumo: no confirmado; el checkpoint `final.pt` esta pensado para ejecutarse con `--device cuda` o `mps`.
- Despliegue: PyTorch con CUDA o MPS, y exportacion Core ML para Neural Engine en Mac (script `deploy/mac/install.sh`, binario `qts-spot`).
- Latencia y throughput: en Mac mini M4, 43 fps end to end en 720p con una consulta (22.5 ms por fotograma) y 210 ms por fotograma con 45 consultas; en PyTorch sobre MPS, unas 520 ms por fotograma con 45 consultas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/consulta | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QTS | Deteccion de texto condicionada por consulta | no disponible | consulta hasta 64 caracteres | MIT | Hugging Face + GitHub |
| Linea base OCR (referida en la model card) | Transcripcion OCR completa | no disponible | no aplica | no disponible | no disponible |
| OCR clasicos (Tesseract, PaddleOCR) | Transcripcion OCR completa | no disponible | no aplica | Apache 2.0 / otros | ampliamente disponible |

La model card solo compara QTS con una linea base OCR generica (75.4 % frente a 93.3 % en variantes de un error; AP@IoU0.7 de 0.114 frente a 0.999). No se aportan datos de otros modelos de text spotting comparables.

## Limitaciones y advertencias

- Solo texto de interfaz en pantalla y subtitulos; el texto de escenas callejeras y documentos (LSVT, ICDAR2015, HierText) queda fuera de distribucion, con recall de 0.28 a 0.53.
- Las cadenas cortas (menos de 6 caracteres entintados) solo se emparejan de forma exacta; hay que anadir variantes como consultas separadas.
- Las consultas estan limitadas a 64 caracteres; el grafo Core ML fija la longitud de consulta y las posiciones de espacios en tiempo de exportacion.
- El texto pequeno (unos 14 px) presenta un error de aproximadamente 1 px por lado; el enmascaramiento depende del margen por defecto.
- El texto grande rotado 90 grados genera cajas holgadas.
- El texto vertical apilado (caracteres en vertical de arriba abajo) no esta en la distribucion de entrenamiento.
- Entrenado principalmente con datos sinteticos; el rendimiento en dominios no cubiertos puede degradarse.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si puede producir falsos positivos o cajas imprecisas en texto fuera de distribucion.
- La licencia MIT cubre codigo y pesos, pero las fuentes de `fonts/` mantienen sus propias licencias (SIL OFL 1.1 y Bitstream Vera).
- No se aportan datos de sesgos demograficos ni de robustez multilingue mas alla del chino y el ingles.

## Enlaces

- Hugging Face: https://huggingface.co/Steven10429/qts-query-text-spotting
- Repositorio de codigo, entrenamiento, evaluacion y exportacion Core ML: https://github.com/StevenLi-phoenix/qts-query-text-spotting
