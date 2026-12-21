# Xylolabs/MiniCPM5-2B-QC

## Resumen

MiniCPM5-2B-QC es una cuantizacion del modelo base openbmb/MiniCPM5-2B (2.000 millones de parametros) publicada por Xylolabs en formato de contextos binarios QNN para la NPU Hexagon de Qualcomm. No es un modelo nuevo, sino un artefacto de despliegue: pesos cuantizados a W4A16 con cabeza LM de 8 bits y cache KV de 8 bits, empaquetados como binarios ejecutables sobre el runtime onnxruntime-qnn.

El modelo resuelve un problema muy concreto: ejecutar inferencia de un LLM de 2B en hardware movil o de borde con aceleracion NPU de Qualcomm (Hexagon HTP), donde el stack de software habitual (llama.cpp, vLLM) no aprovecha el acelerador. Con un tamaño de contexto de 1024 tokens, esta pensado para tareas de generacion de texto cortas y de baja latencia en dispositivos con recursos limitados.

Es relevante ahora porque el despliegue en NPU de borde se ha convertido en una alternativa realista a la inferencia en la nube para aplicaciones on-device, y este repositorio ofrece un paquete listo para ejecutar con un script de referencia (`run_qnn_llm.py`) y benchmarks medidos sobre un QCS6490 DragonWing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-2B; detalles internos no disponibles en esta ficha) |
| Parametros totales | 2B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cabeza LM en 8 bits, cache KV en 8 bits (UINT8) |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn), 2.8 GB de repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base openbmb/MiniCPM5-2B, un transformer de 2.000 millones de parametros. Esta ficha no documenta el proceso de entrenamiento del modelo original (numero de tokens, composicion del dataset, si hubo RLHF o DPO), por lo que esos datos deben consultarse en la model card de openbmb/MiniCPM5-2B.

La contribucion de esta variante es exclusivamente la cuantizacion y el empaquetado para NPU: los pesos se cuantizan a W4A16, la cabeza de salida a 8 bits y la cache KV a UINT8, y se compilan como contextos binarios QNN para el Hexagon HTP (v68 en las pruebas publicadas). El repositorio incluye un script de ejecucion (`run_qnn_llm.py`) y binarios diferenciados para decodificacion autorregresiva con `AR=1` y `AR=64`, con tamanos de 1.288,2 MB y 1.025,2 MB respectivamente.

## Capacidades

- Generacion de texto en ingles, chino y coreano.
- Inferencia acelerada en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- Decodificacion autorregresiva con dos variantes de binario (`AR=1` y `AR=64`) para ajustar latencia y memoria.
- Contexto de 1024 tokens, adecuado para prompts cortos y respuestas acotadas.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes on-device en dispositivos con SoC Qualcomm: el modelo se ejecuta sobre la NPU Hexagon sin depender de la nube, con un consumo de memoria RSS de 181 MB medido en QCS6490, lo que lo hace viable en equipos de borde con RAM limitada.
- Clasificacion y resumen de textos cortos en ingles, chino o coreano: con 1024 tokens de contexto y una tasa de generacion de 10,54 tokens/s, es adecuado para tareas de resumen de mensajes o extraccion de informacion en local.
- Autocompletado y generacion de respuestas en aplicaciones de mensajeria embebidas: la variante `AR=64` reduce el tamano del binario a 1.025,2 MB y permite procesar lotes de tokens con menor huella.
- Prototipado de pipelines de IA en robotica o IoT con SoC DragonWing: el repositorio incluye benchmarks y un script de ejecucion que facilita la integracion en firmware o aplicaciones de borde.
- Evaluacion de cuantizacion W4A16 en NPU: util para investigadores que comparan precision y throughput de esquemas de cuantizacion sobre Hexagon HTP frente a CPU o GPU.
- Despliegue de demos offline en ferias o entornos sin conectividad: al ser un paquete autocontenido de 2,8 GB con dependencias pip minimas, se puede instalar y ejecutar sin infraestructura de servidor.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 1.288,2 MB / 1.025,2 MB | 287,00 | 10,54 | 181 MB / 58,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores son exclusivamente de rendimiento de inferencia y consumo en el hardware indicado.

## Requisitos de hardware

- VRAM/RAM: el binario ocupa entre 1.025,2 MB y 1.288,2 MB; el RSS medido en ejecucion es de 181 MB sobre QCS6490.
- GPU/NPU recomendadas: NPU Hexagon HTP v68 (Qualcomm QCS6490 DragonWing) es el hardware validado en los benchmarks publicados. No se documenta soporte para A100, H100 ni RTX 4090, ya que el paquete esta compilado para QNN.
- Cabe en hardware de borde con SoC Qualcomm; no esta pensado para GPU de consumo con CUDA.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn; el repositorio incluye `run_qnn_llm.py` como script de referencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 287,00 tokens/s en prefill (`pp128`) y 10,54 tokens/s en generacion (`tg32`) sobre QCS6490 en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-QC (este) | 2B | 1024 | ONNX/QNN para Hexagon NPU | Apache-2.0 | Hugging Face (Xylolabs) |
| openbmb/MiniCPM5-2B | 2B | no disponible en esta ficha | Safetensors (modelo base) | Apache-2.0 | Hugging Face (openbmb) |
| Alternativas cuantizadas para NPU Qualcomm | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es frente al modelo base: MiniCPM5-2B-QC sacrifica precision (W4A16, KV en 8 bits) y reduce el contexto a 1024 tokens a cambio de ejecucion acelerada en NPU Hexagon. No se dispone de datos de otros modelos cuantizados para QNN en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A16 con cache KV en UINT8 introduce perdida de precision frente al modelo base; no se han publicado evaluaciones de calidad que cuantifiquen esa degradacion.
- El contexto esta limitado a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo se soportan ingles, chino y coreano; no hay soporte documentado de castellano.
- El paquete esta compilado especificamente para NPU Hexagon (HTP v68 validado); no es portable a GPU CUDA ni a CPU sin recompilacion.
- Licencia Apache-2.0 heredada del modelo base; se recomienda revisar el fichero NOTICE del repositorio para obligaciones de atribucion.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Riesgo de alucinacion inherente a un modelo de 2B; no se documentan mecanismos de mitigacion en esta ficha.
- El repositorio tiene 129 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-QC
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/minicpm5-2b-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
