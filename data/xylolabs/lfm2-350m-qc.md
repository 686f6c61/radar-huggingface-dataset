# Xylolabs/LFM2-350M-QC

## Resumen

LFM2-350M-QC es una distribucion cuantizada del modelo LiquidAI/LFM2-350M preparada por Xylolabs en forma de context binaries QNN para acelerar la inferencia sobre NPUs Qualcomm Hexagon. El modelo base es un decoder hibrido de 16 capas que combina convoluciones cortas (short-conv) con atencion de tipo GQA, disenado para generacion de texto en ingles y otros idiomas con un coste computacional muy reducido.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de una compilacion especifica para el runtime onnxruntime-qnn, con pesos cuantizados a W4A16, KV cache en UINT8 y una longitud de contexto de 1024 tokens. Esta pensado para ejecucion en dispositivos edge con NPU Hexagon (por ejemplo, la plataforma QCS6490 DragonWing), donde ofrece metricas de throughput y latencia que no son alcanzables con inferencia puramente en CPU.

Con solo 350 millones de parametros, el modelo ocupa unos 0.5 GB en el repositorio y esta orientado a tareas ligeras de generacion, clasificacion y asistentes embebidos donde el consumo de memoria y energia es critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder hibrido de 16 capas: short-conv + atencion GQA |
| Parametros totales | 350M (segun nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | Ingles y multilingue |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | QNN context binaries (ONNX/QNN), gestionados via onnxruntime-qnn |

## Arquitectura y entrenamiento

El modelo base LFM2-350M emplea una arquitectura de decoder de 16 capas que alterna mecanismos de convolucion corta con atencion de tipo Grouped Query Attention (GQA), una combinacion habitual en los modelos LFM2 de LiquidAI para reducir el coste de atencion manteniendo capacidad de modelado de contexto. La distribucion QC no altera la arquitectura: recompila el modelo para el backend QNN de Qualcomm, cuantizando los pesos a 4 bits (W4A16) y almacenando la KV cache en UINT8, lo que reduce el tamano de los binarios a 215 MB (AR=1) y 148 MB (AR=64).

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base fue sometido a RLHF o DPO. Tampoco se documentan innovaciones adicionales mas alla de la propia arquitectura hibrida short-conv/GQA del modelo base.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas.
- Razonamiento basico y respuesta a preguntas de conocimiento general (el ejemplo de la model card es "What is the capital of France?").
- Ejecucion sobre NPU Qualcomm Hexagon mediante onnxruntime-qnn, con soporte de modos AR=1 y AR=64.
- Contexto de 1024 tokens, adecuado para prompts cortos y conversaciones de pocos turnos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes embebidos en dispositivos edge: el modelo cabe en 126 MB de RSS en QCS6490 y puede gestionar respuestas cortas en local sin conexion a la nube, lo que resulta adecuado para interfaces de voz o texto en dispositivos con NPU Hexagon.
- Clasificacion y etiquetado de texto en tiempo real: con 44 tokens/s de generacion y 999 tokens/s de prefill en QCS6490, es viable procesar lotes pequenos de textos cortos para tareas de moderacion, enrutado de intenciones o extraccion de campos.
- Autocompletado y sugerencias en aplicaciones moviles: el contexto de 1024 tokens permite mantener el historial reciente de edicion y generar continuaciones breves con baja latencia.
- Prototipado de pipelines de IA en hardware Qualcomm: sirve como referencia para validar el flujo onnxruntime-qnn antes de escalar a modelos mayores, gracias a los scripts de ejecucion incluidos (`run_lfm_qc.py`).
- Generacion de respuestas FAQ en kioscos o terminales industriales: la combinacion de bajo consumo de memoria y ejecucion en NPU encaja en equipos con restricciones termicas y de energia.
- Filtrado y resumen de mensajes cortos en gateways IoT: el modelo puede resumir o reescribir mensajes de telemetria o alertas antes de enviarlos a un backend central.

## Benchmarks y rendimiento

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing (Hexagon HTP v68, burst, ctx_len=1024) | W4A16 + UINT8 KV | 215 MB / 148 MB | 999.33 | 44.01 | 126 MB / 58.6 °C |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para este modelo.

## Requisitos de hardware

- VRAM/RAM estimada: 126 MB de RSS en el dispositivo de referencia QCS6490; el repositorio ocupa 0.5 GB.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Qualcomm Hexagon (HTP v68 en el caso de QCS6490). No se documenta ejecucion en GPU NVIDIA/AMD.
- Cabe en consumer GPU: no disponible; el formato QNN no es directamente ejecutable en GPUs de consumo.
- Opciones de despliegue: onnxruntime + onnxruntime-qnn, con el script `run_lfm_qc.py` incluido en el repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 999.33 tokens/s en prefill (pp128) y 44.01 tokens/s en generacion (tg32) sobre QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-350M-QC (este) | 350M | 1024 | QNN context binaries (onnxruntime-qnn) | LFM Open License v1.0 | Hugging Face (Xylolabs) |
| LiquidAI/LFM2-350M | 350M | no disponible en la informacion | safetensors / transformers | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| Otros modelos edge de ~350M | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base original, ya que no se proporcionan datos de alternativas equivalentes en formato QNN.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo de 350M entrenado principalmente en ingles, es previsible un sesgo hacia ese idioma.
- Riesgo de alucinacion: elevado en un modelo de este tamano, especialmente en tareas de conocimiento factual o razonamiento complejo.
- Limitaciones de contexto: 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Restricciones de licencia: LFM Open License v1.0; es necesario revisar los terminos del archivo LICENSE y NOTICE antes de uso comercial.
- Caveats de produccion: el modelo solo es ejecutable en hardware Qualcomm con NPU Hexagon compatible con QNN; no hay soporte documentado para CPU, GPU ni otros aceleradores. La cuantizacion W4A16 puede degradar la calidad respecto al modelo base en tareas sensibles.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Qualcomm Incorporated.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2-350M-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2-350M
- Repositorio Tensix BFP GPTQ (mencionado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y NOTICE: referenciados dentro del repositorio de Hugging Face (no se proporciona URL directa en la informacion disponible).
