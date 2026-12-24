# ycttt/JointV1-3D-Gaze

## Resumen

JointV1-3D-Gaze es un modelo de vision por computador para estimacion de mirada 3D (3D gaze estimation) a partir de un unico flujo RGB monoculo y los parametros intrinsecos de la camara. Lo publica el usuario ycttt en Hugging Face y su salida consiste en un punto de mirada 3D y su proyeccion en coordenadas de pixel de la imagen original para cada persona detectada, con un maximo de dos personas por fotograma.

El modelo integra en un unico pipeline el detector de personas RT-DETR, el estimador de puntos oculares HRNet, el modelo de profundidad monocula Depth Anything V2, los extractores de caracteristicas DINOv2 y Gaze-LLE, un GaT ajustado y un cabezal de ordenacion de candidatos 3D y correccion de coordenadas (`weights/joint.pt`). El repositorio ocupa 2,4 GB y la inferencia completa requiere 12 archivos de pesos de aproximadamente 1,75 GB en total. No necesita cajas de cabeza, puntos oculares ni vistas adicionales introducidas manualmente durante la inferencia.

Su relevancia radica en que elimina el requisito de calibracion manual por escena y permite estimar mirada 3D en video real con una sola camara, algo util en analisis de atencion, interaccion persona-objeto y robotica. La model card advierte de que el modelo no hace seguimiento de identidad entre fotogramas, que en escenas con dos personas la mirada puede desplazarse hacia la cara del interlocutor y que algunos componentes integrados tienen restricciones de uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pipeline de vision por computador con multiple componentes: RT-DETR (deteccion de personas), HRNet (estimacion de puntos oculares), Depth Anything V2 (profundidad monocula), DINOv2 y Gaze-LLE (caracteristicas), GaT ajustado y cabezal de ordenacion 3D y correccion de coordenadas (`joint.pt`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (etiqueta declarada en el repo); las entradas son imagenes, por lo que el dato de idioma no es sustantivo |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`weights/joint.pt` y otros pesos .pt); el repo declara la libreria `pytorch` y safetensors entre sus tags |

## Arquitectura y entrenamiento

El modelo se compone de varios modulos encadenados: deteccion de personas con RT-DETR, localizacion de puntos oculares con HRNet, estimacion de profundidad con Depth Anything V2, extraccion de caracteristicas con DINOv2 y Gaze-LLE y un modulo GaT ajustado. El cabezal principal `weights/joint.pt` se encarga de la ordenacion de candidatos 3D y la correccion de coordenadas. La inferencia es completamente monocula y no requiere calibracion manual ni vistas adicionales, tan solo los intrinsecos de la camara en formato JSON.

Segun la model card, el modelo principal se entrena de forma conjunta con los conjuntos EgoBody, GFIE y MVGT, mientras que CAD-120 se reserva como prueba cruzada entre conjuntos. Se menciona tambien un "profesor de geometria multivista" que solo se utiliza durante el entrenamiento y no en inferencia. El repositorio ofrece 32 archivos de pesos en total, que incluyen 4 modelos de validacion "leave-one-scene-out" y 16 checkpoints de entrenamiento. No se han publicado detalles sobre numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones como decodificacion especulativa, al tratarse de un modelo de vision sin generacion de texto.

## Capacidades

- Estimacion de mirada 3D monocula a partir de un unico flujo RGB y los intrinsecos de la camara.
- Deteccion automatica de personas e integracion con la estimacion de puntos oculares y de profundidad, sin anotaciones manuales por fotograma.
- Salida por persona: punto de mirada 3D y su proyeccion en coordenadas de pixel de la imagen original.
- Deteccion de hasta dos personas por fotograma.
- Procesamiento fotograma a fotograma de video e imagenes estaticas (MVGT es un conjunto de fotos individuales).
- Funcionamiento con intrinsecos de camara desconocidos en ciertos escenarios, facilitando intrinsecos estimados (por ejemplo, en la muestra de comercio minorista).
- Generacion de visualizacion superpuesta (`--overlay`) con los puntos de mirada sobre el video.

## Casos de uso

- Analisis de atencion en entornos laborales y educativos: el modelo procesa video monoculo de una sola camara y produce, para cada persona detectada, un punto de mirada 3D y su proyeccion en pixel, lo que permite medir hacia donde atienden los participantes sin calibracion manual ni cajas de cabeza.
- Interaccion persona-objeto en robotica: en una escena de manipulacion (por ejemplo, un brazo robotico que entrega un objeto), la mirada 3D indica que objeto ha fijado la persona antes de iniciar la accion; el modelo acepta intrinsecos de camara, lo que simplifica la integracion en cadenas de percepcion existentes.
- Analisis de comercio minorista: la muestra incluida con 33 clips de mostrador permite evaluar la atencion de clientes hacia productos, usando intrinsecos estimados cuando la camara no esta calibrada. La model card advierte de que productos adyacentes en estanterias densas pueden confundirse.
- Investigacion en vision por computador sobre mirada: el modelo sirve como referencia para pruebas cruzadas entre conjuntos (CAD-120, GFIE, EgoBody, MVGT), y el repositorio ofrece manifiestos y 100 muestras indexadas con GT para reproducir evaluaciones.
- Estudios de interaccion social en reuniones o aulas: en escenas con dos personas, el modelo detecta hasta dos individuos por fotograma y estima sus miradas 3D, lo cual es util para analisis de contacto visual y atencion compartida.
- Prototipado de sistemas de asistencia accesible: con un unico flujo RGB y una camara calibrada, se puede integrar en aplicaciones donde un usuario no puede usar raton o teclado y necesita seleccionar elementos por la direccion de su mirada.
- Analisis de videos de ensamblaje o tareas manuales: el modelo procesa clips de IKEA ASM y TUM RGB-D incluidos en el repositorio, lo que permite estudiar el orden y la duracion de fijaciones visuales durante tareas de montaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los clips de demostracion se seleccionaron manualmente dentro de intervalos donde ambos puntos eran visibles y que no sirven para estimar la precision global ni la cobertura de deteccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Los pesos de inferencia completos ocupan aproximadamente 1,75 GB en disco.
- GPU recomendadas: no disponible. No se indica una GPU de referencia ni una huella de memoria concreta.
- Compatibilidad con GPU de consumo: no disponible; con un pipeline que suma RT-DETR, HRNet, Depth Anything V2, DINOv2 y Gaze-LLE, es probable que el requisito de memoria sea superior al de un unico modelo, pero no hay cifras publicadas.
- Opciones de despliegue: el autor proporciona el script `predict.py` con soporte de inferencia sobre video (`--camera`, `--output`, `--overlay`) y una comprobacion `--self-test`. No se mencionan integraciones con vLLM, llama.cpp, Ollama, TGI ni otros servicios de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Personas por fotograma | Requiere calibracion manual | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| JointV1-3D-Gaze (ycttt) | Pipeline de vision (RT-DETR + HRNet + Depth Anything V2 + DINOv2 + GaT) | RGB monocula + intrinsecos | Hasta 2 | No (solo intrinsecos) | no disponible | Hugging Face, descarga sin login |
| Gaze-LLE | Estimador de mirada | RGB | no disponible | no disponible | no disponible | Referenciado como componente dentro del pipeline |
| Depth Anything V2 | Modelo de profundidad | RGB | no aplica | no disponible | no disponible | Referenciado como componente del pipeline |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada. Los tres modelos de la tabla aparecen mencionados en la model card, pero en el caso de Gaze-LLE y Depth Anything V2 no se indica si su licencia permite uso comercial.

## Limitaciones y advertencias

- Sesgos y confusiones conocidas: en escenas con dos personas, la mirada puede desplazarse hacia la cara del interlocutor; objetivos lejanos y productos adyacentes en estanterias densas pueden confundirse.
- El modelo procesa fotograma a fotograma y no realiza seguimiento de identidad entre fotogramas, lo que impide asociar trayectorias de mirada a un individuo concreto a lo largo del tiempo.
- La model card indica que las muestras de demostracion no permiten estimar precision global ni cobertura de deteccion.
- Licencia: no disponible en el repositorio. La model card advierte de que "algunos componentes contienen restricciones de uso no comercial" y remite a los archivos `NOTICE.md` y a las licencias de terceros en el paquete de codigo fuente.
- La muestra de IKEA ASM tiene restricciones de uso no comercial explicitas.
- Riesgo de alucinacion: no aplica en el sentido habitual al no ser un modelo generativo; el riesgo equivalente es la estimacion erronea de mirada en situaciones fuera de la distribucion de entrenamiento.
- La etiqueta de idioma del repo es `zh`, pero las entradas son imagenes, por lo que no se espera que la cobertura linguistica del prompt afecte al rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ycttt/JointV1-3D-Gaze
- Archivos del repositorio: https://huggingface.co/ycttt/JointV1-3D-Gaze/tree/main
- Descarga del modelo principal (`joint.pt`): https://huggingface.co/ycttt/JointV1-3D-Gaze/resolve/main/weights/joint.pt?download=true
- Sumas SHA256: https://huggingface.co/ycttt/JointV1-3D-Gaze/resolve/main/SHA256SUMS
- Muestras de test (100 clips, 4x25): https://huggingface.co/ycttt/JointV1-3D-Gaze/resolve/main/test4x25/JointV1-Test4x25.zip?download=true
- README de las muestras de test: https://huggingface.co/ycttt/JointV1-3D-Gaze/blob/main/test4x25/README.md
- Manifiesto de las 100 muestras indexadas: https://huggingface.co/ycttt/JointV1-3D-Gaze/blob/main/test4x25/manifest.csv
- Videos de inferencia sin GT (100 clips): https://huggingface.co/ycttt/JointV1-3D-Gaze/resolve/main/samples/JointV1-SingleView-100.zip?download=true
- README de los videos de muestra: https://huggingface.co/ycttt/JointV1-3D-Gaze/blob/main/samples/README.md
- Demos completos (8 min 31 s): https://huggingface.co/ycttt/JointV1-3D-Gaze/resolve/main/demos/JointV1-All.mp4
- Demos ZIP (239 MB): https://huggingface.co/ycttt/JointV1-3D-Gaze/resolve/main/demos/JointV1-Demos.zip?download=true
- Clips individuales de demo: https://huggingface.co/ycttt/JointV1-3D-Gaze/tree/main/demos/clips
- Muestras TUM RGB-D: https://huggingface.co/ycttt/JointV1-3D-Gaze/tree/main/samples/tum
- Muestras IKEA ASM: https://huggingface.co/ycttt/JointV1-3D-Gaze/tree/main/samples/ikea
- Muestras MNNIT: https://huggingface.co/ycttt/JointV1-3D-Gaze/tree/main/samples/retail
