# syncrea/stillscan-page-detector

## Resumen

`stillscan-page-detector` es un modelo ONNX de deteccion de esquinas de pagina desarrollado por syncrea. Su tarea es localizar las cuatro esquinas de una hoja de papel en una fotografia y decidir si existe una pagina en la imagen. Es el modelo por defecto de stillscan, un escaner de documentos que funciona integramente en el navegador sin enviar imagenes a servidores externos.

El modelo es deliberadamente pequeno: 2,4 MB en disco, entrada de 256 x 256 pixeles y pesos almacenados en media precision. Su salida no son coordenadas finales, sino cuatro mapas de calor de 128 x 128 (uno por esquina) y una puntuacion global de presencia de pagina; el postprocesado (anadir margen, redimensionar, extraer el centro de la region conectada mayor) corre a cargo del codigo de integracion. Es relevante para desarrolladores que necesitan deteccion de documentos en dispositivos con recursos limitados, como moviles o navegadores, donde modelos como DocAligner (lcnet100) resultan mas lentos.

La version publicada es temprana y coincide con el archivo del paquete npm `@syncrea/stillscan-model` 0.1.0. El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, y ocupa 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal convolucional para deteccion de keypoints (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | pesos almacenados en media precision (float16); entrada y salida en float32 |
| Idiomas soportados | no disponible (la tarea es visual; no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX |

Especificaciones de entrada y salida:

| | Nombre | Forma | Significado |
|---|---|---|---|
| Entrada | `image` | 1 x 3 x 256 x 256 | RGB, rango 0 a 1, sin normalizacion adicional |
| Salida | `heatmaps` | 1 x 4 x 128 x 128 | rango 0 a 1, un mapa por esquina: arriba izquierda, arriba derecha, abajo derecha, abajo izquierda |
| Salida | `page` | 1 x 1 | rango 0 a 1, probabilidad de que haya una pagina en la imagen |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de backbone, numero de capas o parametros). Se trata de un modelo de vision que produce mapas de calor por keypoint y una clasificacion binaria de presencia de pagina, exportado a ONNX para ejecucion en navegador via `onnxruntime`. El archivo pesa 2,4 MB con pesos en media precision.

El entrenamiento se realizo desde pesos aleatorios, exclusivamente con imagenes renderizadas por el propio proyecto: documentos ficticios sobre superficies fotografiadas y con iluminacion fotografiada, generados durante el entrenamiento. Se ejecutaron 160.000 pasos con 128 imagenes por paso, aproximadamente cinco horas en una RTX 5090. No se indica el numero total de tokens ni el uso de RLHF o DPO, que no aplican a esta tarea. La model card menciona que la primera version fue evaluada con SmartDoc y que los resultados observados alli determinaron que escenas se renderizarian para esta version; el modelo nunca se entreno con SmartDoc.

El postprocesado recomendado (implementado en `page_detector.py`) es: anadir un margen del 15 % del lado largo continuando los pixeles de los bordes, redimensionar a 256 x 256 ignorando proporciones y promediando pixeles, considerar que hay pagina cuando `page` >= 0,5 y todos los mapas tienen algun valor >= 0,3, y tomar como esquina el centro de la mayor region conectada por encima de 0,3 ponderada por los valores. El anadido de margen elevo la tasa de paginas correctas del 82 % al 99,5 % en una prueba con 200 fotos simuladas.

## Capacidades

- Deteccion de las cuatro esquinas de una pagina en una imagen, en orden horario desde la esquina superior izquierda de la imagen (no del texto).
- Clasificacion de presencia de pagina: devuelve una puntuacion global entre 0 y 1.
- Ejecucion en navegador y en movil: 2,4 MB, entrada 256 x 256, 26 ms por ejecucion en Chromium de escritorio con un hilo.
- Integracion con el escaner stillscan via `@syncrea/stillscan` y `@syncrea/stillscan-model` en npm, sin descargas desde Hugging Face en tiempo de ejecucion.
- Uso en Python mediante `onnxruntime`, con el script auxiliar `page_detector.py`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual de una sola pasada.

## Casos de uso

- Escaner de documentos en el navegador: el modelo localiza la pagina en la foto capturada por la camara y el escaner aplica la transformacion de perspectiva; al ejecutarse en el dispositivo, ninguna imagen sale del navegador.
- Aplicacion movil de digitalizacion de facturas o recibos: con 2,4 MB y 26 ms por inferencia en escritorio, cabe en un movil y permite deteccion en tiempo casi real antes de capturar.
- Preprocesado en pipelines de OCR: recortar y enderezar la pagina antes de pasarla a un motor de OCR reduce errores de reconocimiento y elimina el fondo.
- Digitalizacion de archivos historicos o formularios: el modelo sirve para localizar la hoja en fotografias tomadas con movil sobre mesas de trabajo, siempre que se acepte la limitacion de una sola pagina por imagen.
- Filtrado previo de imagenes: usar la salida `page` como clasificador para descartar fotos sin documento antes de procesos costosos de vision o almacenamiento.
- Integracion en aplicaciones web de gestion documental: el paquete npm incluye el modelo, de modo que un frontend puede incorporar deteccion de pagina sin dependencias de red ni servidores de inferencia.
- Pruebas de concepto de deteccion de keypoints en dispositivos de borde: el modelo y el script `page_detector.py` sirven como referencia de un pipeline ONNX+postprocesado de bajo consumo.

## Benchmarks y rendimiento

Metrica: solapamiento (IoU) con la pagina real superior a 0,9. Comparacion con DocAligner (lcnet100), modelo abierto para la misma tarea. Los numeros se midieron sin el margen anadido.

| Test | Imagenes | Este modelo | DocAligner |
|---|---|---|---|
| SmartDoc, fotogramas de video reales | 24.889 | 98,0 % | **99,9 %** |
| De estos, paginas sobre una pila de hojas blancas | 2.577 | 82,9 % | **100 %** |
| Escenas simuladas de otro renderizador | 400 | **100 %** | 98,8 % |
| Tiempo por ejecucion en Chromium de escritorio, 1 hilo | | **26 ms** | 62 ms |

Notas de la model card: DocAligner se entreno con SmartDoc, por lo que sus resultados alli dicen poco sobre fotos nuevas; este modelo nunca entreno con SmartDoc. En 180 imagenes simuladas de hasta 640 pixeles, `page_detector.py` produce exactamente las mismas esquinas que el escaner. En 60 imagenes mayores ambos encontraron las mismas 27 paginas, la mitad con diferencias dentro del 0,04 % del lado largo de la imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja (modelo de 2,4 MB); no se publican cifras exactas.
- GPU recomendadas: cualquiera con soporte de onnxruntime, incluidas integradas; el entrenamiento se hizo en una RTX 5090, pero la inferencia no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU; el objetivo declarado es ejecutarse en un navegador de movil.
- Opciones de despliegue: onnxruntime en Python, onnxruntime-web en navegador, paquetes npm `@syncrea/stillscan` y `@syncrea/stillscan-model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 26 ms por ejecucion en Chromium de escritorio con un hilo (frente a 62 ms de DocAligner). No se publica throughput ni latencia en movil.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Rendimiento (SmartDoc) | Rendimiento (simulado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| stillscan-page-detector | no disponible (peso 2,4 MB) | 256 x 256 | 98,0 % IoU > 0,9 | 100 % | MIT | ONNX en Hugging Face y npm |
| DocAligner (lcnet100) | no disponible | no disponible | 99,9 % | 98,8 % | no disponible en la informacion | GitHub DocsaidLab |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo de stillscan es mas rapido (26 ms frente a 62 ms) y mejor en escenas simuladas, pero inferior en fotogramas reales de SmartDoc, especialmente con paginas sobre pilas de hojas blancas (82,9 % frente a 100 %).

## Limitaciones y advertencias

- Ninguna fotografia real de pagina se incluyo en el entrenamiento: todo el entrenamiento uso imagenes renderizadas, lo que explica la brecha con DocAligner en video real.
- Paginas sobre una pila de hojas blancas: puede tomar una esquina de la hoja inferior (82,9 % de acierto en esa subcategoria).
- Barras estrechas de color junto al borde: a veces se confunden con el escritorio y se recortan; ocurrio en el 49,3 % de paginas renderizadas con una barra del 3 al 8 % de la altura, sobre un escritorio de color casi identico (DocAligner: 74,5 %).
- Paginas claras que casi llenan la imagen pueden no detectarse.
- Una sola pagina como maximo: hay un mapa por esquina, no esta disenado para imagenes con varias paginas.
- Las esquinas devueltas son en pixeles de la imagen y no indican la direccion del texto.
- `page_detector.py` no realiza el ajuste final a los bordes del papel que si hace el escaner, por lo que sus esquinas son menos precisas.
- La version publicada es temprana (coincide con `@syncrea/stillscan-model` 0.1.0).
- Licencia MIT: permite uso comercial y modificacion, sin restricciones indicadas en la model card.
- Riesgo de alucinacion en el sentido de falsos positivos: el umbral de `page` >= 0,5 combinado con valores de mapa >= 0,3 es parte del criterio de aceptacion y debe respetarse para evitar detecciones espurias.

## Enlaces

- Hugging Face: https://huggingface.co/syncrea/stillscan-page-detector
- Repositorio stillscan: https://github.com/syncrea/stillscan
- Escaner en linea: https://stillscan.syncrea.ch
- Paquete npm del modelo: https://www.npmjs.com/package/@syncrea/stillscan-model
- Informe completo de pruebas: https://github.com/syncrea/stillscan/blob/main/training/reports/full.md
- DocAligner (modelo comparable): https://github.com/DocsaidLab/DocAligner
