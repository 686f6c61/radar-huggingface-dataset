# ossia-music/realesrgan-onnx

## Resumen

Real-ESRGAN x2 y x4 ONNX es un paquete de exportaciones ONNX en FP32 de los checkpoints oficiales `RealESRGAN_x2plus` y `RealESRGAN_x4plus` del proyecto Real-ESRGAN, realizadas por el usuario ossia-music. No se trata de una release oficial de los autores originales ni cuenta con su aval. Su proposito es ofrecer los modelos de superresolucion de imagen en un formato portable (ONNX, opset 17) que puede ejecutarse con ONNX Runtime en multiples plataformas sin depender de PyTorch.

El modelo subyacente, Real-ESRGAN, es una red de superresolucion basada en la arquitectura RRDBNet de BasicSR, orientada a la restauracion y el reescalado de imagenes reales con degradaciones complejas (ruido, compresion, desenfoque). Esta distribucion mantiene los factores nativos de escala 2x y 4x y no anade ninguna modificacion sobre los pesos originales, limitandose a la conversion de formato.

Su relevancia es practica: permite integrar superresolucion de calidad en pipelines ligeros (aplicaciones de escritorio, herramientas de procesado de imagen, entornos sin GPU o con aceleracion via ONNX Runtime) evitando la dependencia del ecosistema PyTorch. El repositorio ocupa aproximadamente 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (BasicSR), red de superresolucion por bloques residuales densos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (exportaciones en FP32) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | BSD-3-Clause (metadatos); estado de licencia de los pesos incierto segun el autor |
| Formato de pesos | ONNX (opset 17), FP32 |
| Entrada | `input` float32 RGB NCHW `[N,3,H,W]` normalizada a [0,1] |
| Salida | `output` float32 `[N,3,scale*H,scale*W]`, sin recorte |
| Escalas | x2 y x4 |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

La red es una RRDBNet, la implementacion de BasicSR empleada por Real-ESRGAN para superresolucion. Se trata de una arquitectura de bloques residuales densos (RRDB) que procesa la imagen de entrada y genera una salida de mayor resolucion mediante un cabezal de upsampling. Los pesos exportados corresponden a los checkpoints oficiales `RealESRGAN_x2plus` (SHA-256 `49fafd45...`) y `RealESRGAN_x4plus` (SHA-256 `4fa0d389...`), sin reentrenamiento ni ajuste.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de imagenes, la composicion de las degradaciones sinteticas ni si se aplicaron etapas de refinamiento adversarial. El autor no documenta estos aspectos en la model card. La conversion a ONNX se realizo con el script `export.py` incluido, con dependencias fijadas (lockfile), y se valido comparando la salida de ONNX Runtime CPU en macOS arm64 frente a PyTorch sobre tensores aleatorios y un recorte de imagen, con diferencias absolutas maximas de 6,38e-6 (x2) y 7,16e-6 (x4).

## Capacidades

- Superresolucion de imagen con factor de escala 2x y 4x.
- Restauracion de imagenes reales con degradaciones tipicas (ruido, compresion JPEG, desenfoque), segun el diseno de Real-ESRGAN.
- Inferencia portable via ONNX Runtime en CPU y, potencialmente, en GPU con los execution providers correspondientes.
- Procesamiento por lotes (dimension N en la entrada).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje.
- No dispone de modo thinking, vision semantica, audio ni otras capacidades multimodales.
- Capacidades multilingues: no aplica.

## Casos de uso

- Mejora de fotografia de baja resolucion en aplicaciones de escritorio: el modelo x4 permite ampliar imagenes de usuario hasta cuatro veces su tamano original dentro de un pipeline ONNX Runtime sin empaquetar PyTorch.
- Restauracion de escaneos y documentos: la escala x2 es adecuada para recuperar detalle en digitalizaciones con compresion o ruido, manteniendo un coste computacional menor que x4.
- Preprocesado en pipelines de vision por computador: ampliar imagenes de entrada antes de un detector o clasificador para mejorar la resolucion efectiva disponible para etapas posteriores.
- Procesado por lotes en servidor sin GPU: al ser ONNX FP32, puede ejecutarse en CPU con ONNX Runtime para tareas de mejora de imagenes en cola.
- Integracion en herramientas de edicion o retoque: ampliacion de texturas y material grafico antes de su uso en composicion.
- Prototipado rapido en entornos .NET, Java o C++: el formato ONNX permite cargar el modelo desde lenguajes con bindings de ONNX Runtime, sin necesidad de Python.
- Validacion de calidad en flujos de impresion o carteleria: ampliacion controlada de imagenes de baja resolucion para comprobar tolerancia antes de la impresion final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el JSON de validacion incluye tiempos medidos en una maquina compartida y cargada de forma concurrente, y advierte explicitamente de que no constituye un benchmark de rendimiento controlado. Tampoco se aportan metricas de calidad (PSNR, SSIM, LPIPS) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser un modelo de superresolucion de imagen en FP32, el consumo depende del tamano de entrada y de la escala; entradas grandes a x4 generan salidas de 16 veces mas pixeles.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU compatible con los execution providers de ONNX Runtime (CUDA, DirectML, CoreML) puede ejecutar el modelo.
- GPU de consumo: no confirmado. El modelo puede caber en GPUs de consumo, pero no se aportan mediciones de memoria.
- Despliegue: ONNX Runtime (CPU verificado en macOS arm64). No se documenta soporte verificado en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles como datos controlados. El autor solo aporta tiempos de validacion no representativos.
- Requisito de entrada: altura y anchura pares para el modelo x2.

## Comparativa con modelos similares

| Modelo | Tipo | Escalas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Real-ESRGAN x2/x4 ONNX (esta ficha) | RRDBNet | x2, x4 | ONNX FP32 | BSD-3-Clause (metadatos), pesos de licencia incierta | Hugging Face |
| Real-ESRGAN oficial (xinntao) | RRDBNet | x2, x4 | PyTorch (.pth) | BSD-3-Clause | GitHub releases |
| BasicSR | Framework | variable | PyTorch | Apache-2.0 | GitHub |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte de que no existe una concesion explicita de licencia por parte de los autores originales para los pesos de los checkpoints; el estado de licencia de los pesos es incierto y la licencia BSD-3-Clause de los metadatos refleja la del proyecto software subyacente.
- No es una release oficial ni cuenta con el aval de los autores de Real-ESRGAN.
- La salida no se recorta (no se aplica clipping), por lo que pueden aparecer valores fuera del rango [0,1] que el consumidor debe gestionar.
- La calidad sobre partituras musicales y el rendimiento en plataformas distintas de macOS arm64 no han sido verificados segun el autor.
- Riesgo de artefactos propios de la superresolucion: sobreenfoque, texturas inventadas o alucinacion de detalle en imagenes con degradaciones severas.
- No se documentan sesgos, pero al ser un modelo de imagen pueden aparecer sesgos heredados de los datos de entrenamiento originales, no revisados por el autor de la conversion.
- Los scripts de conversion son GPL-3.0-or-later, lo que puede afectar a la redistribucion de dichos scripts (no de los pesos).
- No apto para tareas de lenguaje, razonamiento ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/ossia-music/realesrgan-onnx
- Repositorio Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Licencia Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN/blob/a4abfb2979a7bbff3f69f58f58ae324608821e27/LICENSE
- Checkpoint x2plus: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.1/RealESRGAN_x2plus.pth
- Checkpoint x4plus: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth
- BasicSR (RRDBNet): https://github.com/XPixelGroup/BasicSR/tree/8d56e3a045f9fb3e1d8872f92ee4a4f07f886b0a
