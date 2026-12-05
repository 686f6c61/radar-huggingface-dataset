# software-mansion/react-native-executorch-facemesh

## Resumen

facemesh es un modelo de deteccion de puntos clave faciales (keypoint detection) que regresa 468 landmarks tridimensionales sobre un unico rostro, junto con una puntuacion de confianza sobre la presencia de cara. No es un modelo de lenguaje: es un modelo de vision por computador especializado, exportado a formato ExecuTorch `.pte` para su ejecucion en dispositivos moviles a traves de la libreria React Native ExecuTorch. Lo desarrolla software-mansion, el equipo detrás de React Native ExecuTorch, y se distribuye con licencia Apache 2.0.

El modelo procede del upstream MediaPipe Face Mesh, portado a PyTorch por tiqq111 y posteriormente exportado a ExecuTorch. Su funcion es recibir un recorte (crop) de imagen ya localizado por un detector de caras —como blazeface, del mismo autor— y regresar la malla facial completa. No realiza busqueda de caras en la imagen; asume que el crop contiene una cara.

Es relevante para desarrolladores que construyen aplicaciones moviles con React Native y necesitan inferencia on-device de bajo coste: los pesos ocupan entre 1,6 MB (Core ML fp16) y 2,5 MB (XNNPACK fp32), lo que permite integrar efectos faciales, seguimiento de gestos o analisis de expresiones sin enviar imagenes a un servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de regresion de landmarks faciales (MediaPipe Face Mesh portado a PyTorch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 192x192) |
| Tipos de cuantizacion | fp32 (XNNPACK), fp16 (Core ML) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red (capas, bloques, atencion o convoluciones). Se sabe que es un modelo de vision que regresa 468 landmarks 3D mas una puntuacion de presencia facial, con una unica salida candidata. La entrada es un tensor `[1, 3, 192, 192]` en RGB, canales primero, normalizado como `v / 127.5 - 1`. Las salidas son `boxes [1, 4]` (envolvente xyxy de la malla en pixeles de entrada), `scores [1]` (probabilidad de presencia de cara) y `keypoints [1, 468, 4]` donde cada landmark es `x, y, confidence, z`. La columna de confianza por landmark es constante `1` porque la malla no aporta confianza individual; `z` es profundidad relativa en la misma escala que `x`, negativa hacia la camara.

El orden de los landmarks sigue el modelo facial canonico de MediaPipe, por lo que cualquier lista de indices publicada para MediaPipe Face Mesh (labios, ojos, contorno facial) es aplicable sin cambios. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens o imagenes, ni sobre si hubo ajuste fino con RLHF/DPO (no aplica en este tipo de modelo). La exportacion se realizo para el runtime ExecuTorch v1.4.1, sin garantia de compatibilidad hacia adelante.

## Capacidades

- Regresion de 468 landmarks faciales 3D sobre un unico rostro a partir de un crop de 192x192.
- Puntuacion de confianza de presencia facial (`scores`).
- Calculo de la envolvente xyxy de la malla en coordenadas de pixel de entrada.
- Profundidad relativa por landmark (`z`), util para estimar orientacion y gestos.
- Compatibilidad con los indices canonicos de MediaPipe Face Mesh para labios, ojos y contorno facial.
- Inferencia on-device en moviles mediante ExecuTorch, con backend XNNPACK (fp32) y Core ML (fp16).
- No realiza deteccion de caras por si mismo: requiere un detector previo como blazeface.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no procesa texto).

## Casos de uso

- Efectos y filtros faciales en apps React Native: el modelo entrega la malla completa con profundidad, lo que permite anclar maquillaje virtual, mascaras o gafas a landmarks concretos (ojos, labios) con indices MediaPipe.
- Seguimiento de expresiones faciales: comparando posiciones de landmarks entre frames se pueden detectar parpadeos, sonrisas o apertura de boca para avatares o animaciones.
- Analisis de atencion o fatiga en entornos controlados: la orientacion de la cara y la apertura ocular derivadas de los landmarks permiten estimar si el usuario mira a la pantalla.
- Integracion en pipelines de vision movil: combinado con blazeface (deteccion) y facemesh (malla), se construye un pipeline de dos etapas totalmente on-device sin subir imagenes a un servidor.
- Prototipado rapido en React Native: al estar publicado en el registro de modelos de React Native ExecuTorch, se integra pasando la constante del modelo a la tarea correspondiente, sin gestion manual de pesos.
- Aplicaciones de realidad aumentada ligera: el tamano reducido (1,6-2,5 MB) y la inferencia en dispositivo permiten usar el modelo en moviles de gama media sin latencia de red.
- Verificacion de presencia en capturas: la puntuacion de presencia facial sirve como filtro para descartar crops que no contienen una cara antes de procesar la malla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta una comparacion de velocidad entre precisiones: una build int8 resulto 0,78x mas rapida en un Galaxy S26 Ultra y 0,80x en un iPhone 16 Pro, con una deriva de hasta 6,3 px, motivo por el cual se opto por fp32 en XNNPACK.

## Requisitos de hardware

- VRAM: no aplica en el sentido de GPU de escritorio; el modelo esta pensado para ejecucion en dispositivo movil. Los pesos ocupan 2,5 MB (XNNPACK fp32) y 1,6 MB (Core ML fp16).
- GPU recomendadas: no aplica; se ejecuta en CPU/NPU moviles mediante XNNPACK y Core ML.
- Cabe en cualquier dispositivo movil moderno; no requiere GPU de consumo tipo RTX 4090 ni aceleradores de datacenter.
- Opciones de despliegue: runtime ExecuTorch v1.4.1, a traves de React Native ExecuTorch o de un runtime ExecuTorch propio.
- Latencia y throughput: no disponibles mas alla de la comparacion relativa int8 frente a fp32 mencionada en la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| facemesh (este modelo) | Regresion de landmarks | 468 landmarks 3D + score | 1,6-2,5 MB | Apache 2.0 | Hugging Face, ExecuTorch |
| MediaPipe Face Mesh (upstream) | Regresion de landmarks | 468 landmarks 3D | no disponible | Apache 2.0 | MediaPipe |
| blazeface (software-mansion) | Deteccion de caras | Cajas + keypoints | no disponible | Apache 2.0 | Hugging Face, ExecuTorch |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No detecta caras: requiere un crop previo de un detector como blazeface; si el crop no contiene una cara, la salida no sera fiable.
- La confianza por landmark es constante `1`; no hay senal de incertidumbre individual por punto.
- La profundidad `z` es relativa y en la misma escala que `x`, no una medida metrica absoluta.
- No hay informacion sobre sesgos demograficos, de iluminacion o de oclusion; conviene validar en el dominio de despliegue.
- Compatibilidad limitada: los `.pte` se exportaron para ExecuTorch v1.4.1 y el runtime no garantiza compatibilidad hacia adelante; un runtime mas antiguo puede fallar al cargarlos.
- No procesa texto ni idiomas; las filas de idiomas y contexto no aplican.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribucion correspondiente.
- El modelo upstream es una adaptacion de MediaPipe Face Mesh a PyTorch; verificar los terminos del proyecto original antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/software-mansion/react-native-executorch-facemesh
- Upstream PyTorch: https://github.com/tiqq111/mediapipe_pytorch
- Detector complementario blazeface: https://huggingface.co/software-mansion/react-native-executorch-blazeface
- Libreria React Native ExecuTorch: https://www.npmjs.com/package/react-native-executorch
- Documentacion de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
