# Xylolabs/Llama-3.1-Nemotron-Nano-4B-v1.1-QC

## Resumen

Llama-3.1-Nemotron-Nano-4B-v1.1-QC es una distribucion cuantizada del modelo nvidia/Llama-3.1-Nemotron-Nano-4B-v1.1 preparada por Xylolabs en forma de binarios de contexto QNN para la NPU Hexagon de Qualcomm. No es un modelo nuevo: es una reempaquetado del checkpoint original de NVIDIA (derivado de Llama 3.1, 32 capas, atencion GQA) convertido a ONNX Runtime con el backend onnxruntime-qnn, con pesos en W4A16 y cache KV en UINT8.

El objetivo es ejecutar un modelo de 4.000 millones de parametros en hardware movil o de borde con NPU Qualcomm, algo que el checkpoint original en safetensors no permite directamente. La version fija la longitud de contexto en 1024 tokens, lo que refleja el compromiso tipico de memoria y latencia en SoC de baja potencia. El repositorio ocupa 5,0 GB y contiene los binarios de contexto junto con un script de ejecucion.

Su relevancia ahora es practica: permite inferencia local en plataformas como QCS6490 DragonWing (Hexagon HTP v68) sin GPU dedicada, con un rendimiento medido de 86,26 tokens/s en prefill (pp128) y 3,93 tokens/s en generacion (tg32). Es un ejemplo de la tendencia a portar modelos abiertos de NVIDIA a aceleradores de borde mediante cuantizacion especifica de proveedor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 32 capas con GQA (derivado de Llama 3.1 / Nemotron Nano) |
| Parametros totales | 4B (segun el nombre del modelo base; no se detalla desglose en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16 en pesos, cache KV en UINT8 |
| Idiomas soportados | en, ko |
| Licencia | NVIDIA Open Model License y Llama 3.1 Community License Agreement |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (onnxruntime-qnn); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base nvidia/Llama-3.1-Nemotron-Nano-4B-v1.1: un decoder transformer de 32 capas con atencion de consultas agrupadas (GQA), construido sobre Llama 3.1. La model card de esta distribucion no aporta datos sobre el entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos detalles deben consultarse en la ficha del modelo base de NVIDIA.

La innovacion tecnica de esta version concreta esta en el proceso de cuantizacion y empaquetado: los pesos se convierten a W4A16 (4 bits de peso con activaciones de 16 bits) y la cache KV a UINT8, y se compilan como binarios de contexto QNN para ejecutarse en la NPU Hexagon mediante onnxruntime-qnn. El contexto se limita a 1024 tokens, lo que reduce la huella de memoria de la cache KV. El repositorio incluye un script run_qnn_llm.py para ejecucion directa.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano.
- Razonamiento y respuesta a preguntas de proposito general, heredados del modelo base Nemotron Nano 4B.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime (backend onnxruntime-qnn).
- Inferencia local en hardware de borde sin GPU dedicada.
- Soporte de prompt simple mediante el script incluido (run_qnn_llm.py).
- No se documentan en la model card capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo corre en la NPU Hexagon de un SoC como QCS6490 con 412 MB de RSS, lo que permite integrar un asistente de texto en equipos industriales, IoT o portatiles sin GPU.
- Clasificacion y resumen de texto corto en ingles o coreano: con 1024 tokens de contexto es adecuado para resumir correos, tickets o notas breves en el propio dispositivo, evitando enviar datos a la nube.
- Generacion de respuestas en aplicaciones de kiosco o punto de venta: la latencia de 3,93 tokens/s en generacion es suficiente para respuestas cortas en interfaces conversacionales embebidas.
- Prototipado de aplicaciones QNN: el repositorio sirve como referencia para desarrolladores que quieran compilar y ejecutar modelos Llama/Nemotron en Hexagon usando onnxruntime-qnn.
- Procesamiento offline en campo: en escenarios sin conectividad (vehiculos, maquinaria, dispositivos medicos portatiles) el modelo ofrece generacion de texto local con consumo de memoria reducido.
- Filtrado y etiquetado de contenidos en el dispositivo: tareas de moderacion o extraccion de entidades sobre textos cortos en ingles o coreano, aprovechando el bajo consumo de la NPU.
- Evaluacion comparativa de cuantizacion W4A16 en NPU: util para investigadores que midan el impacto de la cuantizacion en calidad frente al modelo base en safetensors.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 2,30 GB / 1,92 GB | 86,26 | 3,93 | 412 MB / 48,9 °C |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para esta distribucion cuantizada.

## Requisitos de hardware

- VRAM/RAM: el binario de contexto ocupa 2,30 GB (AR=1) o 1,92 GB (AR=64); el proceso en ejecucion consume 412 MB de RSS en el QCS6490 medido.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Qualcomm Hexagon (HTP v68 en el caso medido). No se documenta soporte para GPU NVIDIA, AMD o Apple.
- Cabe en consumer GPU: no es el formato objetivo; los binarios QNN no se ejecutan en GPU de consumo. Para GPU habria que usar el modelo base en safetensors o una cuantizacion GGUF independiente.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn, numpy, tokenizers y huggingface-hub (segun el comando de uso de la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 86,26 tokens/s en prefill (pp128) y 3,93 tokens/s en generacion (tg32) sobre QCS6490 DragonWing en modo burst con contexto de 1024 tokens.
- Temperatura observada: 48,9 °C en la medicion de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-Nemotron-Nano-4B-v1.1-QC | 4B | 1024 | Binarios QNN (ONNX Runtime) | NVIDIA Open Model License + Llama 3.1 Community | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| nvidia/Llama-3.1-Nemotron-Nano-4B-v1.1 | 4B | no disponible en esta ficha (modelo base) | safetensors | NVIDIA Open Model License + Llama 3.1 Community | Hugging Face (modelo base oficial) |
| Cuantizaciones GGUF de Llama 3.1 8B (comunidad) | 8B | hasta 128K en el original | GGUF | Llama 3.1 Community | Amplia disponibilidad en Hugging Face |

La comparativa directa con otras distribuciones QNN del mismo modelo no esta disponible en la informacion proporcionada. Frente al modelo base, esta version sacrifica contexto (1024 frente al contexto original de Llama 3.1) y precision (W4A16) a cambio de ejecucion en NPU Hexagon.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens: no apta para tareas que requieran ventanas largas (documentos extensos, conversaciones multi-turno largas, RAG con muchos fragmentos).
- Cuantizacion W4A16 y cache KV UINT8: puede degradar la calidad respecto al modelo base en tareas sensibles a precision (matematicas, codigo, razonamiento profundo); no se publican benchmarks de calidad que lo cuantifiquen.
- Idiomas limitados a ingles y coreano; no se garantiza un rendimiento correcto en castellano.
- Dependencia de hardware Qualcomm Hexagon: no es portable a GPU ni CPU de forma directa con este formato.
- Licencia con restricciones: NVIDIA Open Model License y Llama 3.1 Community License Agreement; es necesario revisar ambas antes de uso comercial, especialmente los terminos de la licencia de Llama 3.1.
- Proyecto comunitario independiente: la model card indica explicitamente que no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated.
- Riesgo de alucinacion inherente a modelos de 4B; se recomienda validacion en aplicaciones de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: ecosistema y soporte comunitario muy limitados.
- No se documentan capacidades de tool calling ni agentes; no asumir su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-Nemotron-Nano-4B-v1.1-QC
- Modelo base: https://huggingface.co/nvidia/Llama-3.1-Nemotron-Nano-4B-v1.1
- Revision del modelo base referenciada: https://huggingface.co/nvidia/Llama-3.1-Nemotron-Nano-4B-v1.1/tree/d552708a9d575fa8d4a690b988fd870d65279f98
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Licencia Llama 3.1 Community: https://www.llama.com/llama3_1/license/
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
