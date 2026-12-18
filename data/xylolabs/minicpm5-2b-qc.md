# Xylolabs/MiniCPM5-2B-QC

## Resumen
MiniCPM5-2B-QC es una version cuantizada del modelo openbmb/MiniCPM5-2B empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y esta pensado para ejecutar generacion de texto en hardware Qualcomm (plataformas DragonWing como el QCS6490 con Hexagon HTP v68) mediante onnxruntime-qnn.

El modelo base es un transformer de 2B parametros con soporte para ingles, chino y coreano. La version QC aplica cuantizacion W4A16 en los pesos, con LM head de 8 bits y cache KV tambien de 8 bits, y una longitud de contexto de 1024 tokens. El repositorio ocupa 2,8 GB e incluye un script `run_qnn_llm.py` para inferencia directa sobre la NPU.

Es relevante porque permite desplegar un LLM de 2B en dispositivos edge con NPU Qualcomm sin depender de GPU, con un consumo de memoria medido de 181 MB RSS y throughput de 10,54 tokens/s en generacion en el QCS6490. La licencia Apache-2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-2B; empaquetado como grafo ONNX/QNN) |
| Parametros totales | 2B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en la version QC) |
| Tipos de cuantizacion | W4A16 en pesos, LM head W8, cache KV UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN sobre ONNX (libreria onnxruntime) |

## Arquitectura y entrenamiento
El modelo base MiniCPM5-2B es un transformer decoder-only de 2B parametros. Esta version QC no reentrena el modelo: parte del checkpoint `openbmb/MiniCPM5-2B` (revision `42433e90dad9`) y lo convierte a grafos ONNX compilados para el backend QNN de Qualcomm, con cuantizacion W4A16 en los pesos lineales, LM head de 8 bits y cache KV en UINT8 limitada a 1024 tokens.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, ni si el modelo base uso RLHF, DPO u otras tecnicas de alineamiento. La innovacion tecnica destacable de esta publicacion es el empaquetado para NPU Hexagon con el backend `onnxruntime-qnn`, que permite ejecutar el modelo en el Hexagon Tensor Processor (HTP v68 en el QCS6490) en modo `burst`, con soporte de atencion autoregresiva en dos configuraciones (`AR=1` y `AR=64`).

## Capacidades
- Generacion de texto en ingles, chino y coreano.
- Razonamiento y conversacion multi-turno dentro de la ventana de 1024 tokens.
- Ejecucion en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- Inferencia en modo `burst` sobre HTP v68 (QCS6490 DragonWing).
- Soporte de dos modos de atencion autoregresiva: `AR=1` y `AR=64`.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso
- Asistentes de voz o texto en dispositivos edge con NPU Qualcomm: el modelo se ejecuta en el Hexagon HTP con 181 MB RSS, lo que permite integrarlo en dispositivos con memoria limitada para respuestas conversacionales cortas dentro de 1024 tokens.
- Clasificacion y resumen de texto en el dispositivo: con 10,54 tokens/s de generacion y 287 tokens/s de prefill (`pp128`), es adecuado para tareas de resumen o extraccion de informacion en local sin enviar datos a la nube.
- Traduccion y procesamiento multilingue en ingles, chino y coreano en entornos embebidos, aprovechando el soporte nativo de los tres idiomas.
- Prototipado de pipelines LLM sobre hardware Qualcomm: el repo incluye `run_qnn_llm.py` y binarios de contexto QNN listos para usar con `onnxruntime-qnn`, lo que simplifica la validacion en placas DragonWing.
- Complemento de aplicaciones moviles o IoT que requieren inferencia offline con requisitos de privacidad, al no depender de conectividad.
- Evaluacion de cuantizacion W4A16 sobre NPU: util como referencia para medir el impacto de precision reducida en latencia y calidad frente al modelo base en FP16.

## Benchmarks y rendimiento
Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 1.288,2 MB / 1.025,2 MB | 287,00 | 10,54 | 181 MB / 58,3 °C |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para esta version cuantizada ni para el modelo base.

## Requisitos de hardware
- Memoria: 181 MB RSS medidos en inferencia sobre QCS6490; el repositorio pesa 2,8 GB en disco.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing). No se documenta soporte para otras plataformas.
- No esta pensado para GPU consumer (RTX 4090, etc.); el empaquetado es especifico para QNN.
- Despliegue: onnxruntime + onnxruntime-qnn, numpy, tokenizers y huggingface-hub. Script de referencia `run_qnn_llm.py`.
- Rendimiento medido: 287 tokens/s de prefill (`pp128`) y 10,54 tokens/s de generacion (`tg32`) en modo `burst`.
- No se documentan opciones de despliegue alternativas como vLLM, llama.cpp, Ollama o TGI para estos binarios QNN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-2B-QC | 2B | 1024 | NPU Qualcomm Hexagon (QNN) | Apache-2.0 | Hugging Face (126 descargas) |
| openbmb/MiniCPM5-2B | 2B | no disponible | GPU/CPU generica | Apache-2.0 | Hugging Face (modelo base) |
| Alternativas edge 2B (p. ej. Gemma 2B, Qwen2-1.5B) | 1,5-2B | no disponible | GPU/CPU; algunas con soporte NPU via ONNX | varian (Gemma: terminos propios) | Hugging Face |

La comparativa con modelos edge de 2B se limita a parametros y licencia; no hay datos de benchmarks de calidad en la informacion disponible para comparar rendimiento real.

## Limitaciones y advertencias
- Contexto muy limitado: 1024 tokens, insuficiente para tareas de contexto largo o documentos extensos.
- Solo tres idiomas (en, zh, ko); no hay soporte documentado de espanol.
- La cuantizacion W4A16 con cache KV UINT8 puede degradar la calidad respecto al modelo base en FP16; no se publican metricas de calidad para cuantificar el impacto.
- Dependencia de hardware especifico: los binarios QNN solo funcionan en NPU Qualcomm Hexagon compatibles (HTP v68 en QCS6490). No hay ruta de ejecucion en GPU o CPU documentada.
- Riesgo de alucinacion inherente a un modelo de 2B; no se documentan tecnicas de mitigacion ni alineamiento.
- Sesgos conocidos no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto es comunitario e independiente de Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son de Qualcomm Incorporated.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido, lo que limita su uso en pipelines agenticos.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-QC
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Revision del modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Repositorio de assets (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks (referenciado en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE y NOTICE dentro del repositorio de Hugging Face
