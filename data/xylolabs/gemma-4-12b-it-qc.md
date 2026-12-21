# Xylolabs/gemma-4-12B-it-QC

## Resumen

`Xylolabs/gemma-4-12B-it-QC` es una distribucion cuantizada y empaquetada de `google/gemma-4-12B-it` orientada a ejecucion en la NPU Hexagon de Qualcomm. El autor, Xylolabs, no publica pesos en formato generico (safetensors o GGUF), sino context binaries de QNN (`onnxruntime-qnn`) listos para cargar en el runtime de ONNX Runtime sobre aceleradores Hexagon HTP v68. El modelo base es un decoder Gemma 4 de 12.000 millones de parametros y 48 capas, con capacidades multimodales nativas (texto, imagen, video y audio) y una ventana de contexto de hasta 256K tokens.

La relevancia de esta ficha radica en que muestra un patron de despliegue en el borde (edge) muy concreto: el modelo se particiona en 16 context binaries con pesos compartidos (esquema `AR=64`/`AR=1`), se cuantiza a `W4A16` con cache KV en `UINT8` y se reparte la cabeza LM en tres piezas `W8A16` sobre cinco dominios de proteccion FastRPC. El resultado es un paquete de 9,0 GB en el repositorio que, segun el autor, ocupa 6.899,2 MB de binarios en el dispositivo y funciona con `ctx_len=1024`.

El proyecto se declara como iniciativa comunitaria independiente, sin afiliacion con Qualcomm, y hereda la licencia Apache 2.0 del modelo base de Google DeepMind.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 48 capas (Gemma 4, familia multimodal encoder-free) |
| Parametros totales | 12B (modelo base `google/gemma-4-12B-it`) |
| Parametros activos | no disponible (variante densa; la familia Gemma 4 tambien incluye variantes MoE, pero esta es 12B densa) |
| Longitud de contexto | Hasta 256K tokens en el modelo base; los context binaries publicados usan `ctx_len=1024` |
| Tipos de cuantizacion | `W4A16` en el decoder, `W8A16` en la cabeza LM, cache KV en `UINT8` |
| Idiomas soportados | Ingles, coreano y multilingue (el modelo base declara mas de 140 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Context binaries de QNN para `onnxruntime-qnn` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un decoder transformer de 48 capas perteneciente a la familia Gemma 4 de Google DeepMind. La familia combina arquitecturas densas y Mixture-of-Experts; la variante de 12B es densa y se presenta como un modelo multimodal "unificado" y sin encoder separado: procesa texto, imagen con relacion de aspecto y resolucion variables, video y audio de forma nativa, generando salida de texto. Incorpora modos de razonamiento configurables (etiquetas think), soporte nativo del rol `system` en el prompt y function calling nativo.

Esta publicacion concreta no reentrena el modelo: aplica una cuantizacion post-entrenamiento y un particionado especifico para Hexagon. El pipeline descrito por el autor divide las 48 capas en 16 context binaries con pesos compartidos en dos relaciones de aspecto (`AR=64` y `AR=1`), reparte la cabeza LM en tres piezas `W8A16` y distribuye la carga entre cinco dominios de proteccion FastRPC. El objetivo es reducir la huella de memoria y aprovechar la memoria de la NPU en SoCs Qualcomm como el QCS6490 DragonWing (Hexagon HTP v68). No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprension multimodal nativa: texto, imagen, video y audio en el modelo base; en esta distribucion la salida es texto.
- Generacion de codigo y matematicas, con mejoras declaradas por Google en benchmarks de programacion.
- Function calling y tool calling nativos, orientados a agentes autonomos.
- Razonamiento multi-paso y soporte de rol `system` nativo para conversaciones estructuradas.
- Capacidades multilingues: el modelo base declara mas de 140 idiomas; la model card de esta ficha lista ingles, coreano y multilingue.
- Ejecucion en dispositivo (on-device) sobre NPU Hexagon mediante `onnxruntime-qnn`, sin GPU dedicada.

## Casos de uso

- Asistentes locales en dispositivos Qualcomm: el paquete de context binaries permite ejecutar un modelo de 12B en un SoC como el QCS6490 sin GPU, con 6.899,2 MB de binarios y 627 MB de RSS, adecuado para asistentes embebidos en equipos industriales, robots o dispositivos de borde.
- Procesamiento de documentos con imagen y audio en el borde: el modelo base acepta imagen, video y audio de forma nativa, por lo que puede usarse para extraer informacion de capturas, fotos o grabaciones en entornos sin conectividad, siempre que se respete la ventana de 1024 tokens de los binarios publicados.
- Clasificacion y resumen de texto en coreano e ingles: la model card declara soporte de ambos idiomas, util para pipelines de atencion al cliente o moderacion en mercados coreano-parlantes.
- Generacion de codigo asistida en estaciones de trabajo con NPU: con function calling nativo, el modelo puede integrarse en herramientas de edicion que invoquen APIs locales, aunque el rendimiento de decodificacion (1,16 tok/s) limita su uso interactivo.
- Agentes de automatizacion de bajo consumo: el particionado en cinco dominios FastRPC y la cache KV en `UINT8` reducen la memoria, lo que permite desplegar agentes multi-paso en dispositivos con presupuesto de RAM ajustado.
- Evaluacion y prototipado de despliegue QNN: el repositorio incluye `run_gemma4_qcs6490.py` y `verify_prompts.json`, lo que lo convierte en una referencia practica para validar cuantizacion `W4A16`/`W8A16` en Hexagon antes de pasar a produccion.

## Benchmarks y rendimiento

El autor publica una medicion en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `pp128`/`tg32`, `ctx_len=1024`, 5 dominios de proteccion con pesos compartidos `AR=64`/`AR=1`):

| Hardware | Precision | Binarios (AR1+cabeza) | Prefill (`pp128`) | Decode (`tg32`) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + cabeza W8 | 6.899,2 MB | 31,06 tok/s | 1,16 tok/s | 627 MB / 49,6 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible para esta distribucion cuantizada. El autor remite a `BENCHMARKS.md` y al repositorio `XylolabsInc/npu-benchmarks` para resultados completos de verificacion.

## Requisitos de hardware

- VRAM/RAM: los binarios ocupan 6.899,2 MB en el dispositivo y el proceso consume 627 MB de RSS en la medicion del autor; el repositorio completo pesa 9,0 GB.
- GPU recomendadas: no aplica; el paquete esta pensado para la NPU Hexagon HTP v68 de Qualcomm (por ejemplo, QCS6490 DragonWing). No se proporcionan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no disponible; el formato QNN no es ejecutable en GPU de consumo sin reconversion.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con `numpy`, `tokenizers` y `huggingface-hub`; el autor incluye el script `run_gemma4_qcs6490.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 31,06 tok/s en prefill (`pp128`) y 1,16 tok/s en decodificacion (`tg32`) sobre QCS6490 DragonWing en modo `burst`; temperatura medida de 49,6 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-12B-it-QC` | 12B | 256K en el base; 1024 en los binarios | Context binaries QNN para Hexagon | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `google/gemma-4-12B-it` | 12B | Hasta 256K | Pesos originales del modelo base | Apache 2.0 | Hugging Face, modelo oficial de Google DeepMind |
| Gemma 4 26B A4B | 26B totales (MoE, 4B activos) | 256K | Pesos originales | Apache 2.0 | Familia oficial Gemma 4 |
| Gemma 4 31B | 31B | 256K | Pesos originales | Apache 2.0 | Familia oficial Gemma 4 |

La comparativa se limita a la familia Gemma 4 porque la informacion disponible no incluye datos de modelos de terceros equivalentes en despliegue QNN. Frente al modelo base, esta distribucion sacrifica la ventana de contexto (1024 frente a 256K) y la precision (`W4A16`/`W8A16`) a cambio de ejecucion en NPU Hexagon.

## Limitaciones y advertencias

- La ventana de contexto efectiva de los binarios publicados es de 1024 tokens, muy inferior a los 256K del modelo base; no sirve para tareas que requieran contexto largo sin regenerar los binarios.
- El throughput de decodificacion (1,16 tok/s) es bajo para uso interactivo; el prefill (31,06 tok/s) tambien limita aplicaciones en tiempo real.
- La cuantizacion `W4A16` y la cache KV en `UINT8` pueden degradar la calidad respecto al modelo base; no se publican evaluaciones de calidad en la informacion disponible.
- El paquete solo es ejecutable en hardware Qualcomm compatible con Hexagon HTP v68 y `onnxruntime-qnn`; no hay formato GGUF ni safetensors para otros backends.
- La model card lista ingles, coreano y multilingue, pero no se detalla el rendimiento por idioma; el modelo base declara mas de 140 idiomas.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son heredados del modelo base de Google DeepMind.
- El proyecto es comunitario e independiente, sin afiliacion ni respaldo de Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- La licencia Apache 2.0 se hereda de `google/gemma-4-12B-it`; conviene revisar `LICENSE` y `NOTICE` del repositorio antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un nivel de validacion externa muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-QC
- Modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-12b-it-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
