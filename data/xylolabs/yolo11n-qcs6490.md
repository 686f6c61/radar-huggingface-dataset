# Xylolabs/YOLO11n-QCS6490

## Resumen

YOLO11n-QCS6490 es un paquete de binarios de contexto QNN precompilados para el acelerador Hexagon HTP v68 de Qualcomm, que ejecutan el modelo de deteccion de objetos Ultralytics YOLO11n (80 clases COCO) sobre el SoC QCS6490. Lo publica Xylolabs y se distribuye a traves de Hugging Face con la libreria onnxruntime, en dos variantes de cuantizacion: W8A8 y W8A16, ambas con pesos QInt8 simetricos por canal.

El modelo resuelve un problema muy concreto de despliegue en el borde: llevar la inferencia de YOLO11n al NPU Hexagon sin recurrir a la CPU, con `session.disable_cpu_ep_fallback=1` y ONNX Runtime QNN. La relevancia actual radica en que ofrece cifras medidas sobre hardware real (Radxa Dragon Q6A con QCS6490 y 12 GB de RAM): 68,72 FPS y 14,552 ms de latencia mediana en la variante W8A8, con una similitud coseno de 0,999032 frente a FP32 y un consumo de memoria del host de 141,8 MB.

Se trata de un artefacto de despliegue, no de un modelo entrenado desde cero: el autor ha calibrado, cuantizado, compilado y empaquetado los binarios a partir del YOLO11n original de Ultralytics. La licencia heredada es AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de deteccion de objetos de una etapa basada en CNN (Ultralytics YOLO11n), compilada como binario de contexto QNN para Hexagon HTP v68 |
| Parametros totales | No disponible (variante "n" de YOLO11; el repo no publica el recuento) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen `[1, 3, 640, 640]`) |
| Tipos de cuantizacion | W8A8 y W8A16, con pesos QInt8 simetricos por canal |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Binarios de contexto QNN (`.bin`) para Hexagon HTP v68; ejecucion via ONNX Runtime QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`) |

## Arquitectura y entrenamiento

El artefacto empaqueta YOLO11n, el modelo nano de la familia YOLO11 de Ultralytics, entrenado sobre el conjunto COCO de 80 clases para deteccion de objetos. La arquitectura subyacente es una red convolucional de una etapa con extraccion de caracteristicas multi-escala y cabezas de prediccion; el paquete no documenta cambios en la arquitectura original, solo el proceso de compilacion para el acelerador.

El flujo de produccion descrito por el autor consiste en calibracion, cuantizacion a QInt8 simetrico por canal y compilacion a binarios de contexto QNN para HTP v68. Se ofrecen dos variantes: W8A8 (pesos y activaciones en 8 bits), orientada a maxima velocidad, y W8A16 (pesos en 8 bits y activaciones en 16 bits), orientada a mayor fidelidad numerica. Ambas se ejecutan al 100 % en el NPU Hexagon, sin fallback a CPU. No se documentan datos de entrenamiento propios, proceso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de la propia cuantizacion y compilacion para QNN.

## Capacidades

- Deteccion de objetos en imagenes con las 80 clases del conjunto COCO.
- Inferencia completamente en NPU Hexagon HTP v68, sin ejecucion en CPU.
- Dos perfiles de precision intercambiables: W8A8 (mayor rendimiento) y W8A16 (mayor fidelidad).
- Entrada de imagen fija de `[1, 3, 640, 640]`.
- Ejecucion mediante ONNX Runtime con el proveedor de ejecucion QNN.
- Paridad verificada en las tres cabezas de deteccion frente al modelo FP32 de referencia.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue: es exclusivamente un modelo de vision.

## Casos de uso

- Deteccion de personas y objetos en camaras de vigilancia urbana: el modelo procesa fotogramas de 640x640 a 68,72 FPS en W8A8 sobre el QCS6490, suficiente para analitica de video en tiempo real en dispositivos de borde sin GPU dedicada.
- Robotica movil y drones ligeros: al ejecutarse integramente en el NPU Hexagon con 141,8 MB de RSS en el host, deja la CPU libre para el control de navegacion y planificacion de trayectorias.
- Inspeccion industrial en linea de produccion: la latencia mediana de 14,552 ms en W8A8 permite detectar defectos en piezas sobre cinta transportadora a velocidad de fabrica.
- Sistemas de conteo y aforo en comercio minorista: la ventana de inferencia rapida y el bajo consumo de memoria facilitan el despliegue en terminales empotradas con SoC QCS6490.
- Vehiculos autonomos de baja velocidad o AGV en almacenes: la deteccion de obstaculos y personas con paridad verificada en las tres cabezas frente a FP32 reduce el riesgo de falsos negativos por cuantizacion.
- Prototipado de vision en el borde con ONNX Runtime: el script `run_edge_vision_qcs6490.py` y el manifiesto incluidos permiten validar el rendimiento del NPU antes de integrar el modelo en una aplicacion final.
- Comparativa de rendimiento entre aceleradores NPU: el repositorio de benchmarks cruzados de Xylolabs permite contrastar estas cifras con las de otros SoC, util para decisiones de seleccion de hardware.

## Benchmarks y rendimiento

Mediciones del autor sobre Radxa Dragon Q6A (Qualcomm QCS6490, Hexagon HTP v68, 12 GB de RAM, Radxa OS R2, kernel `6.18.2-3-qcom`, QNN en modo `burst`, 2026-12-14, entrada `[1, 3, 640, 640]`):

| Precision | Binario | FPS (single) | Latencia mediana | Coseno vs FP32 | Paridad | RSS del host | Temp. pico |
|---|---:|---:|---:|---:|---|---:|---:|
| W8A8 | 3,39 MB | 68,72 | 14,552 ms | 0,999032 | 3 cabezas con paridad | 141,8 MB | 56,3 °C |
| W8A16 | 3,60 MB | 35,94 | 27,824 ms | 0,999729 | 3 cabezas con paridad | 141,6 MB | 58,3 °C |

No se han publicado resultados de benchmarks adicionales (mAP sobre COCO, comparativas con otras variantes de YOLO) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 con NPU Hexagon HTP v68. No es un modelo portable a GPU de escritorio ni a CPU generica en su formato actual, ya que los binarios de contexto QNN estan compilados para ese acelerador concreto.
- Memoria: 141,8 MB de RSS en el host durante la inferencia (W8A8) y 141,6 MB (W8A16); el dispositivo de referencia dispone de 12 GB de RAM.
- Tamano de los binarios: 3,39 MB (W8A8) y 3,60 MB (W8A16).
- No cabe en GPU consumer convencionales porque no se distribuye en formato GGUF, safetensors ni ONNX estandar; requiere el runtime QNN y el HTP v68.
- Despliegue: ONNX Runtime 1.27.0 con `onnxruntime-qnn` 2.9.0, con `session.disable_cpu_ep_fallback=1` para forzar la ejecucion integra en NPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 14,552 ms / 68,72 FPS en W8A8 y 27,824 ms / 35,94 FPS en W8A16, en modo `burst` de QNN.
- Temperatura pico observada: 56,3 °C (W8A8) y 58,3 °C (W8A16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11n-QCS6490 (W8A8) | No disponible (YOLO11n) | Imagen 640x640 | 68,72 FPS en HTP v68 | AGPL-3.0 | Hugging Face, binarios QNN |
| YOLO11n-QCS6490 (W8A16) | No disponible (YOLO11n) | Imagen 640x640 | 35,94 FPS en HTP v68 | AGPL-3.0 | Hugging Face, binarios QNN |
| Ultralytics YOLO11n (FP32, referencia) | No disponible | Imagen 640x640 | No disponible en esta informacion | AGPL-3.0 | GitHub de Ultralytics |
| Otras variantes de YOLO11 (s, m, l, x) | No disponible | Imagen 640x640 | No disponible en esta informacion | AGPL-3.0 | GitHub de Ultralytics |

No se dispone de datos de rendimiento de modelos comparables ejecutados sobre el mismo QCS6490 en la informacion proporcionada; el repositorio de benchmarks cruzados de Xylolabs se cita como fuente externa pero sus cifras no estan incluidas aqui.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos distribuidos puede obligar a liberar el codigo fuente de la aplicacion que lo integra; conviene revisar las implicaciones legales antes de adoptarlo en produccion.
- El modelo solo detecta las 80 clases de COCO; no cubre clases personalizadas ni dominios especializados sin reentrenamiento previo.
- La cuantizacion W8A8, aunque mantiene una similitud coseno de 0,999032 frente a FP32, puede degradar la precision en objetos pequenos o con bajo contraste; W8A16 ofrece mayor fidelidad (0,999729) a costa de aproximadamente la mitad de rendimiento.
- Los binarios estan compilados especificamente para Hexagon HTP v68 en QCS6490; no son reutilizables en otros NPU de Qualcomm sin recompilacion.
- El artefacto no incluye evaluacion de sesgos, robustez frente a condiciones adversas de iluminacion ni analisis de falsos positivos y falsos negativos sobre COCO.
- La fecha de creacion del repositorio es 2026-12-14 y las mediciones son de la misma fecha; no hay historial de versiones ni validacion independiente de las cifras.
- No se documenta el proceso de calibracion ni el conjunto de datos empleado para la cuantizacion, lo que dificulta evaluar la representatividad de la paridad reportada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/YOLO11n-QCS6490
- Repositorio de benchmarks cruzados de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Repositorio de assets y utilidades de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del modelo: BENCHMARKS.md (referenciado en la model card del repositorio)
- Manifiesto: MANIFEST (referenciado en la model card del repositorio)
- Licencia: LICENSE (AGPL-3.0, incluida en el repositorio)
- Aviso legal: NOTICE (incluido en el repositorio)
