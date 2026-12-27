# Xylolabs/openpilot-QC

## Resumen

`openpilot-QC` es un paquete de context binaries QNN compilados para el Hexagon HTP v68 de Qualcomm, orientado a ejecutar en hardware automovilistico los checkpoints ONNX estandar del proyecto `commaai/openpilot`. Lo publica Xylolabs (organizacion independiente, no afiliada a Qualcomm) y cubre 195 ficheros ONNX: 168 de conduccion y 27 de monitorizacion del conductor, correspondientes a versiones de openpilot desde `v0.8.0` hasta `Scarab`, `Super Leicht 2` y los 19 modelos de conduccion de Chestnut publicados en Hugging Face.

El valor practico esta en el despliegue en el borde: los binarios se compilan en modo `burst` con `soc_model=93` y `vtcm_mb=2`, en dos configuraciones de cuantizacion (`W8A16` y `W8A8`), y se han medido en una placa QCS6490 DragonWing real. Los modelos de conduccion `Scarab`, `Chestnut` y `Springbock` ocupan 42,7 MB en `W8A16` y alcanzan entre 150 y 160 FPS en esa placa, mientras que las variantes `Chestnut large` e `Impala` suben a 444,9 MB y bajan a unos 10-12 FPS.

Es relevante ahora porque el formato de contexto promete menos ~99,78 % frente a FP32 en los modelos pequenos (coseno 0,9994-0,9998) y permite ejecutar el stack de openpilot en un SoC ARM + NPU Hexagon sin GPU dedicada. El repositorio ocupa 16,3 GB y se distribuye con licencia MIT de commaai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes ONNX de conduccion y monitorizacion del conductor (openpilot), compiladas a contexto QNN para Hexagon HTP v68 |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `W8A16` (pesos int8, activaciones fp16) y `W8A8` (pesos y activaciones int8) |
| Idiomas soportados | No disponible (modelos no linguisticos: vision y politica de conduccion) |
| Licencia | MIT (base de commaai/openpilot; scripts de exportacion Copyright 2026 Jiyong Youn y Xylolabs Inc.) |
| Formato de pesos | Context binaries QNN (`qnn_context_binary`), ONNX de origen, I/O en float32 |
| Libreria | `onnxruntime` con `onnxruntime-qnn` |
| Plataforma objetivo | Hexagon HTP v68, `soc_model=93`, `vtcm_mb=2`, modo `burst`; medida en QCS6490 DragonWing |
| Entorno de ejecucion | ONNX Runtime 1.32.0, `onnxruntime-qnn` 2.9.0, QNN 2.53.0 |
| Tamano del repositorio | 16,3 GB (195 ONNX, 372 binarios) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado por el autor, sino de un trabajo de compilacion y empaquetado. Los checkpoints de origen son las redes ONNX de `commaai/openpilot`: modelos de vision (codificador de imagen tipo CNN/backbone compacto) y modelos de politica que consumen caracteristicas visuales y estado del vehiculo para producir trayectorias y controles, mas redes de monitorizacion del conductor. Sobre esos grafos se aplica cuantizacion post-entrenamiento a int8 en pesos (`W8A16`) y opcionalmente tambien en activaciones (`W8A8`), y despues se compilan a context binaries para el Hexagon Tensor Processor via el backend QNN de ONNX Runtime.

El proceso de calibracion usa rutas de comma 3X reales y la evaluacion se hara contra el ONNX Runtime en FP32 sobre fotogramas retenidos de un Kia EV6. La metrica reportada es el coseno de similitud entre la salida cuantizada y la salida FP32, junto con el tiempo mediano de `sess.run` en placa. El grupo de modelos con pesos duplicados se documenta en `BENCHMARKS.md`, e incluye los 15 builds de `Chestnut big`, que en `W8A16` pesan entre 444,7 y 446,1 MB con cosenos de 0,9997 a 0,9998.

## Capacidades

- Inferencia de vision de conduccion y prediccion de politica (trayectoria/control) para el stack de openpilot.
- Monitorizacion del conductor (seguimiento de rostro y atencion) mediante los 27 ONNX de DM, incluidos `Super Leicht` y `Super Leicht 2`.
- Ejecucion acelerada en NPU Hexagon HTP v68 sobre SoC Qualcomm QCS6490.
- Dos perfiles de cuantizacion seleccionables: `W8A16` (mas precision) y `W8A8` (mayor throughput).
- Entrada/salida en float32 con la API estandar de ONNX Runtime (`sess.run`), lo que simplifica la integracion con codigo existente de ORT.
- Script de arranque incluido (`run_openpilot_qc.py`) para validar la ejecucion en 100 iteraciones.
- Cobertura de versiones historicas: desde `v0.8.0` hasta `Scarab`.
- Soporte de tool calling, agentes, lenguaje natural, vision generativa, audio: no aplica; estas redes no generan texto.

## Casos de uso

- Ejecucion de openpilot en placa de bajo consumo: usar los binarios `W8A8` de `Scarab` (42,7 MB, 247,1 FPS en QCS6490) como politica de conduccion embarcada sin GPU dedicada, aprovechando que el coseno frente a FP32 es 0,9998.
- Validacion de cuantizacion en laboratorio: desplegar `W8A16` y `W8A8` del mismo modelo y comparar el coseno (0,9994-0,9998) para decidir el perfil antes de llevarlo a produccion automotriz.
- Porting a SoC Qualcomm: emplear los binarios `soc_model=93`/`vtcm_mb=2` como referencia reproducible y sustituir los ONNX base por los checkpoints propios en el mismo pipeline de compilacion QNN.
- Monitorizacion de conductor en vehiculo: usar `Super Leicht 2` (6,0 MB, 482,6 FPS en `W8A8`, coseno 0,9954) para una DM de baja latencia con presupuesto de ~2 ms por inferencia.
- Investigacion comparativa de builds: los 15 builds de `Chestnut big` y los modelos `Rebellious Hope`/`Smoked Cheddar` permiten comparar variantes de openpilot bajo el mismo perfil de cuantizacion y en el mismo hardware.
- Integracion en pruebas de regresion de CI: los scripts y benchmarks permiten fijar umbrales minimos de coseno y de latencia por modelo en pipelines de integracion continua para el stack de conduccion.
- Prototipado de soluciones de robótica o automocion con presupuesto de 2 GB de VTCM: los modelos de politica de 7,2 MB (`CD210 / POP policy`, 1326 FPS en `W8A8`) sirven para validar la viabilidad de control reactivo en tiempo real sobre NPU.

## Benchmarks y rendimiento

Mediciones sobre una placa QCS6490 DragonWing (Hexagon HTP v68, `burst`, ONNX Runtime 1.32.0 / `onnxruntime-qnn` 2.9.0 / QNN 2.53.0), con tiempo mediano de `sess.run`:

| Modelo | W8A16 (MB) | W8A16 FPS (ms) | Coseno vs FP32 | W8A8 FPS (ms) |
|---|---:|---:|---:|---:|
| Impala (Chestnut large) | 444,9 | 10,2 (98,29) | 0,9995 | - |
| Chestnut big (15 builds) | 444,7-446,1 | 11,9-12,0 (83,1-84,2) | 0,9997-0,9998 | - |
| Chestnut 26ada517 | 42,7 | 154,8 (6,46) | 0,9994 | 237,8 (4,21) |
| Scarab (driving) | 42,7 | 150,9 (6,63) | 0,9998 | 247,1 (4,05) |
| Springbock / Crumbly Cheddar | 42,7 | 156,0 (6,41) | 0,9998 | 246,4 (4,06) |
| Smoked Cheddar | 42,7 | 160,2 (6,24) | 0,9998 | 203,7 (4,91) |
| Rebellious Hope | 55,4 | 115,7 (8,64) | 0,9998 | 168,7 (5,93) |
| CD210 / POP (vision) | 30,7 | 237,0 (4,22) | 0,9990 | 319,8 (3,13) |
| CD210 / POP (policy) | 7,2 | 1133,0 (0,88) | 0,9997 | 1326,0 (0,75) |
| Super Leicht 2 (DM) | 6,0 | 307,0 (3,26) | 0,9954 | 482,6 (2,07) |
| Super Leicht (DM) | 6,0 | 288,6 (3,46) | 0,9971 | 488,7 (2,05) |

Aviso conocido: el build de conduccion `v0.11.2` no es suficientemente preciso (coseno 0,8208 en `W8A16` y 0,8784 en `W8A8` sobre fotogramas retenidos de Kia EV6) y el autor desaconseja su uso. El detalle completo de los 195 ficheros, grupos de pesos duplicados y puntuaciones en silicio esta en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM/VRAM equivalente: no aplica GPU; el modelo usa la memoria de la NPU Hexagon (VTCM configurada en 2 MB). El consumo de memoria del dispositivo depende del tamano del binario (6 MB para DM, 42,7 MB para los driving compactos, 445 MB para `Chestnut big`/`Impala`).
- Plataforma recomendada: Qualcomm QCS6490 DragonWing con Hexagon HTP v68 (`soc_model=93`). No hay datos publicados para otros SoC.
- Cabe en hardware de bajo consumo: si, los binarios de 6-55 MB se ejecutan en un SoC movil/automocion; los de 445 MB tambien caben pero con throughput bajo (11,9-12,0 FPS).
- Opciones de despliegue: ONNX Runtime con el execution provider `onnxruntime-qnn` (`pip install onnxruntime onnxruntime-qnn numpy huggingface-hub`), mas el script `run_openpilot_qc.py` incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,75 ms (1326 FPS) para la policy de `CD210 / POP` en `W8A8`, 4,05 ms (247,1 FPS) para `Scarab`, 98,29 ms (10,2 FPS) para `Impala`, con I/O en float32.

## Comparativa con modelos similares

No se han publicado comparativas con otros repositorios de context binaries QNN en la informacion disponible. La comparativa interna entre variantes se recoge en la tabla de benchmarks. Como referencia de misma categoria y mismo origen, se puede comparar con los ONNX originales de `commaai/openpilot` en FP32, para los que este repositorio reporta cosenos de 0,9990-0,9998 en la mayoria de modelos.

| Modelo | Formato | Tamano | Coseno vs FP32 | Throughput en QCS6490 | Licencia |
|---|---|---|---|---|---|
| openpilot-QC (`Scarab`, W8A8) | Context binary QNN | 42,7 MB | 0,9998 | 247,1 FPS | MIT |
| openpilot ONNX (`Scarab`, FP32) | ONNX | No disponible | 1,0 (referencia) | No disponible en QCS6490 | MIT |
| openpilot-QC (`Super Leicht 2`, W8A8) | Context binary QNN | 6,0 MB | 0,9954 | 482,6 FPS | MIT |

## Limitaciones y advertencias

- El build de conduccion `v0.11.2` esta documentado como no apto: coseno de 0,8208 (`W8A16`) y 0,8784 (`W8A8`) frente a FP32, lo que implica degeneracion critica para la conduccion.
- La cuantizacion `W8A8` reduce masa la precision que `W8A16` en los modelos DM (`Super Leicht 2` baja a 0,9954) y debe validarse por modelo.
- Solo hay mediciones publicadas en una placa QCS6490 DragonWing; no hay datos de rendimiento para otros SoC ni para otros entornos de ejecucion.
- El tamaño del repositorio (16,3 GB) y 372 binarios hacen costosa la descarga y el almacenamiento en sistemas embarcados.
- Licencia MIT del codigo base de commaai/openpilot, con copyright de los scripts de empaquetado y exportacion para Jiyong Youn y Xylolabs Inc.; revisar la `NOTICE` antes de redistribuir.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; `Qualcomm`, `Dragonwing` y `Hexagon` son marcas registradas de Qualcomm.
- No hay informacion sobre sesgos, idiomas, contexto o alucinacion porque no son modelos generativos.
- Los datos de rendimiento en el repositorio son auto-reportados por el autor; conviene reproducirlos antes de asumirlos en un entorno de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-QC
- `BENCHMARKS.md` (dentro del repositorio): https://huggingface.co/Xylolabs/openpilot-QC/blob/main/BENCHMARKS.md
- `LICENSE`: https://huggingface.co/Xylolabs/openpilot-QC/blob/main/LICENSE
- `NOTICE`: https://huggingface.co/Xylolabs/openpilot-QC/blob/main/NOTICE
- `run_openpilot_qc.py`: https://huggingface.co/Xylolabs/openpilot-QC/blob/main/run_openpilot_qc.py
- Repositorio relacionado de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- openpilot (commaai): https://github.com/commaai/openpilot
