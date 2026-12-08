# pupa-880/qwen3-forced-aligner-0.6b-ascend310b1

## Resumen

Qwen3-ForcedAligner-0.6B es un modelo de alineamiento forzado (forced alignment) desarrollado por el equipo Qwen de Alibaba, disenado para asignar marcas temporales precisas a nivel de palabra sobre audio de entrada y una transcripcion de texto dada. El modelo parte de la familia Qwen3 y cuenta con 0,6 mil millones de parametros, lo que lo situa en la gama ligera y permite su despliegue en hardware modesto.

Esta ficha concreta, publicada por el usuario pupa-880, no contiene los pesos en formato estandar, sino un paquete de binarios `.om` precompilados para el acelerador Huawei Ascend 310B1 con CANN 8.5.0, probado sobre una OrangePi AIpro 20T. El objetivo es ejecutar el alineamiento en la NPU del dispositivo sin necesidad de recompilar, con un consumo de memoria NPU de 2,94 GiB y un rendimiento de 8,5x tiempo real (RTF = 0,118).

La relevancia de esta publicacion es practica: demuestra la portabilidad del modelo a hardware Ascend de bajo consumo y valida su precision frente a una referencia ONNX en FP32, con una diferencia de 0,00 ms en 164 fronteras de palabra. Es un artefacto de despliegue, no un modelo nuevo, y esta pensado para quienes trabajan con transcripcion y subtitulado sobre dispositivos Ascend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ForcedAligner-0.6B) |
| Parametros totales | 0,6 mil millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (force_fp16) en los binarios `.om`; pesos del modelo base no disponibles en este repo |
| Idiomas soportados | zh, ja, en, ko, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.om` precompilado para Ascend 310B1 (CANN 8.5.0) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen3-ForcedAligner-0.6B en la informacion proporcionada. Por el nombre y la familia, se trata de un modelo derivado de Qwen3 orientado a la tarea de alineamiento forzado, que recibe audio y texto y produce marcas temporales por palabra. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de compilacion a NPU: los binarios se generaron con CANN 8.5.0, `force_fp16` y la opcion `--disable_reuse_memory=1`, y se organizan en cinco modelos `.om` que comparten un unico workspace de 1542,5 MB, con 1465,6 MB de pesos. El autor reporta determinismo bit-exacto en ejecuciones repetidas y el uso de Scaled-RMSNorm para mantener la precision frente a la referencia FP32.

## Capacidades

- Alineamiento forzado de audio y texto con marcas temporales a nivel de palabra.
- Generacion de timestamps para subtitulado y sincronizacion.
- Soporte de los idiomas chino, japones, ingles, coreano y cantonés.
- Ejecucion en NPU Ascend 310B1 mediante binarios `.om` precompilados.
- Determinismo bit-exacto en ejecuciones repetidas sobre el mismo audio.
- Integracion con el toolkit CANN 8.5.0 y el runtime ACL.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Subtitulado automatico: dado un audio y su transcripcion, el modelo genera marcas temporales por palabra para producir subtitulos sincronizados en chino, japones, ingles, coreano o cantonés.
- Transcripcion con timestamps en dispositivos de borde: al ejecutarse en una OrangePi AIpro 20T con 2,94 GiB de NPU, permite alinear audio en equipos de bajo consumo sin GPU dedicada.
- Verificacion de transcripciones ASR: comparar la salida de un sistema ASR con el audio y detectar desalineaciones o palabras mal transcritas a partir de los timestamps.
- Generacion de datasets de voz: crear corpus alineados a nivel de palabra para entrenamiento de modelos TTS o ASR.
- Analisis de locucion y ritmo: extraer duraciones por palabra para estudios de prosodia, velocidad de habla o pausas.
- Pipelines de postproduccion de video: alinear guiones con locucion para edicion automatica y busqueda por fragmentos de audio.
- Despliegue en entornos Ascend: reutilizar los binarios `.om` en flotas con aceleradores Ascend 310B1 sin recompilar, o recompilar con `compile_om.sh` para otros chips.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision frente a referencia FP32 ONNX | 100,00 % (0,00 ms de diferencia en 164 fronteras de palabra) |
| Velocidad en Ascend 310B1 | 8,5x tiempo real (RTF = 0,118) |
| Memoria NPU | 2,94 GiB (1465,6 MB pesos + 1542,5 MB workspace compartido) |
| Determinismo | bit-exacto en ejecuciones repetidas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER) en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: Huawei Ascend 310B1 con CANN 8.5.0 (probado en OrangePi AIpro 20T, HDK 25.2.0).
- Memoria NPU estimada: 2,94 GiB en total, con workspace compartido de 1542,5 MB entre los cinco modelos `.om`.
- No requiere GPU dedicada; la inferencia se ejecuta en la NPU Ascend.
- Para otros chips Ascend (310B4, 310P3, 910B) es necesario reexportar y recompilar con `compile_om.sh`.
- Despliegue mediante el runtime ACL y el script `acl_aligner.py` del repositorio del autor.
- Throughput estimado: RTF = 0,118, es decir, aproximadamente 8,5 segundos de audio procesados por segundo de computo.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un artefacto `.om` especifico de Ascend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| Qwen3-ForcedAligner-0.6B (base) | 0,6 B | no disponible | zh, ja, en, ko, yue | Apache 2.0 | pesos estandar (safetensors, presumiblemente) |
| pupa-880/qwen3-forced-aligner-0.6b-ascend310b1 | 0,6 B | no disponible | zh, ja, en, ko, yue | Apache 2.0 | `.om` para Ascend 310B1 |
| Alternativas de alineamiento forzado | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otras alternativas de alineamiento forzado en la informacion proporcionada.

## Limitaciones y advertencias

- Los binarios `.om` solo son compatibles con Ascend 310B1 y CANN 8.5.0; otros chips requieren recompilacion.
- El repositorio no incluye los pesos en formato estandar, solo artefactos precompilados, lo que limita su reutilizacion fuera del ecosistema Ascend.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni limitaciones de contexto.
- El modelo esta especializado en alineamiento forzado; no es un modelo generativo de proposito general.
- El soporte de idiomas se limita a zh, ja, en, ko y yue; no se menciona el castellano.
- El autor reporta precision del 100 % frente a una referencia FP32, pero se trata de una validacion interna del autor, no de un benchmark independiente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-ForcedAligner-0.6B.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pupa-880/qwen3-forced-aligner-0.6b-ascend310b1
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Repositorio de codigo y reproducibilidad: https://github.com/pupa880/orangepi-ascend310b-asr/tree/main/qwen3-forced-aligner-0.6b
