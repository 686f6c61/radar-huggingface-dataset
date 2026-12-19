# Xylolabs/Falcon3-10B-Instruct-QC

## Resumen

Falcon3-10B-Instruct-QC es una cuantización del modelo tiiuae/Falcon3-10B-Instruct preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor QNN. El modelo base es un decoder Llama-style de 40 capas con atención GQA desarrollado por el Technology Innovation Institute (TII) de Abu Dabi, orientado a generación de texto e instrucciones en inglés, francés, español y portugués.

La variante QC empaqueta el modelo como binarios de contexto QNN con cuantización W4A16 (pesos en 4 bits, activaciones en 16 bits) y KV cache en UINT8, con una longitud de contexto de 1024 tokens. El repositorio ocupa 10,8 GB y está pensado para despliegue en dispositivos con NPU Hexagon HTP v68, como el QCS6490 DragonWing.

Su relevancia radica en que permite ejecutar un modelo de 10B parámetros en hardware embebido de Qualcomm con consumo de memoria contenido (unos 516 MB de RSS medidos en el benchmark del autor), algo poco habitual en este rango de tamaño y útil para escenarios de inferencia en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer Llama-style con GQA, 40 capas |
| Parametros totales | 10B (modelo base Falcon3-10B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en la build QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, fr, es, pt |
| Licencia | falcon-llm-license (TII Falcon-LLM License 2.0) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base Falcon3-10B-Instruct es un transformer decoder de tipo Llama con 40 capas y atención con query grouping (GQA), entrenado por TII. La model card de esta variante no detalla el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO); esa información corresponde a la ficha del modelo original tiiuae/Falcon3-10B-Instruct y no está disponible en la información proporcionada.

La innovación de esta versión es la cadena de cuantización y compilación para NPU: los pesos se cuantizan a 4 bits con activaciones en 16 bits (W4A16), el KV cache se almacena en UINT8 y el grafo se compila a binarios de contexto QNN ejecutables en el Hexagon Tensor Processor (HTP v68) mediante el proveedor onnxruntime-qnn. El autor publica dos variantes de binario según el factor de autoregresión (AR=1 y AR=64), con tamaños de 5,18 GB y 4,79 GB respectivamente.

## Capacidades

- Generación de texto e instrucciones en inglés, francés, español y portugués.
- Razonamiento y respuesta a preguntas de propósito general heredados del modelo base.
- Generación de código y matemáticas (capacidades del modelo base Falcon3-10B-Instruct).
- Ejecución en NPU Hexagon de Qualcomm mediante ONNX Runtime con proveedor QNN.
- Inferencia local en dispositivos embebidos con contexto de hasta 1024 tokens.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistentes locales en dispositivos embebidos con NPU Qualcomm: el modelo se ejecuta íntegramente en el Hexagon HTP v68 con unos 516 MB de RSS, lo que permite integrar un asistente conversacional en equipos de borde sin GPU dedicada.
- Clasificación y resumen de texto en el dispositivo: con contexto de 1024 tokens, es adecuado para resumir correos, noticias o documentos cortos en aplicaciones de escritorio o IoT que no pueden enviar datos a la nube.
- Traducción entre inglés, francés, español y portugués: el soporte multilingüe del modelo base permite traducciones de párrafos cortos en local, útil en dispositivos de consumo o industriales con conectividad limitada.
- Generación de respuestas en asistentes de voz o interfaces conversacionales: la latencia de generación medida (2,14 tokens/s en QCS6490) es suficiente para respuestas breves en aplicaciones de dictado o comandos por voz.
- Prototipado de pipelines de IA en el borde: investigadores pueden validar flujos de cuantización W4A16 y despliegue QNN con un modelo de 10B antes de pasar a producción en hardware Qualcomm.
- Evaluación de cuantización y rendimiento en NPU: el repositorio incluye BENCHMARKS.md con desglose de precisión y métricas (pp128, tg32), útil para comparar configuraciones de cuantización en HTP v68.
- Aplicaciones de privacidad por diseño: al ejecutarse en local sin dependencia de servicios externos, encaja en escenarios donde los datos no pueden salir del dispositivo (salud, industria, administración).

## Benchmarks y rendimiento

Datos publicados por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 5,18 GB / 4,79 GB | 57,69 | 2,14 | 516 MB / 53,2 °C |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta variante cuantizada.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing); no se documenta compatibilidad con otras generaciones de HTP.
- Memoria: binarios de contexto de 5,18 GB (AR=1) o 4,79 GB (AR=64); RSS medido de 516 MB durante la inferencia.
- No está pensado para GPU consumer (RTX 4090, etc.) ni para ejecución en CPU genérica: el formato QNN es específico de la NPU Hexagon.
- Despliegue mediante ONNX Runtime con el proveedor onnxruntime-qnn; el repositorio incluye `run_qnn_llm.py` como script de referencia.
- Dependencias: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers`, `huggingface-hub`.
- Rendimiento medido: 57,69 tokens/s en prefill (pp128) y 2,14 tokens/s en generación (tg32) en QCS6490; temperatura de 53,2 °C.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Falcon3-10B-Instruct-QC (este) | 10B | 1024 | QNN / NPU Hexagon | Falcon-LLM License 2.0 | Hugging Face (Xylolabs) |
| tiiuae/Falcon3-10B-Instruct | 10B | No disponible en esta ficha (modelo base) | safetensors / GPU-CPU | Falcon-LLM License 2.0 | Hugging Face (TII) |
| Otras cuantizaciones GGUF de Falcon3-10B | 10B | Según build | GGUF / CPU-GPU | Falcon-LLM License 2.0 | Comunidad |

No se dispone de datos de benchmarks comparativos entre esta variante y alternativas en la información proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en esta build QNN, muy por debajo del contexto típico del modelo base; no apta para tareas que requieran ventanas largas.
- Rendimiento de generación bajo (2,14 tokens/s en QCS6490), adecuado solo para respuestas breves o aplicaciones no interactivas en tiempo real.
- La cuantización W4A16 y el KV cache en UINT8 pueden degradar la calidad respecto al modelo base en tareas sensibles a precisión; no se publican métricas de calidad comparativas.
- Licencia Falcon-LLM License 2.0: es necesario revisar los términos en falconllm.tii.ae antes de uso comercial; no es una licencia permisiva estándar.
- Hardware restringido a NPU Hexagon HTP v68; no es portable a GPU o CPU sin reconvertir el modelo.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en esta variante.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte limitados.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Falcon3-10B-Instruct-QC
- Modelo base: https://huggingface.co/tiiuae/Falcon3-10B-Instruct
- Licencia Falcon-LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Script de ejecución: falcon3-10b-instruct-qc/run_qnn_llm.py
