# Xylolabs/Nanbeige4.3-3B-QC

## Resumen

Nanbeige4.3-3B-QC es una distribucion cuantizada del modelo de lenguaje Nanbeige4.3-3B (3.000 millones de parametros) preparada por Xylolabs especificamente para aceleradores Qualcomm Hexagon NPU. Empaqueta el modelo en binarios de contexto QNN (Qualcomm Neural Network) y se ejecuta mediante ONNX Runtime con el ejecutor QNN, lo que permite inferencia local en hardware movil y de borde de Qualcomm en lugar de depender de GPU o CPU.

La relevancia de esta version radica en que traslada un LLM conversacional multilingue (ingles, chino y coreano) a un formato desplegable en NPU integradas, con cuantizacion mixta W4A16, cabeza LM de 8 bits y cache KV de 8 bits. El repositorio ocupa 4,9 GB e incluye un script `run_qnn_llm.py` para arranque rapido.

Es importante senalar que esta ficha corresponde a la variante QC (Qualcomm), no al modelo base: las especificaciones de arquitectura y entrenamiento del modelo original solo se conocen parcialmente a partir de los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B; detalles de atencion y MLP no disponibles). En la distribucion QC se reutiliza un unico juego de pesos de 22 capas en ambos bucles, equivalentes a 44 capas efectivas |
| Parametros totales | 3.000 millones (modelo base; parametros exactos del modelo original no disponibles) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1.024 tokens (`ctx_len=1024` en la distribucion QC) |
| Tipos de cuantizacion | W4A16 (pesos de 4 bits, activaciones de 16 bits), cabeza LM de 8 bits, cache KV de 8 bits (UINT8) |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 (heredada de Nanbeige/Nanbeige4.3-3B) |
| Formato de pesos | ONNX / binarios de contexto QNN para Qualcomm Hexagon NPU (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer de 3.000 millones de parametros orientado a generacion de texto y conversacion multilingue. La distribucion QC no altera la logica de atencion del modelo original, sino que reorganiza y cuantiza sus pesos para ejecutarse en la unidad de procesamiento neuronal Hexagon de Qualcomm. Una particularidad destacable de este empaquetado es el reuso de un unico conjunto de 22 capas de pesos recorrido dos veces, lo que produce 44 capas efectivas y reduce el tamano de los binarios en memoria.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni la existencia de fases de RLHF o DPO del modelo base. Tampoco se documenta en la informacion proporcionada si el modelo original emplea tecnicas como decodificacion especulativa o atencion lineal. Las innovaciones visibles en esta distribucion son la cuantizacion W4A16 con cabeza de salida de 8 bits de precision y cache KV de 8 bits, ambas orientadas a minimizar el consumo de memoria en NPU.

## Capacidades

- Generacion de texto y conversacion multilingue en ingles, chino y coreano.
- Razonamiento basico y tareas aritmeticas (el ejemplo de la model card es `23 * 17`), condicionado por el contexto de 1.024 tokens.
- Ejecucion local en NPU Qualcomm Hexagon (QCS6490 DragonWing y plataformas compatibles con QNN HTP v68).
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, razonamiento multi-paso estructurado, vision, audio o modo de pensamiento explicito.
- Compatibilidad con el ecosistema ONNX Runtime y `onnxruntime-qnn`; no se ofrece formato para vLLM, llama.cpp ni TGI.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo puede gestionar intercambios de varios turnos en ingles, chino o coreano dentro de los 1.024 tokens de contexto, ejecutandose integramente en la NPU sin salida a la nube.
- Aplicaciones moviles de traduccion o ayuda linguistica: la combinacion de los tres idiomas soportados y la ejecucion local permiten asistencias de redaccion y traduccion sin latencia de red.
- Automatizacion embebida en hardware Qualcomm (kioscos, equipos industriales, IoT): el consumo de 426 MB RSS y la operacion a 58,3 C lo hacen viable en entornos con restricciones termicas y de memoria.
- Prototipado y benchmarking de NPU: el repositorio incluye instrucciones de ejecucion y datos de rendimiento para comparar y validar plataformas Hexagon.
- Procesamiento offline de texto en dispositivos sin conectividad: los binarios QNN permiten inferencia sin red en campo.
- Educacion y demostraciones tecnicas: con 4,9 GB de repositorio y un script de arranque, sirve como ejemplo de despliegue LLM en ONNX Runtime QNN.

## Benchmarks y rendimiento

| Hardware | Precision | Tamano (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024) | W4A16 + UINT8 KV + W8 head | 2.097 MB / 1.598 MB | 58,38 | 2,84 | 426 MB / 58,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: los binarios QNN ocupan 2.097 MB con AR=1 y 1.598 MB con AR=64; RSS en ejecucion medido de 426 MB.
- Hardware objetivo: NPU Qualcomm Hexagon, verificado en QCS6490 DragonWing con HTP v68 y modo `burst`.
- No cabe en GPU consumer al no existir version CUDA; no se distribuyen pesos GGUF ni safetensors para RTX 4090, A100 o H100.
- Despliegue: ONNX Runtime + `onnxruntime-qnn`, con el script incluido `run_qnn_llm.py`.
- Rendimiento observado: 58,38 tokens/s en prefilling (`pp128`) y 2,84 tokens/s en generacion (`tg32`) con `ctx_len=1024`.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros modelos cuantizados para NPU en la informacion proporcionada. Como referencia, la unica alternativa directa es el modelo base sin cuantizar Nanbeige/Nanbeige4.3-3B, del que se hereda arquitectura y licencia pero que no se ejecuta en QNN sin conversion previa.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-3B-QC | 3.000 M | 1.024 tokens (QC) | Apache-2.0 | ONNX/QNN | Hugging Face (364 descargas) |
| Nanbeige/Nanbeige4.3-3B | 3.000 M (no disponible detalle) | no disponible | Apache-2.0 | no disponible | Hugging Face |

## Limitaciones y advertencias

- La factura se realiza sobre una distribucion cuantizada: la precision W4A16 y la cache KV de 8 bits pueden degradar la calidad respecto al modelo base; no hay datos de evaluación disponibles.
- Contexto limitado a 1.024 tokens, insuficiente para conversaciones largas o documentos extensos.
- Idiomas: solo en, zh y ko; no hay soporte documentado de espanol.
- La cuantizacion y el reuso de 22 capas podrian introducir sesgos o artefactos no documentados; no hay evaluaciones de sesgo publicadas.
- Riesgo de alucinacion inherente a modelos de este tamano, no mitigado por tecnicas de verificacion descritas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el empaquetado depende de componentes de Qualcomm (QNN) y del ejecutor ONNX Runtime QNN, cuyos terminos aplican al despliegue.
- No es un proyecto oficial de Qualcomm: la model card indica que es un proyecto comunitario independiente.
- Sin soporte para tool calling, agentes ni capacidades multimodales en la informacion disponible.
- Requiere hardware Qualcomm Hexagon especifico; no es portable a GPU o CPU genericas sin reconversion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QC
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QC/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QC/blob/main/LICENSE
