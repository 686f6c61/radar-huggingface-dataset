# Xylolabs/LFM2.5-1.2B-Instruct-QC

## Resumen

LFM2.5-1.2B-Instruct-QC es una cuantizacion y empaquetado para NPU de Qualcomm del modelo LiquidAI/LFM2.5-1.2B-Instruct, publicado por Xylolabs. Se distribuye como binarios de contexto QNN (Qualcomm Neural Network) listos para ejecutarse sobre la Hexagon NPU mediante onnxruntime-qnn, con pesos en formato W4A16 y cache KV en UINT8. El modelo base es un decoder de 16 capas con atencion GQA y convoluciones cortas en un esquema hibrido, con 1.2B parametros y una ventana de contexto configurada en 1024 tokens en este empaquetado.

El valor de esta publicacion no esta en el modelo en si, sino en el formato de despliegue: permite ejecutar inferencia de un LLM de 1.2B en hardware Qualcomm de bajo consumo (QCS6490 DragonWing, Hexagon HTP v68) con un consumo de memoria de aproximadamente 130 MB en RSS y una temperatura de 51.5 C. Es relevante para desarrolladores que trabajan en edge computing, dispositivos moviles, IoT industrial o plataformas embebidas con NPU Qualcomm y necesitan un modelo de texto multilingue (ingles, coreano, chino, japones) con licencia permisiva para uso comercial bajo condiciones.

La ficha cubre tanto el modelo base de LiquidAI como el empaquetado especifico de Xylolabs, indicando explicitamente cuando un dato no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder hibrido: 16 capas con convolucion corta y atencion GQA (Grouped Query Attention) |
| Parametros totales | 1.2B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en este empaquetado QC (ctx_len=1024) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cache KV en UINT8 |
| Idiomas soportados | Ingles, coreano, chino, japones, multilingue |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU, cargables con onnxruntime-qnn; repo en 1.5 GB |
| Libreria | onnxruntime |
| Modelo base | LiquidAI/LFM2.5-1.2B-Instruct (commit b9d816ab510f) |
| Tamano del repo | 1.5 GB |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68 en QCS6490 DragonWing) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-1.2B-Instruct emplea una arquitectura de decoder hibrida de 16 capas que combina convoluciones cortas con atencion GQA. Este diseno reduce el coste computacional frente a un transformer puramente atencional, lo que resulta adecuado para despliegue en NPU con presupuesto de memoria y latencia limitados. El empaquetado QC de Xylolabs no reentrena el modelo: cuantiza los pesos a W4A16 y la cache KV a UINT8, y compila los binarios de contexto QNN especificos para la Hexagon NPU.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en este empaquetado. La innovacion principal de esta publicacion es el formato de despliegue: binarios QNN con dos variantes de batch autoregresivo (AR=1 y AR=64) que permiten ajustar el equilibrio entre latencia y throughput en NPU.

## Capacidades

- Generacion de texto en ingles, coreano, chino y japones, con soporte multilingue.
- Razonamiento y respuesta a instrucciones (variante Instruct del modelo base).
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base LFM2.5-1.2B-Instruct (no se detallan benchmarks especificos en esta ficha).
- Ejecucion en NPU Qualcomm Hexagon mediante onnxruntime-qnn, con dos modos de batch autoregresivo (AR=1 para baja latencia, AR=64 para mayor throughput).
- Contexto de 1024 tokens en este empaquetado, adecuado para conversaciones cortas y tareas de un solo turno.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en la informacion proporcionada para este empaquetado.

## Casos de uso

- Asistentes en dispositivos moviles y edge con NPU Qualcomm: el empaquetado permite ejecutar un LLM de 1.2B en QCS6490 DragonWing con 130 MB de RSS, lo que lo hace viable en smartphones, tablets industriales y equipos embebidos con presupuesto de memoria reducido.
- Clasificacion y enrutado de texto en el borde: con 1024 tokens de contexto y generacion corta, el modelo puede etiquetar tickets, correos o mensajes en ingles, coreano, chino o japones sin enviar datos a la nube.
- Generacion de respuestas en asistentes de atencion al cliente locales: conversaciones de un solo turno o de pocos turnos con contexto de hasta 1024 tokens, ejecutadas en el dispositivo para cumplir requisitos de privacidad.
- Traduccion y resumen de textos cortos multilingues: el soporte de en, ko, zh y ja permite tareas de traduccion o resumen en dispositivos sin conectividad.
- Automatizacion industrial y IoT: inferencia de texto en equipos con NPU Qualcomm para generar alertas, resumir logs o interpretar comandos en lenguaje natural con latencia baja (20.54 tokens/s en tg32).
- Prototipado de pipelines de IA en el borde con onnxruntime: el repo incluye un script run_lfm25_qc.py que facilita la integracion en aplicaciones Python existentes que ya usan onnxruntime.
- Evaluacion de rendimiento en NPU: el repo XylolabsInc/npu-benchmarks y el Model Zoo run guide permiten reproducir los benchmarks y comparar configuraciones de precision y batch.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden al empaquetado QC sobre QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 658 MB / 526 MB | 475.40 | 20.54 | 130 MB / 51.5 C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para este empaquetado ni para el modelo base en esta ficha.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 130 MB de RSS en el dispositivo QCS6490 DragonWing con el binario AR=1 (658 MB en disco) o AR=64 (526 MB en disco).
- GPU/NPU recomendadas: Qualcomm Hexagon NPU con HTP v68 (QCS6490 DragonWing). No se documenta soporte para GPU NVIDIA, AMD ni Apple Silicon en este empaquetado.
- Cabe en hardware de bajo consumo: si, en plataformas Qualcomm con Hexagon NPU. No esta pensado para GPU consumer (RTX 4090, etc.) en este formato QNN.
- Opciones de despliegue: onnxruntime-qnn con los binarios de contexto QNN incluidos en el repo; el script run_lfm25_qc.py sirve como punto de entrada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este empaquetado.
- Latencia y throughput: pp128 de 475.40 tokens/s y tg32 de 20.54 tokens/s en QCS6490 DragonWing con ctx_len=1024 y modo burst, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-1.2B-Instruct-QC | 1.2B | 1024 tokens (en este empaquetado) | Binarios QNN para Hexagon NPU | lfm1.0 | Qualcomm Hexagon NPU |
| LiquidAI/LFM2.5-1.2B-Instruct | 1.2B | no disponible en esta ficha | safetensors (modelo base) | lfm1.0 | GPU/CPU genericos |
| Otros LLM de ~1B en NPU Qualcomm | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas de la misma categoria (LLM de ~1B empaquetados para NPU Qualcomm) no esta disponible en la informacion proporcionada. Frente al modelo base de LiquidAI, la diferencia principal es el formato de despliegue (QNN vs safetensors) y la ventana de contexto reducida a 1024 tokens en este empaquetado.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en este empaquetado, lo que restringe tareas que requieran ventanas largas (documentos extensos, conversaciones multi-turno largas).
- Alucinacion: como cualquier LLM de 1.2B, el riesgo de generar informacion incorrecta es alto, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Sesgos conocidos: no se documentan en la informacion proporcionada; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Licencia lfm1.0 (LFM Open License v1.0): es una licencia "other" con condiciones especificas; es necesario revisar el archivo LICENSE y NOTICE antes de uso comercial. No se garantiza uso comercial sin restricciones.
- Dependencia de hardware Qualcomm: los binarios QNN solo se ejecutan en Hexagon NPU; no son portables a GPU o CPU genericas sin reconversion.
- Proyecto comunitario: la model card indica explicitamente que es un proyecto independiente no afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Repositorio con pocas descargas (49) y 0 likes en el momento de la consulta: menor validacion comunitaria que el modelo base.
- No se documenta soporte de tool calling, agentes, vision ni audio en este empaquetado.
- El modelo base es Instruct, pero no se detallan en esta ficha los datos de alineacion (RLHF/DPO) ni el numero de tokens de entrenamiento.

## Enlaces

- Hugging Face (empaquetado QC): https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-instruct-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-QC/blob/main/BENCHMARKS.md
- LICENSE: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-QC/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-QC/blob/main/NOTICE
