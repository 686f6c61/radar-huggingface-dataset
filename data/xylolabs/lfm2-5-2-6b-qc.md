# Xylolabs/LFM2.5-2.6B-QC

## Resumen

LFM2.5-2.6B-QC es una cuantizacion del modelo LiquidAI/LFM2.5-2.6B empaquetada como context binaries de QNN para la NPU Hexagon de Qualcomm, distribuida por Xylolabs. El proyecto no reentrena el modelo: toma los pesos originales de LiquidAI (commit `7141b56cd465`) y los convierte a formato ejecutable por ONNX Runtime con el backend `onnxruntime-qnn`, de modo que el modelo pueda correr en hardware movil y de borde con aceleracion NPU en lugar de CPU o GPU.

El modelo es un decoder de 30 capas con atencion GQA y convolucion corta hibrida (disposicion propia de la familia LFM2), cuantizado en W4A16 con KV cache en UINT8 y una longitud de contexto configurada de 1024 tokens. Esta orientado a generacion de texto en ingles, coreano, chino, japones y otros idiomas multilingues segun la model card.

Su relevancia ahora es practica: demuestra que un modelo de 2.6B puede ejecutarse en un SoC de gama media como el QCS6490 con un consumo de memoria de aproximadamente 237 MB en RSS y temperaturas de 53.5 C, algo interesante para despliegues de inferencia local en dispositivos con Hexagon NPU. El repositorio pesa 3.3 GB y se publica bajo licencia LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder de 30 capas con convolucion corta hibrida y atencion GQA (familia LFM2) |
| Parametros totales | 2.6B (modelo base LiquidAI/LFM2.5-2.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en los binaries QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | Ingles, coreano, chino, japones y multilingue |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiquetada como `other`) |
| Formato de pesos | Context binaries QNN para ONNX Runtime QNN (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a LFM2.5-2.6B de LiquidAI, un decoder de 30 capas que combina convoluciones cortas con atencion de tipo grouped-query attention (GQA). Este diseno hibrido busca reducir el coste computacional frente a un transformer puro con atencion completa, manteniendo capacidad de modelado de secuencias largas. La model card no indica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, por lo que esos datos deben considerarse no disponibles desde este repositorio.

La contribucion de Xylolabs es la cuantizacion y compilacion a QNN: el modelo se convierte a W4A16 con KV cache en UINT8 y se empaqueta como context binaries para el Hexagon Tensor Processor (HTP). La card menciona dos variantes de binario, `AR=1` y `AR=64` (autoregressive 1 y 64), con tamanos de 1.49 GB y 1.23 GB respectivamente sobre QCS6490, lo que sugiere una variante optimizada para decodificacion token a token y otra para procesado por lotes. No se documenta ninguna innovacion adicional de entrenamiento o decodificacion especulativa en el repositorio.

## Capacidades

- Generacion de texto autoregresiva en ingles, coreano, chino, japones y otros idiomas multilingues.
- Razonamiento y conversacion multi-turno limitada a la ventana de 1024 tokens configurada en los binaries.
- Ejecucion en NPU Hexagon mediante ONNX Runtime con backend QNN (`onnxruntime-qnn`).
- Inferencia local en dispositivos moviles y de borde con huella de memoria reducida (aproximadamente 237 MB RSS en benchmarks).
- Variantes de binario para distintos regimenes de decodificacion (`AR=1` y `AR=64`).
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la model card.

## Casos de uso

- Asistentes en dispositivos moviles con SoC Qualcomm: el modelo corre en la NPU Hexagon con un RSS de unos 237 MB, lo que permite ofrecer generacion de texto local sin depender de la nube en telefonos y tablets de gama media-alta.
- Autocompletado y generacion de texto en aplicaciones de borde: con 1024 tokens de contexto y throughput de 9.6 tokens/s en QCS6490, es adecuado para sugerencias y respuestas cortas en pantallas pequenas.
- Traduccion y generacion multilingue ligera: el soporte de en, ko, zh, ja y multilingue lo hace util para localizacion de interfaz y respuestas cortas en varios idiomas en un mismo dispositivo.
- Procesamiento offline de texto en entornos sin conectividad: el paquete es autocontenido (ONNX + QNN) y no necesita descargar pesos en tiempo de ejecucion, lo que simplifica despliegues en campo con conectividad limitada.
- Inferencia dentro de pipelines de procesado de documentos ligeros: la variante `AR=64` permite procesar lotes de prompts cortos con throughput mas alto de prefill (238.74 tokens/s en `pp128`), util para clasificacion o resumen de fragmentos pequenos.
- Prototipado y evaluacion de modelos LFM2 en hardware Qualcomm: el repositorio y la guia de Model Zoo sirven como referencia para equipos que quieran medir rendimiento de LLMs sobre Hexagon antes de llevar modelos mayores a produccion.
- Educacion e investigacion en cuantizacion NPU: al ser un proyecto comunitario independiente con benchmarks abiertos, permite estudiar el efecto de W4A16 y UINT8 KV cache en la calidad de generacion en un modelo de 2.6B.

## Benchmarks y rendimiento

Los unicos benchmarks publicados en la model card son de hardware y precision, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1.49 GB / 1.23 GB | 238.74 | 9.60 | 237 MB / 53.5 C |

No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. La model card remite a `BENCHMARKS.md` para un desglose completo, pero los datos de ese archivo no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- Hardware objetivo: Qualcomm Hexagon NPU, concretamente HTP v68 en el caso de los benchmarks citados (QCS6490 DragonWing). No se documenta ejecucion en CPU o GPU generica mediante este paquete.
- Memoria: aproximadamente 237 MB de RSS en inferencia y binarios QNN de 1.49 GB (`AR=1`) y 1.23 GB (`AR=64`); el repositorio completo ocupa 3.3 GB.
- Opciones de despliegue: ONNX Runtime con backend `onnxruntime-qnn`, junto con `onnxruntime`, `numpy`, `tokenizers<1` y `huggingface-hub` segun instrucciones del autor. No se documenta vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 238.74 tokens/s en prefill (`pp128`) y 9.60 tokens/s en generacion (`tg32`) sobre QCS6490 DragonWing.
- No cabe en GPU de consumo por diseno: el paquete esta orientado a NPU Hexagon, no a CUDA ni a GGUF sobre GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / backend | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-2.6B-QC | 2.6B | 1024 | QNN/ONNX Runtime QNN | LFM Open License v1.0 | Cuantizacion W4A16 para NPU Hexagon |
| LiquidAI/LFM2.5-2.6B | 2.6B | no disponible | Safetensors (original) | LFM Open License v1.0 | Modelo base sin cuantizar para GPU o CPU |
| Xylolabs/LFM2.5-2.6B-QC vs Qwen2.5-3B / Gemma 2 2B | no disponible | no disponible | no disponible | no disponible | No hay datos de comparativa en la informacion disponible |

El unico comparable directo documentado es LiquidAI/LFM2.5-2.6B, del que este repositorio es una cuantizacion. Para alternativas de otros proveedores no se dispone de datos de rendimiento ni de compatibilidad con QNN en la informacion proporcionada, por lo que la comparativa numerica queda marcada como no disponible.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en los binaries QNN, muy por debajo de las ventanas tipicas de uso conversacional largo; no sirve para agentes que dependan de contexto extenso.
- Proyecto comunitario independiente de terceros (Xylolabs), no afiliado ni respaldado por Qualcomm ni por LiquidAI; las marcas Qualcomm, Dragonwing y Hexagon se mencionan con fines identificativos.
- Licencia LFM Open License v1.0: antes de uso comercial conviene revisar los terminos exactos en `LICENSE` y `NOTICE`, porque la licencia se etiqueta como `other` en el repositorio.
- Requiere hardware Qualcomm Hexagon con HTP compatible; no es portable a GPU NVIDIA ni a otros aceleradores sin reconversion.
- Riesgo de alucinacion tipico de un LLM de 2.6B cuantizado a W4A16; la cuantizacion a 4 bits puede degradar sensiblemente la calidad respecto al modelo base, y no hay evaluaciones de calidad en la informacion disponible que lo confirmen o descarten.
- El rendimiento de generacion (9.60 tokens/s en `tg32`) es moderado y limita experiencias interactivas en tiempo real.
- Los idiomas listados en la metadata (en, ko, zh, ja, multilingual) no son exclusivos: no consta castellano como idioma declarado, por lo que su calidad en espanol no esta verificada.
- Datos ausentes en la ficha: no hay documentacion sobre datos de entrenamiento, sesgos, politicas de seguridad ni licencias de terceros embebidas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-2.6B-QC
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/lfm2.5-2.6b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B/tree/7141b56cd4650af95c7c7b86983443aed050c96a
- Referencia de benchmarks detallados: `BENCHMARKS.md` (en el repositorio de Hugging Face)
- Licencia del modelo base: `LICENSE` y `NOTICE` en el repositorio de Hugging Face
