# Xylolabs/DeepSeek-R1-Distill-Qwen-1.5B-QC

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-QC es una version cuantizada y empaquetada como binarios de contexto QNN del modelo DeepSeek-R1-Distill-Qwen-1.5B, distribuida por Xylolabs. El modelo original es un decoder destilado de razonamiento de 28 capas derivado de la familia DeepSeek-R1 y basado en la arquitectura Qwen; esta variante adapta los pesos para ejecutarse sobre la NPU Hexagon de Qualcomm mediante el backend `onnxruntime-qnn`.

El paquete esta pensado para despliegue en el borde (edge), concretamente en el SoC QCS6490 DragonWing con Hexagon HTP v68. Emplea cuantizacion W4A16 (pesos de 4 bits, activaciones de 16 bits) con cache KV en UINT8 y una longitud de contexto de 1024 tokens, lo que reduce el peso de los binarios a entre 702 MB y 925 MB segun el modo de ejecucion.

Su relevancia radica en que demuestra la ejecucion de un modelo de razonamiento de 1.5 mil millones de parametros en hardware movil/embebido con aceleracion NPU, con tasas de prefill superiores a 300 tokens por segundo y generacion de aproximadamente 14,8 tokens por segundo en el dispositivo de referencia, manteniendo un consumo de memoria RSS de 167 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder destilado (28 capas), base Qwen |
| Parametros totales | 1.5B (modelo base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16, cache KV en UINT8 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN (Qualcomm Hexagon), libreria onnxruntime; repo de 2.1 GB |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion del modelo `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` (commit `ad9f0ae0864d`), no a un entrenamiento nuevo. El modelo base es un decoder de 28 capas obtenido por destilacion de la familia DeepSeek-R1 sobre la arquitectura Qwen, orientado a tareas de razonamiento con generacion de cadenas de pensamiento. En la model card se menciona el uso de etiquetas think en el formato de salida del modelo original, aunque esta variante no detalla cambios en la plantilla de chat.

La innovacion tecnica de esta publicacion es el empaquetado para la NPU Hexagon de Qualcomm: los pesos se convierten a binarios de contexto QNN ejecutables con `onnxruntime-qnn`, con cuantizacion de pesos a 4 bits y activaciones a 16 bits (W4A16) y cache KV en UINT8. El repositorio incluye un script `run_qnn_llm.py` para inferencia y un `BENCHMARKS.md` con el desglose de precision. No se proporcionan detalles sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO en el modelo base dentro de la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento (cadenas de pensamiento mediante etiquetas think en el modelo base).
- Razonamiento multi-paso y resolucion de problemas matematicos y logicos, heredados del proceso de destilacion de DeepSeek-R1.
- Generacion de codigo y explicaciones tecnicas en ingles y chino.
- Soporte multilingue limitado a ingles y chino.
- Inferencia en dispositivos con NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en esta variante.

## Casos de uso

- Asistentes locales en dispositivos moviles o embebidos: el modelo cabe en un paquete de 702-925 MB y se ejecuta en la NPU Hexagon del QCS6490, lo que permite asistentes de razonamiento sin conexion a la nube.
- Razonamiento en el borde para robots o dispositivos IoT: con 1024 tokens de contexto y ~14,8 tokens/s de generacion, es adecuado para tareas de planificacion breve y respuesta a consultas locales.
- Clasificacion y resumen de texto en ingles o chino en gateways industriales: el prefill de ~306 tokens/s permite procesar entradas cortas con baja latencia.
- Prototipado de aplicaciones de razonamiento en hardware Qualcomm: sirve como referencia para medir rendimiento de modelos destilados en HTP v68 antes de escalar a modelos mayores.
- Educacion y tutoria offline: explicaciones paso a paso de problemas matematicos o de programacion en dispositivos sin conectividad.
- Evaluacion de pipelines de cuantizacion W4A16: util para investigadores que comparan precision y velocidad de cuantizacion en NPU frente a GPU o CPU.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 925 MB / 702 MB | 306.75 | 14.81 | 167 MB / 52.7 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El desglose completo de precision y detalles adicionales se encuentra en el archivo `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM/RAM: el binario ocupa 925 MB con `AR=1` y 702 MB con `AR=64`; el RSS medido en el dispositivo de referencia es de 167 MB.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (SoC QCS6490 DragonWing). No se documenta soporte para GPU NVIDIA, AMD ni Apple Silicon en esta variante.
- No cabe en GPU consumer en el sentido habitual porque los pesos estan en formato QNN; para ejecucion en GPU habria que usar el modelo base en otro formato.
- Opciones de despliegue: `onnxruntime` con backend `onnxruntime-qnn`; el repositorio incluye `run_qnn_llm.py`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill `pp128` de 306,75 tokens/s y generacion `tg32` de 14,81 tokens/s en el dispositivo de referencia, con temperatura de 52,7 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B-QC (este) | 1.5B | 1024 | Binarios QNN (W4A16) | MIT | Hugging Face, Xylolabs |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | no disponible en la informacion | safetensors (modelo base) | MIT | Hugging Face, DeepSeek |
| Qwen2.5-1.5B | 1.5B | no disponible en la informacion | safetensors, GGUF | Apache 2.0 (segun modelo base) | Hugging Face, Alibaba |
| Llama-3.2-1B | 1.2B | no disponible en la informacion | safetensors, GGUF | Llama 3.2 Community License | Hugging Face, Meta |

La comparativa se limita a parametros y disponibilidad; no hay datos de benchmarks de calidad en la informacion proporcionada para comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para conversaciones largas o documentos extensos.
- Solo soporta ingles y chino; no hay soporte documentado de castellano.
- Al ser un modelo destilado de 1.5B, el riesgo de alucinacion en tareas de razonamiento complejo es mayor que en modelos de mayor tamano.
- La cuantizacion W4A16 puede degradar la precision respecto al modelo base; no se publican metricas de calidad comparativas.
- Los binarios estan ligados a la NPU Hexagon HTP v68; no son portables a otras plataformas sin reconversion.
- La licencia MIT proviene del modelo base; se debe revisar el archivo `NOTICE` para atribuciones adicionales.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-1.5B-QC
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
