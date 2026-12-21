# Xylolabs/MiniCPM5-1B-QC

## Resumen

MiniCPM5-1B-QC es una version cuantizada de openbmb/MiniCPM5-1B, un modelo de lenguaje de 1.000 millones de parametros, empaquetada como context binaries de QNN para ejecutarse sobre la NPU Hexagon de Qualcomm. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y su proposito es llevar la inferencia de un LLM de ~1B a hardware movil y de borde con aceleracion NPU, en lugar de GPU o CPU.

El repositorio contiene los pesos en formato ONNX/ONNX Runtime con el execution provider QNN, cuantizados en W4A16 (pesos de 4 bits, activaciones de 16 bits) con cabeza LM de 8 bits y cache KV tambien de 8 bits, con una longitud de contexto configurada de 1024 tokens. El modelo base es MiniCPM5-1B, de la familia MiniCPM de OpenBMB, y hereda su licencia Apache-2.0.

Es relevante porque demuestra un caso real de despliegue LLM en NPU de Qualcomm con metricas medidas: sobre un QCS6490 DragonWing (Hexagon HTP v68) alcanza 611,27 tokens/s en prefill (pp128) y 22,04 tokens/s en generacion (tg32), con un consumo de memoria RSS de 176 MB y 59,8 °C de temperatura. El interes practico esta en el binario de 350,4 MB (AR=64) frente a los 549,6 MB (AR=1), que permite encajar el modelo en dispositivos con memoria muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-1B); empaquetado como QNN context binaries / ONNX Runtime con execution provider QNN |
| Parametros totales | 1.000 millones (1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en la cuantizacion) |
| Tipos de cuantizacion | W4A16 para pesos, LM head en 8 bits, cache KV en 8 bits (UINT8) |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (libreria onnxruntime), mas script de inferencia en Python |
| Tamano del repo | 1,3 GB |
| Binario AR=1 / AR=64 | 549,6 MB / 350,4 MB |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68 en las pruebas) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-1B es un transformer denso de 1.000 millones de parametros desarrollado por OpenBMB. Esta ficha cubre la version cuantizada por Xylolabs, de modo que los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en el empaquetado para NPU: los pesos se convierten a W4A16 con cabeza LM y cache KV en 8 bits, y se compilan a context binaries de QNN para el Hexagon Tensor Processor de Qualcomm. Se ofrecen dos variantes de binario segun el factor de autoregressive decoding (AR=1 y AR=64), que intercambian tamano en disco (549,6 MB frente a 350,4 MB) y presumiblemente latencia o reutilizacion de buffers. El repositorio incluye un script `run_qnn_llm.py` que ejecuta la inferencia sobre `onnxruntime-qnn` con un prompt de texto.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Modelo de proposito general de 1B parametros: razonamiento basico, redaccion, resumen y respuesta a preguntas.
- Generacion de codigo y matematicas a nivel basico, limitado por el tamano de 1B parametros.
- Inferencia en dispositivo (on-device) sobre NPU Qualcomm Hexagon, sin necesidad de GPU.
- Contexto corto de 1024 tokens, adecuado para tareas de una sola vuelta o conversaciones breves.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes de voz o texto en dispositivos moviles y de borde: con 1024 tokens de contexto y 22 tokens/s de generacion sobre un QCS6490, el modelo puede gestionar respuestas cortas en local sin enviar datos a la nube, lo que reduce latencia y cumple requisitos de privacidad.
- Clasificacion y etiquetado de texto en el dispositivo: tareas como deteccion de intencion, moderacion de contenido o enrutado de consultas en aplicaciones Android/Windows on Snapdragon, donde el modelo cabe en 350-550 MB de almacenamiento y 176 MB de RSS.
- Autocompletado y sugerencias en editores o teclados: la ventana de 1024 tokens y el throughput de 22 tokens/s permiten sugerencias de una o dos frases con latencia aceptable en hardware de gama media.
- Resumen de notificaciones o correos en el dispositivo: el modelo puede condensar mensajes cortos en ingles, chino o coreano antes de mostrarlos al usuario, evitando subir contenido sensible.
- Prototipado de pipelines LLM en NPU: el repositorio y la guia de Model Zoo permiten a desarrolladores validar inferencia QNN con un modelo de referencia antes de portar modelos mayores o propios.
- Traduccion de frases cortas entre ingles, chino y coreano en aplicaciones de viaje o mensajeria, siempre dentro del limite de 1024 tokens de contexto.
- Evaluacion comparativa de cuantizacion W4A16 en Hexagon: util como baseline reproducible para medir el impacto de precision y tamano de binario (AR=1 frente a AR=64) en latencia y consumo.

## Benchmarks y rendimiento

Datos medidos por el autor sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 549,6 MB / 350,4 MB | 611,27 | 22,04 | 176 MB / 59,8 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores son exclusivamente de rendimiento y recursos en el hardware indicado.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para NPU Qualcomm Hexagon, no para GPU. El consumo de memoria del sistema medido es de 176 MB de RSS.
- Almacenamiento: 549,6 MB (binario AR=1) o 350,4 MB (binario AR=64); el repositorio completo ocupa 1,3 GB.
- GPU recomendadas: no aplica. El execution provider es QNN sobre Hexagon; no se documenta soporte para CUDA, ROCm ni Metal en esta publicacion.
- Hardware de referencia: Qualcomm QCS6490 DragonWing con Hexagon HTP v68. No se especifican otros SoC compatibles en la informacion disponible.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 611,27 tokens/s en prefill de 128 tokens (pp128) y 22,04 tokens/s en generacion de 32 tokens (tg32) sobre el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B-QC (este) | 1B | 1024 | ONNX/QNN, NPU Hexagon | Apache-2.0 | Hugging Face (134 descargas) |
| openbmb/MiniCPM5-1B | 1B | no disponible en la informacion | Pesos originales (safetensors) | Apache-2.0 | Hugging Face |
| Otros modelos de ~1B para borde | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de otros modelos de 1B orientados a NPU. Frente a MiniCPM5-1B original, la version QC sacrifica precision (W4A16 + KV en 8 bits) y reduce el contexto a 1024 tokens a cambio de ejecucion nativa en NPU con un footprint de 350-550 MB.

## Limitaciones y advertencias

- La cuantizacion W4A16 con cache KV en 8 bits y cabeza LM en 8 bits introduce perdida de precision frente al modelo base; no se publican evaluaciones de calidad que cuantifiquen esa degradacion.
- Contexto limitado a 1024 tokens: no es adecuado para documentos largos, RAG con muchos fragmentos ni conversaciones multi-turno extensas.
- Solo tres idiomas declarados (ingles, chino y coreano); el espanol no esta soportado de forma explicita.
- Riesgo de alucinacion propio de un modelo de 1B parametros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Dependencia de hardware Qualcomm Hexagon: no es portable a GPU o CPU sin reconvertir los pesos; el despliegue esta atado a `onnxruntime-qnn` y a SoC compatibles.
- Proyecto comunitario independiente: el autor declara no estar afiliado, respaldado ni patrocinado por Qualcomm; no hay garantia de soporte ni de actualizaciones.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero conviene revisar el fichero NOTICE del repositorio por avisos de terceros.
- El repositorio tiene muy poca traccion (134 descargas, 0 likes) y fue creado y actualizado en diciembre de 2026; no hay historial de mantenimiento.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido; si se necesitan, habria que implementarlas en la capa de aplicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-QC
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/minicpm5-1b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio Tensix BFP GPTQ (assets y proyecto): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repositorio de Hugging Face)
- LICENSE y NOTICE (dentro del repositorio de Hugging Face)
