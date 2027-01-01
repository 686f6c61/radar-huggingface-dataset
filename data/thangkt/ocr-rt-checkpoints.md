# thangkt/ocr-rt-checkpoints

## Resumen

ViLiteOCR es un modelo de reconocimiento de texto (OCR) especializado en vietnamés impreso, desarrollado por el usuario thangkt como un fine-tune de PP-OCRv6 tiny de PaddlePaddle. Se distribuye como ficheros ONNX de aproximadamente 2,5 MB, pensado para ejecutarse en el dispositivo (telefono Android o navegador mediante WebAssembly) de forma totalmente offline, con una latencia de alrededor de 8 ms por linea en dos hilos de CPU.

El modelo resuelve un problema concreto: los vocabularios originales de PP-OCR para vietnamés carecian de 92 de las 134 letras acentuadas del idioma, lo que provocaba tasas de error muy altas (15,98 % CER en escaneos de oficina). ViLiteOCR reconstruye el vocabulario (elimina 6.174 caracteres chinos y anade las letras acentuadas ausentes) y se reentrena con lineas sinteticas generadas con tipografias que reconstruyen los diacriticos apilados, logrando bajar el CER a 0,54 % en escaneos limpios y a 10,06 % en fotos reales de recibos.

Es relevante porque demuestra que un reconocedor de texto para un idioma con diacriticos complejos puede caber en 2,5 MB y ejecutarse sin red en dispositivos de gama baja, con un rendimiento competitivo frente a modelos ocho veces mas grandes como PP-OCRv5 mobile vietnamita (8 MB), aunque todavia por detras en fotos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor de texto de PaddleOCR (PP-OCRv6 tiny, base PaddlePaddle/PP-OCRv6_tiny_rec) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a texto por linea; no disponible) |
| Tipos de cuantizacion | ONNX (fichero de 2,5 MB); no se detallan otros formatos de cuantizacion |
| Idiomas soportados | Vietnamés (vi) |
| Licencia | other / mixed-see-model-card (ver nota de licencia en la model card) |
| Formato de pesos | ONNX (ficheros .onnx en los directorios phase3 y phase4 del repo) |

## Arquitectura y entrenamiento

ViLiteOCR es un fine-tune de PP-OCRv6_tiny_rec, el reconocedor tiny de la familia PP-OCRv6 de PaddlePaddle, orientado a reconocimiento de lineas de texto. El autor indica que el modelo se entreno con 260.000 lineas sinteticas, casi la mitad de estilo recibo, usando PP-OCRv5 como modelo profesor (destilacion). La innovacion principal esta en el preprocesado del vocabulario y de las fuentes: se reconstruyeron los diacriticos apilados del vietnamés (`ề`, `ố`, `ễ`) en las tipografias de entrenamiento para que las marcas tonales se colocaran correctamente, lo que redujo el error del primer modelo solo-sintetico en escaneos reales de 3,95 % a 1,24 %.

El repo contiene varias variantes entrenadas en fases distintas. El "app model" (`phase4/vi_lite_ocr.onnx`) se entreno solo con lineas sinteticas con PP-OCRv5 como profesor y es el recomendado para fotos, recibos y uso general. El "scan model" (`phase3/kaggle/res/tiny_vi.onnx`) se entreno con lineas sinteticas mas escaneos reales (~9.000 lineas de la misma fuente que el conjunto de evaluacion) y rinde mejor en escaneos limpios de oficina, aunque su licencia debe revisarse antes de uso comercial. Todos comparten el diccionario `phase4/vi_dict.txt`.

## Capacidades

- Reconocimiento de texto impreso en vietnamés a partir de imagenes de lineas de texto (pipeline image-to-text).
- Manejo de diacriticos apilados y multiples tipografias (Times, Arial, fuentes libres).
- Inferencia offline en dispositivo: Android (Kotlin), navegador (WebAssembly/JavaScript) y Python.
- Salida en ONNX Runtime, con fichero de 2,5 MB apto para movil.
- Deteccion de lineas dudosas en la demo (lineas marcadas en amarillo), aunque esto corresponde a la aplicacion, no al modelo.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente de OCR.

## Casos de uso

- Digitalizacion de documentos administrativos en movil: el modelo procesa lineas escaneadas con 0,54-0,93 % CER, suficiente para extraer texto de formularios y oficios en apps Android sin conexion.
- Lectura de recibos y tickets con la camara del telefono: el app model logra ~10 % CER en fotos reales de recibos (MC-OCR 2021), util para apps de contabilidad personal que toleran cierto ruido y necesitan funcionar offline.
- OCR en navegador para privacidad: al ejecutarse via WebAssembly sin red, permite digitalizar documentos en el cliente sin enviar imagenes a un servidor, con ~8 ms por linea en dos hilos de CPU.
- Extraccion de texto en dispositivos de gama baja (camaras IP, escaneres de bajo coste, Raspberry Pi): 2,5 MB y 8 ms por linea lo hacen viable en hardware limitado frente a modelos de 8 MB.
- Preprocesado de corpus vietnamitas: digitalizar escaneos de libros o articulos para alimentar pipelines de NLP o busqueda, usando el scan model en documentos limpios.
- Integracion en apps de accesibilidad: lectura en voz alta de texto impreso en tiempo real desde la camara, gracias a la latencia baja en Android.
- Clasificacion y revision de calidad: marcar lineas con confianza baja para revision manual en flujos de digitalizacion masiva.

## Benchmarks y rendimiento

Las metricas son CER (tasa de error de caracteres, menor es mejor) e includen intervalos de confianza bootstrap al 95 %.

| Modelo | Tamano | Escaneos de oficina | Fotos simuladas | MC-OCR 2021 (recibos reales) | Tiempo por linea |
|---|---:|---:|---:|---:|---:|
| App model | 2,5 MB | 0,93 % [0,74-1,12] | 2,61 % [2,30-2,95] | 10,06 % [8,95-11,31] | 8 ms |
| Scan model | 2,5 MB | 0,54 % [0,42-0,66] | 1,78 % [1,53-2,08] | 13,71 % [12,60-14,91] | 8 ms |
| App model anterior | 2,5 MB | 1,24 % [1,04-1,46] | 4,62 % [4,17-5,13] | 13,05 % [11,92-14,31] | 8 ms |
| PP-OCRv5 mobile, vietnamita | 8 MB | 0,73 % [0,59-0,88] | 0,80 % [0,65-0,97] | 9,49 % [8,46-10,73] | 64 ms |
| PP-OCRv6 tiny original | 4,4 MB | 15,98 % | 18,02 % | 17,91 % [16,95-19,10] | 10 ms |

Notas de los datos: el scan model vio unas 9.000 lineas de entrenamiento de la misma fuente que los escaneos de oficina, por lo que su ventaja ahi puede no transferirse a otros documentos. El app model todavia esta ~0,6 puntos por detras de PP-OCRv5 en recibos reales y no alcanzo el objetivo de bajar del 10 %; falla en el digito en 16,7 % de lineas con digitos (original: 18,5 %; PP-OCRv5: 15,7 %). Las cifras de MC-OCR son sobre lineas pre-recortadas, no la metrica oficial del reto.

## Requisitos de hardware

- VRAM/CPU: el fichero ONNX es de 2,5 MB; no requiere GPU y se ejecuta en CPU (el autor lo midio en un ordenador de Kaggle con 2 hilos de CPU).
- Latencia: ~8 ms por linea en 2 hilos de CPU (no medido en telefono).
- GPU recomendadas: no aplica; no se han publicado requisitos de GPU. Puede ejecutarse en CPU, Android 9+ o navegador con WebAssembly.
- Cabe en cualquier dispositivo con ONNX Runtime: telefonos Android, Raspberry Pi, navegadores.
- Opciones de despliegue: ONNX Runtime (Python, Kotlin/Android, JavaScript/WebAssembly); la libreria indicada es paddleocr para los pesos de origen.
- Throughput estimado: no disponible (solo latencia por linea).

## Comparativa con modelos similares

| Modelo | Tamano | Escaneos (CER) | Recibos reales (CER) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| ViLiteOCR app model | 2,5 MB | 0,93 % | 10,06 % | otra / mixta | Hugging Face + GitHub + Android + web |
| ViLiteOCR scan model | 2,5 MB | 0,54 % | 13,71 % | otra / mixta | Hugging Face |
| PP-OCRv5 mobile (vi) | 8 MB | 0,73 % | 9,49 % | no disponible en la informacion | Hugging Face (dekthedev) |
| PP-OCRv6 tiny original | 4,4 MB | 15,98 % | 17,91 % | no disponible en la informacion | Hugging Face (PaddlePaddle) |

## Limitaciones y advertencias

- Vocabulario y modelo solo para vietnamés; no reconoce otros idiomas.
- Riesgo alto de error en fotos reales de recibos: ~10 % CER y fallos en digitos en 16,7 % de lineas; no es fiable para extraccion exacta de importes sin revision humana.
- Las evaluaciones usan etiquetas de escaneos revisadas por un asistente de IA (44 lineas corregidas), lo que introduce posible sesgo en el conjunto de prueba.
- El scan model puede sobreajustarse a la fuente de escaneos de entrenamiento; su ventaja en escaneos de oficina podria no generalizar.
- Licencia mixta y ambigua: el fichero de la app y el scan model parecen tener condiciones distintas; hay que leer la nota de licencia de la model card antes de uso comercial.
- Rendimiento medido en una sola ejecucion por configuracion; no hay intervalos para todas las cifras.
- Cifras de MC-OCR no comparables con el leaderboard oficial del reto.
- Sin informacion sobre parametros, cuantizacion adicional ni sesgos conocidos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/thangkt/ocr-rt-checkpoints
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec
- Demo en Spaces: https://huggingface.co/spaces/thangkt/ViLiteOCR
- Demo en GitHub Pages: https://pnthang04.github.io/ViLiteOCR/
- Codigo fuente y app Android: https://github.com/pnthang04/ViLiteOCR
- Dataset de escaneos: https://huggingface.co/datasets/ademax/ocr_scan_vi_01
- MC-OCR 2021 (copia en Kaggle): https://www.kaggle.com/datasets/domixi1989/vietnamese-receipts-mc-ocr-2021
- PP-OCRv5 mobile vietnamita: https://huggingface.co/dekthedev/PP-OCRv5-mobile-rec-vi-synth-RK3588
- Nota de licencia: https://huggingface.co/thangkt/ocr-rt-checkpoints#license
