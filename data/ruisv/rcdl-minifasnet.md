# ruisv/rcdl-minifasnet

## Resumen

`ruisv/rcdl-minifasnet` es un paquete de modelos MiniFASNet (V2 y V1SE) compilados en formato `.rnpu` para la NPU de los SoC Rockchip RK3588 y RK3588S, derivados del proyecto upstream Silent-Face-Anti-Spoofing de MiniVision. Resuelve la detección de vivacidad facial (*face anti-spoofing*): dada una imagen y una caja de cara, devuelve una distribución softmax sobre tres clases, donde la clase 1 corresponde a una persona viva frente a una foto o una pantalla.

El interés práctico está en que son binarios fp16 listos para cargar en la NPU, compilados por el compilador propio de RCDL (biblioteca C++17/Python para visión y voz en placas Rockchip) y ejecutados por su runtime, que maneja directamente el driver de kernel `rknpu`. No requieren `librknnrt` ni `rknn-toolkit2`, y no existe build `.rknn` de estos modelos. Cada archivo ocupa 0,9 MB y procesa recortes de 80×80 en formato uint8 BGR.

El modelo es relevante para despliegues de verificación facial en el borde con latencia sub-3 milisegundos por cara en RK3588S (2,3 ms para puntuar ambos recortes con ambos modelos, mediana de nueve ejecuciones), lo que permite integrarlo en pipelines de cámara en tiempo real sin salir del SoC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MiniFASNet V2 y MiniFASNet V1SE (clasificador de imagen) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 80×80×3 BGR) |
| Tipos de cuantizacion | fp16 (binarios `.rnpu` fp16) |
| Idiomas soportados | no aplica (modelo de imagen; no disponible) |
| Licencia | Apache-2.0 (código y pesos; términos de los datos de entrenamiento no declarados) |
| Formato de pesos | `.rnpu` (formato propietario de RCDL para NPU Rockchip; no hay `.rknn` ni ONNX publicado) |

## Arquitectura y entrenamiento

La arquitectura corresponde a MiniFASNet, una red convolucional ligera de clasificación de imagen en dos variantes: V2, que recibe la caja facial ensanchada 2,7 veces, y V1SE, que la recibe ensanchada 4,0 veces. Cada modelo toma un recorte de 80×80 en uint8 BGR y produce una softmax de tres clases. La clase 1 identifica cara viva; la puntuación final de vivacidad es la media de las probabilidades de clase viva de ambos modelos. La librería RCDL recorta los dos crops replicando el procedimiento original: caja ensanchada respecto a su centro, desplazada dentro del frame y redimensionada igual que `cv2.resize`.

Los modelos proceden del repositorio upstream Silent-Face-Anti-Spoofing (MiniVision) y RCDL los compiló desde ONNX a `.rnpu` fp16 para su propio stack NPU. Todos los detalles de entrenamiento (número de tokens/epochs, composición del dataset, uso de fine-tuning o métodos de regularización) son **no disponibles**: la model card no los documenta. La fidelidad numérica frente a los modelos ONNX en coma flotante está medida: con dos caras de `zidane.jpg` recortadas con la misma regla, todas las probabilidades por clase coinciden dentro de 0,004.

## Capacidades

- Clasificación de imagen orientada a vivacidad facial (*liveness detection* / anti-spoofing) en tres clases.
- Distinción entre cara viva, foto impresa y pantalla, evaluada sobre un único frame.
- Inferencia en la NPU de RK3588/RK3588S con 0,75–0,77 ms por ejecución de un modelo.
- Puntuación combinada de dos modelos (V2 + V1SE) mediante la media de probabilidades de clase viva.
- Ejecución con un solo modelo si se desea menor coste (V2 por sí solo funciona).
- Integración como componente de un pipeline de detección + recorte + clasificación, cortando los crops con la misma regla que el modelo original.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica).

## Casos de uso

- **Control de acceso en dispositivo**: en un lector de puerta con cámara y SoC RK3588, el sistema detecta la cara, recorta la caja y llama a `rcdl.FaceLiveness` en 2,3 ms por cara; el umbral se fija con el detector real desplegado para evitar falsos positivos.
- **Kioscos de verificación de identidad**: en terminales de autoservicio que capturan un frame y necesitan descartar fotos o pantallas antes de pasar a una etapa de reconocimiento facial; la latencia sub-3 ms permite procesar múltiples caras por frame en tiempo real.
- **Autenticación en aplicaciones de banca o administración electrónica con hardware empotrado**: el modelo aporta una señal de vivacidad de un solo frame que se combina con un challenge activo (parpadeo o giro de cabeza) para reducir ataques de presentación.
- **Cámaras industriales o de seguridad con NPU integrada**: validación de presencia real de personas frente a cámaras en un sistema de conteo o control, dentro de un SoC de bajo consumo sin depender de la nube.
- **Pilotos de reconocimiento facial con Detector propio**: como pasarela para integrar cualquier detector que devuelva `(x1, y1, x2, y2)` en píxeles de la imagen original, por ejemplo un RetinaFace propio o un detector YOLO adaptado.
- **Prototipado rápido en placas Rockchip**: usando el paquete conda de RCDL 0.3.1+, se puede evaluar vivacidad con los dos `.rnpu` y el script de ejemplo sobre `zidane.jpg`, con puntuaciones esperadas de 0,57 y 0,98.
- **Doble modelo como verificación redundante**: usar V2 y V1SE en paralelo y contrastar sus salidas; aunque son variedades de la misma red, ofrecen dos vistas del recorte con escalas distintas (2,7× y 4,0×).
- **Aplicaciones de análisis de vídeo en el borde**: ejecutar el modelo sobre recortes aislados en flujos de vídeo a 30 fps, donde el coste de 2,3 ms por cara deja margen para la detección y el resto del pipeline.

## Benchmarks y rendimiento

Mediciones publicadas en la model card realizadas con paquetes de RCDL 0.3.0 sobre el runtime NPU propio, con un núcleo NPU, driver NPU 0.9.8 (kernels BSP 6.1.118 y 6.1.141) y gobernador de CPU `performance`; medianas de nueve ejecuciones:

| Metrica | RK3588S | RK3588 |
|---|---|---|
| Ejecucion de un modelo | 0,77 ms | 0,75 ms |
| Una cara puntuada (ambos recortes, ambos modelos) | 2,3 ms | 2,2 ms |
| Score de vivacidad en las dos caras de `zidane.jpg` | 0,57 y 0,98 | 0,57 y 0,98 |

Fidelidad frente a los ONNX en coma flotante: todas las probabilidades por clase coinciden dentro de 0,004. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, AUC de anti-spoofing sobre datasets públicos) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Rockchip RK3588 y RK3588S; desde RCDL 0.12.0 también RK3576.
- No requiere GPU; la inferencia ocurre en la NPU del SoC, con kernel de Rockchip (driver rknpu 0.9.8). El driver `rocket` de kernels mainline no está soportado.
- Dos modelos en fp16 de 0,9 MB cada uno; memoria de ejecución muy baja, no disponible el dato exacto de VRAM/RAM consumida.
- No cabe en GPU de consumo de forma nativa porque los `.rnpu` no son ejecutables en CUDA; para usar el modelo en otra plataforma habría que recurrir a los ONNX originales del proyecto upstream, que no se publican en este repo.
- Despliegue mediante la librería RCDL (C++17/Python), instalable con `conda` desde el canal `https://mirrors.ruis.ai/conda` en linux-aarch64; requiere RCDL 0.3.1 o superior.
- Latencia medida: 0,75–0,77 ms por modelo y 2,2–2,3 ms por cara completa con los dos modelos; throughput no publicado.
- Advertencia de rendimiento: las placas usan por defecto el gobernador `schedutil`, que baja la frecuencia de CPU mientras espera a la NPU; con él, las tareas que alternan NPU y CPU midieron hasta unas cuatro veces más lentas.

## Comparativa con modelos similares

La información disponible no documenta modelos comparables de anti-spoofing facial cuantificados para NPU Rockchip con métricas publicadas. Se compara la variante con su versión upsa ordenada:

| Modelo | Formato | Tamano | Entrada | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| MiniFASNet V2 (este repo) | `.rnpu` fp16 | 0,9 MB | 80×80 BGR, caja ensanchada 2,7× | 0,77 ms por modelo en RK3588S | Apache-2.0 (datos no declarados) |
| MiniFASNet V1SE (este repo) | `.rnpu` fp16 | 0,9 MB | 80×80 BGR, caja ensanchada 4,0× | 0,77 ms por modelo en RK3588S | Apache-2.0 (datos no declarados) |
| Silent-Face-Anti-Spoofing (upstream) | ONNX/PyTorch | no disponible | 80×80 | no disponible | no declarada en la informacion |
| Modelos anti-spoofing de propósito general | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Requiere un detector de caras externo**: los modelos necesitan una caja `(x1, y1, x2, y2)` en píxeles originales; el detector RetinaFace de RCDL no se publica en este repo por no haber revisado su licencia.
- **La caja afecta la puntuación**: un cambio de detector modifica el recorte y, con él, el score. En la misma foto, cajas de un detector del benchmark obtuvieron 0,48 y 0,94 frente a 0,57 y 0,98 con las cajas de referencia; hay que fijar el umbral con el detector que se despliega.
- **Un solo frame y sin challenge**: el modelo no pide ninguna acción a la persona; para escenarios con riesgo de suplantación debe combinarse con parpadeo o giro de cabeza.
- **Dependencia del stack RCDL**: los `.rnpu` solo funcionan con el runtime NPU de RCDL; el soporte en IK3576 es reciente (RCDL 0.12.0) y el stack está marcado como experimental, por lo que el formato `.rnpu` puede cambiar.
- **Kernel y driver**: solo verificado sobre dos placas y dos kernels (6.1.118, 6.1.141) con el driver rknpu 0.9.8; kernel mainline con `rocket` no soportado.
- **Licencia y datos de entrenamiento**: el código y los pesos son Apache-2.0, pero los términos del dataset de entrenamiento no están declarados, lo que puede ser un riesgo en producción comercial si se exige trazabilidad de los datos.
- **Riesgo de alucinación**: no aplica en el sentido habitual (es un clasificador, no un generador); los errores se manifiestan como falsos positivos o falsos negativos de vivacidad y no hay datos publicados de tasas de error por dataset.
- **Sesgos**: no disponibles en la información proporcionada; no hay evaluación diferenciada por edad, etnia, iluminación o calidad de cámara.

## Enlaces

- Hugging Face: https://huggingface.co/ruisv/rcdl-minifasnet
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentación del stack NPU de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Contrato de entrada de modelos de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/MODELS.md
- Model zoo y estado de licencias de modelos verificados: https://github.com/ruisv/rcdl/tree/main/model_zoo
- Imagen de ejemplo `zidane.jpg`: https://github.com/ruisv/rcdl/tree/main/data/images
- Proyecto upstream Silent-Face-Anti-Spoofing: https://github.com/minivision-ai/Silent-Face-Anti-Spoofing
