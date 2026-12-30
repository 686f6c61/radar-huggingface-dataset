# Xylolabs/openpilot-QCS6490

## Resumen

Xylolabs/openpilot-QCS6490 es un paquete de binarios de contexto QNN para Hexagon HTP v68, compilados a partir de los checkpoints ONNX del proyecto openpilot de commaai. Incluye 195 ficheros ONNX (168 de conduccion y 27 de monitorizacion del conductor) que se traducen en 372 binarios en dos variantes de cuantizacion, W8A16 y W8A8, cubriendo las versiones de v0.8.0 hasta Scarab, Super Leicht 2 y los 19 modelos de conduccion Chestnut. Lo publica Xylolabs (usuario de Hugging Face), como proyecto comunitario independiente no afiliado a Qualcomm.

No es un modelo de lenguaje generativo, sino un conjunto de redes de vision y politica para conduccion asistida en el hardware QCS6490 DragonWing de Qualcomm, con ejecucion via ONNX Runtime QNN. Su relevancia actual reside en que permite desplegar la pila de conduccion de openpilot sobre la NPU Hexagon de un SoC de gama media-baja sin recompilar desde cero, con latencias de milisegundos y fidelidad numericamente verificada frente a la ejecucion FP32 de referencia.

El repositorio ocupa 16,3 GB y acumula 220 descargas y 0 likes en el momento de redactar esta ficha. La licencia declarada es MIT, heredada de commaai/openpilot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales de vision y politica (checkpoints ONNX de commaai/openpilot) compiladas a binarios QNN Hexagon HTP v68 |
| Parametros totales | No disponible en numero de parametros; los binarios W8A16 oscilan entre 6,0 MB y 444,9 MB segun modelo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantizacion | W8A16 y W8A8 (pesos de 8 bits, activaciones de 16 o 8 bits) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT (heredada de commaai/openpilot); scripts de empaquetado y export QNN Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc. |
| Formato de pesos | ONNX compilado a binarios de contexto QNN (QCS6490, HTP v68); libreria onnxruntime / onnxruntime-qnn |

## Arquitectura y entrenamiento

El paquete no entrena modelos nuevos: reempaqueta y compila los checkpoints ONNX publicados por commaai/openpilot. Cada checkpoint se exporta a formatos QNN para el Hexagon Tensor Processor v68 del QCS6490, con dos variantes de cuantizacion: W8A16 (pesos a 8 bits y activaciones a 16 bits) y W8A8 (ambos a 8 bits). El total es de 195 ficheros ONNX, 168 de modelos de conduccion y 27 de monitorizacion del conductor, que generan 372 binarios.

Las redes incluyen modelos de vision (por ejemplo CD210 / POP vision, de 30,7 MB), modelos de politica (CD210 / POP policy, de 7,2 MB) y modelos de monitorizacion del conductor (Super Leicht 2, de 6,0 MB), ademas de modelos de conduccion mas grandes de la familia Chestnut (hasta 444,9 MB en W8A16). La validacion se apoya en la similitud coseno frente a la inferencia FP32 en ONNX Runtime sobre fotogramas retenidos de rutas con Kia EV6, y los tiempos se miden en una placa DragonWing con ONNX Runtime 1.32.0, onnxruntime-qnn 2.9.0 y QNN 2.53.0, en modo burst. No se documentan datos de entrenamiento ni procesos de RLHF/DPO en la informacion disponible.

## Capacidades

- Inferencia de vision para conduccion asistida: percepcion de carretera, carriles y entorno a partir de fotogramas de camara, con salidas verificadas frente a FP32 (coseno entre 0,9982 y 0,9998 en los modelos de conduccion listados).
- Inferencia de politica de conduccion: prediccion de trayectoria y control a partir de la salida del modelo de vision (CD210 / POP policy).
- Monitorizacion del conductor (driver monitoring): modelos especificos, como Super Leicht 2 (coseno 0,9954 en W8A16).
- Ejecucion en NPU Hexagon HTP v68 via onnxruntime-qnn, con cuantizacion W8A16 y W8A8.
- Compatibilidad con el proyecto openpilot y sus checkpoints ONNX desde v0.8.0 hasta Scarab y los 19 modelos Chestnut.
- Generacion de texto, tool calling, agentes, multilingue, modo de razonamiento, vision generativa o audio: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Despliegue de openpilot en hardware de bajo coste: compilar y ejecutar los binarios QNN sobre un QCS6490 DragonWing permite llevar el pilot assist a una NPU integrada con 30,7 MB (vision) y 7,2 MB (politica) en los modelos CD210 / POP, a 237 FPS y 1133 FPS respectivamente en W8A16.
- Validacion numerica de cuantizacion en produccion: comparar el coseno frente a FP32 (0,9982-0,9998) permite decidir que variante W8A16 o W8A8 usar antes de embarcar en vehiculo.
- Prototipado de ADAS en vehiculos de bajo presupuesto: modelos de conduccion de 42,7 MB con 150-160 FPS en W8A16 (6,24-6,63 ms) permiten iterar en placa sin recompilar el stack completo.
- Monitorizacion del conductor en tiempo real: Super Leicht 2 ocupa 6,0 MB y alcanza 307 FPS en W8A16 (3,26 ms) o 482,6 FPS en W8A8 (2,07 ms), adecuado para ejecutarse en paralelo con el modelo de conduccion.
- Comparacion de versiones de calcular en investigacion: el repositorio incluye todos los checkpoints desde v0.8.0 hasta Scarab, permitiendo medir deriva entre versiones; el README senala que v0.11.2 tiene un coseno de 0,8208 en W8A16 y 0,8784 en W8A8, insuficiente para uso real.
- Integracion en pipelines de agentes de codigo: el script run_openpilot_qc.py y el prompt de inicio rapido permiten a un agente descargar el repositorio, instalar onnxruntime-qnn y ejecutar 100 iteraciones de prueba sobre la placa.
- Evaluacion de rendimiento de NPU Hexagon: el repositorio documenta FPS y latencias por modelo, util para comparar configuraciones de QNN y versiones de runtime (QNN 2.53.0, onnxruntime-qnn 2.9.0).

## Benchmarks y rendimiento

Datos medidos en una placa DragonWing (QCS6490), modo burst, ONNX Runtime 1.32.0 con onnxruntime-qnn 2.9.0 y QNN 2.53.0, mediana, calibrados en rutas de comma 3X y evaluados frente a FP32 ONNX Runtime en fotogramas retenidos de Kia EV6. La columna Cos se obtiene con 12 fotogramas de comma2k19 para Springbock y se omite para Super Leicht 2.

| Modelo | Fecha | Tamano W8A16 | Velocidad W8A16 | Cos W8A16 | Velocidad W8A8 |
|---|---|---:|---:|---:|---:|
| Impala (Chestnut large) | 2026-12-17 | 444,9 MB | 10,2 FPS (98,29 ms) | 0,9995 | no disponible |
| Chestnut big (15 builds) | 2026-12 | 444,7-446,1 MB | 11,9-12,0 FPS (83,1-84,2 ms) | 0,9997-0,9998 | no disponible |
| Chestnut 26ada517 | 2026-12 | 42,7 MB | 154,8 FPS (6,46 ms) | 0,9994 | 237,8 FPS (4,21 ms) |
| Scarab (latest driving) | 2026-12-14 | 42,7 MB | 150,9 FPS (6,63 ms) | 0,9998 | 247,1 FPS (4,05 ms) |
| Springbock / Crumbly Cheddar | 2026-11-25 | 42,7 MB | 156,0 FPS (6,41 ms) | 0,9982 | 246,4 FPS (4,06 ms) |
| Smoked Cheddar | 2026-11-24 | 42,7 MB | 160,2 FPS (6,24 ms) | 0,9998 | 203,7 FPS (4,91 ms) |
| CD210 / POP (vision) | 2026-04-12 | 30,7 MB | 237,0 FPS (4,22 ms) | 0,9990 | 319,8 FPS (3,13 ms) |
| CD210 / POP (policy) | 2026-04-12 | 7,2 MB | 1133,0 FPS (0,88 ms) | 0,9997 | 1326,0 FPS (0,75 ms) |
| Super Leicht 2 (latest DM) | 2026-11-15 | 6,0 MB | 307,0 FPS (3,26 ms) | 0,9954 | 482,6 FPS (2,07 ms) |

Estado conocido: la build de conduccion v0.11.2 no es suficientemente precisa, con coseno de 0,8208 en W8A16 y 0,8784 en W8A8 frente a FP32. No hay mas resultados publicados en la informacion disponible; el fichero BENCHMARKS.md del repositorio contiene los 195 ficheros.

## Requisitos de hardware

- Plataforma objetivo: SoC Qualcomm QCS6490 con NPU Hexagon HTP v68 (placa DragonWing), segun el nombre del repositorio y las mediciones del README.
- Sistema: Linux embarcado con fastrpc 1.0.7; el README indica instalar fastrpc-dev via apt.
- Software: onnxruntime, onnxruntime-qnn 2.9.0, QNN 2.53.0, numpy y huggingface-hub; pip install onnxruntime onnxruntime-qnn numpy huggingface-hub.
- Tamano en disco: 16,3 GB para el repositorio completo; cada binario individual va desde 6,0 MB (Super Leicht 2) hasta 444,9 MB (Impala / Chestnut large).
- GPU consumer (RTX 4090, A100, H100): no disponible; estos binarios estan compilados para la NPU Hexagon del QCS6490 y no hay indicacion de ejecucion en GPU.
- Despliegue: via ONNX Runtime con el proveedor QNN; el script run_openpilot_qc.py del repositorio ejecuta la inferencia sobre la placa con --iters.
- Latencia y throughput: los valores del README van de 0,75 ms (CD210 policy W8A8, 1326 FPS) a 98,29 ms (Impala W8A16, 10,2 FPS).

## Comparativa con modelos similares

| Modelo | Naturaleza | Tamano | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/openpilot-QCS6490 | Checkpoints openpilot compilados a binarios QNN para Hexagon HTP v68 | 6,0-444,9 MB por modelo; 16,3 GB el repo | 0,75-98,29 ms segun modelo y variante | MIT | Hugging Face (220 descargas) |
| commaai/openpilot (checkpoints ONNX originales) | Modelos ONNX sin compilar para NPU | No disponible | Depende del runtime y hardware | MIT | GitHub commaai/openpilot |
| ONNX Runtime QNN de Qualcomm | Runtime de ejecucion para NPU Hexagon, no un modelo | No aplica | No aplica | No disponible | Distribucion via pip / Qualcomm |

No se han identificado en la informacion proporcionada otros paquetes comparables de binarios QNN para openpilot u otra categoria equivalente.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de proposito general: no genera texto, no admite tool calling ni agentes conversacionales.
- La build de conduccion v0.11.2 no es utilizable en produccion por su baja fidelidad numerica (coseno 0,8208 en W8A16 y 0,8784 en W8A8 respecto a FP32).
- Los binarios solo estan compilados para QCS6490 / Hexagon HTP v68; no hay informacion de compatibilidad con otras NPU de Qualcomm ni con GPU.
- El subtitulo del README menciona QCS6490 y el runner depende de fastrpc 1.0.7 y fastrpc-dev, lo que limita el entorno de ejecucion a placas con ese stack.
- El modo burst empleado en las mediciones puede no reflejar el comportamiento sostenido en produccion.
- Falta de datos de parametros totales, idiomas y conjunto de entrenamiento en la informacion disponible.
- Riesgo de sesgos: no disponible; no hay evaluacion de sesgos en la model card.
- Uso comercial: la licencia MIT lo permite, pero el proyecto se declara no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son de Qualcomm Incorporated y su uso debe respetar esas condiciones.
- En modelos como CD210 / POP y Super Leicht 2 la validacion de coseno es mas limitada (0,9954 para Super Leicht 2, sin medicion de coseno para el test de Springbock).
- Algunos textos del README (referencias a "Slowstart for humans" o "comma 3X routes") son de la documentacion original del autor y no aportan garantias tecnicas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-QC
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/openpilot-qc/
- Repositorio commaai/openpilot: https://github.com/commaai/openpilot
- Repositorio XylolabsInc/tensix-bfp-gptq (assets y referencias): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero BENCHMARKS.md en el repositorio de Hugging Face: https://huggingface.co/Xylolabs/openpilot-QC/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/openpilot-QC/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/openpilot-QC/blob/main/NOTICE
