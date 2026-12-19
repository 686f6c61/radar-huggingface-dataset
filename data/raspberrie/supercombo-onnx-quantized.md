# raspberrie/supercombo-onnx-quantized

## Resumen

`supercombo-onnx-quantized` es un paquete de variantes cuantizadas del modelo `driving_supercombo.onnx` de openpilot, el sistema de conduccion asistida de codigo abierto desarrollado por comma.ai. El modelo original es una red neuronal de vision en formato ONNX nativo FP16 (opset 20) que procesa fotogramas de camara a 20 Hz y produce predicciones de trayectoria, cinematica de vehiculos precedentes y probabilidades de frenado de emergencia. Este repositorio, publicado por el usuario `raspberrie`, ofrece tres variantes comprimidas (int4, int8-dynamic e int8-static) derivadas del build del 25 de noviembre de 2026 (commit `c162fdcc`).

La relevancia de este paquete radica en que openpilot se ejecuta historicamente sobre hardware embebido de recursos limitados (por ejemplo, dispositivos comma three), por lo que reducir el tamano del modelo de 66,47 MB a 29,07 MB (int4) o 33,2 MB (int8) manteniendo una similitud coseno superior a 0,93 frente al modelo base tiene implicaciones directas en despliegue en dispositivos de borde. El modelo no es un LLM ni un modelo generativo de texto: es un modelo de percepcion y planificacion para conduccion autonoma, por lo que las secciones de esta ficha se adaptan a esa categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de vision para conduccion autonoma (detalles internos de capas no disponibles) |
| Parametros totales | No disponible (tamano del modelo base FP16: 69.699.272 bytes / 66,47 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision por fotograma con estado temporal; procesa pasos a 20 Hz) |
| Tipos de cuantizacion | INT4 (MatMulNBitsQuantizer, bits=4, block_size=32, simetrico), INT8 dinamico (QInt8), INT8 estatico (QDQ, QUInt8/QInt8) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 20 en el modelo base) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | commaai/openpilot-lfs (driving_supercombo.onnx) |
| Libreria | onnx / onnxruntime |

## Arquitectura y entrenamiento

El modelo base `driving_supercombo.onnx` procede del repositorio `commaai/openpilot-lfs` (ruta `openpilot/selfdrive/modeld/models/driving_supercombo.onnx`), en el commit `c162fdcc02927c17610716ef47fbd57fc9db0e10` (denominado "Crumbly Cheddar Model (#39451)"), con SHA-256 `962396e7909556af6a9c7bfb7ad6db01a8d2c8da0760379eb71efda004cb3548`. Se distribuye en formato ONNX nativo FP16 con opset 20 y un tamano de 69.699.272 bytes. No se dispone de informacion detallada sobre la arquitectura interna (tipo de backbone, numero de capas, atencion o convoluciones) ni sobre el dataset de entrenamiento, el numero de tokens o si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

El trabajo de cuantizacion realizado en este repositorio incluye dos innovaciones tecnicas documentadas por el autor. Primero, para las variantes INT8 sobre el ONNX FP16 nativo, se promocionan los inicializadores y casts internos de float16 a float32 antes de aplicar `quantize_dynamic` o `quantize_static`, evitando nodos invalidos `DynamicQuantizeLinear(tensor(float16))` y manteniendo intactos los tipos de E/S externos uint8/float32. Segundo, para la variante INT4, se convierten las capas `Gemm` de peso constante (22,54 MB) a `MatMul + Add`, lo que permite que `MatMulNBitsQuantizer` comprima tanto capas `MatMul` como `Gemm` lineales, alcanzando 29,07 MB (2,29x mas pequeno que el modelo original). El modelo procesa pasos consecutivos a 20 Hz con retroalimentacion de estado temporal real.

## Capacidades

- Percepcion visual para conduccion: procesa fotogramas de camara y produce predicciones de trayectoria y cinematica de vehiculos precedentes.
- Prediccion de cinematica del vehiculo lider (lead kinematics) a partir de la secuencia de video.
- Estimacion de probabilidades de frenado de emergencia (`HARD_BRAKE_*`), utilizadas aguas arriba para Forward Collision Warning (FCW).
- Procesamiento temporal: mantiene estado entre pasos consecutivos a 20 Hz, lo que permite razonamiento sobre la evolucion de la escena.
- Inferencia en CPU mediante ONNX Runtime (`CPUExecutionProvider`), sin requerir GPU.
- No soporta generacion de texto, tool calling, agentes, capacidades multilingues ni modos de razonamiento tipo thinking; no es un modelo de lenguaje.

## Casos de uso

- Sistemas avanzados de asistencia a la conduccion (ADAS) en vehiculos: el modelo puede integrarse en pipelines de percepcion para generar predicciones de trayectoria y avisos de colision frontal (FCW) a partir de video de camara a 20 Hz, aprovechando su bajo coste computacional (12,4-23,5 ms por paso en CPU Apple M1).
- Despliegue en hardware embebido de recursos limitados: la variante int4 (29,07 MB) reduce el tamano un 2,29x respecto al modelo base, lo que facilita su inclusion en dispositivos de borde con memoria y almacenamiento restringidos, como placas ARM o dispositivos tipo comma three.
- Prototipado e investigacion en conduccion autonoma: investigadores pueden ejecutar el modelo en CPU sin GPU dedicada usando `onnxruntime`, `numpy` y `opencv-python`, y comparar variantes de cuantizacion con el script `run_overlay.py` sobre clips de video de conduccion.
- Validacion de pipelines de cuantizacion: el repositorio sirve como referencia tecnica para cuantizar modelos ONNX FP16 con `MatMulNBitsQuantizer` y `quantize_static`/`quantize_dynamic`, incluyendo las correcciones necesarias para evitar nodos invalidos sobre float16.
- Analisis offline de grabaciones de conduccion: el script `run_overlay.py` permite procesar videos grabados y generar overlays visuales con las predicciones del modelo, util para auditoria y depuracion de comportamiento.
- Integracion en sistemas de simulacion o reejecucion (replay): al mantener estado temporal real entre pasos, el modelo puede alimentarse con secuencias de video sinteticas o grabadas para evaluar su respuesta ante escenarios de trafico.
- Evaluacion comparativa de variantes: las metricas MAE y similitud coseno frente al modelo base permiten seleccionar la variante adecuada segun el compromiso entre tamano, latencia y fidelidad (por ejemplo, int4 con similitud 0,999631 y 14,4 ms/paso frente a int8-static con 0,936390 y 12,4 ms/paso).

## Benchmarks y rendimiento

Mediciones realizadas en CPU Apple M1 (`CPUExecutionProvider`) sobre 16 pasos consecutivos a 20 Hz de un clip de autopista, con retroalimentacion de estado temporal real. Modelo base: FP16 nativo, 66,47 MB, 14,3 ms/paso.

| Variante | Metodo | Tamano | Compresion vs base | Latencia (CPU) | MAE vs base | Similitud coseno |
|---|---|---|---|---|---|---|
| int4 | MatMulNBitsQuantizer (bits=4, block_size=32, simetrico) | 29,07 MB | 2,29x | 14,4 ms/paso | 0,21478 | 0,999631 |
| int8-dynamic | quantize_dynamic (QInt8) | 33,20 MB | 2,00x | 23,5 ms/paso | 1,47996 | 0,977066 |
| int8-static | quantize_static QDQ (QUInt8/QInt8) | 33,33 MB | 1,99x | 12,4 ms/paso | 2,65150 | 0,936390 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para ejecucion en CPU mediante ONNX Runtime, sin requerir GPU.
- GPU recomendadas: no disponibles; las mediciones publicadas usan `CPUExecutionProvider` en Apple M1.
- Cabe en consumer GPU: si, aunque no es el objetivo principal; el modelo (29-33 MB cuantizado) es lo suficientemente pequeno para cualquier GPU consumer, pero la inferencia documentada es en CPU.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`), con dependencias `numpy` y `opencv-python`; el script `run_overlay.py` permite ejecutar inferencia sobre video.
- Latencia y throughput estimados: 12,4-23,5 ms por paso en CPU Apple M1 segun la variante, lo que cumple con el requisito de 20 Hz (50 ms por paso) con margen suficiente.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| supercombo-onnx-quantized (int4) | 29,07 MB | No aplica (vision temporal a 20 Hz) | Similitud coseno 0,999631 vs base; 14,4 ms/paso en CPU M1 | MIT | Hugging Face |
| supercombo-onnx-quantized (int8-static) | 33,33 MB | No aplica | Similitud coseno 0,936390 vs base; 12,4 ms/paso en CPU M1 | MIT | Hugging Face |
| driving_supercombo.onnx (base FP16) | 66,47 MB | No aplica | Referencia; 14,3 ms/paso en CPU M1 | MIT | commaai/openpilot-lfs |

No se dispone de informacion sobre otros modelos comparables de conduccion autonoma en la informacion proporcionada; los unicos puntos de comparacion disponibles son las variantes del propio repositorio y el modelo base upstream.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues; cualquier uso fuera de percepcion y planificacion para conduccion no esta respaldado por la documentacion.
- Riesgo de alucinacion en el sentido de predicciones erroneas: las metricas MAE frente al modelo base muestran degradacion en las variantes cuantizadas (0,21478 en int4, 1,47996 en int8-dynamic, 2,65150 en int8-static), por lo que la fidelidad numerica no es identica al modelo original.
- Aviso de seguridad del autor: el modelo emite predicciones de cinematica del vehiculo lider y probabilidades `HARD_BRAKE_*` usadas para Forward Collision Warning (FCW); la frenada de emergencia (AEB) sigue siendo responsabilidad de los sistemas ADAS de serie del vehiculo, fuera de este modelo.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion y sin garantia; el modelo deriva de commaai/openpilot (MIT).
- Dependencia de la version upstream: el modelo se basa en un build concreto (commit `c162fdcc`, 25 de noviembre de 2026); cambios en openpilot pueden invalidar la compatibilidad de las predicciones o del pipeline.
- Sin datos de idiomas, sesgos o composicion del dataset de entrenamiento: no disponibles en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion comunitaria ni de uso en produccion.
- Las mediciones de latencia son especificas de CPU Apple M1; el rendimiento en otras plataformas (ARM embebido, x86, GPU) no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/raspberrie/supercombo-onnx-quantized
- Modelo base en Hugging Face: https://huggingface.co/commaai/openpilot-lfs
- Repositorio openpilot: https://github.com/commaai/openpilot
- Commit upstream: c162fdcc02927c17610716ef47fbd57fc9db0e10 ("Crumbly Cheddar Model (#39451)")
- Script de ejemplo: `run_overlay.py` (incluido en el repositorio del modelo)
