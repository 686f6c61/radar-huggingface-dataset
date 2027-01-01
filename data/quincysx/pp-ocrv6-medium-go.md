# QuincySx/pp-ocrv6-medium-go

## Resumen

PP-OCRv6 Medium para SmallPin Go OCR es una conversion comunitaria de los modelos de deteccion y reconocimiento de texto PP-OCRv6 Medium de PaddlePaddle, empaquetados para el motor de CPU en Go de SmallPin. Lo publica el usuario QuincySx en Hugging Face y su proposito es ejecutar OCR completo (localizacion de lineas de texto y transcripcion) en local, sin GPU ni runtime de inferencia adicional, en macOS, Windows y Linux sobre ARM64 y x86-64.

El paquete distribuye dos grafos compilados a un formato propio (SPQ): un detector de 6.125.400 bytes y un reconocedor de 22.108.487 bytes, junto con un diccionario de 18.708 entradas (incluye caracteres chinos, latinos y kana japonesa). La version recomendada, Hybrid9, cuantiza el detector en INT8 y el reconocedor en una mezcla de nueve tensores de convolucion pointwise en FP16 y el resto en INT8 con escalas por canal de salida y codificacion entropica sin perdida.

Es relevante porque demuestra un flujo de despliegue de OCR de tamano reducido (25,92 MB el archivo Hybrid9) orientado a capturas de pantalla y a equipos sin acelerador, con verificacion de integridad de los ficheros por parte de la aplicacion anfitriona. No hay entrenamiento adicional: es una conversion de pesos de los modelos originales de PaddlePaddle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de dos etapas: detector de texto y reconocedor de texto (grafos originales de PP-OCRv6 Medium, convertidos a formato SPQ) |
| Parametros totales | No disponible (el paquete ocupa 25,92 MB en Hybrid9 y 20,34 MB en la version INT8 Q2) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision para image-to-text, no de lenguaje) |
| Tipos de cuantizacion | Hybrid9: detector INT8, reconocedor con 9 tensores pointwise en FP16 y resto en INT8 con escalas por canal de salida y codificacion entropica; version legacy: INT8 Q2 |
| Idiomas soportados | Chino, ingles y japones (kana); el diccionario tiene 18.708 entradas |
| Licencia | Apache-2.0 para los pesos; el codigo propio del motor Go bajo `engine/` se distribuye aparte como AGPL-3.0-only |
| Formato de pesos | SPQ (formato propio del motor SmallPin Go); los grafos originales de referencia estan en ONNX |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de PP-OCR: una red de deteccion que localiza regiones de texto en la imagen y una red de reconocimiento que transcribe cada region. Los grafos proceden de `PaddlePaddle/PP-OCRv6_medium_det_onnx` y `PaddlePaddle/PP-OCRv6_medium_rec_onnx`, y el diccionario de caracteres es la lista `PostProcess.character_dict` de la configuracion del reconocedor. El autor no publica detalles de la arquitectura interna (tipos de capa, numero de parametros, datos de entrenamiento, tokens vistos ni si hubo RLHF o DPO), por lo que esos datos quedan como no disponibles.

La innovacion de esta publicacion es el proceso de compilacion y cuantizacion para CPU: el detector usa el mismo Q2 INT8 de la release anterior, mientras que el reconocedor M1 conserva nueve tensores de peso de convolucion pointwise (`conv2d_{122,62,63,125,126,129,130,72,70}.w_0`) en FP16 tomados directamente del grafo FP32 original, y comprime el resto de pesos grandes con INT8 con signo y escalas por canal de salida mas codificacion entropica sin perdida. El worker en Go expande los pesos a FP32 para la inferencia en CPU. No hubo entrenamiento adicional en ninguna fase.

## Capacidades

- Deteccion de regiones de texto en imagenes (modo `--regions`), con salida de lineas separadas por tabuladores y coordenadas en pixeles relativas a la esquina superior izquierda.
- Reconocimiento de texto en capturas de pantalla con mezcla de chino e ingles, y cobertura de kana japonesa segun el diccionario de 18.708 entradas.
- Entrada de una unica imagen PNG por invocacion; salida por defecto en texto UTF-8.
- Ejecucion 100% local en CPU, sin GPU ni runtime de inferencia adicional.
- Verificacion previa de los dos ficheros de modelo y del diccionario por parte de SmallPin antes de activarlos.
- No incluye deteccion de caras, lectura de codigos QR ni traduccion.
- No es un modelo generativo: no hay tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Extraccion de texto de capturas de pantalla en herramientas de productividad: el pipeline detecta y transcribe lineas horizontales de capturas de escritorio o navegador, que es el dominio declarado por el autor.
- Digitalizacion de documentacion interna en equipos sin GPU: al ejecutarse en CPU sobre macOS, Windows y Linux (ARM64 y x86-64) con un paquete de 25,92 MB, es adecuado para portatiles y estaciones de trabajo ofimaticas.
- Indexacion de texto para busqueda local: el modo `--regions` devuelve texto y coordenadas, lo que permite construir indices con referencia posicional sobre imagenes archivadas.
- Preprocesado de OCR en pipelines de datos: la salida UTF-8 limpia puede alimentar etapas posteriores de extraccion de entidades o clasificacion, sin dependencias de Python ni de CUDA.
- Revision de contenido en entornos aislados: el paquete se importa sin descomprimir en SmallPin y funciona sin conexion, lo que encaja en equipos con requisitos de red restringida.
- Revisión de areas a censurar: el autor recomienda comprobar caracteres ambiguos y el alcance de las redacciones sugeridas, por lo que el modelo sirve como primera pasada en flujos de anonimizacion con verificacion humana.

## Benchmarks y rendimiento

El autor publica una comprobacion de regresion sobre capturas sinteticas, no un benchmark general:

| Prueba | Hybrid9 | INT8 Q2 |
|---|---|---|
| 96 capturas sinteticas chino-ingles (24 textos renderizados de 4 formas, 6.924 caracteres de referencia) | 33 ediciones de caracter | 50 ediciones de caracter |
| 32 capturas renderizadas en navegador | 5 ediciones de caracter | 5 ediciones de caracter |

La metrica es distancia de Levenshtein sensible a mayusculas, contando puntuacion, espacios y saltos de linea. El propio autor advierte de que son muestras pequenas y relacionadas, usadas para seleccionar el modelo, y que no estiman la precision general. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU; el autor indica que no se requiere GPU ni runtime de inferencia adicional.
- VRAM estimada: no aplica (no hay uso de GPU documentado).
- GPU recomendadas: no disponibles; el modelo no esta pensado para aceleracion grafica en este paquete. Para Apple Core ML existe una conversion separada (`QuincySx/pp-ocrv6-medium-coreml`).
- Cabe en cualquier CPU consumer actual de ARM64 o x86-64; el requisito real es disponer del ejecutable `smallpin-ocr` compatible con SPQ.
- Opciones de despliegue: aplicacion SmallPin (importando `SmallPin-GoOCR-Medium-hybrid9.zip` sin descomprimir) o el binario `smallpin-ocr` con los comandos `--check`, modo texto y `--regions`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato / runtime | Tamano del paquete | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| QuincySx/pp-ocrv6-medium-go (Hybrid9) | SPQ, motor Go en CPU | 25,92 MB | zh, en, ja | Apache-2.0 (pesos) + AGPL-3.0-only (motor) | Conversion comunitaria; requiere worker SmallPin compatible |
| QuincySx/pp-ocrv6-medium-go (INT8 Q2 legacy) | SPQ, motor Go en CPU | 20,34 MB | zh, en, ja | Apache-2.0 (pesos) + AGPL-3.0-only (motor) | Solo para workers antiguos; 50 ediciones frente a 33 en la prueba sintetica |
| PaddlePaddle/PP-OCRv6_medium_det_onnx y _rec_onnx | ONNX | No disponible | zh, en, ja | Apache-2.0 | Grafos originales; requieren un runtime ONNX o Paddle |
| QuincySx/pp-ocrv6-medium-coreml | Core ML | No disponible | zh, en, ja | No disponible en la informacion proporcionada | Alternativa para Apple Core ML |

## Limitaciones y advertencias

- El modelo esta orientado a texto horizontal en capturas de pantalla; texto inclinado o vertical, orden de lectura complejo, cuerpos de letra pequenos y alfabetos poco familiares pueden dar resultados pobres.
- La precision mixta altera algunas predicciones: el propio autor senala que Hybrid9 cambia predicciones respecto a Q2 y recomienda revisar caracteres ambiguos y letras de forma parecida.
- Riesgo de error en caracteres confundibles y en texto de tamano reducido; la salida debe verificarse antes de usarse en procesos sensibles.
- No incluye deteccion de caras, detector de QR ni modelo de traduccion, por lo que no cubre esos casos de uso.
- Licencia dual: los pesos son Apache-2.0, pero el codigo propio del motor Go bajo `engine/` es AGPL-3.0-only. El uso comercial del motor exige conservar la atribucion de codigo fuente indicada en la seccion 7(b) o negociar otra licencia con el autor.
- El formato SPQ exige un worker SmallPin Go compatible; los workers antiguos solo entienden el archivo INT8 Q2.
- Tamano del repositorio de 0,0 GB y 0 descargas en el momento de la consulta: se trata de una publicacion reciente (creada el 29 de diciembre de 2026), con poca validacion externa disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QuincySx/pp-ocrv6-medium-go
- Descarga de Hybrid9 (25,92 MB): https://huggingface.co/QuincySx/pp-ocrv6-medium-go/resolve/main/SmallPin-GoOCR-Medium-hybrid9.zip
- Descarga legacy INT8 Q2 (20,34 MB): https://huggingface.co/QuincySx/pp-ocrv6-medium-go/resolve/main/SmallPin-GoOCR-Medium.zip
- Checksums SHA-256: https://huggingface.co/QuincySx/pp-ocrv6-medium-go/blob/main/SHA256SUMS.txt
- Codigo del motor Go, compilador y tests: https://huggingface.co/QuincySx/pp-ocrv6-medium-go/tree/main/engine
- Instrucciones de compilacion: https://huggingface.co/QuincySx/pp-ocrv6-medium-go/blob/main/engine/README.md
- Licencia del motor (AGPL-3.0-only): https://huggingface.co/QuincySx/pp-ocrv6-medium-go/blob/main/engine/LICENSE
- Atribucion y licencia comercial del motor: https://huggingface.co/QuincySx/pp-ocrv6-medium-go/blob/main/engine/Ports/GoOCR/LICENSING.md
- Modelo base de deteccion: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det_onnx/tree/61323801669c338b7891481ec7bac61ce31b576a
- Modelo base de reconocimiento: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_onnx/tree/50c7eacafc52fa7bcf4194e8cd08e46f8558504b
- Conversion para Apple Core ML: https://huggingface.co/QuincySx/pp-ocrv6-medium-coreml
- Discusiones y contacto con el autor: https://huggingface.co/QuincySx/pp-ocrv6-medium-go/discussions
