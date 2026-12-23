# roshanmlds/image-studio

## Resumen

`roshanmlds/image-studio` es un repositorio de modelos ONNX mantenido por roshanmlds para la libreria Python Image Studio, una coleccion de funciones de imagen y video. En la version actual solo contiene un modelo: la conversion a ONNX de AdaFace IR-50 entrenado con WebFace4M, un extractor de caracteristicas faciales orientado al reconocimiento y verificacion de rostros. El modelo original fue desarrollado por Minchul Kim et al. (CVLface) y se publica aqui como artefacto derivado, sin cambios en los pesos.

La arquitectura es una red convolucional ResNet de 50 capas con el modulo de atencion por calidad de AdaFace, que produce un embedding de 512 dimensiones por rostro alineado a 112x112 pixeles. La entrada debe seguir la plantilla estandar de cinco puntos ArcFace y el vector de salida se normaliza a longitud unitaria para comparar por similitud coseno. Su relevancia practica esta en que ofrece un pipeline de verificacion facial reproducible en ONNX Runtime, con precision medida del 95,4% en CPLFW y 94,8% en CALFW.

El uso esta restringido: los pesos originales no tienen licencia explicita y el dataset de entrenamiento (WebFace260M/WebFace4M) solo permite investigacion no comercial. No es un modelo de lenguaje ni un modelo multimodal generativo; es exclusivamente un extractor de caracteristicas faciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet IR-50 con modulo de atencion AdaFace |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos exportados en float32) |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | other / training-data-terms (solo investigacion no comercial) |
| Formato de pesos | ONNX (opset 17), fichero `adaface_ir50_webface4m.onnx` |
| Entrada | float32, forma (n, 3, 112, 112), RGB, normalizada `(pixel/255 - 0.5)/0.5` |
| Salida | float32, forma (n, 512), embedding a normalizar |
| Tamano del repo | 0,2 GB |
| SHA-256 | `e7bdd024abf2e868d22a079cc75d753083ee8f829c7c452ed3823e7306a8bcba` |

## Arquitectura y entrenamiento

AdaFace IR-50 es una red ResNet de 50 capas (variante IR-50 de la familia IResNet usada en reconocimiento facial) que incorpora el mecanismo AdaFace, una funcion de perdida basada en margen adaptativo a la calidad de la imagen. La idea central es que el margen de la perdida de clasificacion se ajusta segun la calidad estimada del rostro, de modo que las muestras de baja calidad (borrosas, pequenas o con pose extrema) no dominan el entrenamiento. El modelo fue entrenado sobre WebFace4M, un subconjunto de 4 millones de imagenes de identidades de WebFace260M.

La conversion a ONNX se realizo cargando el `model.safetensors` original en el codigo `IR_50` de los autores y exportando con `torch.onnx.export` (opset 17, PyTorch 2.14 en CPU). Sobre entrada aleatoria, la salida ONNX coincide con la de PyTorch con una diferencia maxima de 5e-6. No se dispone de informacion sobre el numero total de tokens o imagenes de entrenamiento mas alla del nombre del dataset, ni sobre procesos de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Extraccion de embeddings faciales de 512 dimensiones a partir de rostros alineados a 112x112.
- Verificacion de identidad (mismo rostro / distinto rostro) mediante similitud coseno entre embeddings normalizados.
- Estimacion implicita de calidad facial: la norma del embedding antes de normalizar baja en rostros borrosos, pequenos o girados.
- Reconocimiento facial de comparacion 1:1 (verificacion) y, por extension, 1:N mediante busqueda por similitud.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.
- Integracion con la libreria Image Studio mediante la funcion `match_face`, que encadena deteccion YuNet, alineacion de cinco puntos y este modelo (incluyendo el rostro espejado).

## Casos de uso

- Verificacion de identidad en control de acceso: el modelo compara el embedding de una captura en vivo con el de una foto de referencia usando similitud coseno; su entrenamiento con margen adaptativo a la calidad lo hace robusto ante poses y edades distintas, como muestran los resultados en CPLFW y CALFW.
- Deduplicacion de fotos en una biblioteca personal: extrayendo embeddings de todos los rostros detectados y agrupando por umbral de similitud coseno se pueden agrupar automaticamente fotos de la misma persona.
- Etiquetado asistido de archivos fotograficos: combinado con el detector YuNet de la libreria, permite asociar nombres a caras recurrentes en un album sin enviar imagenes a servicios externos.
- Prototipos de investigacion en reconocimiento facial: al ser un ONNX ligero y reproducible, sirve como linea base para experimentos academicos de verificacion 1:1 sobre CPLFW, CALFW u otros conjuntos.
- Control de calidad de capturas: la norma del embedding antes de normalizar actua como indicador de si la cara es demasiado borrosa o pequena, lo que permite rechazar capturas deficientes en un flujo de registro.
- Filtrado de contenido en pipelines de imagen: detectar y localizar rostros para aplicar politicas de privacidad (desenfoque o recorte) antes de publicar imagenes.
- Integracion en aplicaciones de escritorio o moviles con ONNX Runtime: el formato ONNX y el tamano reducido del fichero permiten ejecucion local en CPU sin dependencias de PyTorch.

## Benchmarks y rendimiento

Datos medidos por el autor del repositorio en un pipeline completo (deteccion YuNet, alineacion de cinco puntos, este modelo y el rostro espejado), sobre los folds 1-2 de CPLFW y CALFW, con 1.200 pares cada uno:

| Conjunto | Metrica | AdaFace IR-50 (este pipeline) | OpenCV SFace |
|---|---|---|---|
| CPLFW (cross-pose) | Precision de verificacion | 95,4% | 89,8% |
| CALFW (cross-age) | Precision de verificacion | 94,8% | 92,9% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para lotes pequenos; el fichero ONNX ocupa parte de los 0,2 GB del repositorio.
- GPU recomendadas: cualquier GPU con soporte CUDA para ONNX Runtime, incluidas GTX 1060 o superiores; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer, e incluso en CPU y dispositivos moviles con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, CoreML), integracion directa con la libreria Image Studio, o conversion a otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un ResNet-50 sobre 112x112, la inferencia por rostro es del orden de milisegundos en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AdaFace IR-50 (este repo) | no disponible (ResNet-50) | 112x112 RGB alineado | 512 | Solo investigacion no comercial (WebFace4M) | ONNX en Hugging Face |
| OpenCV SFace | no disponible | 112x112 | 128 | Apache 2.0 (segun OpenCV) | Incluido en OpenCV |
| ArcFace (modelos CVLface/InsightFace) | no disponible | 112x112 | 512 | Variable segun dataset de entrenamiento | Multiples repositorios |

En los pares evaluados por el autor, AdaFace IR-50 supera a SFace en CPLFW (95,4% frente a 89,8%) y en CALFW (94,8% frente a 92,9%). La ventaja de SFace es su licencia permisiva, mientras que AdaFace IR-50 queda limitado a investigacion no comercial.

## Limitaciones y advertencias

- Licencia restrictiva: los autores originales no otorgan licencia explicita y remiten a la del dataset de entrenamiento (WebFace260M/WebFace4M), que solo permite uso en investigacion no comercial. No es apto para productos comerciales sin autorizacion.
- Sesgos conocidos: no hay informacion publicada en el repositorio sobre sesgos por genero, etnia o edad; los modelos entrenados con WebFace4M pueden heredar los sesgos de su dataset.
- Riesgo de falsos positivos y negativos: la verificacion depende del umbral de similitud coseno elegido; no se documenta un umbral recomendado.
- Requiere preprocesado estricto: la entrada debe estar alineada a la plantilla de cinco puntos ArcFace y normalizada exactamente como se indica; rostros sin alinear degradan el rendimiento.
- Limitaciones de pose y calidad: aunque el modulo AdaFace mitiga el efecto de baja calidad, rostros muy girados, ocluidos o de muy baja resolucion siguen siendo propensos a error.
- Privacidad y regulacion: el reconocimiento facial esta sujeto a normativas como el RGPD y el AI Act europeo; su uso en identificacion biometrica requiere base legal y evaluacion de impacto.
- Caveat de produccion: el repositorio se describe como una coleccion de conversiones para una libreria concreta y puede cambiar de contenido; la version citada corresponde al commit indicado en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/roshanmlds/image-studio
- Modelo original: https://huggingface.co/minchul/cvlface_adaface_ir50_webface4m
- Paper AdaFace: https://arxiv.org/abs/2204.00964
- Codigo CVLface: https://github.com/mk-minchul/CVLface
- Libreria Image Studio: https://github.com/roshancharlie/Image-Studio
- Licencias de Image Studio: https://github.com/roshancharlie/Image-Studio/blob/develop/docs/licences.md
