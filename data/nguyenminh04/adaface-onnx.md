# nguyenminh04/adaface-onnx

## Resumen

AdaFace ONNX es un paquete de exportaciones a formato ONNX de modelos de reconocimiento facial basados en AdaFace (IR-18) y de deteccion facial SCRFD, preparados para ejecutarse directamente con `onnxruntime`. Lo publica el usuario nguyenminh04 en Hugging Face y su proposito es ofrecer un pipeline de extraccion de embeddings faciales listo para produccion, con el preprocesado (normalizacion y conversion NHWC a NCHW) y la normalizacion L2 integrados dentro del propio grafo.

El repositorio incluye tres variantes de AdaFace IR-18 entrenadas con distintos conjuntos de datos (WebFace4M, VGGFace2 y CASIA-WebFace), un modelo ligero InsightFace MobileFaceNet entrenado con WebFace600K y un detector facial SCRFD-500M con cinco puntos clave. La entrada es un recorte facial RGB en `uint8` de 112x112 alineado con la plantilla ArcFace de cinco puntos, y la salida es un embedding de 512 dimensiones ya normalizado a longitud unitaria, junto con una norma de caracteristica que en AdaFace actua como indicador de calidad del rostro.

Su relevancia radica en que elimina la dependencia de frameworks de entrenamiento (PyTorch) y simplifica el despliegue en entornos de inferencia ligeros, con modelos de entre 2,5 MB y 96 MB. La licencia es exclusivamente de investigacion, lo que condiciona su uso en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (AdaFace IR-18 basado en ResNet-18; MobileFaceNet; detector SCRFD-500M) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (exportaciones ONNX en precision original; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | research-only (solo investigacion, no comercial) |
| Formato de pesos | ONNX (`onnxruntime`) |
| Tamano del repositorio | 0,3 GB |
| Dimension del embedding | 512 (normalizado L2) |
| Entrada | `uint8`, forma `(N, 112, 112, 3)`, RGB, recorte alineado |
| Salidas | `embedding` float32 `(N, 512)`; `norm` float32 `(N, 1)` |

## Arquitectura y entrenamiento

Los modelos de reconocimiento son redes convolucionales: AdaFace IR-18 emplea un backbone ResNet-18 con la funcion de perdida AdaFace (Quality Adaptive Margin), presentada en el paper de Kim et al. en CVPR 2022. Esta perdida adapta el margen de la funcion de clasificacion segun la calidad de la imagen, de modo que las muestras de baja calidad (borrosas, mal iluminadas) reciben un margen menor y no degradan el entrenamiento. El modelo MobileFaceNet es una red convolucional compacta de InsightFace orientada a dispositivos con recursos limitados.

Las exportaciones integran en el grafo ONNX el preprocesado completo (normalizacion y transposicion NHWC a NCHW) y la normalizacion L2 de la salida, de forma que el usuario solo debe alimentar recortes RGB en `uint8`. Las variantes de AdaFace IR-18 se entrenaron con WebFace4M, VGGFace2 y CASIA-WebFace respectivamente, y MobileFaceNet con WebFace600K. El detector SCRFD-500M se entreno con WIDER FACE y devuelve puntuaciones, cajas y cinco puntos clave en los strides 8, 16 y 32. No se documentan en la informacion disponible el numero de tokens ni detalles de aumento de datos o regimen de entrenamiento mas alla de los conjuntos citados.

## Capacidades

- Extraccion de embeddings faciales de 512 dimensiones normalizados L2 a partir de recortes alineados de 112x112.
- Comparacion de identidades mediante similitud coseno entre embeddings.
- Estimacion de calidad del rostro a traves de la salida `norm` de AdaFace (valores mas altos indican mejor calidad); en MobileFaceNet esta norma no esta entrenada como puntuacion de calidad.
- Deteccion facial con SCRFD-500M: cajas delimitadoras y cinco puntos clave faciales.
- Preprocesado integrado en el grafo ONNX (normalizacion y NHWC a NCHW), sin necesidad de codigo adicional.
- Ejecucion con `onnxruntime`, con soporte automatico del execution provider de OpenVINO si `onnxruntime-openvino` esta instalado (mas rapido en CPU Intel).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision para reconocimiento facial.

## Casos de uso

- Control de acceso en entornos de investigacion: se detecta el rostro con `det_500m.onnx`, se alinea a 112x112 con los cinco puntos clave y se compara el embedding resultante con la plantilla registrada mediante similitud coseno; la salida `norm` permite descartar capturas de baja calidad antes de decidir.
- Verificacion de identidad en aplicaciones de laboratorio: el embedding de 512 dimensiones y la similitud coseno permiten construir un verificador 1:1 con umbral calibrado sobre un conjunto de validacion propio.
- Agrupacion y deduplicacion de rostros en conjuntos de datos de investigacion: extrayendo embeddings en lote (`N` mayor que 1) y aplicando clustering sobre la matriz de similitudes coseno.
- Filtrado de calidad en pipelines de anotacion: la norma de caracteristica de AdaFace actua como indicador de calidad para priorizar o descartar imagenes antes del etiquetado.
- Despliegue en CPU sin GPU: los modelos de 14 MB (MobileFaceNet) y 96 MB (IR-18) se ejecutan con `onnxruntime` en CPU, y con el execution provider de OpenVINO se acelera en procesadores Intel.
- Integracion en sistemas embebidos o de borde: MobileFaceNet (14 MB) y el detector SCRFD-500M (2,5 MB) suman menos de 20 MB, lo que permite incluirlos en aplicaciones con memoria limitada.
- Prototipado rapido de pipelines de reconocimiento facial: el preprocesado y la normalizacion L2 integrados en el grafo reducen el codigo necesario para pasar de una imagen a un embedding utilizable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los modelos (96 MB para AdaFace IR-18, 14 MB para MobileFaceNet, 2,5 MB para SCRFD-500M) la huella en memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo esta pensado para `onnxruntime`, por lo que funciona en cualquier GPU compatible con los execution providers de ONNX Runtime (CUDA, TensorRT) y en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, dado el tamano de los pesos.
- Opciones de despliegue: `onnxruntime` (CPU o GPU), `onnxruntime-openvino` para CPU Intel, y el decoder de SCRFD de `insightface.model_zoo` o un decoder propio para el detector.
- Latencia y throughput estimados: no disponibles; el autor solo indica que el execution provider de OpenVINO es mas rapido en CPU Intel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AdaFace ONNX (este repo) | no disponible (IR-18, 96 MB) | no aplica | no disponible | research-only | Hugging Face, ONNX |
| AdaFace original (mk-minchul/AdaFace) | IR-18 / IR-50 / IR-101 | no aplica | resultados en paper CVPR 2022 | licencia del repositorio original | GitHub, PyTorch |
| InsightFace (deepinsight/insightface) | ArcFace, MobileFaceNet, SCRFD | no aplica | resultados en repositorio | no comercial, solo investigacion | GitHub, ONNX y PyTorch |

La ventaja de este paquete frente a las implementaciones originales es la disponibilidad directa en ONNX con preprocesado y normalizacion integrados, lo que simplifica el despliegue. No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia research-only: el uso comercial esta restringido tanto por la licencia del repositorio como por las condiciones de los modelos de InsightFace (solo investigacion no comercial) y de los conjuntos de datos de entrenamiento (WebFace4M, VGGFace2, CASIA-WebFace, WebFace600K), que tienen sus propios terminos.
- Riesgo de sesgo: los conjuntos de entrenamiento de reconocimiento facial son conocidos por presentar desequilibrios demograficos; no se documenta ninguna evaluacion de sesgo en la informacion disponible.
- Dependencia de la alineacion: el modelo espera recortes alineados a 112x112 con la plantilla ArcFace de cinco puntos; recortes mal alineados degradan la calidad del embedding.
- La salida `norm` solo es interpretable como puntuacion de calidad en los modelos AdaFace; en MobileFaceNet no esta entrenada con ese proposito.
- Entrada en RGB: si se leen imagenes con OpenCV (BGR), es necesario invertir los canales (`img[..., ::-1]`).
- No se documentan variantes cuantizadas ni requisitos de version de `onnxruntime`; el rendimiento real dependera del hardware y del execution provider elegido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/nguyenminh04/adaface-onnx
- AdaFace (repositorio original): https://github.com/mk-minchul/AdaFace
- InsightFace (MobileFaceNet y SCRFD): https://github.com/deepinsight/insightface
- Paper AdaFace, Kim et al., CVPR 2022: *AdaFace: Quality Adaptive Margin for Face Recognition* (referenciado en la model card; no se incluye URL directa en la informacion disponible)
