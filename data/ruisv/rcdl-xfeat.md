# ruisv/rcdl-xfeat

## Resumen

`ruisv/rcdl-xfeat` es un paquete de modelos compilados de XFeat (accelerated features for lightweight image matching, CVPR 2024) para la NPU de los SoC Rockchip RK3588 y RK3588S. No se distribuye el modelo en formato de entrenamiento ni como ONNX: se ofrecen dos builds int8 listos para cargar, uno en formato `.rknn` (generado con rknn-toolkit2 2.3.2 para el runtime propietario librknnrt) y otro en formato `.rnpu` (generado con el compilador propio de RCDL para su runtime de NPU alternativo, que solo requiere el driver de kernel rknpu de la imagen de placa).

El modelo resuelve la extraccion de caracteristicas locales dispersas (keypoints y descriptores de 64 dimensiones) y el emparejamiento de imagenes en dispositivos edge con recursos limitados. La entrada es una imagen en escala de grises de 640x480 y la salida son tres tensores int8 en formato NCHW: `feats [1,64,60,80]`, `keypoints [1,65,60,80]` y `reliability [1,1,60,80]`, que el decodificador de RCDL convierte en hasta 4096 keypoints con descriptores L2-normalizados.

Su relevancia practica es que elimina todo el pipeline de exportacion y calibracion (no hace falta ONNX ni rknn-toolkit2 en el dispositivo), ocupa entre 0.8 MB y 1.3 MB en disco y esta licenciado bajo Apache-2.0 tanto en codigo como en pesos, lo que permite redistribucion y uso comercial. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XFeat (red de extraccion de caracteristicas locales acelerada, CVPR 2024); grafo compilado para NPU con salida densa de mapas de descriptores, keypoints y fiabilidad |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | int8 (ambos builds: `.rknn` y `.rnpu`) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | `.rknn` (1.3 MB, rknn-toolkit2 2.3.2 para librknnrt) y `.rnpu` (0.8 MB, runtime propio de RCDL) |

Datos adicionales de entrada y salida:

| Aspecto | Valor |
|---|---|
| Entrada | imagen en gris 640x480, mapa normalizado en float (requiere `float_inputs=[0]`) |
| Salidas | `feats [1,64,60,80]`, `keypoints [1,65,60,80]`, `reliability [1,1,60,80]`, int8, NCHW |
| Keypoints maximos | 4096, con descriptores de 64 dimensiones L2-normalizados |
| Plataforma objetivo | Rockchip RK3588 / RK3588S (NPU, driver 0.9.8) |
| Librerias | RCDL (C++17 / Python), librknnrt 2.3.2 o runtime NPU propio de RCDL 0.3.0+ |

## Arquitectura y entrenamiento

XFeat es una red de extraccion de caracteristicas locales disenada para matching ligero de imagenes, presentada en CVPR 2024 por el grupo verlab. El modelo original se entrena para producir simultaneamente un mapa denso de descriptores, un mapa de keypoints y un mapa de fiabilidad a partir de una unica pasada, de modo que la seleccion de puntos y el calculo de descriptores no requieren dos etapas separadas. En este repositorio no se distribuye el modelo en float ni el proceso de entrenamiento: se distribuyen dos compilaciones int8 del grafo, una para librknnrt y otra para el runtime de NPU de RCDL.

El detalle tecnico relevante del grafo compilado es que empieza despues de la InstanceNorm de XFeat, por lo que su entrada no son bytes de imagen sino un mapa normalizado que RCDL calcula en CPU y entrega como float. El decodificador de RCDL transforma las tres salidas int8 en hasta 4096 keypoints con coordenadas en pixeles del fotograma original y descriptores normalizados. El emparejamiento se realiza por similitud coseno con correspondencias mutuas, con coste `O(|a|·|b|·64)`, aproximadamente 10^9 multiplicaciones-sumas para 4096 keypoints por lado. No se han publicado en la informacion disponible datos sobre numero de tokens, composicion del dataset ni uso de RLHF o DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Extraccion de caracteristicas locales dispersas: hasta 4096 keypoints con descriptores de 64 dimensiones por imagen.
- Generacion de mapas densos de descriptores, keypoints y fiabilidad en una sola pasada.
- Emparejamiento de imagenes mediante similitud coseno y correspondencias mutuas (`rcdl.match_features`).
- Estimacion geometrica aguas abajo: las coordenadas devueltas se pueden pasar directamente a `cv2.findHomography` u otros estimadores.
- Procesamiento en NPU de Rockchip RK3588 / RK3588S con dos runtimes intercambiables (`.rknn` con librknnrt y `.rnpu` con el runtime de RCDL).
- Cambio de runtime sin modificar codigo: con `RCDL_OPEN_NPU=1`, `Engine` carga el `.rnpu` situado junto al `.rknn` con el mismo nombre.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision.

## Casos de uso

- SLAM y odometria visual en robots o drones con RK3588: el modelo extrae keypoints y descriptores en 45-47 ms por fotograma (extraccion completa) y permite emparejar fotogramas consecutivos para estimar el movimiento de la camara sin GPU dedicada.
- Reconstruccion 3D y fotogrametria embarcada: las correspondencias mutuas entre pares de imagenes alimentan directamente `cv2.findHomography` o la triangulacion, con 2033 emparejamientos en un par con warp conocido y un error mediano de 1.36 px.
- Registro de imagenes (image registration) en inspeccion industrial: alinear una captura de camara con una plantilla de referencia en la propia placa, usando los descriptores L2-normalizados y la similitud coseno para descartar correspondencias erroneas.
- Seguimiento visual y aumento de realidad en dispositivos edge: el coste de extraccion (47 ms en RK3588S) y de matching (206-243 ms con 4096 keypoints) permite procesar pares de imagenes en tiempo casi interactivo en una placa de bajo consumo.
- Deteccion de cambios o duplicados en archivos de imagen a gran escala: comparar pares de imagenes mediante correspondencias mutuas (2033 en el par con warp frente a 69 en dos escenas distintas como control) para decidir si dos imagenes comparten contenido.
- Pipelines de vision zero-copy: al integrarse en RCDL, que coordina NPU, RGA y VPU en un solo pipeline sin copias, el modelo se puede encadenar con escalado, recorte y decodificacion de video en la misma placa.
- Prototipado y despliegue rapido en campo: al no requerir ONNX, calibracion ni rknn-toolkit2 en el dispositivo, se puede cargar el `.rknn` o el `.rnpu` directamente en la placa con un `conda create` y una descarga de 0.8-1.3 MB.

## Benchmarks y rendimiento

Evaluacion con un warp conocido (fotografia rotada 12 grados, escalada 0.85 y desplazada), de modo que cada keypoint tiene una respuesta correcta:

| Build | Keypoints | Emparejamientos | Dentro de 3 px | Error mediano |
|---|---|---|---|---|
| ONNX float (CPU) | 4096 + 4096 | 2192 | 77.4% | 1.35 px |
| RKNN int8, simulador de toolkit | 4096 + 4096 | 2022 | 77.5% | 1.34 px |
| `.rknn` en la NPU | 4096 + 4096 | 2033 | 76.6% | 1.36 px |

Los descriptores alcanzan una similitud coseno de 0.9978 (minimo 0.9910) frente a los del modelo float, medido sobre los 3348 keypoints que ambos builds detectaron en el mismo pixel. Como control, dos escenas distintas producen 69 correspondencias mutuas frente a las 2033 del par con warp.

Tiempos medidos en RK3588S con librknnrt 2.3.2, driver de NPU 0.9.8 y un nucleo de NPU:

| Etapa | Tiempo |
|---|---|
| Extraccion (preprocesado, NPU y decodificacion) | 56-85 ms, de los cuales 35 ms son de NPU |
| Emparejamiento 4096 x 4096 | 213-243 ms en 8 hilos (824 ms en un hilo) |

Rendimiento del build `.rnpu` con el runtime de RCDL, medido en dos placas (RK3588S con kernel BSP 6.1.118 y RK3588 con kernel BSP 6.1.141, driver de NPU 0.9.8, un nucleo de NPU, governor `performance`, proceso fijado a los cuatro nucleos A76, mediana de nueve ejecuciones tras al menos un segundo de calentamiento):

| Build | Inferencia RK3588S | Extraccion RK3588S | Inferencia RK3588 | Extraccion RK3588 | Resultado |
|---|---|---|---|---|---|
| `xfeat_640x480_i8` | 17.54 ms | 47.2 ms | 16.51 ms | 45.7 ms | 4096 + 4096 caracteristicas, 1986 emparejamientos (+206 ms para emparejar) |

## Requisitos de hardware

- Plataforma objetivo: SoC Rockchip RK3588 o RK3588S con NPU (driver de kernel rknpu 0.9.8 en las mediciones).
- Memoria: no disponible de forma explicita; los ficheros de modelo ocupan 1.3 MB (`.rknn`) y 0.8 MB (`.rnpu`), por lo que el peso del modelo es despreciable frente al resto del pipeline.
- No esta pensado para GPU de escritorio (A100, H100, RTX 4090) ni para consumer GPU: es un modelo compilado especificamente para la NPU de Rockchip.
- Despliegue: runtime librknnrt 2.3.2 (para `.rknn`) o runtime de NPU propio de RCDL 0.3.0 o superior (para `.rnpu`, que no necesita librknnrt). La libreria RCDL se instala en linux-aarch64 con `conda create -n rcdl -c https://mirrors.ruis.ai/conda -c conda-forge rcdl`.
- Latencia: inferencia de 16.51-17.54 ms y extraccion completa de 45.7-47.2 ms por fotograma en RK3588 y RK3588S con un nucleo de NPU; el emparejamiento de 4096 x 4096 anade 206-243 ms en 8 hilos.
- Throughput: no disponible de forma explicita; a partir de la extraccion de 47.2 ms se puede estimar del orden de 21 fotogramas por segundo solo en la etapa de extraccion, pero el dato no esta publicado como tal.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de extraccion de caracteristicas locales compilados para RK3588. La unica referencia interna es el propio modelo XFeat en su version ONNX float sobre CPU, incluida en la tabla de benchmarks (77.4% de acierto dentro de 3 px y 1.35 px de error mediano, frente a 76.6% y 1.36 px del build int8 en NPU).

| Modelo | Parametros | Contexto | Rendimiento (warp conocido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ruisv/rcdl-xfeat` (`.rknn`) | no disponible | no aplica | 76.6% dentro de 3 px, 1.36 px error mediano | Apache-2.0 | Hugging Face, 1.3 MB |
| `ruisv/rcdl-xfeat` (`.rnpu`) | no disponible | no aplica | 1986 emparejamientos en el benchmark de RCDL | Apache-2.0 | Hugging Face, 0.8 MB |
| XFeat ONNX float (CPU) | no disponible | no aplica | 77.4% dentro de 3 px, 1.35 px error mediano | Apache-2.0 | Referencia en la model card |

## Limitaciones y advertencias

- `float_inputs=[0]` no es opcional: el grafo empieza despues de la InstanceNorm de XFeat y espera un mapa normalizado en float, no bytes de imagen. `FeatureExtractor` rechaza un `Engine` abierto sin ese flag.
- El emparejamiento cuesta mas que la inferencia: `O(|a|·|b|·64)`, aproximadamente 10^9 multiplicaciones-sumas con 4096 keypoints por lado. Reducir `top_k` a 1024 baja el emparejamiento a 72 ms pero el acuerdo con el warp conocido cae al 62.7%, porque los puntos de mayor puntuacion son tambien los mas repetitivos.
- La equivalencia int8 frente a float esta demostrada para este modelo concreto en el test de warp conocido; no es una regla general. Otros modelos del registro de RCDL se distribuyen en fp16 porque int8 los degrada.
- El modelo esta compilado exclusivamente para la NPU de Rockchip RK3588 / RK3588S; no es portable a otras plataformas sin recompilar.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura linguistica, al no ser un modelo de lenguaje.
- Licencia Apache-2.0 en codigo y pesos, con redistribucion y uso comercial permitidos; no se han identificado restricciones adicionales en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.
- El build `.rnpu` requiere RCDL 0.3.0 o superior y no necesita librknnrt; el cambio entre runtimes se hace con la variable de entorno `RCDL_OPEN_NPU=1`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ruisv/rcdl-xfeat
- Repositorio de RCDL: https://github.com/ruisv/rcdl
- Documentacion del runtime de NPU propio de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Benchmarks de RCDL: https://github.com/ruisv/rcdl/blob/main/benchmarks/RESULTS.md
- Repositorio upstream de XFeat: https://github.com/verlab/accelerated_features
- Fichero `.rknn`: https://huggingface.co/ruisv/rcdl-xfeat/resolve/main/xfeat_640x480_i8_rk3588.rknn
- Fichero `.rnpu`: https://huggingface.co/ruisv/rcdl-xfeat/resolve/main/xfeat_640x480_i8_rk3588.rnpu
