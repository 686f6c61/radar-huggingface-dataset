# qhddz/yolo26-pose-rknn3-rk1828

## Resumen

YOLO26 Pose (RKNN3 / RK1828) es un paquete de modelos de estimación de pose derivados de Ultralytics YOLO26, convertidos al formato propietario RKNN3 para su ejecución sobre la NPU del SoC Rockchip RK1828. El autor, qhddz, publica las variantes n, s y m del detector de pose (detección de persona más 17 keypoints) en cuantización int8 y fp16, junto con un demo precompilado para host x86_64 que se comunica con el acelerador por PCIe.

No se trata de un modelo de lenguaje ni de un modelo generativo: es un artefacto de despliegue orientado a visión por computador en el borde. Su relevancia radica en que evita al desarrollador todo el proceso de conversión y compilación con el SDK de Rockchip, ya que los ficheros `.rknn` han sido verificados sobre hardware real RK1828. El repositorio ocupa aproximadamente 0,1 GB e incluye etiquetas COCO y una imagen de muestra para pruebas inmediatas.

La información disponible es escasa en cuanto a arquitectura interna, datos de entrenamiento y benchmarks: la model card se limita a indicar la procedencia (Ultralytics YOLO26), las variantes incluidas y una medición de latencia. Cualquier dato no presente en esa fuente se marca como no disponible en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO26 Pose de Ultralytics (detector de persona + 17 keypoints), convertido a RKNN3 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | int8 (i8) y fp16; la variante m solo se distribuye en i8 |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.rknn` + fichero `.weight` asociado; demo x86_64 en `.tar.gz` |
| Plataforma objetivo | Rockchip RK1828 (RKNN3, host x86_64 vía PCIe) |
| Variantes incluidas | yolo26n-pose, yolo26s-pose, yolo26m-pose |
| Resolución de entrada | no disponible |
| Tamaño del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de identificar el modelo de origen como Ultralytics YOLO26 en su tarea de pose estimation, que combina detección de personas con la regresión de 17 keypoints por instancia. Se desconoce el backbone, el número de parámetros, la resolución de entrenamiento y la composición del dataset utilizado por Ultralytics; todo ello debe consultarse en la documentación oficial del modelo original.

El trabajo técnico del autor se centra en la conversión: los ficheros `.rknn` se generaron con los pipelines oficiales de rknn3-model-zoo y se validaron sobre hardware RK1828 real. Se incluye un demo en C++ precompilado para x86_64 con las librerías de runtime necesarias, de modo que el flujo de uso se reduce a descomprimir, ejecutar el binario pasando el `.rknn`, el `.weight` y una imagen. La variante m en fp16 se omite porque el fichero del paquete oficial del SDK estaba corrupto (era una copia byte a byte del `.rknn`), y el i8 incluido procede del paquete de demo precompilado del SDK.

## Capacidades

- Detección de personas en imagen con estimación de 17 keypoints por instancia.
- Ejecución sobre NPU Rockchip RK1828 mediante el runtime RKNN3, con host x86_64 conectado por PCIe.
- Dos precisiones disponibles: int8 para máximo rendimiento y fp16 para mayor fidelidad numérica (salvo en la variante m, solo i8).
- Tres escalas de modelo (n, s, m) para ajustar el compromiso entre latencia y precisión.
- Incluye lista de etiquetas COCO de 80 clases y una imagen de muestra lista para probar.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje: es exclusivamente un modelo de visión.

## Casos de uso

- Análisis de postura en gimnasios y entrenamiento deportivo: el modelo detecta la persona y sus 17 keypoints en cada fotograma, lo que permite calcular ángulos articulares y corregir la técnica en tiempo real sobre un dispositivo empotrado con RK1828.
- Control de calidad ergonómico en líneas de montaje: la variante n en int8 ofrece la latencia más baja de la familia y permite monitorizar posturas de operarios con cámaras industriales conectadas al SoC.
- Videovigilancia y análisis de ocupación: la detección de personas con keypoints sirve para contar individuos, estimar orientación y detectar caídas en entornos residenciales o comerciales sin enviar vídeo a la nube.
- Robótica e interacción humano-máquina: los keypoints de brazos y cabeza alimentan módulos de seguimiento o gestos en robots colaborativos que embarcan el RK1828 como acelerador de percepción.
- Rehabilitación y teleasistencia: el modelo permite registrar rangos de movimiento articulares en sesiones domésticas, procesando localmente las imágenes para preservar la privacidad del paciente.
- Prototipado rápido de visión en el borde: el demo precompilado de x86_64 permite validar el pipeline completo (cámara, inferencia, postproceso) antes de portar la solución al dispositivo final, gracias a que los pesos ya están compilados y verificados.
- Análisis de vídeo deportivo offline: la variante m en int8, con 152 ms por fotograma medidos, es adecuada para procesar secuencias grabadas donde la latencia no es crítica y se prioriza la calidad de los keypoints.

## Benchmarks y rendimiento

La única medición publicada en la información disponible es la de latencia sobre hardware RK1828:

| Modelo | Precisión | Latencia | Confianza de persona (imagen de muestra) |
|---|---|---|---|
| yolo26m-pose | int8 | 152 ms/fotograma | 0,929 |

No se han publicado resultados de benchmarks estándar (COCO AP de pose, OKS, etc.) ni mediciones para las variantes n y s en la información disponible.

## Requisitos de hardware

- Acelerador: NPU del SoC Rockchip RK1828, obligatorio para ejecutar los ficheros `.rknn`; no son portables a otras plataformas sin reconversión.
- Host: máquina x86_64 con conexión PCIe al RK1828, según indica la model card.
- Memoria: no disponible; el repositorio completo ocupa aproximadamente 0,1 GB, pero no se detalla el consumo de memoria en ejecución.
- GPU de consumo: no aplica; el modelo no se ejecuta en CUDA ni en GPUs convencionales.
- Opciones de despliegue: runtime RKNN3 con el demo C++ incluido (`rknn_yolo26_pose_demo`) y las librerías de `./lib`; para otras integraciones, los pipelines de rknn3-model-zoo.
- Latencia: 152 ms/fotograma para yolo26m-pose int8 en RK1828; sin datos de throughput para el resto de variantes.

## Comparativa con modelos similares

| Modelo | Formato / plataforma | Variantes | Precisión | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 Pose RKNN3 (este) | RKNN3 / RK1828 | n, s, m | int8, fp16 (m solo int8) | AGPL-3.0 | Pesos compilados y verificados en hardware; demo x86_64 incluido |
| Ultralytics YOLO26 Pose (original) | PyTorch / ONNX | n, s, m, l, x | fp32, fp16 | AGPL-3.0 | Requiere conversión propia al formato de destino; más variantes disponibles |
| Otros paquetes RKNN de pose en la comunidad | RKNN / RK35xx | variable | int8 | variable | No disponible información concreta para comparar en esta ficha |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Solo se ejecuta en la NPU del RK1828 mediante RKNN3; no es utilizable en GPUs, CPUs genéricas ni otras NPU sin reconversión desde el modelo original.
- La variante m no incluye pesos fp16 por corrupción del fichero en el SDK oficial; si se necesita fp16 en esa escala, hay que reconvertir desde Ultralytics.
- No hay datos publicados de precisión (AP de keypoints, OKS) que permitan estimar la degradación introducida por la cuantización int8.
- La licencia AGPL-3.0 de Ultralytics impone obligaciones copyleft fuertes: el uso comercial en servicios de red exige liberar el código correspondiente; conviene revisar los términos con asesoría legal antes de integrarlo en producto.
- Riesgo de fallo en escenas con oclusiones, multitud, personas de cuerpo parcial o resoluciones muy distintas a las de entrenamiento; no hay información sobre el dataset para evaluar sesgos demográficos o de contexto.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no existe validación comunitaria independiente más allá de la verificación declarada por el autor.
- El demo se distribuye como binario precompilado; la auditabilidad del código de inferencia queda limitada a lo que publique el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qhddz/yolo26-pose-rknn3-rk1828
- Repositorio de pipelines de conversión: https://github.com/airockchip/rknn3_model_zoo
- Ultralytics (modelo original YOLO26): no disponible en la información proporcionada.
