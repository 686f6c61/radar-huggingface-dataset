# nnopt-dev/YOLO11n-ONNXRuntime-QNN

## Resumen

YOLO11n-ONNXRuntime-QNN es un port del detector de objetos Ultralytics YOLO11n (variante "nano") optimizado para ejecutarse en la NPU Hexagon del SoC Snapdragon 8 Elite (SM8750) mediante el execution provider QNN de ONNX Runtime. El trabajo de portabilidad y verificacion lo ha realizado nnopt (job NN-8BDC41), mientras que el modelo original pertenece a Ultralytics. El resultado se ha validado en un Samsung Galaxy S25 Ultra con Android 15.

El modelo resuelve deteccion de objetos en imagen en tiempo real sobre hardware movil, delegando la inferencia a la NPU (Hexagon HTP v79) y dejando en CPU el preprocesado (decodificacion JPEG, letterbox) y el postprocesado (NMS). El formato entregado es un ONNX en FP16 exportado desde `yolo11n.pt` v8.3.0, con el contexto HTP compilado en el propio telefono durante el despliegue.

Es relevante porque demuestra un flujo completo de portabilidad y verificacion de un modelo de vision a NPU movil con metricas reproducibles: 99,3% de mAP@0.5 respecto a la referencia, 450 imagenes/s de throughput, 2,2 ms de latencia y 43 MB de memoria pico. La licencia es AGPL-3.0, heredada de Ultralytics YOLO11.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de deteccion de objetos (Ultralytics YOLO11n, variante nano) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | FP16 (export ONNX); contexto HTP compilado en el dispositivo |
| Idiomas soportados | no aplica (deteccion de objetos, sin salida de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`model/yolo11n.onnx`, FP16); contexto HTP compilado on-device |

## Arquitectura y entrenamiento

Se trata de YOLO11n, la variante nano de la familia YOLO11 de Ultralytics, una red convolucional de una sola etapa para deteccion de objetos. El repositorio no incluye detalles del entrenamiento original (dataset, numero de tokens o imagenes, tecnicas de aumento de datos); esa informacion corresponde a la model card de Ultralytics/YOLO11 y no se reproduce aqui. El trabajo de nnopt consiste en la exportacion a ONNX en FP16 y la compilacion del contexto para el Hexagon HTP v79 mediante ONNX Runtime 1.29.0 con el execution provider QNN (qnn-runtime 2.42.0).

La innovacion tecnica del port es la particion del pipeline: la NPU ejecuta la red convolucional, mientras que la CPU asume la decodificacion de imagen, el letterbox y el NMS. El contexto HTP se compila en el propio telefono durante `deploy.sh`, lo que permite adaptar el grafo al hardware concreto sin distribuir binarios precompilados. El repositorio incluye el codigo fuente completo del port y el kit de verificacion que compara la salida contra el codigo de referencia del modelo con entradas ocultas.

## Capacidades

- Deteccion de objetos en imagen (salida de cajas y clases) sobre NPU movil.
- Inferencia en FP16 en el Hexagon HTP v79 del Snapdragon 8 Elite.
- Preprocesado en CPU: decodificacion JPEG y letterbox.
- Postprocesado en CPU: supresion de no maximos (NMS).
- Ejecucion por lotes mediante `--repeat` en el runner incluido.
- Salida de metricas en JSON (`--metrics`) y de detecciones en JSON (`--out`).
- No soporta tool calling, agentes, texto ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Deteccion de objetos en tiempo real en aplicaciones Android: el modelo se ejecuta en la NPU del Snapdragon 8 Elite con 2,2 ms de latencia, adecuado para procesar el flujo de camara sin cargar la CPU.
- Procesamiento por lotes de imagenes en el dispositivo: con 450 imagenes/s de throughput, sirve para indexar o clasificar galerias fotograficas localmente sin subir datos a la nube.
- Vision para agentes moviles: integrado en un pipeline de agente que necesite localizar objetos en capturas de pantalla o fotos antes de actuar, aprovechando la NPU para no competir con el resto del sistema.
- Control de calidad en inspeccion visual movil: desplegado en un telefono Snapdragon con soporte HTP v73/v75/v79/v81, permite contar o localizar piezas en una linea de produccion mediante captura y deteccion on-device.
- Aplicaciones de realidad aumentada: la latencia de 2,2 ms y el consumo contenido (43 MB pico) permiten anclar objetos virtuales sobre elementos detectados en el mundo real.
- Automatizacion de pruebas en dispositivos: el runner con `--repeat` y salida de metricas JSON facilita benchmarks reproducibles de la NPU en pipelines de CI para hardware movil.
- Prototipado de modelos de vision en NPU: el flujo `fetch.sh`/`deploy.sh`/`run.sh` sirve como plantilla para portar otros modelos Ultralytics al Hexagon HTP.

## Benchmarks y rendimiento

Resultados verificados por nnopt en Samsung Galaxy S25 Ultra (Snapdragon 8 Elite, Hexagon HTP v79, ONNX Runtime 1.29.0 QNN, FP16):

| Metrica | Valor |
|---|---|
| mAP@0.5 frente a referencia | 99,3% (umbral exigido: al menos 95,0%) |
| Throughput | 450 imagenes/s |
| Latencia | 2,2 ms |
| Tiempo de carga | 117 ms |
| Memoria pico | 43 MB |

No se han publicado en la informacion disponible resultados de benchmarks estandar (COCO mAP, etc.) ni comparaciones con otros modelos.

## Requisitos de hardware

- Dispositivo con SoC Snapdragon y NPU Hexagon HTP. El repositorio empaqueta contextos para v73, v75, v79 y v81; la verificacion se hizo en v79 (Galaxy S25 Ultra).
- Memoria pico de 43 MB durante la inferencia, muy por debajo de los limites de un telefono actual.
- No requiere GPU de escritorio ni cabe plantearlo en GPU consumer: esta disenado para la NPU movil.
- Despliegue mediante adb, curl y unzip; la reconstruccion (`build.sh`) requiere el Android NDK r27.
- Runtime: ONNX Runtime 1.29.0 con execution provider QNN y qnn-runtime 2.42.0, descargados desde Maven Central por `fetch.sh`.
- Latencia de 2,2 ms y throughput de 450 imagenes/s medidos en el dispositivo de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11n-ONNXRuntime-QNN (este) | no disponible | no aplica | 99,3% mAP@0.5 vs referencia, 2,2 ms, 450 img/s (S25 Ultra) | AGPL-3.0 | Hugging Face, verificado on-device |
| Ultralytics YOLO11n (original) | no disponible | no aplica | referencia de comparacion; sin datos de latencia publicados aqui | AGPL-3.0 / Enterprise | Hugging Face (Ultralytics/YOLO11) |
| Otros ports YOLO11 a NPU movil | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de datos de benchmarks comparables de otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision: no genera texto, no razona ni soporta tool calling; cualquier caso de uso debe integrarlo en un pipeline externo.
- La verificacion se limita a un dispositivo concreto (Galaxy S25 Ultra, HTP v79); en otros Snapdragon con v73/v75/v81 el rendimiento puede diferir.
- El contexto HTP se compila en el telefono, por lo que el primer despliegue requiere pasos manuales via adb y el NDK para reconstruir.
- La licencia AGPL-3.0 impone obligaciones de distribucion del codigo fuente; para usos que no puedan cumplirla, Ultralytics ofrece una licencia Enterprise.
- El runtime QNN y ONNX Runtime se descargan de Maven Central bajo sus propias licencias, no incluidas en el repositorio.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos propios de un detector nano, con menor precision que variantes mayores de YOLO11.
- El modelo base mantiene los sesgos de su dataset de entrenamiento original, no detallado en esta ficha.
- No se han publicado datos de consumo energetico ni de deriva termica en uso prolongado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/YOLO11n-ONNXRuntime-QNN
- Carpeta del port: https://huggingface.co/nnopt-dev/YOLO11n-ONNXRuntime-QNN/tree/main/sm8750-npu-fp16
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- nnopt: https://nnopt.dev
- Informe de verificacion: `report.html` dentro de la carpeta del port
- Instrucciones de reproduccion: `REPRO.md` y `README.md` dentro de la carpeta del port
