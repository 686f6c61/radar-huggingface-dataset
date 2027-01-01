# Xylolabs/Llama-3.2-3B-Instruct-QC

## Resumen

Llama-3.2-3B-Instruct-QC es una distribucion cuantizada de meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs, pensada para ejecutar el modelo en la NPU Hexagon de Qualcomm. No se trata de un modelo nuevo, sino de binarios de contexto QNN (Qualcomm Neural Network) derivados del checkpoint oficial de Meta, empaquetados para el runtime onnxruntime-qnn.

El objetivo es permitir inferencia local de un modelo de 3B en hardware Qualcomm de borde (por ejemplo, la placa QCS6490 DragonWing con Hexagon HTP v68), donde una GPU no esta disponible y la ejecucion en CPU seria demasiado lenta. El repositorio incluye scripts de arranque (`run_qnn_llm.py`, `qnn_multipd.py`) y una guia de uso, ademas de benchmarks medidos en placa.

Es relevante para desarrolladores que quieran desplegar un asistente de texto multilingue en dispositivos con NPU Qualcomm sin depender de la nube. La cuantizacion W4A16 con KV en UINT8 y una ventana de contexto de 1024 tokens lo acotan a tareas de baja latencia y prompts cortos, no a cargas de trabajo de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer con GQA, 28 capas (base Llama-3.2-3B-Instruct) |
| Parametros totales | 3B (modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 en pesos, KV en UINT8 (binarios QNN) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.2 Community License + Acceptable Use Policy |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un decoder transformer de 28 capas con Grouped Query Attention (GQA). Sobre ese checkpoint, Xylolabs ha generado binarios de contexto QNN con cuantizacion W4A16 (pesos en 4 bits, activaciones en 16 bits) y cache KV en UINT8, optimizados para el Hexagon Tensor Processor (HTP) via el backend onnxruntime-qnn.

No se publican en la informacion disponible datos sobre el proceso de entrenamiento de Meta (numero de tokens, composicion del dataset, tecnicas de alineamiento como RLHF o DPO). La model card unicamente detalla el proceso de cuantizacion y el empaquetado para NPU, incluyendo un changelog del 2026-12-29 en el que se reemplazo `run_qnn_llm.py`, se anadio `qnn_multipd.py` para repartir los pesos entre dos procesos NPU (con una caida de velocidad de alrededor del 12 %) y se incorporo el bloque de sistema que escribe la plantilla de Meta.

## Capacidades

- Generacion de texto en modo instruct, con plantilla de chat de Meta (incluye bloque de sistema).
- Razonamiento y respuestas a preguntas generales dentro del limite de 1024 tokens de contexto.
- Capacidad multilingue declarada para ocho idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Ejecucion en NPU Qualcomm Hexagon mediante onnxruntime-qnn, con reparto opcional de pesos en dos procesos.
- Inferencia local sin conexion a la nube.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de texto en dispositivo de borde con NPU Qualcomm: el modelo se ejecuta sobre el HTP con un consumo medido de 409 MB de RSS y 50 grados Celsius en la placa QCS6490, adecuado para dispositivos con restricciones termicas y de memoria.
- Generacion de respuestas cortas en la industria del automovil o la robotica: con 1024 tokens de contexto y una velocidad de generacion de unos 5 tokens por segundo, sirve para dialogos breves y comandos de voz transcritos en un sistema embebido.
- Clasificacion y resumen de textos cortos en local: el modelo puede procesar entradas de hasta 128 tokens a 122 tokens por segundo, util para etiquetado rapido en dispositivos sin acceso a internet.
- Aplicaciones de privacidad estricta: al ejecutarse integramente en el SoC del dispositivo, no se envia informacion sensible fuera del equipo, lo que encaja con entornos sanitarios o industriales aislados.
- Prototipado de aplicaciones con ONNX Runtime: el repositorio ofrece un script de arranque (`run_qnn_llm.py`) y una guia de instalacion que facilitan integraciones sobre el runtime de ONNX.
- Evaluacion comparativa de rendimiento en NPU: junto con `XylolabsInc/npu-benchmarks`, el modelo sirve como referencia reproducible para medir el rendimiento de un 3B en HTP v68.
- Soporte multilingue en kioscos y terminales: los ocho idiomas declarados permiten atender usuarios en espanol, hindi, tailandes, etc., dentro de limites de contexto cortos.

## Benchmarks y rendimiento

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---:|---:|---|
| QCS6490 DragonWing (Hexagon HTP v68, burst, ctx_len=1024) | W4A16 + UINT8 KV | 1.83 GB / 1.44 GB | 122.46 | 5.02 | 409 MB / 50.0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Orientado especificamente a NPU Qualcomm Hexagon; requiere el SDK de QNN y onnxruntime-qnn.
- Tamano de los binarios de contexto: 1.83 GB con auto-regresivo 1 (AR=1) y 1.44 GB con AR=64.
- Memoria residente medida: 409 MB de RSS en QCS6490 DragonWing.
- Hardware de referencia: QCS6490 DragonWing con Hexagon HTP v68 en modo burst.
- Requiere `fastrpc` 1.0.7 en la placa y el paquete `fastrpc-dev`.
- No cabe en GPU de consumo estandar porque no esta pensado para CUDA; la ejecucion es en NPU Qualcomm.
- Despliegue: onnxruntime-qnn mediante los scripts `run_qnn_llm.py` y `qnn_multipd.py` del repositorio.
- Throughput medido: 122.46 tokens/s en prefill (pp128) y 5.02 tokens/s en generacion (tg32). En la version 2026-12-29 se indica una caida de velocidad de aproximadamente el 12 % por el reparto en dos procesos NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-QC (este) | 3B | 1024 | W4A16 + UINT8 KV, QNN | Llama 3.2 Community | Hugging Face, 559 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3B | 128K (segun model card de Meta) | safetensors, bf16/fp16 | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1B | No disponible en la informacion | safetensors | Llama 3.2 Community | Hugging Face |

El modelo base ofrece contexto mucho mayor y se ejecuta en GPUs, mientras que esta version esta optimizada para NPU Qualcomm con un contexto reducido a 1024 tokens.

## Limitaciones y advertencias

- Ventana de contexto reducida a 1024 tokens, lo que limita conversaciones multi-turno largas y documentos extensos.
- Rendimiento de generacion bajo (5.02 tokens/s), insuficiente para aplicaciones interactivas con respuestas largas.
- Restriccion de hardware: solo se ejecuta en NPU Qualcomm Hexagon con onnxruntime-qnn; no funciona en CPU ni en GPU sin conversion previa.
- Licencia Llama 3.2 Community License con Acceptable Use Policy; existen restricciones para uso comercial segun los terminos de Meta.
- El proyecto es una iniciativa independiente y no esta afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedades de Qualcomm.
- Riesgo de alucinaciones inherente al modelo base de 3B; no se dispone de evaluaciones de calidad en la informacion proporcionada.
- El changelog advierte de un comportamiento anterior que podia bloquear la placa si la NPU rechazaba un fichero de pesos; se recomienda usar la version posterior al 2026-12-29.
- Al estar cuantizado en 4 bits, la precision puede degradarse respecto al modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-QC
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/tree/0cb88a4f764b7a12671c53f0838cd831a0843b95
