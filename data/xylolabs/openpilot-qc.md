# Xylolabs/openpilot-QC

## Resumen

openpilot-QC es un repositorio de modelos compilados para la NPU Hexagon HTP v68 de Qualcomm, derivados de los checkpoints ONNX de `commaai/openpilot`. Lo publica Xylolabs y contiene 195 archivos ONNX (168 de conduccion y 27 de monitorizacion del conductor) que generan 372 binarios de contexto QNN en cuantizacion W8A16 y W8A8. No es un modelo de lenguaje: son redes de percepcion y politica para asistencia a la conduccion, empaquetadas para ejecutarse con ONNX Runtime QNN en placas con SoC Qualcomm como el QCS6490 DragonWing.

El valor practico del repositorio es que evita al desarrollador el paso de compilar los checkpoints de openpilot a binarios QNN para Hexagon: cubre desde openpilot v0.8.0 hasta Scarab, Super Leicht 2 y los 19 modelos de conduccion de la familia Chestnut. Incluye un script de ejecucion (`run_openpilot_qc.py`) y mediciones de latencia y fidelidad frente a FP32 sobre tramas del Kia EV6.

Es relevante ahora porque permite desplegar la percepcion de openpilot sobre hardware Qualcomm de bajo consumo con latencias de milisegundos (hasta 247 FPS en W8A8 para Scarab y mas de 1000 FPS en la rama de politica de CD210), con licencia MIT heredada de openpilot. El repositorio ocupa 16,3 GB y registra 220 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de openpilot exportadas a ONNX y compiladas a QNN Hexagon HTP v68 (context binaries); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | W8A16 y W8A8 |
| Idiomas soportados | no disponible |
| Licencia | MIT (de commaai/openpilot) |
| Formato de pesos | ONNX y binarios de contexto QNN para Hexagon HTP v68 |

## Arquitectura y entrenamiento

El repositorio no contiene pesos entrenados por Xylolabs: reempaqueta los checkpoints ONNX publicados en `commaai/openpilot` y los compila a binarios de contexto QNN para la NPU Hexagon HTP v68 mediante el backend `onnxruntime-qnn`. Las variantes disponibles son W8A16 (pesos de 8 bits, activaciones de 16 bits) y W8A8 (pesos y activaciones de 8 bits). Los modelos se dividen funcionalmente en redes de conduccion (168 archivos) y redes de monitorizacion del conductor (27 archivos).

La model card no describe la arquitectura interna, la composicion del dataset ni el proceso de entrenamiento de los modelos originales. Las mediciones publicadas se hicieron en una placa QCS6490 DragonWing con ONNX Runtime 1.32.0, `onnxruntime-qnn` 2.9.0 y QNN 2.53.0, calibradas con rutas de comma 3X y evaluadas sobre tramas retenidas del Kia EV6 comparando contra FP32 en ONNX Runtime. El script de prueba evalua Springbock sobre 12 tramas de comma2k19 mediante similitud coseno.

## Capacidades

- Percepcion de conduccion: procesamiento de vision para los modelos de conduccion de openpilot (Scarab, Springbock, Crumbly Cheddar, Smoked Cheddar, Chestnut, Impala).
- Politica de conduccion: modelos de politica como la rama policy de CD210/POP, con latencias sub-milisegundo.
- Monitorizacion del conductor: 27 archivos dedicados, incluido Super Leicht 2.
- Cobertura historica: checkpoints desde openpilot v0.8.0 hasta Scarab, Super Leicht 2 y los 19 modelos Chestnut.
- Ejecucion en NPU Hexagon HTP v68 via ONNX Runtime QNN, con dos niveles de cuantizacion (W8A16 y W8A8).
- Generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes y capacidades multilingues: no aplica, no es un modelo de lenguaje.

## Casos de uso

- Despliegue de openpilot en hardware Qualcomm: uso directo de los binarios QNN en una placa con QCS6490 DragonWing para ejecutar la percepcion sin recompilar los ONNX, con el script `run_openpilot_qc.py` como punto de partida.
- Benchmark de latencia en NPU: medir FPS y tiempo por inferencia de cada checkpoint con `--iters`, util para decidir que version de modelo cabe en el presupuesto de tiempo del bucle de control.
- Seleccion de modelo por fidelidad: comparar la similitud coseno frente a FP32 (0,9954-0,9998 en los modelos listados) para elegir entre W8A16 y W8A8 segun el margen de precision aceptable.
- Integracion en pipelines de conduccion asistida: sustituir la ejecucion CPU por la NPU Hexagon en prototipos de asistencia a la conduccion basados en openpilot, con latencias de 0,75-98,29 ms segun el modelo.
- Monitorizacion del conductor en vehiculo: usar Super Leicht 2 (6,0 MB, 307 FPS en W8A16 y 482,6 FPS en W8A8) para tareas de atencion del conductor con huella minima de memoria.
- Investigacion comparativa de cuantizacion: usar los pares W8A16/W8A8 para estudiar la perdida de fidelidad de la cuantizacion de activaciones en una NPU real (por ejemplo, Scarab pasa de 0,9998 a 0,9998 en coseno, mientras Smoked Cheddar baja de 0,9998 en W8A16).
- Validacion en banco de pruebas: reproducir la evaluacion con tramas de comma2k19 para comparar modelos antes de flashear una placa.

## Benchmarks y rendimiento

Mediciones en una placa QCS6490 DragonWing (ejecucion `burst`, ONNX Runtime 1.32.0 con `onnxruntime-qnn` 2.9.0 y QNN 2.53.0), tiempo mediano, calibradas en rutas de comma 3X y puntuadas contra FP32 ONNX Runtime sobre tramas retenidas del Kia EV6.

| Modelo | Fecha | Tamano W8A16 | Velocidad W8A16 | Coseno W8A16 | Velocidad W8A8 |
|---|---|---:|---:|---:|---:|
| Impala (Chestnut large) | 2026-12-17 | 444,9 MB | 10,2 FPS (98,29 ms) | 0,9995 | no disponible |
| Chestnut big (15 builds) | 2026-12 | 444,7-446,1 MB | 11,9-12,0 FPS (83,1-84,2 ms) | 0,9997-0,9998 | no disponible |
| Chestnut 26ada517 | 2026-12 | 42,7 MB | 154,8 FPS (6,46 ms) | 0,9994 | 237,8 FPS (4,21 ms) |
| Scarab (ultimo de conduccion) | 2026-12-14 | 42,7 MB | 150,9 FPS (6,63 ms) | 0,9998 | 247,1 FPS (4,05 ms) |
| Springbock / Crumbly Cheddar | 2026-11-25 | 42,7 MB | 156,0 FPS (6,41 ms) | 0,9982 | 246,4 FPS (4,06 ms) |
| Smoked Cheddar | 2026-11-24 | 42,7 MB | 160,2 FPS (6,24 ms) | 0,9998 | 203,7 FPS (4,91 ms) |
| CD210 / POP (vision) | 2026-04-12 | 30,7 MB | 237,0 FPS (4,22 ms) | 0,9990 | 319,8 FPS (3,13 ms) |
| CD210 / POP (policy) | 2026-04-12 | 7,2 MB | 1133,0 FPS (0,88 ms) | 0,9997 | 1326,0 FPS (0,75 ms) |
| Super Leicht 2 (ultimo DM) | 2026-11-15 | 6,0 MB | 307,0 FPS (3,26 ms) | 0,9954 | 482,6 FPS (2,07 ms) |

Resultados de benchmarks para los 195 archivos: disponibles en `BENCHMARKS.md` del repositorio. No se publican metricas de tareas de conduccion (MSE de trayectoria, etc.) en la informacion proporcionada.

## Requisitos de hardware

- NPU objetivo: Hexagon HTP v68 de Qualcomm, probada en una placa QCS6490 DragonWing.
- VRAM: no aplica; los modelos suman desde 6,0 MB (Super Leicht 2) hasta 446,1 MB (Chestnut big) en representacion W8A16. El repositorio completo ocupa 16,3 GB en disco.
- GPU recomendadas: no disponible; el despliegue esta orientado a NPU Qualcomm, no a GPU de escritorio.
- Compatibilidad con GPU de consumo: no disponible, el formato de destino son binarios de contexto QNN para Hexagon.
- Opciones de despliegue: ONNX Runtime con el backend `onnxruntime-qnn` (version 2.9.0 / QNN 2.53.0 en las mediciones), libreria `onnxruntime-qnn`, y en placa `fastrpc` 1.0.7 con `sudo apt install fastrpc-dev`.
- Latencia y throughput: desde 1326 FPS (0,75 ms) para la rama de politica de CD210 hasta 10,2 FPS (98,29 ms) para Impala en W8A16; los modelos de conduccion de tamano 42,7 MB se sitúan entre 150 y 247 FPS.
- Reinicio ante fallo: el runner se detiene si la NPU rechaza un archivo de pesos (el runner anterior podia bloquear la placa).

## Comparativa con modelos similares

| Aspecto | openpilot-QC (Xylolabs) | Checkpoints ONNX de commaai/openpilot | Modelos de conduccion propietarios |
|---|---|---|---|
| Formato | Binarios QNN Hexagon HTP v68 + ONNX | ONNX | no disponible |
| Cuantizacion | W8A16 y W8A8 | no disponible (se compilan externamente) | no disponible |
| Hardware objetivo | NPU Qualcomm (QCS6490 DragonWing) | CPU/GPU y NPU tras compilar | no disponible |
| Licencia | MIT | MIT | propietaria |
| Rendimiento publicado | FPS y coseno frente a FP32 por modelo | no disponible | no disponible |
| Cobertura de versiones | v0.8.0 hasta Scarab y Schestnut | segun la rama del repositorio | no disponible |

No se dispone de comparativas frente a otros repositorios de binarios QNN para openpilot en la informacion proporcionada.

## Limitaciones y advertencias

- La build de conduccion v0.11.2 no es lo bastante precisa para usarse: coseno frente a FP32 de 0,8208 en W8A16 y 0,8784 en W8A8.
- No es un modelo de lenguaje ni de proposito general: las filas de parametros, contexto e idiomas no aplican y no hay datos publicados.
- Las mediciones de tramas de prueba no se pueden compartir; la tabla principal se calibro en rutas de comma 3X y se puntuo sobre tramas retenidas del Kia EV6, por lo que la fidelidad fuera de ese dominio no esta caracterizada.
- La prueba con tramas de comma2k19 solo se ejecuta para Springbock y se omite en Super Leicht 2.
- Licencia MIT heredada de commaai/openpilot; el empaquetado y los scripts de exportacion QNN tienen copyright de Jiyong Youn (hletrd) y Xylolabs Inc., segun el archivo NOTICE.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El uso de estos modelos en conduccion real exige cumplir las advertencias de seguridad del proyecto openpilot; los datos de fidelidad coseno no garantizan el comportamiento en carretera.
- El repositorio ocupa 16,3 GB, lo que exige espacio en disco y ancho de banda de descarga considerables antes de probar un solo modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/openpilot-QC
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/openpilot-qc/
- Repositorio openpilot: https://github.com/commaai/openpilot
- Repositorio de scripts y assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Resultados completos por archivo: BENCHMARKS.md en el repositorio del modelo
- Licencia: LICENSE en el repositorio del modelo (MIT) y NOTICE
- FastRPC en placa: paquete `fastrpc-dev` (version 1.0.7 probada)
