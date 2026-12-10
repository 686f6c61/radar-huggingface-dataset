# raspberrie/supercombo-onnx-quantized

## Resumen

supercombo-onnx-quantized es una coleccion de variantes cuantizadas del modelo `driving_supercombo.onnx` que forma parte del stack de conduccion autonoma de openpilot, el sistema de asistencia a la conduccion desarrollado por comma.ai. El autor del repositorio, raspberrie, no entrena un modelo nuevo: toma el binario nativo en FP16 publicado por comma.ai (build del 25 de noviembre de 2026, commit c162fdcc, opset 20, 69.699.272 bytes) y genera tres versiones comprimidas en formato ONNX listas para ejecucion con onnxruntime.

El modelo original es una red neuronal convolucional y recurrente que procesa imagenes de camara de un vehiculo y produce predicciones de trayectoria, carriles, estado de la via y probabilidades de deseo de maniobra, realimentando estado temporal entre pasos a 20 Hz. Esta ficha describe exclusivamente las variantes cuantizadas, no el modelo upstream, del que no se dispone de informacion de arquitectura detallada en la documentacion proporcionada.

La relevancia de este repositorio es practica: reduce el tamano del modelo entre 2,00x y 2,29x y permite ejecutar la inferencia en CPU (probado en Apple Silicon M1) con latencias de 12,4 a 23,5 ms por paso, lo que abre la puerta a desplegar el pipeline de percepcion de openpilot en hardware de bajo consumo sin GPU dedicada. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo upstream de openpilot; red de percepcion para conduccion autonoma) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | int4 (MatMulNBitsQuantizer, bits=4, block_size=32, simetrica), int8-dynamic (QInt8), int8-static (QDQ, QUInt8/QInt8) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 20); base en FP16 nativo |

Datos adicionales del modelo base upstream: tamano 66,47 MB en FP16, SHA-256 962396e7909556af6a9c7bfb7ad6db01a8d2c8da0760379eb71efda004cb3548, origen en el repositorio LFS commaai/openpilot-lfs (ruta openpilot/selfdrive/modeld/models/driving_supercombo.onnx).

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo upstream en la documentacion proporcionada. Por el uso descrito (entrada de imagen de 512x256, estado temporal realimentado entre pasos a 20 Hz, salidas de trayectoria de 33 puntos, 528 valores de carriles, 8 valores de probabilidad de deseo y predicciones de estado de via) se trata de una red de percepcion end-to-end para conduccion, pero no se detallan capas, atencion ni esquema de entrenamiento.

El trabajo de este repositorio es exclusivamente de cuantizacion post-entrenamiento. Se aplican tres metodos sobre el binario FP16: cuantizacion de pesos a 4 bits con MatMulNBitsQuantizer (block_size 32, simetrica), cuantizacion dinamica a int8 de pesos y cuantizacion estatica QDQ con calibracion. No hay reentrenamiento ni ajuste fino; la fidelidad se mide respecto al modelo base mediante MAE y similitud coseno sobre 16 pasos consecutivos de un clip de autopista.

## Capacidades

- Inferencia de percepcion de conduccion: produce predicciones de trayectoria futura del vehiculo a partir de fotogramas de camara.
- Deteccion de carriles: genera 528 valores que se reorganizan en 2 conjuntos de 4 carriles con 33 puntos cada uno, mas probabilidades por carril.
- Prediccion de estado de la via y de probabilidades de deseo de maniobra (none, turnL, turnR, lcLeft, lcRight, keepL, keepR, unk).
- Procesamiento temporal: mantiene estado recurrente entre pasos a 20 Hz, lo que permite inferencia sobre secuencias de video consecutivas.
- Ejecucion en CPU mediante onnxruntime con CPUExecutionProvider.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Despliegue de openpilot en hardware sin GPU: la variante int8-static ejecuta la inferencia en CPU a 12,4 ms por paso, por debajo del presupuesto de 50 ms de un bucle a 20 Hz, lo que permite correr la percepcion en placas de bajo consumo como Raspberry Pi o mini-PC.
- Prototipado y validacion de pipelines ADAS: usar la variante int4 (29,07 MB, similitud coseno 0,999631 respecto al base) para iterar rapidamente sobre logica de control y planificacion sin necesidad del binario FP16 completo.
- Investigacion academica en conduccion autonoma: el modelo cuantizado permite reproducir el pipeline de percepcion de openpilot en entornos de laboratorio con recursos limitados y comparar el impacto de la cuantizacion en la calidad de la trayectoria.
- Analisis offline de clips de conduccion: procesar videos grabados con la variante int8-dynamic para extraer carriles y trayectorias estimadas en herramientas de anotacion o auditoria de datos.
- Sistemas embebidos de bajo presupuesto energetico: la reduccion de tamano de 66,47 MB a 29-33 MB facilita el almacenamiento y la carga en dispositivos con memoria limitada.
- Educacion y demostraciones: el codigo de ejemplo incluido en la model card permite visualizar en tiempo real la trayectoria y los carriles predichos sobre un video, util para explicar como funciona la percepcion end-to-end en un curso de vision por computador.

## Benchmarks y rendimiento

Medido en CPU Apple Silicon M1 (CPUExecutionProvider) sobre 16 pasos consecutivos de 20 Hz de un clip de autopista, con realimentacion de estado temporal real. Modelo base: FP16 nativo, 66,47 MB, 14,3 ms/paso.

| Variante | Tamano | Compresion | Latencia (CPU) | MAE vs base | Similitud coseno |
|---|---|---|---|---|---|
| int8-dynamic | 33,20 MB | 2,00x | 23,5 ms/paso | 1,47996 | 0,977066 |
| int8-static | 33,33 MB | 1,99x | 12,4 ms/paso | 2,65150 | 0,936390 |
| int4 | 29,07 MB | 2,29x | 14,4 ms/paso | 0,21478 | 0,999631 |

El resultado mas destacable es la variante int4: es la mas pequena, la mas fiel al modelo base (MAE 0,21478, coseno 0,999631) y su latencia de 14,4 ms/paso es practicamente identica a la del FP16 (14,3 ms/paso). La int8-dynamic es la mas lenta (23,5 ms/paso) pese a su menor error que la estatica. No se han publicado resultados de benchmarks de calidad de conduccion (desvios de trayectoria en metros, tasas de error por maniobra) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en las pruebas publicadas, que se ejecutan en CPU; el modelo ocupa entre 29 y 34 MB en disco y una huella de memoria en RAM del mismo orden.
- GPU recomendadas: no se han publicado mediciones en GPU; el modelo esta pensado para CPUExecutionProvider de onnxruntime.
- Cabe en cualquier GPU consumer y en practicamente cualquier SoC moderno con al menos unos cientos de MB de RAM libre.
- Opciones de despliegue: onnxruntime (CPUExecutionProvider probado; otros execution providers de onnxruntime no documentados), con Python y OpenCV para el ejemplo de visualizacion.
- Latencia y throughput: 12,4-23,5 ms por paso en M1 CPU, equivalente a 42-80 pasos por segundo, suficiente para el bucle de 20 Hz de openpilot.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (percepcion end-to-end para conduccion autonoma cuantizada) en la documentacion proporcionada. La comparativa natural es contra el propio modelo base upstream:

| Modelo | Formato | Tamano | Latencia CPU (M1) | Fidelidad vs FP16 | Licencia |
|---|---|---|---|---|---|
| supercombo FP16 (base) | ONNX FP16 | 66,47 MB | 14,3 ms/paso | referencia | MIT (upstream) |
| supercombo int4 | ONNX int4 | 29,07 MB | 14,4 ms/paso | MAE 0,21478 / cos 0,999631 | MIT |
| supercombo int8-dynamic | ONNX int8 | 33,20 MB | 23,5 ms/paso | MAE 1,47996 / cos 0,977066 | MIT |
| supercombo int8-static | ONNX int8 QDQ | 33,33 MB | 12,4 ms/paso | MAE 2,65150 / cos 0,936390 | MIT |

## Limitaciones y advertencias

- El modelo es de percepcion para conduccion, no un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones.
- La validacion publicada se limita a 16 pasos de un unico clip de autopista en CPU M1; no hay evidencia de comportamiento en escenarios urbanos, nocturnos, con lluvia o con oclusiones.
- La variante int8-static, aunque es la mas rapida, presenta el mayor error (MAE 2,65150, coseno 0,936390); no es la opcion recomendada si prima la fidelidad.
- La variante int8-dynamic es mas lenta que el propio modelo FP16 en la medicion publicada, por lo que su utilidad se reduce al ahorro de tamano.
- No se documenta el proceso de calibracion de la variante estatica ni el conjunto de datos usado, lo que dificulta evaluar su robustez fuera de la distribucion de calibracion.
- Cualquier uso en un vehiculo real exige validacion independiente y cumplimiento de la normativa de seguridad funcional aplicable; estos artefactos no sustituyen al modelo oficial de openpilot.
- La licencia MIT del repositorio no exime de verificar la licencia y las condiciones del modelo upstream de comma.ai para uso comercial.
- No se dispone de informacion sobre sesgos del modelo upstream ni sobre su comportamiento en distintas regiones o condiciones de calzada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/raspberrie/supercombo-onnx-quantized
- Modelo base upstream (LFS): https://huggingface.co/commaai/openpilot-lfs
- Repositorio de openpilot en GitHub: https://github.com/commaai/openpilot
- Ruta del modelo upstream: openpilot/selfdrive/modeld/models/driving_supercombo.onnx (commit c162fdcc02927c17610716ef47fbd57fc9db0e10)
- Documentacion de onnxruntime: https://onnxruntime.ai/
