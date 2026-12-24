# Xylolabs/kanana-2-3b-instruct-QC

## Resumen

kanana-2-3b-instruct-QC es una compilacion cuantizada del modelo kakaocorp/kanana-2-3b-instruct, preparada por Xylolabs como binarios de contexto QNN para ejecutarse en la NPU Hexagon de Qualcomm. El modelo original es un SLM de 3.000 millones de parametros desarrollado por Kakao y entrenado desde cero sobre clusters de TPU, con soporte nativo de coreano e ingles y una ventana de contexto de hasta 32.768 tokens.

Esta version concreta no es un checkpoint de pesos estandar, sino un paquete de inferencia para ONNX Runtime con el proveedor QNN. La cuantizacion es W4A16 en los pesos (con la cabeza LM en W8A16), la cache KV se almacena en UINT8 y la longitud de contexto efectiva se recorta a 1.024 tokens, repartida en cuatro shards sobre dos dominios de proteccion. El repositorio ocupa 4,2 GB.

Su relevancia radica en que permite ejecutar un SLM de 3B en hardware Qualcomm de bajo consumo sin GPU dedicada: en un QCS6490 DragonWing con Hexagon HTP v68 alcanza 89,84 tok/s en prefilling y 5,01 tok/s en decodificacion con tan solo 365 MB de RSS. Es una pieza util para aplicaciones on-device en coreano y ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 32 capas con GQA (según ficha; el paquete QNN se describe como "32-layer GQA decoder") |
| Parametros totales | ~3.000 millones (derivado del nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; 1.024 tokens en esta compilacion QNN (`ctx_len=1024`) |
| Tipos de cuantizacion | Pesos W4A16, cabeza LM W8A16, cache KV UINT8 |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | kanana-open-license (otra, con texto en LICENSE) |
| Formato de pesos | Binarios de contexto QNN (QNN context binaries) dentro de ONNX Runtime con `onnxruntime-qnn` |

## Arquitectura y entrenamiento

El modelo base es un decoder transformer de 32 capas con Grouped Query Attention, entrenado por Kakao desde cero sobre clusters de TPU y refinado mediante supervised fine-tuning y refuerzo (RL) en la fase de post-entrenamiento. La generacion Kanana-2, de la que forma parte, se presenta con tres tamanos (3B, 1.3B y 0.9B); el 3B es el modelo "grande" de la serie, mientras que el 1.3B se obtiene por cascade pruning y distillation. Los modelos 1.3B incorporan Sliding Window Attention (SWA) en un esquema 3:1 y YaRN en las capas de atencion completa, pero la informacion disponible no indica que el 3B emplee esas optimizaciones, por lo que no debe asumirse.

La innovacion clave de la version -QC reside en la ingenieria de despliegue: el modelo se compila a binarios QNN ejecutables en Hexagon HTP (v68 en el benchmark publicado), con cuatro shards distribuidos en dos dominios de proteccion, W4A16 en los pesos y W8A16 en la cabeza LM. La cuantizacion y la compilacion reducen la memoria de 6-7 GB habituales en fp16 a un paquete de 4,2 GB y a un pico de RSS de 365 MB durante la inferencia en el SoC. El tokenizer es el "kanana-2 tokenizer", que segun el fabricante mejora la eficiencia de tokenizacion en coreano mas de un 30% frente a la generacion anterior.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en coreano e ingles.
- Razonamiento y tareas de lenguaje general, mejorados segun el fabricante mediante SFT y RL.
- Generacion de codigo y matematicas: no se detalla en la informacion disponible; debe validarse antes de usarse en produccion.
- Multi-turno conversacional con ventana de contexto de 1.024 tokens en esta compilacion QNN (32.768 en el modelo base sin cuantizar).
- Ejecucion en NPU de Qualcomm sin dependencia de GPU, mediante `onnxruntime-qnn`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Asistentes on-device en coreano: aplicaciones para smartphones, wearables o dispositivos IoT con SoC Qualcomm pueden integrar el paquete QNN para responder consultas del usuario en local sin enviar datos a la nube, gracias a los 365 MB de RSS medidos en QCS6490.
- Traduccion y procesamiento de texto coreano-ingles en el borde: el tokenizer kanana-2 y el soporte bilingue encajan en tareas de resumen o clasificacion de textos cortos, siempre respetando el limite de 1.024 tokens.
- Sistemas de atencion al cliente en in-store kiosks o terminales Android con SoC Qualcomm: conversaciones cortas multi-turno con latencia fija sobre la NPU, sin coste de GPU ni de servidor.
- Automatizacion industrial o robótica ligera con QCS6490 y similares: procesado de comandos en lenguaje natural y generacion de respuestas cortas en el dispositivo, donde el overheating o el consumo energetico son limitantes (52,8 °C medidos en el benchmark).
- Prototipado y evaluacion de NPU Hexagon: investigacion sobre deployment de SLMs en hardware Qualcomm usando `run_qnn_llm.py` y los scripts de benchmarks en `XylolabsInc/npu-benchmarks`.
- Aplicaciones embebidas que requieren baja memoria: con 365 MB de RSS, el modelo puede convivir con otras tareas en dispositivos de memoria restringida donde un transformer de 3B en fp16 no cabria.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`, `AR=64` para prefill y `AR=1` para decode, 2-PD Multi-PD):

| Hardware | Precision | Binarios de decode | Prefill (`pp128`) | Decode (`tg32`) | RSS / Temperatura |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + W8 head | 1.946,8 MB | 89,84 tok/s | 5,01 tok/s | 365 MB / 52,8 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto (ejecucion en NPU); en memoria del SoC el paquete ocupa 1.946,8 MB de binarios de decode y la inferencia consume unos 365 MB de RSS.
- Hardware objetivo: Qualcomm Hexagon HTP v68 (QCS6490 DragonWing) segun el benchmark publicado. Otros SoC Qualcomm con soporte QNN no estan validados en la informacion disponible.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no aplica; los binarios QNN son especificos de Hexagon y no se ejecutan en CUDA. El modelo base si podria ejecutarse en GPU, pero esta cuantizacion QNN no.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con `run_qnn_llm.py` del propio repositorio. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI para esta compilacion.
- Latencia y throughput: 89,84 tok/s en prefill (`pp128`) y 5,01 tok/s en decode (`tg32`) en QCS6490 con modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-QC (este) | ~3B | 1.024 tokens (32.768 en base) | NPU Hexagon (QNN) | kanana-open-license | Hugging Face, ONNX Runtime |
| kakaocorp/kanana-2-3b-instruct | ~3B | 32.768 tokens | GPU/CPU (checkpoint estandar) | kanana-open-license | Hugging Face |
| kakaocorp/kanana-2-1.3b-instruct | ~1,3B | 32.768 tokens | On-device / GPU/CPU | kanana-open-license | Hugging Face |

La comparativa mas directa es con su modelo base: el -QC sacrifica la ventana de 32K por 1K y la portabilidad a GPU a cambio de ejecutarse en NPU Hexagon con bajo consumo. El 1.3B es una alternativa mas ligera de la misma familia con SWA, aunque con menos capacidad general.

## Limitaciones y advertencias

- Ventana de contexto reducida a 1.024 tokens en esta compilacion: no apta para tareas que requieran contexto largo pese a que el modelo base soporte 32K.
- Solo coreano e ingles; el rendimiento en otros idiomas no esta documentado y sera previsiblemente pobre.
- Riesgo de alucinacion propio de un SLM de 3B; no hay benchmarks de calidad publicados para esta cuantizacion W4A16, por lo que puede haber degradacion frente al modelo en precision completa.
- Hardware muy especifico: solo se ha validado en Hexagon HTP v68 (QCS6490); no hay garantia de funcionamiento en otros SoC o versiones de QNN.
- Licencia kanana-open-license ("other"): revisar LICENSE y NOTICE antes de uso comercial; es una licencia propia de Kakao con condiciones que deben verificarse.
- Temperatura medida de 52,8 °C en QCS6490: considerar thermal throttling en dispositivos sin disipacion adecuada.
- Proyecto comunitario: el propio autor declara no estar afiliado ni patrocinado por Qualcomm; el soporte y mantenimiento dependen de Xylolabs.
- No hay evidencia en la informacion disponible de soporte de tool calling, agentes o modos de razonamiento especiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-QC
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Coleccion Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao sobre la serie Kanana-2 SLM: https://tech.kakao.com/posts/826
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/kanana-2-3b-instruct-qc/
- Benchmarks NPU de Xylolabs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (activos del proyecto): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados del repo: BENCHMARKS.md (incluido en el repositorio de Hugging Face)
