# tysirai/YuNet-FaceDet

## Resumen

YuNet-FaceDet es un contenedor de inferencia publicado por TysirAI que expone el detector facial YuNet, un modelo de visión por computador de tipo red neuronal convolucional ligera disenado especificamente para la deteccion de rostros en tiempo real. El modelo original fue desarrollado por Peng Wu y Yu Shiqi y presentado en el articulo "YuNet: A Tiny Millisecond-level Face Detector" (Machine Intelligence Research, 2023). Esta publicacion no contiene pesos propios: actua como un nodo que carga los pesos ONNX oficiales de opencv_zoo en un commit fijo y los envuelve en una interfaz tipada del framework tysirai.

La tarea que resuelve es la deteccion de caras con localizacion de cinco puntos faciales (landmarks) y puntuaciones de confianza, sobre imagenes de entrada. Es relevante porque YuNet es uno de los detectores faciales mas eficientes disponibles en cuanto a relacion precision/latencia, y esta ficha lo empaqueta con una API declarativa que devuelve tensores de cajas, landmarks, scores y una mascara de validez, lo que facilita su integracion en pipelines de vision.

El repositorio tiene un tamano de 0.0 GB, cero descargas y cero likes en el momento de la consulta, lo que indica que es una publicacion reciente y poco difundida. La licencia de los pesos es MIT, la del codigo Apache-2.0 y los datos de entrenamiento estan bajo CC-BY-NC-ND-4.0, una restriccion que condiciona el uso comercial derivado del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional ligera (YuNet, detector facial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX de opencv_zoo) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT (pesos); Apache-2.0 (codigo); CC-BY-NC-ND-4.0 (datos de entrenamiento) |
| Formato de pesos | ONNX (cargado desde opencv/opencv_zoo en commit eb9f4f2d) |

## Arquitectura y entrenamiento

YuNet es un detector facial de una sola etapa basado en una red convolucional compacta, disenada para operar en el rango de milisegundos por imagen en CPU. La arquitectura prioriza la reduccion de coste computacional manteniendo la precision en la deteccion de rostros de diversos tamanos. El modelo original se entreno sobre el conjunto WIDER FACE (split de entrenamiento), un benchmark de referencia para deteccion facial en escenas no controladas con gran variabilidad de escala, pose, iluminacion y oclusion.

Esta publicacion concreta no entrena ningun modelo: carga el archivo ONNX oficial de opencv_zoo en el commit `eb9f4f2d4b79b58e5513b5d25d5f0243a8357bf4`, verifica su integridad mediante SHA-256 y lo expone a traves del framework tysirai. La evaluacion de fidelidad se realizo en CPU sobre escenas dibujadas, con umbral de score 0.3 y umbral de NMS 0.45, y las tolerancias reportadas son atol 0.05 para cajas y landmarks, 0.001 para scores y 0 para la mascara `valid`. No se documentan innovaciones de entrenamiento adicionales en la informacion disponible.

## Capacidades

- Deteccion de rostros en imagenes, devolviendo cajas delimitadoras en formato x, y, w, h en pixeles de la imagen de entrada.
- Localizacion de cinco landmarks faciales por rostro (ojos, nariz y comisuras de la boca), con forma de tensor (B, N, 5, 2).
- Puntuacion de confianza por deteccion, ordenada de mayor a menor score.
- Mascara de validez (`valid`) para distinguir detecciones reales del padding aplicado al lote.
- Procesamiento por lotes: las salidas se rellenan hasta el maximo numero de caras del batch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente visual.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Preprocesado en pipelines de reconocimiento facial: el detector localiza caras y landmarks que alimentan un modelo posterior de identificacion o alineacion, aprovechando su baja latencia en CPU.
- Moderacion de contenido en imagenes: deteccion de rostros para aplicar desenfoque o anonimizacion automatica antes de publicar imagenes en plataformas.
- Analitica de audiencia en retail: conteo de personas y caras en camaras de videovigilancia con umbral de score configurable, adecuado por su coste computacional reducido.
- Fotografia computacional: deteccion de caras y landmarks para encuadre automatico, recorte inteligente o aplicacion de filtros basados en puntos faciales.
- Sistemas de acceso y control de presencia: verificacion de presencia de rostro en el encuadre como paso previo a autenticacion biometrica.
- Procesamiento en dispositivos de borde: al ser un modelo ligero con pesos ONNX, puede ejecutarse en CPUs modestas o dispositivos embebidos para deteccion en tiempo real sin GPU.
- Automatizacion de catalogos de imagenes: indexacion y etiquetado de fotos por presencia y numero de caras detectadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta tolerancias de fidelidad respecto al ONNX de referencia (atol 0.05 en cajas y landmarks, 0.001 en scores, 0 en `valid`), no metricas de precision como AP sobre WIDER FACE.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo original esta pensado para inferencia en CPU y no requiere GPU.
- GPU recomendadas: no aplica; cualquier GPU moderna puede ejecutarlo, pero no es necesario.
- Cabe en GPU de consumo: si, aunque su diseno objetivo es CPU.
- Opciones de despliegue: el framework tysirai (carga via `tysirai.load("hf://tysirai/YuNet-FaceDet@v1")`), ONNX Runtime directamente sobre el archivo de opencv_zoo, y OpenCV mediante `cv2.FaceDetectorYN` que integra los mismos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada; el articulo original describe el modelo como de nivel milisegundos, pero no se incluyen cifras concretas en esta ficha.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuNet-FaceDet (esta ficha) | CNN detector facial | no disponible | no aplica | MIT (pesos) | Hugging Face (tysirai) |
| MTCNN | CNN multi-etapa | no disponible | no aplica | MIT | Implementaciones multiples |
| RetinaFace | CNN detector facial | no disponible | no aplica | MIT (segun implementacion) | Repositorios publicos |
| BlazeFace | CNN detector facial | no disponible | no aplica | Apache-2.0 | MediaPipe |

La comparacion cuantitativa de precision y latencia entre estos detectores no esta disponible en la informacion proporcionada. YuNet se distingue por su enfasis en latencia de milisegundos y su integracion nativa en OpenCV, mientras que MTCNN y RetinaFace priorizan precision en escenarios dificiles a mayor coste computacional.

## Limitaciones y advertencias

- Detector especializado exclusivamente en caras: no realiza reconocimiento de identidad, generacion ni ninguna otra tarea visual.
- Riesgo de falsos positivos y negativos en escenas con oclusiones, poses extremas, caras de muy pequeno tamano o iluminacion adversa, inherente a los detectores de una etapa.
- La licencia de los datos de entrenamiento (WIDER FACE, CC-BY-NC-ND-4.0) prohibe el uso comercial y las obras derivadas del conjunto de datos; conviene revisar la implicacion legal antes de desplegar en produccion comercial.
- Los pesos se cargan externamente desde opencv_zoo en un commit fijo; la disponibilidad del modelo depende de que ese repositorio y commit sigan accesibles.
- El repositorio no tiene descargas ni validacion comunitaria, por lo que la fiabilidad en produccion no esta contrastada por terceros.
- La fidelidad declarada se midio en CPU sobre escenas dibujadas, no sobre imagenes reales de WIDER FACE, lo que limita la extrapolacion de esas tolerancias.
- No se documentan sesgos demograficos especificos, pero los detectores entrenados en WIDER FACE pueden presentar disparidad de rendimiento entre grupos etnicos, edades y generos.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/YuNet-FaceDet
- Paper original: Wu, Peng and Yu, YuNet: A Tiny Millisecond-level Face Detector, Machine Intelligence Research 20(5), 2023
- Codigo original: https://github.com/ShiqiYu/libfacedetection.train
- Pesos originales: https://github.com/opencv/opencv_zoo/tree/eb9f4f2d4b79b58e5513b5d25d5f0243a8357bf4/models/face_detection_yunet
- Repositorio de pesos externos: https://huggingface.co/opencv/opencv_zoo (commit eb9f4f2d4b79b58e5513b5d25d5f0243a8357bf4)
- Dataset de entrenamiento: CUHK-CSE/wider_face
