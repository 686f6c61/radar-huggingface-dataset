# Xylolabs/Qwen3.5-4B-QC

## Resumen

Qwen3.5-4B-QC es una version cuantizada y empaquetada para la NPU Hexagon de Qualcomm del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs el 20 de diciembre de 2026. El modelo base, desarrollado por Alibaba (equipo Qwen), es un modelo de lenguaje causal de 4.000 millones de parametros con arquitectura hibrida que combina Gated DeltaNet y atencion con Rotary Position Embedding parcial, y una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000.

El artefacto de Xylolabs no son pesos en formato Transformers, sino context binaries de QNN para la NPU Hexagon, cuantizados con GPTQ en W4A16 (con proteccion W8 por canal en las proyecciones sensibles) y una LM head en dos partes en W8A16. Se reparten en cuatro context binaries con pesos compartidos (AR=8 y AR=1), estado recurrente en UINT16 y cache KV en UINT8, distribuidos en cinco dominios de proteccion FastRPC y con `ctx_len=1024`.

Es relevante porque demuestra la ejecucion de un modelo de 4B en hardware de borde con NPU integrada (QCS6490 DragonWing, Hexagon HTP v68) a aproximadamente 3,4 tokens por segundo en decodificacion, con un consumo de memoria residente de 666 MB. La ficha describe tanto el artefacto cuantizado como las caracteristicas del modelo base heredadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 32 capas, 24 de Gated DeltaNet (atencion lineal) y 8 de Gated Attention (GQA con Partial-RoPE); layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 4B (modelo base); dimension oculta 2560, FFN intermedio 9216 |
| Parametros activos | No aplica (no es MoE en el modelo base descrito) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000; en esta build QNN limitada a `ctx_len=1024` |
| Tipos de cuantizacion | GPTQ W4A16 con proteccion W8 por canal en proyecciones sensibles; LM head W8A16; estado recurrente UINT16; cache KV UINT8 |
| Idiomas soportados | El modelo base declara 201 idiomas y dialectos; esta ficha declara en, zh, ko y multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX / QNN context binaries (libreria onnxruntime, target onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer causal hibrido de 32 capas. Veinticuatro capas usan Gated DeltaNet, una familia de atencion lineal con estado recurrente (32 cabezas para V y 16 para QK, dimension de cabeza 128), y ocho capas usan Gated Attention con Grouped Query Attention (16 cabezas de Q y 4 de KV, dimension de cabeza 256, dimension de RoPE 64). La token embedding tiene 248.320 entradas (con padding) y la LM head esta atada a la embedding. Incluye Multi-Token Prediction (MTP) entrenado con varios pasos. El modelo base se entreno en dos fases, pre-entrenamiento y post-entrenamiento, con entrenamiento de fusion temprana multimodal y RL escalado en entornos de agentes, segun la documentacion de Qwen.

La cuantizacion de Xylolabs aplica GPTQ en W4A16 con proteccion per-channel W8 sobre las proyecciones consideradas sensibles y separa la LM head en dos partes en W8A16. El resultado se compila a cuatro QNN context binaries con pesos compartidos para los niveles AR=8 y AR=1, con estado recurrente en UINT16 y cache KV en UINT8, distribuidos en cinco dominios de proteccion FastRPC. El script de ejecucion incluido (`run_qwen3_5_qcs6490.py`) expone un modo `--bench` para medir prefill y decode.

## Capacidades

- Generacion de texto en ingles, chino, coreano y soporte multilingue amplio (el modelo base declara 201 idiomas y dialectos).
- Razonamiento, codigo, matematicas y comprension visual: el modelo base integra un encoder de vision y fue entrenado con fusion temprana multimodal.
- Soporte de tool calling y function calling en el modelo base segun la documentacion de Qwen; no se detalla en la model card del artefacto cuantizado.
- Capacidades de agente y razonamiento multi-step heredadas del modelo base, con MTP entrenado para acelerar decodificacion.
- En esta build QNN: generacion de texto autoregresiva con ventana de 1024 tokens sobre NPU Hexagon; no se declara soporte de vision en el artefacto.
- Ejecucion local en hardware de borde con estado recurrente en UINT16 y cache KV en UINT8.

## Casos de uso

- Asistentes de voz y chat en dispositivos de borde: el artefacto cabe en 666 MB de RSS y corre en la NPU de un QCS6490, lo que permite asistentes locales en movilidad sin depender de la nube.
- Automatizacion industrial y domotica con IA embebida: un NPU de 6 TOPS clase Dragonwing con 3,4 tok/s de decodificacion es suficiente para clasificacion de intenciones, resumenes cortos y respuestas guiadas con contexto de 1024 tokens.
- Generacion asistida de codigo en IDE de portatil o estacion embebida: el modelo base tiene capacidad de codigo y tool calling; con la ventana de 1024 tokens de esta build se usa para autocompletado y consultas cortas.
- Traduccion y procesamiento multilingue en el dispositivo: la cobertura multilingue del modelo base (201 idiomas) permite traduccion en, zh, ko y europeos en entornos sin conectividad.
- Filtrado y clasificacion de contenido en el borde: el modelo evalua y etiqueta textos de hasta 1024 tokens localmente, reduciendo datos enviados a servidor.
- Prototipado de IA en Qualcomm Hexagon: investigadores que quieren estudiar decodificacion especulativa, atencion lineal y cuantizacion W4A16 en NPU encuentran aqui un pipeline reproducible con script de benchmark.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `pp128` / `tg32`, `ctx_len=1024`, 5-PD con pesos compartidos AR=8/AR=1):

| Hardware | Precision | Binarios | Prefill (`pp128`, AR=1) | Decode (`tg32`) | RSS / Temperatura |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + W8 head | 2.473,6 MB | 3,93 tok/s | 3,42 tok/s | 666 MB / 49,3 °C |

Los benchmarks del modelo base Qwen3.5-4B se publican como figura comparativa en la model card original, pero los valores numericos concretos de MMLU, HumanEval o GSM8K no aparecen en la informacion proporcionada, por lo que no se reproducen aqui.

## Requisitos de hardware

- VRAM/RAM de inferencia: el artefacto ocupa 2.473,6 MB en binarios (shards + head) y 666 MB de RSS en ejecucion en QCS6490.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing). No es un formato para GPU generica.
- GPU recomendadas: no aplica; para el modelo base original en Transformers se usarian GPUs NVIDIA (no se detallan cifras en la informacion disponible).
- Cabe en consumer: si, en dispositivos con Qualcomm Hexagon; no hay soporte descrito para GPUs de consumo.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con la libreria `onnxruntime` y el script `run_qwen3_5_qcs6490.py`. No se declara soporte de vLLM, llama.cpp u Ollama para este artefacto cuantizado.
- Latencia y throughput: 3,93 tok/s de prefill (`pp128`) y 3,42 tok/s de decode (`tg32`) en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / target | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B original | 4B | 262.144 (ext. a 1.010.000) | Transformers, safetensors | Apache 2.0 | Hugging Face, Qwen Chat |
| Xylolabs/Qwen3.5-4B-QC (esta ficha) | 4B | 1024 en build QNN | ONNX / QNN context binaries | Apache 2.0 | Hugging Face |
| Qwen3.5-4B cuantizado a GGUF o AWQ (otras builds) | 4B | segun build | GGUF / AWQ | Apache 2.0 | no disponible en la informacion |

No se dispone de datos comparativos con otros modelos cuantizados para Hexagon en la informacion proporcionada.

## Limitaciones y advertencias

- La ventana de contexto efectiva de esta build es 1.024 tokens, muy inferior a los 262.144 tokens nativos del modelo base; no sirve para tareas de contexto largo.
- Es un artefacto destinado exclusivamente a QNN/QNN-EP en NPU Hexagon; no puede cargarse con Transformers, vLLM ni llama.cpp.
- Rendimiento de 3,4 tok/s en decode: apto para respuestas cortas y tareas de clasificacion, no para generacion larga interactiva.
- Riesgo de alucinacion inherente a los modelos de 4B y acentuado por la cuantizacion W4A16; conviene validar en produccion.
- Sesgos no documentados en la model card; al declarar 201 idiomas en el modelo base, la calidad puede variar por idioma y la build no detalla evaluacion por lengua.
- No es un proyecto oficial de Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache 2.0 heredada: permite uso comercial con atribucion y conservacion de NOTICE.
- Los tags del repositorio declaran en, zh, ko y multilingual; no se lista oficialmente el espanol en esta build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-5-4b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de utilidades GPTQ/BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
