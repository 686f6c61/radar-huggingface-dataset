# Xylolabs/Llama-3.2-1B-Instruct-QCS6490

## Resumen
Llama-3.2-1B-Instruct-QCS6490 es una exportacion cuantizada y compilada del modelo meta-llama/Llama-3.2-1B-Instruct para su ejecucion en la NPU Qualcomm Hexagon del SoC QCS6490 (HTP v68). La publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Qualcomm, usando binarios de contexto QNN (QNN context binaries) generados con la libreria onnxruntime-qnn.

El modelo resuelve la inferencia de un LLM conversacional de 1.000 millones de parametros enteramente en el acelerador neuronal de una plataforma embebida, con pesos en W4A16 (activaciones de 16 bits, pesos de 4 bits), cabeza LM de 8 bits y cache KV en UINT8 con `ctx_len=1024`. El repositorio ocupa 1,8 GB y los binarios ocupados en memoria declarados son de 764,1 MB (AR=1) y 504,8 MB (AR=64).

Es relevante porque demuestra la viabilidad de ejecutar un modelo de la familia Llama 3.2 con modos de thinking (etiquetas think) en hardware de borde, con un throughput de 14,52 tokens/s en generacion y 294,65 tokens/s en prefilling `pp128` sobre un QCS6490 DragonWing, a 47,3 °C y con 228 MB de RSS.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Llama 3.2 (exportado a grafo ONNX/QNN) |
| Parametros totales | 1.000 millones (modelo base Llama 3.2 1B Instruct; no se detalla conteo exacto en la ficha) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en los binarios QNN publicados) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), LM head W8, cache KV UINT8 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | Binarios de contexto QNN para onnxruntime-qnn (libreria `onnxruntime`); repo de 1,8 GB |

## Arquitectura y entrenamiento
Se trata de una cuantizacion del checkpoint `meta-llama/Llama-3.2-1B-Instruct` (revision `9213176726f574b556790deb65791e0c5aa438b6`), no de un modelo entrenado desde cero. La arquitectura subyacente es un transformer decoder-only con atencion causal y RoPE, propio de la generacion Llama 3.2, del que no se detallan en la informacion disponible el numero de capas, la dimension oculta ni la composicion exacta del dataset de entrenamiento.

La innovacion tecnica principal es el pipeline de compilacion para la NPU Hexagon: los pesos se cuantizan a W4A16 con cabeza de salida de 8 bits y cache KV de 8 bits, y se empaquetan como binarios de contexto QNN que se ejecutan con el backend `onnxruntime-qnn`. Se publican dos variantes de binario segun el factor de auto-regresion (`AR=1` y `AR=64`), lo que permite ajustar el equilibrio entre memoria residente y rendimiento. El modelo base fue entrenado por Meta con datos hasta un corte de conocimiento de Llama 3.2, y en la informacion disponible no se detalla si el proceso de instruccion incluyo RLHF o DPO concretos ni el numero de tokens vistos.

## Capacidades
- Generacion de texto y conversacion multi-turno con el formato de chat de Llama 3.2 Instruct.
- Modo de razonamiento con etiquetas think, heredado del modelo base.
- Soporte multilingue declarado en ocho idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Generacion de codigo, matematicas y razonamiento basico dentro del rango de un modelo de 1.000 millones de parametros.
- Ejecucion en la NPU Hexagon del QCS6490 mediante onnxruntime-qnn con las utilidades de `run_qnn_llm.py`.
- Capacidad de desplegarse en dispositivos de borde con limitaciones de memoria y temperatura.
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente o vision en la informacion proporcionada.

## Casos de uso
- Asistente conversacional local en un dispositivo de borde basado en QCS6490: el modelo atiende consultas de texto en ocho idiomas sin salir del dispositivo, gracias a un consumo de 228 MB de RSS y una temperatura de 47,3 °C.
- Automatizacion de atención al cliente en kioscos o terminales sin conectividad: gestiona conversaciones multi-turno dentro de la ventana de 1024 tokens y responde con latencia compatible con una interaccion humana (14,52 tokens/s en generacion).
- Clasificacion y reescritura de texto en pipelines industriales o logistica: integrado como componente on-device, procesa descripciones, resumenes o etiquetado sin depender de servicios en la nube.
- Resumen y extraccion de informacion de notas o informes breves en aplicaciones moviles: el prefilling de 294,65 tokens/s permite procesar entradas cortas de forma rapida.
- Asistente de programacion ligero en entornos aislados: el modelo base Llama 3.2 1B ofrece generacion y explicacion de codigo en contextos pequenos, adecuado para autocompletado acotado.
- Tutoria o asistente educativo offline en dispositivos portatiles: el modo de razonamiento con etiquetas think y el soporte multilingue permiten practicar idiomas o resolver problemas sencillos.
- Prototipaje de aplicaciones de IA en borde con Qualcomm IA Hub o el Model Zoo de Xylolabs: sirve para validar el rendimiento real de la NPU Hexagon antes de portar modelos mayores.

## Benchmarks y rendimiento
Resultados publicados por Xylolabs medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binary (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 764,1 MB / 504,8 MB | 294,65 | 14,52 | 228 MB / 47,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; solo se proporcionan mediciones de throughput, memoria y temperatura.

## Requisitos de hardware
- Hardware objetivo: SoC Qualcomm QCS6490 con NPU Hexagon HTP v68; los binarios QNN no estan disenados para GPU o CPU genericas.
- Memoria en dispositivo: 228 MB de RSS y binarios de 764,1 MB (AR=1) o 504,8 MB (AR=64), segun el modo de auto-regresion.
- Precisión: pesos W4A16, cabeza LM de 8 bits y cache KV en UINT8; las cuantizaciones GGUF o similares no aplican a este formato.
- Despliegue: onnxruntime y onnxruntime-qnn, con numpy, `tokenizers<1` y `huggingface-hub`; script incluido `run_qnn_llm.py`.
- No cabe en GPU de consumo de escritorio, ya que al ser binarios QNN requires una NPU Hexagon.
- Latencia y throughput observados: `pp128` de 294,65 tokens/s y `tg32` de 14,52 tokens/s; temperatura de 47,3 °C en el entorno de prueba.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Plataforma | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-1B-Instruct-QCS6490 | 1B | 1024 tokens (compilado) | Llama 3.2 Community License | Qualcomm Hexagon NPU (QCS6490) | 294,65 tok/s prefill, 14,52 tok/s decode |
| meta-llama/Llama-3.2-1B-Instruct | 1B | 128k tokens (modelo base) | Llama 3.2 Community License | GPU/CPU, formatos safetensors/GGUF | No comparable en este formato |
| Llama-3.2-3B-Instruct | 3B | 128k tokens | Llama 3.2 Community License | GPU/CPU | No disponible |
| Otros modelos de borde de ~1B cuantizados a 4 bits | ~1B | variable | variable | CPU/NPU | No disponible |

No se dispone de datos comparativos de estos modelos en la misma NPU QCS6490 en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo pequeno (1B): presenta mayor riesgo de alucinacion y menor precision en razonamiento complejo que modelos de mayor tamano.
- La ventana de contexto queda limitada a 1024 tokens en esta compilacion, muy inferior a los 128k tokens del modelo base; las conversaciones largas deben truncarse o resumirse.
- Al estar compilado exclusivamente para QCS6490/HTP v68, no es portable a otras NPU, GPUs ni CPUs sin recompilar.
- Los binarios QNN no son directamente compatibles con vLLM, llama.cpp, Ollama o TGI; el despliegue requiere onnxruntime-qnn.
- Licencia Llama 3.2 Community License: el uso comercial esta permitido bajo condiciones, pero requiere cumplir la politica de uso aceptable y las obligaciones de atribucion.
- Proyecto comunitario no afiliado a Qualcomm; marcas y nombres comerciales pertenecen a sus titulares.
- No se dispone de informacion sobre sesgos especificos del modelo cuantizado, ni de evaluaciones de seguridad en la informacion proporcionada.
- No se ha publicado informacion sobre soporte de herramientas, agentes o capacidades multimodales, por lo que no deben asumirse en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-QCS6490
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/llama-3.2-1b-instruct-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantizacion (BFP/GPTQ): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.2 y politica de uso: disponibles en el propio repositorio de Hugging Face (`LICENSE.txt` y `USE_POLICY.md`)
