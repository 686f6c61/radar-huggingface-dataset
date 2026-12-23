# Xylolabs/Qwen3-4B-Thinking-2507-QC

## Resumen

Qwen3-4B-Thinking-2507-QC es una cuantizacion del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, publicada por Xylolabs y empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse en la NPU Hexagon de Qualcomm. El modelo original es un decodificador de 4.000 millones de parametros con arquitectura transformer de 36 capas y atencion GQA, especializado en razonamiento paso a paso mediante etiquetas think. Esta variante aplica cuantizacion de pesos a 4 bits con activaciones en 16 bits (W4A16) y cache KV en UINT8, con una longitud de contexto fijada en 1024 tokens.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de 4B en hardware de borde basado en Snapdragon (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68) sin GPU dedicada, con un consumo de memoria RSS de 386 MB y temperaturas de 52,4 grados centigrados en las pruebas publicadas. El repositorio ocupa 5,0 GB e incluye los binarios QNN, el script de ejecucion y la documentacion de benchmarks. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con atencion GQA, 36 capas |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Thinking-2507) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer decoder con 36 capas y atencion de consultas agrupadas (GQA), disenado para razonamiento explicito mediante etiquetas think que el modelo genera antes de la respuesta final. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion de esta variante concreta es la compilacion del modelo a binarios de contexto QNN para la NPU Hexagon de Qualcomm, con cuantizacion W4A16 y cache KV en UINT8. Los binarios tienen dos variantes segun el factor de autoregresion: AR=1 (2,27 GB) y AR=64 (1,89 GB). El script run_qnn_llm.py permite ejecutar inferencia directamente sobre la NPU usando onnxruntime-qnn, sin necesidad de GPU.

## Capacidades

- Generacion de texto en ingles, chino y coreano.
- Razonamiento paso a paso mediante etiquetas think, orientado a problemas matematicos y logicos.
- Generacion de codigo y resolucion de problemas de programacion.
- Capacidad de seguir instrucciones y responder preguntas de conocimiento general.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes multi-paso en la informacion disponible.
- No se documenta capacidad de vision ni audio en la informacion disponible.
- Ejecucion en NPU Hexagon de Qualcomm con ONNX Runtime QNN.

## Casos de uso

- Asistente de razonamiento en dispositivos de borde: el modelo puede ejecutarse en un Snapdragon QCS6490 con 386 MB de RSS y 4,08 tokens/s en generacion, adecuado para asistentes locales que resuelven problemas matematicos o logicos sin conexion a la nube.
- Verificacion de calculos en entornos industriales: con una ventana de 1024 tokens y razonamiento explicito, el modelo puede comprobar operaciones aritmeticas y registrar el proceso de razonamiento en equipos de campo con NPU Hexagon.
- Generacion de codigo asistida en portatiles Snapdragon: el modelo puede integrarse en editores o scripts locales para autocompletar y explicar fragmentos de codigo en ingles, chino o coreano, aprovechando la NPU sin GPU dedicada.
- Clasificacion y extraccion de informacion en dispositivos IoT: con 1024 tokens de contexto, el modelo puede procesar consultas cortas y devolver respuestas estructuradas en entornos con recursos limitados.
- Prototipado de agentes de razonamiento en hardware Qualcomm: los binarios QNN permiten validar pipelines de razonamiento multi-paso en NPU antes de escalar a modelos mayores, usando el script run_qnn_llm.py como referencia.
- Educacion y tutoria local: el modelo puede explicar conceptos de matematicas y programacion en tres idiomas, con la ventaja de ejecutarse integramente en el dispositivo y no requerir conectividad.
- Evaluacion de cuantizacion W4A16 en NPU: investigadores pueden comparar la calidad de las variantes AR=1 y AR=64 en tareas de razonamiento para estudiar el impacto de la cuantizacion en modelos de 4B.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion proporcionada corresponden a la ejecucion en QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 2,27 GB / 1,89 GB | 80,45 | 4,08 | 386 MB / 52,4 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El archivo BENCHMARKS.md del repositorio contiene el desglose completo de precision y detalles adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional, ya que el modelo se ejecuta en NPU Hexagon; el consumo de memoria RSS medido es de 386 MB.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Hexagon (HTP v68 en QCS6490 DragonWing).
- Cabe en consumer GPU: no es el objetivo de esta variante; los binarios QNN estan pensados para NPU Qualcomm. Para GPU convencional habria que usar el modelo base Qwen3-4B-Thinking-2507 en otro formato.
- Opciones de despliegue: ONNX Runtime con el proveedor QNN (onnxruntime-qnn), mediante el script run_qnn_llm.py incluido en el repositorio. Instalacion: pip install onnxruntime onnxruntime-qnn numpy "tokenizers<1" huggingface-hub.
- Latencia y throughput estimados: 80,45 tokens/s en prefill (pp128) y 4,08 tokens/s en generacion (tg32) sobre QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-QC (este) | 4B | 1024 tokens | Binarios QNN (W4A16, KV UINT8) | Apache-2.0 | Hugging Face, 74 descargas |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4B | No disponible en la informacion proporcionada | Safetensors (formato original) | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-4B-Thinking-2507 | 4B | Depende de la variante | GGUF, ONNX u otros | Apache-2.0 | No disponible en la informacion proporcionada |

La comparativa detallada con alternativas de la misma categoria (mismo tamano o misma tarea en NPU Qualcomm) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La longitud de contexto esta limitada a 1024 tokens en los binarios QNN, muy por debajo de lo habitual en modelos de 4B; no es adecuado para documentos largos ni conversaciones extensas.
- La cuantizacion W4A16 y el cache KV en UINT8 pueden degradar la calidad del razonamiento frente al modelo base en precision completa; no se han publicado benchmarks de calidad que lo cuantifiquen.
- Solo se declaran soporte para ingles, chino y coreano; el rendimiento en castellano no esta documentado.
- El modelo esta compilado especificamente para NPU Hexagon (HTP v68); no es portable a GPU o CPU sin reconvertir el modelo base.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso, lo que limita su uso en pipelines de automatizacion complejos.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de conocimiento factual; el modo de razonamiento con etiquetas think no elimina este riesgo.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada ni respaldada por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El repositorio tiene solo 74 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/tree/768f209d9ea81521153ed38c47d515654e938aea
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: LICENSE (en el repositorio de Hugging Face)
- Aviso legal: NOTICE (en el repositorio de Hugging Face)
