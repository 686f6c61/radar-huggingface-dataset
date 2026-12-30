# Xylolabs/openpilot-driver-monitoring-Tenstorrent-Tensix

## Resumen

`Xylolabs/openpilot-driver-monitoring-Tenstorrent-Tensix` es un paquete de ports optimizados para el acelerador Tensix de Tenstorrent de los 26 checkpoints activos del modelo de monitorizacion de conductor de `commaai/openpilot` (desde `v0.8.2` hasta `Super Leicht 2`, cerrado el 2026-11-16). Lo publica Xylolabs, un proyecto comunitario independiente sin afiliacion con Tenstorrent, y convierte el modelo original de openpilot a un formato `bf16x2` ejecutable con la libreria `ttnn` sobre un chip Blackhole.

El modelo no es un LLM generativo: es una red de vision de ~25 millones de parametros (~24,97 MB en pesos `bf16x2`) que produce 553 valores de salida a partir de una imagen de camara de interior, los cuales alimentan los avisos de atencion del conductor en openpilot. La relevancia actual reside en que permite ejecutar inferencia de baja latencia (28,71 ms de mediana, 34,83 FPS a batch 1) en hardware Tenstorrent con una fidelidad declarada de PCC 1,000000 frente a ONNX Runtime en FP32, algo inedito para este tipo de red en una plataforma que no es NVIDIA.

Con 80 descargas y sin likes, el publico objetivo es quien integra openpilot o prototipos ADAS en hardware Tenstorrent, no el desarrollador que busca un modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de vision convolucional (checkpoint de driver monitoring de commaai/openpilot); capa de ejecucion Tensix `bf16x2` |
| Parametros totales | No disponible (pesos del checkpoint `Super Leicht 2`: 24.971.808 bytes en `bf16x2`; el indice completo de BENCHMARKS.md no se detalla) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (entrada de imagenes; ventana de 48 fotogramas en la metrica Min PCC) |
| Tipos de cuantizacion | `bf16x2` (matrices de pesos partidas en tiles high y residual BF16 con sesgos FP32) |
| Idiomas soportados | No disponible (tarea de vision, no lenguaje) |
| Licencia | MIT |
| Formato de pesos | Pesos Tensix `ttnn` en carpeta `bf16x2/`; 553 valores de salida en `.npy`; referencias de prueba en `.npz` |
| Tamano del repositorio | 1,3 GB (26 checkpoints) |
| Libreria | `ttnn==0.83.0` |
| Hardware objetivo | Tenstorrent Blackhole (chip p300c de referencia) |

## Arquitectura y entrenamiento

El modelo upstream es el detector de atencion del conductor (`driver monitoring`) de `commaai/openpilot`, Copyright 2018 de Comma.ai Inc., consumido por el stack openpilot. La contribucion de Xylolabs es un interprete Tensix y un conjunto de kernels que ejecutan el checkpoint en el core Tensix de Tenstorrent mediante `ttnn`, empaquetados en carpeta `bf16x2/`. Esta variante divide cada matriz de pesos en dos tiles BF16 (uno de alta magnitud y otro residual) con sesgos FP32, una tecnica de precision mejorada que busca acercar la salida en hardware de precision reducida al resultado de referencia en FP32.

Cada checkpoint se publica tambien en una subcarpeta `<slug>/bf16x2/`, lo que permite reproducir versiones historicas (por ejemplo `super-leicht`, `sleep-shadow-mode`, `v0-11-1-3e7b31df`, `le-mans-gt3`). No se han publicado datos de entrenamiento, composicion del dataset ni si existio RLHF/DPO: el port no reentrena, solo transforma y valida pesos del modelo original de openpilot.

## Capacidades

- Inferencia de vision para monitorizacion de conductor: procesa una imagen (o ventana de fotogramas, 48f en la validacion) y devuelve 553 valores de salida que openpilot interpeta como estado de atencion.
- Ejecucion en hardware Tenstorrent Blackhole con la API `ttnn`, a 34,83 FPS y 28,71 ms de mediana para el checkpoint `Super Leicht 2`.
- Paridad numerica declarada con ONNX Runtime FP32: Min PCC 1,000000 sobre las 48 ventanas de test.
- Indexado de 26 checkpoints activos (v0.8.2 a Super Leicht 2, 2026-11-16), con metricas por modelo en `BENCHMARKS.md`.
- Script de ejecucion rapida (`run.py`) con referencia de prueba incluida (`oracle/references/seed-0.npz`).
- No soporta generacion de texto, tool calling, agentes, multimodalidad generativa ni capacidades multilingues: el pipeline no esta definido (`Pipeline: no disponible`) porque no encaja en las categorias de transformers.

## Casos de uso

- Integracion en prototipos ADAS con hardware Tenstorrent: sustituir la ejecucion CUDA/ONNX Runtime del driver monitoring de openpilot por `run.py` sobre un Blackhole p300c, a 28,71 ms por inferencia y 36,3 W de consumo.
- Validacion de paridad numerica en pipeline de CI: usar `run.py oracle/references/seed-0.npz` como test de regresion y comparar el `output.npy` de 553 valores frente al `.npz` de referencia, exigiendo PCC cercano a 1,000000.
- Investigacion de comparativa de plataformas: medir latencia, potencia y FPS en Blackhole frente a la misma red en GPU, con un baseline publicado (por ejemplo 40,11 FPS en `le-mans-gt3`, 33,8 W en `sleep-shadow-mode`).
- Reproduccion historica de releases de openpilot: descargar subcarpetas `<slug>/bf16x2/` para caracterizar la evolucion entre versiones (v0.8.2 a Super Leicht 2) y detectar cambios de comportamiento del detector.
- Evaluacion de rendimiento energetico embebido: comparar los 33,8-36,3 W a batch 1 frente a otros aceleradores para decidir el presupuesto termico de un sistema empotrado de cabina.
- Base para ports a otros SoC Tenstorrent: reutilizar el interprete `bf16x2` y los kernels comunitarios como plantilla para llevar redes de vision pequenas (~25 MB de pesos) a Wormhole u otros chips Tensix.
- Benchmarking en el Model Zoo de Xylolabs: registrar los checkpoints en `modelzoo.xylolabs.com` y ejecutar la guia de arranque para validar nuevas compilaciones de `ttnn`.

## Benchmarks y rendimiento

Datos publicados por el autor para el chip Blackhole p300c, batch 1, sin captura de traza. Min PCC es la correlacion minima con ONNX Runtime FP32 sobre todas las entradas de prueba (48 fotogramas).

| Modelo | Carpeta | Fecha | Bytes de pesos | FPS | Mediana (ms) | Potencia (W) | Min PCC |
|---|---|---|---:|---:|---:|---:|---:|
| Super Leicht 2 (ultimo) | `bf16x2/` | 2026-11-16 | 24.971.808 | 34,83 | 28,71 | 36,3 | 1,000000 |
| Super Leicht (v0.11.2) | `super-leicht/bf16x2/` | 2026-10-08 | 24.971.808 | 39,05 | 25,61 | 34,9 | 1,000000 |
| Sleep Shadow Mode | `sleep-shadow-mode/bf16x2/` | 2026-08-19 | 24.259.096 | 40,39 | 24,76 | 33,8 | 1,000000 |
| v0.11.1 (`3e7b31df`) | `v0-11-1-3e7b31df/bf16x2/` | 2026-06-29 | 24.259.096 | 37,78 | 26,47 | 35,1 | 1,000000 |
| Le Mans GT3 | `le-mans-gt3/bf16x2/` | 2026-05-06 | 24.061.288 | 40,11 | 24,93 | 35,5 | 1,000000 |

No se han publicado resultados de benchmarks en la informacion disponible para tareas academicas (MMLU, HumanEval, GSM8K, etc.); no aplican porque el modelo no es un LLM. El indice completo de 26 checkpoints y sus metricas esta referenciado en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- Hardware de referencia: un chip Tenstorrent Blackhole p300c por inferencia a batch 1; el repositorio no documenta soporte para Wormhole, Grayskull ni GPU convencional.
- VRAM/on-chip: pesos de 24.971.808 bytes (~24 MB) para el checkpoint `Super Leicht 2`; el resumen del chip p300c soporta el modelo completo en su memoria on-chip sin necesidad de particionar entre dispositivos.
- Consumo: 33,8-36,3 W medidos a batch 1 segun checkpoint.
- Latencia: 24,76-28,71 ms de mediana segun checkpoint; throughput 34,83-40,39 FPS.
- No cabe en GPU de consumo convencional por ausencia de backend: el repositorio depende de `ttnn==0.83.0` y kernels Tensix.
- Despliegue: entorno Linux con Python 3.10 o 3.12, `ttnn==0.83.0`, `numpy`, `ml_dtypes`, `safetensors` y `huggingface_hub`; la ejecucion se hace con `python run.py oracle/references/seed-0.npz output.npy`.
- Descarga de pesos: `hf download Xylolabs/openpilot-driver-monitoring-Tenstorrent-Tensix --include "bf16x2/*"` (o `<slug>/bf16x2/*` para versiones historicas).
- No soporta vLLM, llama.cpp, Ollama ni TGI: el artefacto no es un LLM y no encaja en sus pipelines.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | Rendimiento | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|---|
| openpilot driver monitoring (commaai, ONNX Runtime FP32) | No disponible; ~24 MB en `bf16x2` en este port | 48 fotogramas de validacion | Referencia de paridad (PCC 1,0 contra el port) | MIT | GPU/CPU via ONNX Runtime | Repositorio publico commaai/openpilot |
| Este port (Xylolabs, `bf16x2`) | 24.971.808 bytes en `bf16x2` para Super Leicht 2 | 48 fotogramas de validacion | 34,83 FPS, 28,71 ms, 36,3 W en Blackhole | MIT | Tenstorrent Blackhole p300c | 80 descargas, 0 likes |
| Checkpoint `le-mans-gt3` del mismo port | 24.061.288 bytes | 48 fotogramas | 40,11 FPS, 24,93 ms, 35,5 W | MIT | Blackhole p300c | Incluido en el repo |
| Otros ports Tensix de Xylolabs | No disponible | No disponible | No disponible | No disponible | Tensix | Via Model Zoo |

No hay modelos comparables publicados dentro de la informacion disponible mas alla de los propios checkpoints del paquete y el modelo upstream de commaai.

## Limitaciones y advertencias

- No es un modelo generativo: no soporta texto, codigo, vision general ni razonamiento; solo monitorizacion de conductor y 553 salidas numericas.
- Documentacion muy escasa: no se detallan parametros exactos, arquitectura interna, dataset de entrenamiento ni idiomas; el campo `Pipeline` esta sin definir.
- Dependencia dura de `ttnn==0.83.0` y de Python 3.10/3.12 en Linux: cualquier cambio de version de la pila Tensix o de los kernels puede romper la ejecucion.
- Portabilidad nula fuera de Tenstorrent Blackhole: no hay backend CUDA, CPU ni otros chips Tensix documentados.
- Riesgo de validacion insuficiente: la paridad PCC 1,000000 se mide sobre un conjunto de test incluido en el repo (`oracle/references/seed-0.npz`); no se ha publicado validacion en datos externos ni en escenarios reales de conduccion.
- Las cifras de FPS y potencia son de un unico chip y sin captura de traza; en produccion la cifra real puede variar con el trafico concurrente y el estado termico.
- Uso en seguridad: cualquier despliegue real sobre avisos de atencion del conductor requiere validacion regulatoria y verificacion independiente; este paquete es una portabilidad comunitaria, no una certificacion.
- Licencia MIT permite uso comercial, pero el modelo upstream pertenece a Comma.ai Inc. y las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.; revision de cumplimiento en productos comerciales recomendable.
- Sin garantia de mantenimiento: 0 likes y 80 descargas a la fecha; el autor no publica roadmap ni canal de soporte en la ficha.
- El contenido de la model card procede del autor; los scripts y referencias en `bf16x2/` deben auditarse antes de ejecutarlos en entornos de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/openpilot-driver-monitoring-Tenstorrent-Tensix
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/openpilot-driver-monitoring-tenstorrent-tensix/
- Repositorio de kernels: https://github.com/tenstorrent/tt-metal
- Proyecto upstream: https://github.com/commaai/openpilot
- Repositorio de Xylolabs (assets y `tensix-bfp-gptq`): https://github.com/XylolabsInc/tensix-bfp-gptq
- Indicaciones del repositorio para `BENCHMARKS.md` e indice completo de 26 checkpoints: `BENCHMARKS.md` y `LICENSE` en la raiz del repositorio de Hugging Face.
