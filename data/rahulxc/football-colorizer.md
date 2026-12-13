# rahulxc/football-colorizer

## Resumen

football-colorizer es un modelo de colorizacion de imagen (image-to-image) desarrollado por el usuario de Hugging Face rahulxc. Se trata de un ajuste fino de DDColor, el modelo de colorizacion de piddnad, especializado en colorear metraje historico de futbol en blanco y negro. El modelo parte de la arquitectura DDColor con encoder ConvNeXt-L y un decodificador de color multiescala, con 227.921.855 parametros totales, y se distribuye bajo licencia Apache 2.0.

El problema que resuelve es concreto: los modelos de colorizacion genericos tienden a producir colores poco realistas en metraje antiguo degradado (granos, desenfoque, parpadeo, rayaduras, polvo). En particular, el DDColor original colorea los campos de futbol de rosa, azul o amarillo en lugar de verde. Este ajuste fino corrige ese comportamiento y reduce el error de color medido en CIEDE2000 de forma sustancial en pruebas sobre el Mundial de 1966 y partidos de la Bundesliga.

Es relevante para proyectos de archivo audiovisual, restauracion de patrimonio deportivo y divulgacion historica, ya que ofrece un modelo pequeno (228M parametros), con exportaciones ONNX listas para navegador y GPU, y un script de video que mitiga el parpadeo entre fotogramas. El repositorio ocupa 1.4 GB e incluye pesos en safetensors, PyTorch y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDColor: encoder ConvNeXt-L + decodificador de color multiescala |
| Parametros totales | 227.921.855 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada 384x384) |
| Tipos de cuantizacion | int8 (ONNX), fp16 (ONNX), w8 (pesos int8 con matematicas en float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (PyTorchModelHubMixin), ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura DDColor de piddnad: un encoder ConvNeXt-L que procesa el canal L (luminancia) de la imagen en espacio de color Lab como imagen gris de 3 canales, y un decodificador de color multiescala que predice los canales a y b de forma continua. La salida conserva siempre la luminancia de la entrada; el modelo solo anade color. La entrada de entrenamiento son recortes de 256x256 y la inferencia se realiza a 384x384, tamano elegido sobre un conjunto de validacion tras probar 256, 384 y 512.

El ajuste fino se realizo sobre 140.736 imagenes: 21.477 fotogramas de Bundesliga (5 de 6 sesiones de grabacion), 972 fotogramas de otros partidos y 118.287 fotos de COCO train. El muestreo fue 45% Bundesliga, 20% otro futbol y 35% COCO, para que el modelo no olvidara cielos, arboles y personas. La aumentacion incluyo recorte cuadrado aleatorio del 50 al 100% del lado corto, volteo horizontal y degradacion al estilo de pelicula antigua en el 85% de las muestras (grano, desenfoque, desvanecimiento, parpadeo, rayaduras, polvo y dano JPEG). No se menciona RLHF ni DPO, al no ser un modelo generativo de texto.

## Capacidades

- Colorizacion de imagenes en blanco y negro preservando la luminancia original.
- Colorizacion de fotogramas de video con mitigacion de parpadeo mediante flujo optico y mezcla temporal.
- Deteccion de cortes de plano basada en miniaturas normalizadas por brillo (robusta al parpadeo del film).
- Mantenimiento de rotulos y tarjetas de titulo en blanco y negro.
- Reconocimiento implicito de escenas deportivas: campos verdes, piel, camisetas blancas y trajes oscuros.
- Exportacion ONNX con soporte para navegador (WebGPU y WebAssembly) y para CPU con onnxruntime.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Restauracion de archivo deportivo: colorear metraje historico de futbol en blanco y negro para documentales y exposiciones, aprovechando que el modelo produce campos verdes realistas donde el DDColor original falla.
- Digitalizacion de filmotecas: procesar lotes de fotogramas con el script de video para obtener secuencias coloreadas sin parpadeo, manteniendo los rotulos en blanco y negro.
- Divulgacion historica: colorear resumenes de mundiales antiguos (por ejemplo, el Mundial de 1966) para contenido editorial y redes sociales con una fidelidad cromatica cercana al film original.
- Demos interactivas en navegador: usar la exportacion `model_w8.onnx` (231 MB) en una aplicacion web con WebGPU o WebAssembly para colorear fotogramas subidos por el usuario sin backend GPU.
- Pipelines de postproduccion: integrar el modelo en flujos con PyTorch u ONNX fp16 en GPU para colorear material de archivo antes de etalonaje final.
- Investigacion en colorizacion: emplear el modelo como referencia de ajuste fino sobre dominios degradados, comparando el error CIEDE2000 frente al DDColor base.
- Previsualizacion rapida en CPU: usar `model_int8.onnx` (230 MB) con onnxruntime en Python o C++ para generar previsualizaciones de bajo coste.

## Benchmarks y rendimiento

Los resultados publicados miden el error de color en CIEDE2000 (menor es mejor) frente al DDColor preentrenado:

| Conjunto de prueba | Fotogramas | DDColor preentrenado | Este modelo | Fotogramas mejorados |
|---|---|---|---|---|
| Final del Mundial 1966, British Pathé (color real de 1966) | 300 | 17.3 | 7.3 | 86% de 597 fotogramas de ambos clips |
| Final del Mundial 1966, British Movietone (color real de 1966) | 297 | 12.2 | 9.1 | (mismo dato) |
| Partido de Bundesliga reservado, estilo film antiguo | 200 | 14.0 | 5.2 | 100% |
| Emision de Egipto (dataset separado), estilo film antiguo | 200 | 16.5 | 7.6 | 99% |
| Fotos cotidianas (COCO val), estilo film antiguo | 190 | 14.2 | 9.1 | 96% |
| Partido de Bundesliga reservado, limpio | 200 | 9.2 | 5.3 | 100% |
| Emision de Egipto, limpio | 200 | 28.4 | 7.5 | 98% |
| Fotos cotidianas (COCO val), limpio | 190 | 10.3 | 8.3 | 85% |

La saturacion cromatica en el metraje de 1966 se acerca al film real: 29.8 frente a 30.4 en Pathé y 36.9 frente a 33.5 en Movietone, mientras que el modelo preentrenado sobresatura (45.7 y 41.5). El autor advierte que los conjuntos de Bundesliga y Egipto provienen cada uno de un solo partido, por lo que los fotogramas no son independientes y los p-valores muy pequenos de la prueba de Wilcoxon pareada no deben interpretarse estrictamente.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 228M parametros; en fp32 ocupa aproximadamente 0.9 GB de pesos, en fp16 unos 0.45 GB y en int8 unos 0.23 GB, mas memoria de activaciones para entrada 384x384.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para PyTorch fp32; para ONNX fp16 basta con una GPU con soporte fp16.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; tambien en CPU para inferencia por lotes con onnxruntime.
- Opciones de despliegue: PyTorch con PyTorchModelHubMixin, ONNX Runtime (CPU y GPU), navegador con WebGPU y WebAssembly (solo `model_w8.onnx`), y el script `colorize_video.py` para secuencias.
- Latencia y throughput: no disponible en la informacion proporcionada; el autor solo reporta el error medio por fotograma frente a PyTorch (0.03 en w8, 0.002 en fp16, 0.14 en int8).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Error CIEDE2000 (Mundial 1966, Pathé) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| football-colorizer (este) | 227.921.855 | 384x384 | 7.3 | Apache 2.0 | Hugging Face, ONNX, demo |
| DDColor preentrenado (piddnad/ddcolor_modelscope) | 228M | configurable | 17.3 | no disponible en la informacion | Hugging Face |
| Otros colorizadores (DeOldify, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas como DeOldify no esta disponible en la informacion proporcionada; el unico punto de referencia con datos es el DDColor preentrenado del que deriva.

## Limitaciones y advertencias

- Los colores de las equipaciones son una suposicion: ningun colorizador puede conocerlos a partir de un fotograma en blanco y negro.
- Las camisetas rojas pequenas y lejanas suelen salir marrones; los primeros planos funcionan mejor.
- Los planos generales de publico en film muy antiguo (anos 20) pueden quedar casi en gris.
- Los rotulos pueden adquirir un tinte; el script de video los mantiene en blanco y negro, pero el uso directo de la funcion de imagen no.
- La colorizacion fotograma a fotograma produce parpadeo; es necesario usar el pipeline de video con flujo optico y mezcla temporal.
- Los conjuntos de evaluacion de Bundesliga y Egipto provienen de un solo partido cada uno, lo que limita la significancia estadistica de las mejoras reportadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento (COCO, Bundesliga) por posibles restricciones adicionales.
- El modelo no es un modelo de lenguaje: no soporta texto, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rahulxc/football-colorizer
- Demo en Spaces: https://huggingface.co/spaces/rahulxc/football-colorizer
- Repositorio DDColor: https://github.com/piddnad/DDColor
- Modelo base: https://huggingface.co/piddnad/ddcolor_modelscope
