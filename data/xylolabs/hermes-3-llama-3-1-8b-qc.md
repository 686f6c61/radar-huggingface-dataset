# Xylolabs/Hermes-3-Llama-3.1-8B-QC

## Resumen

Hermes-3-Llama-3.1-8B-QC es una compilación en binarios de contexto QNN (Qualcomm Neural Network) del modelo NousResearch/Hermes-3-Llama-3.1-8B, preparada por Xylolabs para su ejecución sobre la NPU Hexagon de Qualcomm. No se trata de un modelo nuevo, sino de una versión cuantizada y empaquetada en formato ONNX Runtime con el backend onnxruntime-qnn, pensada para inferencia local en hardware Qualcomm (por ejemplo, la plataforma QCS6490 DragonWing con Hexagon HTP v68).

El modelo subyacente es un decoder transformer de 32 capas con atención GQA (Grouped Query Attention), derivado de Llama 3.1 8B y ajustado por NousResearch con el objetivo de mejorar el seguimiento de instrucciones, el razonamiento y el uso de herramientas. La versión QC aplica cuantización W4A16 (pesos en 4 bits, activaciones en 16 bits) con KV cache en UINT8 y una longitud de contexto de 1024 tokens, lo que reduce el peso de los binarios a unos 3,55-4,06 GB.

Su relevancia radica en que permite desplegar un modelo de 8B parámetros en dispositivos con NPU Qualcomm de bajo consumo (RSS de 488 MB y temperatura de 51,6 °C en las pruebas del autor), un escenario típico de edge computing, robótica embebida o dispositivos IoT con aceleración Hexagon. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 18 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 32 capas con GQA (Grouped Query Attention), derivado de Llama 3.1 8B |
| Parametros totales | 8B (modelo base); no se detalla el recuento exacto tras cuantización |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, ko |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (onnxruntime-qnn); tamano del repo 8,7 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base NousResearch/Hermes-3-Llama-3.1-8B, un transformer decoder de 32 capas con atención GQA, que a su vez deriva de Llama 3.1 8B. NousResearch realizó ajuste fino sobre el modelo base para mejorar el seguimiento de instrucciones, el razonamiento multi-paso y el uso de herramientas, aunque la model card de esta versión cuantizada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica de esta ficha es el proceso de cuantización y compilación: Xylolabs convierte los pesos a W4A16, mantiene la KV cache en UINT8 y genera binarios de contexto QNN con 3-PD Multi-PD (presumiblemente pipeline paralelo de decodificación) para ejecutarse en la NPU Hexagon HTP v68. El resultado son dos binarios según el factor de auto-regresión: 4,06 GB con AR=1 y 3,55 GB con AR=64. No se especifica si el ajuste fino de Hermes-3 introdujo decodificación especulativa u otras optimizaciones de atención.

## Capacidades

- Generación de texto autoregresiva en inglés y coreano.
- Razonamiento multi-paso y seguimiento de instrucciones (heredado del ajuste de NousResearch sobre Llama 3.1).
- Generación de código y matemáticas (capacidades típicas de Hermes-3, aunque no se detallan en la model card de esta versión).
- Soporte de tool calling / function calling (heredado del modelo base Hermes-3; no se confirma explícitamente en la ficha QC).
- Capacidades multilingües limitadas a inglés y coreano según los metadatos.
- Ejecución en NPU Qualcomm Hexagon mediante onnxruntime-qnn, con modo `burst` en el HTP.
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en esta versión.

## Casos de uso

- Inferencia local en dispositivos edge con NPU Qualcomm: el modelo se ejecuta sobre Hexagon HTP v68 con un consumo de memoria de 488 MB y una temperatura de 51,6 °C, adecuado para dispositivos embebidos con presupuesto térmico y de memoria reducido.
- Asistentes de voz o texto en dispositivos IoT y robótica: con 1024 tokens de contexto y generación a 2,60 tokens/s en QCS6490, sirve para interacciones cortas de tipo comando-respuesta o diálogo acotado.
- Procesamiento de prompts en lote en el borde: el rendimiento de prefill de 65,74 tokens/s (pp128) permite procesar entradas moderadas en dispositivos con NPU, útil para clasificación o extracción de información en local.
- Prototipado de aplicaciones de IA en hardware Qualcomm: al estar empaquetado como binarios QNN con un script `run_qnn_llm.py`, facilita validar flujos de inferencia en placas de desarrollo DragonWing sin depender de GPU.
- Escenarios de privacidad donde los datos no pueden salir del dispositivo: al ejecutarse íntegramente en local sobre la NPU, es apto para procesar texto sensible en entornos industriales o sanitarios.
- Evaluación de cuantización W4A16 en NPU: el repositorio incluye BENCHMARKS.md con desglose de precisión, útil para investigar el impacto de la cuantización en la calidad de salida frente al modelo base en fp16/bf16.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del autor, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4,06 GB / 3,55 GB | 65,74 | 2,60 | 488 MB / 51,6 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 488 MB de RSS en QCS6490 con los binarios QNN; el tamaño en disco de los binarios es de 4,06 GB (AR=1) o 3,55 GB (AR=64), y el repo completo ocupa 8,7 GB.
- GPU recomendadas: no aplica; el modelo está compilado para NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing). No se proporcionan requisitos para GPU NVIDIA/AMD.
- Cabe en consumer GPU: no es el objetivo de esta versión; no hay datos de ejecución en GPU.
- Opciones de despliegue: onnxruntime con backend onnxruntime-qnn (`pip install onnxruntime onnxruntime-qnn numpy tokenizers huggingface-hub`), script `run_qnn_llm.py` incluido en el repo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 65,74 tokens/s en prefill (pp128) y 2,60 tokens/s en generación (tg32) sobre QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hermes-3-Llama-3.1-8B-QC (este) | 8B | 1024 | QNN / NPU Qualcomm Hexagon | llama3.1 | Hugging Face (0 descargas) |
| NousResearch/Hermes-3-Llama-3.1-8B | 8B | 131072 (modelo base Llama 3.1) | safetensors / GPU | llama3.1 | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 131072 | safetensors, GGUF / GPU, CPU | llama3.1 | Hugging Face, Meta |

Nota: los datos de contexto del modelo base Hermes-3 y de Llama 3.1 8B se incluyen como referencia general; la model card de esta versión QC no los detalla. No se dispone de comparativas de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy reducido: 1024 tokens, frente a los 131072 del modelo base Llama 3.1, lo que limita tareas que requieran ventanas largas.
- Idiomas limitados a inglés y coreano; no hay soporte declarado para español.
- Rendimiento de generación bajo (2,60 tokens/s en QCS6490), insuficiente para aplicaciones interactivas en tiempo real exigentes.
- La cuantización W4A16 puede degradar la calidad respecto al modelo en fp16/bf16; no se publican métricas de calidad que lo cuantifiquen.
- Licencia Llama 3.1 Community License: impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales, obligaciones de atribución y política de uso aceptable); es necesario revisar LICENSE y NOTICE antes de producción.
- Riesgo de alucinación heredado del modelo base; no se ha evaluado específicamente en esta versión cuantizada.
- Dependencia de hardware Qualcomm Hexagon: no es portable a GPU o CPU sin reconvertir el modelo.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hermes-3-Llama-3.1-8B-QC
- Modelo base: https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
- Repositorio del proyecto (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y LICENSE/NOTICE: incluidos en el repositorio de Hugging Face del modelo.
