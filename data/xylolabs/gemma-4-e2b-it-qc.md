# Xylolabs/gemma-4-E2B-it-QC

## Resumen

Gemma-4-E2B-it-QC es una distribucion cuantizada en binarios de contexto QNN del modelo google/gemma-4-E2B-it, preparada para ejecutarse en las NPU Hexagon de Qualcomm mediante ONNX Runtime QNN. No se trata de un modelo entrenado desde cero, sino de un build de inferencia que convierte los pesos del modelo base de Google en artefactos compatibles con el acelerador HTP (Hexagon Tensor Processor), lo que permite ejecutar un decodificador de 35 capas en hardware embebido con un consumo de memoria muy reducido. El autor es Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm.

El modelo resuelve un problema concreto: llevar un LLM conversacional de tamano pequeno a placas con NPU, como la QCS6490 DragonWing, donde no hay GPU dedicada y la memoria es limitada. Segun la model card, el build ocupa 1,38 GB en modo autoregresivo simple (AR=1) y 984 MB en modo AR=64, con un RSS medido de 488 MB y una temperatura de 53,6 C en la placa de referencia. La relevancia ahora es practica: el cuatro de diciembre de dos mil veintiseis no habia builds publicos de esta familia de modelos para Hexagon, y este artefacto ya ofrece un runner ejecutable y documentacion de benchmarks.

Conviene advertir que el propio autor indica que esta build responde con menos precision que el modelo original (7 de 8 preguntas cortas correctas frente a 8) y que sera reemplazada por una version corregida. Es, por tanto, un artefacto valido para evaluacion tecnica temprana, no para produccion sin validar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador híbrido de 35 capas con atención deslizante y atención completa, con Per-Layer Embeddings (PLE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en las binarias QNN) |
| Tipos de cuantizacion | W4A16 en pesos + INT8 en las PLE |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | Apache-2.0 (heredada de google/gemma-4-E2B-it) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (libreria onnxruntime) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder de 35 capas que alterna atencion deslizante (sliding) y atencion completa (full), una estrategia habitual para reducir el coste del KV cache manteniendo acceso a contexto lejano en algunas capas. Ademas incorpora Per-Layer Embeddings, que en este build se almacenan especificamente en INT8 para comprimir un componente que en otros formatos consume mucho espacio. Sobre esa base se aplica cuantizacion W4A16: pesos en 4 bits y activaciones en 16 bits.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, el uso de RLHF/DPO ni las tecnicas de alineacion del modelo base, ya que la model card de este artefacto solo documenta el proceso de cuantizacion y empaquetado para QNN. Tampoco se detallan las innovaciones del modelo original; la unica informacion tecnica propia del build es la separacion entre pesos W4A16 y PLE INT8, y la generacion de binarios en modo AR=1 y AR=64.

## Capacidades

- Generacion de texto conversacional en formato instruccion (sufijo `-it` del modelo base).
- Razonamiento y respuesta a preguntas cortas: el autor reporta 7 de 8 aciertos en su bateria de prueba, frente a 8 de 8 del modelo original.
- Multilinguee limitado a los idiomas declarados: ingles, coreano, chino, japones y soporte multilingue generico.
- Ejecucion en NPU Hexagon mediante ONNX Runtime QNN, con runner Python incluido (`run_gemma4_qc.py`).
- Dos modos de ejecucion documentados: autoregresivo simple (AR=1) y agrupado (AR=64), este ultimo con menor huella de memoria.
- No se documentan capacidades de vision, audio, tool calling ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Clasificacion y enrutado de consultas en el borde: sobre una placa QCS6490 con NPU, el modelo puede etiquetar intenciones y filtrar peticiones antes de enviarlas a un LLM mayor, aprovechando su tamano inferior a 1 GB en modo AR=64.
- Asistente conversacional embebido en dispositivos sin GPU: con 488 MB de RSS medido y 53,6 C de temperatura, es viable integrarlo en dispositivos portatiles con disipacion limitada.
- Preprocesado local de texto en hubs de conectividad o gateways industriales: dada la ventana de 1024 tokens, encaja en tareas de reescritura, resumen corto o extraccion de campos sobre fragmentos breves.
- Evaluacion de pipelines NPU en entornos de desarrollo: el runner y los benchmarks publicados permiten medir rendimiento real de `pp128` y `tg32` en placas DragonWing como paso previo a desplegar modelos mayores.
- Prototipado multilinguee en el borde para mercados asiaticos: los idiomas declarados (en, ko, zh, ja) cubren casos de asistencia local en coreano, chino y japones sin salir del dispositivo.
- Automatizacion de pruebas de regresion de cuantizacion: el ejemplo de 7/8 frente a 8/8 sirve como plantilla para construir baterias de validacion que midan la perdida de precision de un build QNN frente al modelo original.
- Integracion en agentes de codigo: la model card propone un prompt de inicio rapido para que un agente de programacion instale y ejecute el modelo en ONNX Runtime QNN.

## Benchmarks y rendimiento

Resultados publicados por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binaria (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temperatura |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + INT8 PLE | 1,38 GB / 984 MB | 218,46 | 7,52 | 488 MB / 53,6 C |

Ademas, en una bateria de 8 preguntas cortas el build obtiene 7 aciertos frente a 8 del modelo base original, segun la propia model card. No se publican resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- NPU Hexagon HTP v68 (QCS6490 DragonWing) como plataforma de referencia y unica medida por el autor.
- VRAM/RAM: huella de pesos de 1,38 GB en AR=1 y 984 MB en AR=64; RSS en ejecucion de 488 MB medido.
- No se ha validado en consumer GPU (RTX 4090, etc.) ni en GPU de datacenter (A100, H100); el build esta empaquetado para QNN, no para CUDA.
- Despliegue mediante ONNX Runtime con el proveedor de ejecucion `onnxruntime-qnn`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 218,46 tokens/s de prefill (`pp128`) y 7,52 tokens/s de generacion (`tg32`) en AR=1/AR=64 sobre la placa de referencia.
- Requisitos de entorno: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`.
- Nota del changelog: la version de `run_gemma4_qc.py` del 29 de diciembre de dos mil veintiseis termina con error si la NPU rechaza un fichero de pesos, evitando el bloqueo de la placa que provocaba la version anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Plataforma objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-QC | no disponible | 1024 | NPU Hexagon QNN | Apache-2.0 | Hugging Face (179 descargas, 0 likes) |
| google/gemma-4-E2B-it | no disponible | no disponible | General (formato original) | Apache-2.0 | Hugging Face (revision `4adf15748de9`) |
| Otros builds QNN para Hexagon | no disponible | no disponible | NPU Hexagon QNN | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros artefactos QNN comparables. Frente a `google/gemma-4-E2B-it`, este build sacrifica precision (7/8 frente a 8/8) a cambio de ejecucion nativa en NPU y una huella de memoria inferior a 1,4 GB.

## Limitaciones y advertencias

- Precisión degradada: el autor reconoce explicitamente que el build es menos preciso que el original y que sera sustituido por una version corregida.
- Contexto muy corto: 1024 tokens fijos en las binarias QNN, insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Riesgo de alucinacion: inherente a un modelo de este tamano, agravado por la cuantizacion W4A16.
- Plataforma cerrada: solo funciona en hardware Qualcomm Hexagon compatible con QNN; no es portable a GPU ni a CPU sin reconvertir.
- Licencia: Apache-2.0 heredada del modelo base, con las obligaciones de NOTICE incluidas en el repositorio; es necesario revisar NOTICE antes de un uso comercial.
- Soporte de idiomas limitado a en, ko, zh, ja y multilinguee generico; no se declara castellano.
- No afiliado a Qualcomm: proyecto comunitario independiente; las marcas mencionadas pertenecen a Qualcomm Incorporated.
- Herramienta en evolucion: el runner fue reemplazado el 29 de diciembre de dos mil veintiseis; conviene fijar versiones concretas en produccion.
- Sin datos de benchmarks estandar, por lo que no es posible comparar su calidad con modelos de la misma categoria mas alla de la prueba de 8 preguntas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-QC
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Revision del modelo base citada: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-qc/
- Benchmarks y repositorio de referencia: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas BFP/GPTQ del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
