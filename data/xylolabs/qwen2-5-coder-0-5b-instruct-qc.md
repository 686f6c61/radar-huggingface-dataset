# Xylolabs/Qwen2.5-Coder-0.5B-Instruct-QC

## Resumen

Qwen2.5-Coder-0.5B-Instruct-QC es una version cuantizada en formato QNN (Qualcomm Neural Network) del modelo Qwen/Qwen2.5-Coder-0.5B-Instruct, publicada por Xylolabs. El objetivo es ejecutar un modelo de generacion de codigo de 0,5 mil millones de parametros directamente sobre la NPU Hexagon de Qualcomm, en concreto en plataformas como el QCS6490 DragonWing (HTP v68), sin depender de la CPU ni de una GPU dedicada.

El paquete se distribuye como binarios de contexto QNN para onnxruntime-qnn, con pesos cuantizados en W8A16 (activaciones en 16 bits, pesos en 8 bits) y KV cache en UINT8, con una longitud de contexto fijada en 1024 tokens. El modelo base es un decoder Qwen2.5-Coder de 24 capas con atencion GQA, orientado a generacion de codigo y texto, y hereda la licencia Apache-2.0 del original.

Su relevancia radica en que demuestra la viabilidad de desplegar LLMs de codigo en hardware de borde con NPU Hexagon: el autor reporta 450 tokens/s en prefill (pp128) y 25,67 tokens/s en generacion (tg32) sobre QCS6490, con un consumo de memoria RSS de 170 MB y una temperatura de 49,3 °C. Es un caso de uso de inferencia local en dispositivos embebidos, no de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2.5-Coder, 24 capas, atencion GQA |
| Parametros totales | 0,5 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (fijada en el contexto QNN) |
| Tipos de cuantizacion | W8A16 (pesos UINT8, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, zh, ko, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (onnxruntime-qnn); repo de 1,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-Coder-0.5B-Instruct es un transformer decoder de 24 capas con atencion de queries agrupadas (GQA). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta ficha; esos datos corresponden a la model card del modelo original de Qwen, no incluida en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la conversion a binarios de contexto QNN para la NPU Hexagon (HTP v68) de Qualcomm, con cuantizacion W8A16 y KV cache en UINT8. El paquete incluye dos binarios segun el tamano de batch autoregresivo: 499 MB para AR=1 y 368 MB para AR=64. La inferencia se realiza mediante onnxruntime-qnn, y el repositorio incluye el script run_qnn_llm.py para ejecucion directa.

## Capacidades

- Generacion de texto y codigo en ingles, chino y coreano, con soporte multilingue declarado.
- Razonamiento basico y resolucion de problemas de programacion propios de un modelo de 0,5B.
- Generacion de codigo en multiples lenguajes, heredada del entrenamiento del modelo base Qwen2.5-Coder.
- Ejecucion local en NPU Hexagon mediante onnxruntime-qnn, sin GPU dedicada.
- No se declara soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.
- No se declara soporte de vision ni audio.

## Casos de uso

- Autocompletado de codigo en dispositivos de borde: el modelo puede ejecutarse sobre la NPU Hexagon de un QCS6490 con 170 MB de RSS, lo que permite integrar asistencia de codigo en herramientas locales sin conexion a la nube.
- Asistente de programacion embebido en terminales o IDE ligeros: con 25,67 tokens/s en generacion, es adecuado para sugerencias cortas y autocompletado interactivo en lugar de generacion de archivos completos.
- Clasificacion y explicacion de fragmentos de codigo en pipelines de analisis estatico: el modelo puede resumir funciones o generar comentarios en un paso de preprocesado local.
- Traduccion de fragmentos de codigo entre lenguajes en entornos sin conectividad: el soporte multilingue (en, zh, ko) permite asistir a desarrolladores en esos idiomas.
- Prototipado de agentes de codigo en hardware de bajo consumo: el binario AR=64 (368 MB) permite procesar lotes pequenos en un dispositivo embebido para tareas de generacion por lotes.
- Educacion y demos de inferencia en NPU: el paquete sirve como referencia reproducible para medir rendimiento de LLMs en Hexagon con onnxruntime-qnn.
- Generacion de documentacion tecnica breve: con contexto de 1024 tokens, es util para resumenes de funciones y descripciones de APIs cortas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 + UINT8 KV | 499 MB / 368 MB | 450,03 | 25,67 | 170 MB / 49,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el modelo se ejecuta en NPU Hexagon; el autor reporta 170 MB de RSS en QCS6490. Los binarios ocupan 499 MB (AR=1) y 368 MB (AR=64).
- GPU recomendadas: no aplica; el destino es la NPU Hexagon HTP v68 de Qualcomm (QCS6490 DragonWing). No se declara soporte para A100, H100 ni RTX 4090 en esta publicacion.
- Cabe en GPU consumer: no aplica, al estar orientado a NPU.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn, numpy, tokenizers y huggingface-hub. El repositorio incluye run_qnn_llm.py.
- Latencia y throughput: 450,03 tokens/s en prefill (pp128) y 25,67 tokens/s en generacion (tg32) en QCS6490 en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Destino |
|---|---|---|---|---|---|
| Qwen2.5-Coder-0.5B-Instruct-QC (este) | 0,5B | 1024 | QNN (onnxruntime-qnn) | Apache-2.0 | NPU Hexagon |
| Qwen/Qwen2.5-Coder-0.5B-Instruct | 0,5B | no disponible en esta ficha | safetensors (modelo base) | Apache-2.0 | GPU/CPU |
| Otros modelos de 0,5B cuantizados para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de otras publicaciones QNN comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para tareas que requieran ventanas largas de codigo o conversaciones extensas.
- El modelo base de 0,5B tiene capacidad limitada de razonamiento y puede alucinar en tareas complejas de programacion.
- La cuantizacion W8A16 y el KV cache UINT8 pueden degradar la calidad respecto al modelo original en precision completa; no se han publicado metricas de calidad que lo cuantifiquen.
- Dependencia de hardware Qualcomm Hexagon: no es portable a GPU o CPU sin reconvertir el modelo.
- No se declara soporte de tool calling ni de agentes; su uso en pipelines automatizados complejos no esta garantizado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen2.5-Coder.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm Incorporated.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-0.5B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Repositorio de assets y utilidades: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card del repositorio de Hugging Face)
