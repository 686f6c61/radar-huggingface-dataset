# nnopt-dev/YOLO11n-ONNXRuntime-QNN

## Resumen

YOLO11n-ONNXRuntime-QNN es un paquete de despliegue del modelo de detección de objetos Ultralytics YOLO11n (variante nano) portado y optimizado para ejecutarse en la NPU Hexagon del SoC Snapdragon 8 Elite. No es un modelo nuevo: los pesos son los de YOLO11n v8.3.0 de Ultralytics, exportados a ONNX en fp16 por el autor (nnopt-dev), y lo que aporta el repositorio es el binario y el código fuente en C de un runner para el backend QNN de ONNX Runtime, además de los scripts de despliegue en Android.

El problema que resuelve es la integración práctica de un detector en la NPU de un móvil: exportación del grafo, compilación del contexto HTP en el propio dispositivo, y ejecución con decodificación de JPEG, letterbox y NMS en CPU mientras la inferencia se delega a la NPU. El autor reporta métricas verificadas sobre un Samsung Galaxy S25 Ultra (Android 15): 450 imágenes por segundo, 2,2 ms de latencia por imagen, 117 ms de carga y 43 MB de memoria pico, con una coincidencia de mAP@0.5 del 99,3 % frente a la referencia.

Es relevante para quien necesite inferencia de detección de objetos en tiempo real en hardware móvil de gama alta, con una ruta de despliegue reproducible (adb, scripts, NDK) y una verificación numérica contra el código de referencia. El modelo base YOLO11n es una red convolucional de detección de una etapa, muy ligera (el ONNX fp16 ocupa 10,8 MB), pensada para dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de detección de una etapa (Ultralytics YOLO11n), exportada a ONNX |
| Parametros totales | no disponible (el ONNX fp16 pesa 10,8 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | fp16 (único formato incluido); el runner compila el contexto HTP en el dispositivo |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (fp16); contexto HTP compilado en el teléfono |
| Entrada | imagen (JPEG/decodificada) |
| Salida | detecciones de objetos (cajas + clases) |
| Dispositivo objetivo | Samsung Galaxy S25 Ultra, Snapdragon 8 Elite (SM8750), Hexagon HTP v79 |
| Runtime | ONNX Runtime 1.29.0 (QNN execution provider), qnn-runtime 2.42.0 |
| Precisión | FP16 |
| Tamaño del repo | 0,0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

El modelo base es YOLO11n de Ultralytics, una red convolucional de detección de objetos de una sola etapa, la variante más pequeña de la familia YOLO11. El repositorio no aporta información sobre el entrenamiento del modelo base (número de tokens o imágenes, composición del dataset, uso de RLHF/DPO); esa información corresponde a Ultralytics y no está recogida aquí. Lo que sí documenta el autor es el proceso de exportación: los pesos `yolo11n.pt` v8.3.0 se exportaron a ONNX en fp16 (10,8 MB) y el contexto HTP se compila en el propio teléfono mediante `deploy.sh`.

La innovación técnica del paquete no está en la red sino en el pipeline de despliegue: el runner en C usa el QNN execution provider de ONNX Runtime para ejecutar la inferencia en la NPU Hexagon, mientras que la decodificación de JPEG, el letterbox y el NMS se ejecutan en CPU. El repositorio incluye el código fuente del runner, un binario precompilado y scripts (`fetch.sh`, `deploy.sh`, `build.sh`) que descargan ONNX Runtime 1.29.0 y QNN 2.42.0 desde Maven Central y despliegan el paquete por adb. El paquete soporta contextos HTP v73/v75/v79/v81, aunque la verificación se hizo en v79.

## Capacidades

- Detección de objetos en imágenes: devuelve cajas delimitadoras y clases, con salida en JSON.
- Inferencia en NPU (Hexagon HTP) con el backend QNN de ONNX Runtime.
- Ejecución por lotes con repetición (`--repeat`) y volcado de métricas (`--metrics`).
- Preprocesado y postprocesado en CPU: decodificación de JPEG, letterbox y NMS.
- Despliegue en Android vía adb, con compilación del contexto HTP en el dispositivo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un detector de visión puro.
- No hay modo thinking, visión generativa ni audio.

## Casos de uso

- Detección en tiempo real en apps Android: el modelo se ejecuta en la NPU del Snapdragon 8 Elite a 2,2 ms por imagen y 450 imágenes/s, adecuado para procesar el flujo de cámara sin cargar la CPU.
- Inspección visual en el borde: con 43 MB de memoria pico, cabe en un proceso ligero del teléfono para tareas de conteo o localización de objetos en campo.
- Automatización de pruebas de visión: el runner con `--repeat` y `--metrics` permite medir latencia y throughput de forma reproducible en CI sobre un dispositivo físico.
- Prototipado de productos de detección en móvil: el paquete incluye binario y scripts, de modo que un equipo puede validar la viabilidad de YOLO11n en su hardware antes de integrarlo en su propia app.
- Procesamiento por lotes de imágenes en el dispositivo: la salida JSON (`--out`) facilita encadenar detecciones con otros pipelines locales.
- Benchmarking de NPU para selección de hardware: los scripts permiten comparar el rendimiento entre contextos HTP v73/v75/v79/v81 en distintos Snapdragon.

## Benchmarks y rendimiento

Resultados verificados por el autor sobre Samsung Galaxy S25 Ultra (Snapdragon 8 Elite, Hexagon HTP v79):

| Metrica | Valor |
|---|---|
| mAP@0.5 vs referencia | 99,3 % (umbral mínimo 95,0 %, precisión original) |
| Throughput | 450 imágenes/s |
| Latencia | 2,2 ms |
| Tiempo de carga | 117 ms |
| Memoria pico | 43 MB |

No se han publicado resultados de benchmarks estándar (COCO mAP, etc.) del modelo base en la información disponible; los datos anteriores son de la verificación de nnopt contra el código de referencia del modelo, no del dataset de evaluación original.

## Requisitos de hardware

- Dispositivo objetivo: teléfono Snapdragon con Hexagon HTP; contextos v73/v75/v79/v81 empaquetados, probado en v79 (Galaxy S25 Ultra, Android 15).
- Memoria pico en dispositivo: 43 MB según la verificación del autor.
- Almacenamiento: pesos ONNX fp16 de 10,8 MB más el runner, ONNX Runtime y QNN.
- Herramientas de desarrollo: adb, curl, unzip; para recompilar, Android NDK r27.
- No está pensado para GPU de escritorio (A100, H100, RTX 4090); el despliegue es exclusivamente en NPU móvil vía ONNX Runtime QNN.
- Opciones de despliegue: scripts `fetch.sh`/`deploy.sh` del repositorio; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este modelo).
- Latencia y throughput: 2,2 ms y 450 imágenes/s en el dispositivo de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11n-ONNXRuntime-QNN | no disponible (ONNX fp16 10,8 MB) | imagen | 450 img/s, 2,2 ms en S25 Ultra | AGPL-3.0 | Hugging Face, repo nnopt-dev |
| Ultralytics YOLO11n (base) | no disponible | imagen | no disponible en esta ficha | AGPL-3.0 | Hugging Face, Ultralytics |
| Otros portes de YOLO11n a NPU móvil | no disponible | imagen | no disponible | según autor | no disponible |

No se dispone de datos de benchmarks comparables de otras alternativas en la información proporcionada; la comparación con el modelo base se limita a que este repositorio añade el runner y la verificación en dispositivo.

## Limitaciones y advertencias

- Es un modelo de detección de objetos: no genera texto, no razona y no soporta conversación ni tool calling.
- La verificación se hizo en un único dispositivo (Galaxy S25 Ultra, HTP v79); el rendimiento en otros Snapdragon puede diferir.
- Solo se incluye precisión fp16; no hay variantes cuantizadas a int8 en el repositorio.
- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial que no pueda cumplirla requiere la licencia Enterprise de Ultralytics.
- El runtime QNN de Qualcomm no se incluye en el repositorio; `fetch.sh` lo descarga desde Maven Central bajo sus propias licencias.
- El modelo base pertenece a Ultralytics; los pesos no son obra del autor del porte.
- Riesgo de falsos positivos/negativos inherente al detector nano; no se documentan sesgos específicos en la información disponible.
- No hay datos sobre idiomas ni sobre alucinación (no aplica a un detector).

## Enlaces

- Hugging Face: https://huggingface.co/nnopt-dev/YOLO11n-ONNXRuntime-QNN
- Carpeta del porte: https://huggingface.co/nnopt-dev/YOLO11n-ONNXRuntime-QNN/tree/main/sm8750-npu-fp16
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- nnopt: https://nnopt.dev
