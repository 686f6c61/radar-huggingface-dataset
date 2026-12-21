# Xylolabs/Llama-3.2-1B-Instruct-QCS6490

## Resumen

Llama-3.2-1B-Instruct-QCS6490 es una distribucion cuantizada del modelo meta-llama/Llama-3.2-1B-Instruct preparada por Xylolabs para ejecutarse sobre la NPU Hexagon (HTP v68) de la plataforma Qualcomm QCS6490 (DragonWing). No es un modelo nuevo: reutiliza los pesos del Llama 3.2 1B Instruct de Meta y los empaqueta como binarios de contexto QNN consumibles desde ONNX Runtime con el execution provider `onnxruntime-qnn`.

La relevancia de esta publicacion es practica: permite llevar un modelo de lenguaje conversacional de 1.000 millones de parametros a hardware embebido de Qualcomm, con un consumo de memoria de 228 MB en ejecucion y un binario de 504,8 MB en modo autorregresivo. Se cuantiza a W4A16 con cabeza LM en 8 bits y cache KV en UINT8, limitando la longitud de contexto a 1024 tokens.

El proyecto es una iniciativa comunitaria independiente, no afiliada a Qualcomm, y hereda la licencia Llama 3.2 Community License del modelo base. Su interes principal para desarrolladores es la integracion en dispositivos edge con NPU, no la mejora de capacidades respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), empaquetado como grafo QNN/ONNX |
| Parametros totales | 1.000 millones (modelo base Llama-3.2-1B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16, cabeza LM en 8 bits, cache KV en UINT8 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU (distribuidos via ONNX Runtime) |

Datos adicionales: tamano del repositorio 1,8 GB; binario autorregresivo `AR=1` de 764,1 MB y `AR=64` de 504,8 MB; descargas registradas 137; creado el 2026-12-14 y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama 3.2 1B Instruct de Meta: un transformer decoder-only con normalizacion RMSNorm, atencion agrupada por queries (GQA) y activacion SwiGLU, entrenado originalmente con datos multilingues y ajustado con instrucciones y preferencias. Este repositorio no aporta entrenamiento nuevo; su valor esta en la conversion y cuantizacion del modelo para el stack de Qualcomm.

El proceso de conversion produce binarios de contexto QNN compilados para el Hexagon Tensor Processor v68 de la plataforma QCS6490. Los pesos se cuantizan a W4A16 (pesos de 4 bits, activaciones de 16 bits), con la cabeza de prediccion en 8 bits y la cache KV en UINT8. La ventana efectiva queda fijada en 1024 tokens, lo que reduce el coste de memoria y encaja en el presupuesto de un SoC embebido. El despliegue se realiza con ONNX Runtime y el execution provider `onnxruntime-qnn`, acompanado de un script `run_qnn_llm.py` que gestiona la carga del binario y la generacion.

## Capacidades

- Generacion de texto conversacional en modo instruct, heredada del Llama 3.2 1B Instruct.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano de 1B parametros.
- Generacion de codigo sencillo y explicaciones tecnicas breves.
- Capacidades multilingues en ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes, segun los idiomas declarados del modelo base.
- Soporte de conversaciones multi-turno dentro de una ventana de 1024 tokens.
- Ejecucion en NPU Hexagon mediante ONNX Runtime QNN, con modos autorregresivos `AR=1` y `AR=64`.
- No se declara soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en dispositivos edge: el modelo puede atender dialogos breves en local sobre un SoC QCS6490 sin depender de la nube, aprovechando la NPU Hexagon y un consumo de memoria de 228 MB.
- Clasificacion y enrutado de texto en tiempo real: con `pp128` de 294,65 tokens/s en prefill, es viable procesar prompts cortos para categorizar tickets, correos o mensajes antes de enviarlos a un modelo mayor.
- Generacion de respuestas en asistentes de voz embebidos: la latencia de generacion de 14,52 tokens/s permite producir respuestas cortas en dispositivos con pantalla o altavoz, siempre que la respuesta no supere unos pocos cientos de tokens.
- Prototipado de aplicaciones de IA en robotica o IoT industrial: el modelo sirve como capa de comprension de instrucciones en lenguaje natural dentro de un controlador local con NPU.
- Traduccion y resumen de textos cortos multilingues: los ocho idiomas declarados permiten tareas ligeras de reescritura, resumen o traduccion de fragmentos de menos de 1024 tokens.
- Evaluacion de pipelines QNN en laboratorio: util como referencia para medir throughput, temperatura y consumo en placas DragonWing antes de portar modelos mayores al mismo stack.
- Educacion y demos offline: permite mostrar generacion de texto en hardware de bajo consumo sin conexion a internet.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 764,1 MB / 504,8 MB | 294,65 | 14,52 | 228 MB / 47,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son de rendimiento de inferencia en hardware concreto, no de capacidad del modelo.

## Requisitos de hardware

- Hardware objetivo: plataforma Qualcomm QCS6490 con NPU Hexagon HTP v68 (DragonWing). Los binarios QNN son especificos de esta arquitectura y no son portables a otras NPU sin recompilacion.
- Memoria en ejecucion: 228 MB de RSS medidos en el benchmark del autor.
- Almacenamiento: repositorio de 1,8 GB; binarios de 764,1 MB (`AR=1`) y 504,8 MB (`AR=64`).
- No cabe en GPU consumer convencionales en este formato: los pesos no son safetensors ni GGUF, sino binarios QNN. Para ejecucion en GPU o CPU habria que usar el modelo base Llama-3.2-1B-Instruct en otro formato.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn`, usando el script `run_qnn_llm.py` incluido en el repositorio. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 294,65 tokens/s en prefill (`pp128`) y 14,52 tokens/s en generacion (`tg32`), con temperatura de 47,3 °C en el benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-1B-Instruct-QCS6490 | 1B | 1024 | Binarios QNN, ONNX Runtime QNN | Llama 3.2 Community | Hugging Face, 137 descargas |
| meta-llama/Llama-3.2-1B-Instruct | 1B | 128k (segun model card original) | safetensors, transformers | Llama 3.2 Community | Hugging Face, oficial |
| Llama-3.2-1B-Instruct en GGUF (comunidad) | 1B | Depende de la conversion | GGUF, llama.cpp | Llama 3.2 Community | Multiples repos comunitarios |

La diferencia clave frente al modelo base es el contexto: la version QCS6490 lo recorta a 1024 tokens para encajar en la NPU, mientras que el original soporta ventanas mucho mayores. Frente a las conversiones GGUF, esta version esta optimizada exclusivamente para Hexagon y no para CPU/GPU de proposito general. No se dispone de comparativas de calidad publicadas para esta distribucion.

## Limitaciones y advertencias

- Modelo de 1B parametros: capacidad de razonamiento, conocimiento factual y generacion de codigo muy limitadas en comparacion con modelos de mayor tamano; riesgo alto de alucinacion en preguntas factuales.
- Contexto restringido a 1024 tokens: no apto para documentos largos, RAG con muchos fragmentos ni conversaciones extensas sin resumir el historial.
- Dependencia total del hardware: los binarios QNN estan compilados para Hexagon HTP v68 y no funcionan en otras NPU, GPU o CPU sin reconversion.
- Licencia Llama 3.2 Community License: uso comercial permitido con condiciones (politica de uso aceptable, atribucion "Built with Llama", umbral de usuarios mensuales para licencia adicional). Revisar `LICENSE.txt` y `USE_POLICY.md` antes de produccion.
- Proyecto comunitario independiente: no cuenta con soporte de Qualcomm ni de Meta; la mantenibilidad depende del autor.
- Idiomas: aunque se declaran ocho, el rendimiento en hindi, tailandes o espanol puede ser inferior al ingles por el tamano del modelo.
- Sin datos publicados de evaluacion de calidad ni de sesgos; no se recomienda su uso en dominios sensibles sin validacion previa.
- El benchmark reportado corresponde a un modo concreto (`burst`) y una placa concreta; el rendimiento puede variar en otras configuraciones termicas o de frecuencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-QCS6490
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-1b-instruct-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de ONNX Runtime QNN: https://onnxruntime.ai/docs/execution-providers/QNN-ExecutionProvider.html
