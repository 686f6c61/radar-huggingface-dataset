# Xylolabs/kanana-2-3b-instruct-QC

## Resumen

kanana-2-3b-instruct-QC es una distribucion cuantizada del modelo de lenguaje kanana-2-3b-instruct de Kakao Corp., publicada por Xylolabs en formato ONNX Runtime con ejecucion acelerada en la NPU Hexagon de Qualcomm (backend QNN). El modelo original es un decoder transformer de 3B parametros con arquitectura GQA de 32 capas, entrenado desde cero por Kakao y ajustado con supervisado y aprendizaje por refuerzo para seguir instrucciones. Esta version concreta empaqueta los binarios de contexto QNN en cuatro shards para ejecutarse en hardware Snapdragon/Hexagon.

La relevancia de esta publicacion es la inferencia en dispositivo (on-device) sobre NPUs de Qualcomm: pesos en W4A16 con cabeza LM en W8A16, cache KV en UINT8 y una ventana declarada de 1024 tokens en los binarios QNN. El repositorio ocupa 4,2 GB y se distribuye bajo la Kanana Open License, con soporte de coreano e ingles. Esta orientado a desarrolladores que quieren ejecutar un modelo de 3B en placas como la QCS6490 (DragonWing, Hexagon HTP v68) sin depender de la GPU, con consumo de memoria RAM del orden de 365 MB en decodificacion segun las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA, 32 capas (modelo base kanana-2-3b-instruct) |
| Parametros totales | ~3B (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en binarios QNN (ctx_len=1024); el modelo base soporta hasta 32K segun la model card de Kakao |
| Tipos de cuantizacion | W4A16 en pesos, W8A16 en LM head, KV cache UINT8 (binarios QNN) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (etiqueta "other", license_name kanana-open-license) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (onnxruntime-qnn), 4 shards en 2 dominios de proteccion, 1.946,8 MB de binarios de decodificacion |

## Arquitectura y entrenamiento

El modelo base kanana-2-3b-instruct forma parte de la serie Kanana-2 SLM de Kakao, preentrenada desde cero en clusters de TPU y posteriormente ajustada mediante fine-tuning supervisado y aprendizaje por refuerzo, lo que le aporta capacidad de seguimiento de instrucciones y razonamiento. Es un decoder transformer de 32 capas con GQA (grouped-query attention). Segun la model card del modelo base, la serie incluye variantes de 3B, 1,3B y 0,9B; las variantes pequenas se obtienen mediante un pipeline de poda en cascada y destilacion, y las de 1,3B incorporan Sliding Window Attention en un esquema hibrido 3:1 con ventana de 1024 y YaRN en las capas de atencion completa. Kakao declara que no se usaron datos de usuarios de Kakao ni en preentrenamiento ni en postentrenamiento.

Esta release concreta no reentrena el modelo: Xylolabs convierte el checkpoint kakaocorp/kanana-2-3b-instruct (revision 6a5d7889964c) a binarios de contexto QNN para la NPU Hexagon, con cuantizacion W4A16 en los pesos, W8A16 en la cabeza LM y cache KV en UINT8. Los binarios se dividen en 4 shards repartidos en 2 dominios de proteccion y se ejecutan con el backend onnxruntime-qnn. El contexto efectivo de los binarios queda fijado en 1024 tokens. El repositorio incluye scripts `run_qnn_llm.py` y `qnn_multipd.py`, reemplazados el 2026-12-29 para que la NPU lance un error al rechazar un fichero de pesos en lugar de bloquear la placa.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en coreano e ingles.
- Razonamiento y respuesta a preguntas, con soporte de modo de razonamiento (etiquetas think) heredado del modelo instruct base.
- Conversacion multiturno dentro de la ventana de contexto de 1024 tokens de los binarios QNN.
- Ejecucion en NPU Hexagon mediante ONNX Runtime QNN, sin necesidad de GPU.
- Despliegue en dispositivos con Qualcomm Snapdragon/DragonWing (HTP v68 y compatibles con fastrpc 1.0.7).
- Ejecucion multiproceso/multi-dominio de proteccion (2-PD Multi-PD) segun la configuracion de benchmarks.
- No se documentan capacidades de vision, audio ni tool calling especificas en la informacion disponible.

## Casos de uso

- Asistentes en dispositivo para dispositivos embebidos: el modelo corre en la NPU Hexagon con ~365 MB de RSS en decodificacion, lo que permite integrar un chatbot local en placas con memoria limitada sin GPU.
- Aplicaciones de automatizacion del hogar o industrial en coreano: la ventana de 1024 tokens es suficiente para comandos y dialogos cortos, y la ejecucion local evita enviar datos a la nube.
- Traduccion y asistencia bilingue coreano-ingles: el modelo cubre ambos idiomas y puede generar respuestas o resumenes cortos en portatiles o terminales con Snapdragon.
- Prototipado de pipelines ONNX Runtime QNN: los scripts `run_qnn_llm.py` y `qnn_multipd.py` sirven como referencia para validar la ejecucion de LLMs en NPU y medir prefill/decode con `pp128` y `tg32`.
- Clasificacion y extraccion de informacion breve: con prompts cortos y contexto de 1024 tokens, es adecuado para etiquetado de textos, extraccion de campos y respuestas estructuradas en local.
- Evaluacion de cuantizacion W4A16/W8A16 en hardware real: los binarios y el repositorio `npu-benchmarks` permiten reproducir mediciones de 89,84 tok/s de prefill y 5,01 tok/s de decode en QCS6490.
- Generacion de texto offline en vehiculos o equipos de campo con DragonWing: el bajo consumo y la ausencia de dependencia de red son adecuados para entornos sin conectividad.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024, AR=64 en prefill y AR=1 en decode, 2-PD Multi-PD):

| Hardware | Precision | Binarios de decode | Prefill (pp128) | Decode (tg32) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + W8 head | 1.946,8 MB | 89,84 tok/s | 5,01 tok/s | 365 MB / 52,8 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (placa QCS6490 DragonWing) como hardware de referencia; se requiere `onnxruntime-qnn` y, con fastrpc 1.0.7, el paquete `fastrpc-dev`.
- Memoria: binarios de decodificacion de 1.946,8 MB y RSS medido de 365 MB durante la ejecucion; el repositorio completo ocupa 4,2 GB.
- Contexto fijo de 1024 tokens en los binarios QNN, con AR=64 en prefill y AR=1 en decode.
- No se especifican requisitos de VRAM para GPU ni compatibilidad con CUDA en la informacion disponible.
- Despliegue mediante ONNX Runtime QNN (`run_qnn_llm.py`, `qnn_multipd.py`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos binarios.
- Rendimiento medido: 89,84 tok/s de prefill y 5,01 tok/s de decode en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-QC (esta ficha) | ~3B | 1024 tokens en binarios QNN (base hasta 32K) | QNN / Hexagon NPU | Kanana Open License | Hugging Face, 4,2 GB |
| kakaocorp/kanana-2-3b-instruct | ~3B | hasta 32K segun la model card | Pesos HF originales | Kanana Open License | Hugging Face |
| kakaocorp/kanana-2-1.3b-instruct | 1,3B | hasta 32K con SWA | Pesos HF, orientado a on-device | Kanana Open License | Hugging Face |
| kanana-2-3b-base | ~3B | no disponible en la informacion | Pesos HF | Kanana Open License | Hugging Face |

## Limitaciones y advertencias

- Contexto reducido a 1024 tokens en los binarios QNN, muy inferior a los 32K del modelo base; no apto para tareas de contexto largo sin recompilar.
- Solo coreano e ingles; no hay soporte documentado de otros idiomas.
- La licencia Kanana Open License impone cumplimiento de las leyes aplicables y de las Guidelines for Responsible AI de Kakao, extensivas a terceros que reciban los ficheros; conviene revisar el texto completo antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Riesgo de alucinacion inherente a un modelo de 3B cuantizado a W4A16; conviene validar salidas en produccion.
- Dependencia de hardware especifico (NPU Hexagon y versiones concretas de fastrpc); los binarios no son portables a GPU o CPU sin conversion.
- El changelog advierte de que versiones anteriores de los scripts podian bloquear la placa al rechazar la NPU un fichero de pesos; usar la version del 2026-12-29.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; soporte de la comunidad no verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-QC
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-3b-instruct-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- Coleccion Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Guidelines for Responsible AI de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
