# Xylolabs/Falcon3-7B-Instruct-QC

## Resumen
Falcon3-7B-Instruct-QC es una cuantización de tiiuae/Falcon3-7B-Instruct empaquetada como context binaries de QNN (Qualcomm AI Engine Direct) para ejecutarse sobre la NPU Hexagon de Qualcomm. El repositorio lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Qualcomm, y su propósito es permitir inferencia local de un modelo de 7B en hardware Qualcomm (por ejemplo, QCS6490 DragonWing) mediante ONNX Runtime con el execution provider `onnxruntime-qnn`.

El modelo subyacente es un decoder estilo Llama de 28 capas con atención GQA; esta versión emplea cuantización W4A16 (pesos de 4 bits, activaciones de 16 bits) y caché KV en UINT8, con una longitud de contexto configurada de 1024 tokens. Los binarios ocupan 3,75 GB (AR=1) o 3,35 GB (AR=64), lo que reduce notablemente el peso respecto al modelo original en precisión completa y lo hace viable en dispositivos con memoria limitada.

Su relevancia radica en que demuestra una ruta práctica de despliegue de LLMs en NPUs Hexagon con ONNX Runtime, un nicho poco cubierto frente a las alternativas centradas en GPU (GGUF/llama.cpp, vLLM). El rendimiento medido en QCS6490 es de 81,72 tokens/s en prefill (pp128) y 2,94 tokens/s en generación (tg32), con 413 MB de RSS y 50,4 °C.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama, 28 capas, atención GQA (según model card) |
| Parametros totales | 7B (modelo base Falcon3-7B-Instruct); número exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) en esta cuantización |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits); caché KV en UINT8 |
| Idiomas soportados | en, fr, es, pt |
| Licencia | falcon-llm-license (TII Falcon-LLM License 2.0) |
| Formato de pesos | Context binaries QNN (ONNX Runtime QNN EP); repositorio de 7,9 GB |

## Arquitectura y entrenamiento
La arquitectura corresponde al modelo base Falcon3-7B-Instruct de TII: un decoder transformer de 28 capas con atención de consultas agrupadas (GQA), del que esta publicación solo redistribuye los artefactos cuantizados y compilados para QNN. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación.

La innovación técnica de esta versión es el pipeline de cuantización y compilación: pesos en 4 bits con activaciones en 16 bits (W4A16), caché KV en UINT8 y compilación a context binaries de QNN con dos variantes de autoregresión (`AR=1` y `AR=64`). Los binarios se ejecutan en la NPU Hexagon (HTP v68 en el hardware de referencia) en modo `burst`, con un consumo de memoria RSS de 413 MB durante la inferencia medida.

## Capacidades
- Generación de texto en inglés, francés, español y portugués.
- Razonamiento y respuesta a instrucciones heredados de Falcon3-7B-Instruct (modelo instruct).
- Generación de código y tareas de matemáticas básicas, según las capacidades del modelo base (no se detallan métricas específicas en la información disponible).
- Ejecución de inferencia en NPU Hexagon mediante ONNX Runtime con el execution provider QNN.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito en la información disponible.
- Contexto efectivo limitado a 1024 tokens en esta cuantización.

## Casos de uso
- Asistentes locales en dispositivos Qualcomm: el modelo puede ejecutarse íntegramente en la NPU Hexagon de un QCS6490, lo que permite asistentes de texto sin conexión a la nube y con consumo de memoria de 413 MB.
- Generación de texto en edge computing para kioscos o terminales industriales: con 2,94 tokens/s en generación y 81,72 tokens/s en prefill, es adecuado para respuestas cortas y prompts de hasta 1024 tokens.
- Traducción y atención multilingüe entre inglés, francés, español y portugués en aplicaciones embebidas, aprovechando el soporte de los cuatro idiomas.
- Prototipado de pipelines de IA en NPU: sirve como referencia para desarrolladores que quieran integrar LLMs con `onnxruntime-qnn` y validar el flujo de compilación QNN.
- Clasificación y resumen de documentos cortos en entornos con restricciones de memoria, donde el límite de 1024 tokens es suficiente.
- Evaluación comparativa de cuantización W4A16 frente a otras precisiones en hardware Hexagon, usando los scripts y benchmarks incluidos en el repositorio.
- Aplicaciones de privacidad por diseño: al ejecutarse en dispositivo, evita el envío de datos a servicios externos.

## Benchmarks y rendimiento
Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W4A16 + UINT8 KV | 3.75 GB / 3.35 GB | 81.72 | 2.94 | 413 MB / 50.4 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada: 413 MB de RSS durante la inferencia medida; los binarios ocupan 3,75 GB (AR=1) y 3,35 GB (AR=64) en almacenamiento.
- Hardware objetivo: NPU Hexagon de Qualcomm (HTP v68 en el QCS6490 DragonWing de referencia); no está pensado para GPU NVIDIA ni CPU genérica.
- No cabe en GPU consumer en el sentido habitual: el formato QNN es específico de Qualcomm y no se ejecuta con llama.cpp, vLLM, Ollama ni TGI.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn`, usando el script `run_qnn_llm.py` incluido en el repositorio.
- Latencia y throughput: 81,72 tokens/s en prefill (pp128) y 2,94 tokens/s en generación (tg32) en QCS6490; no hay datos para otros SoC.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Falcon3-7B-Instruct-QC (este) | 7B | 1024 | QNN / NPU Hexagon | Falcon-LLM License 2.0 | Hugging Face (Xylolabs) |
| tiiuae/Falcon3-7B-Instruct | 7B | No disponible en esta ficha | Safetensors / GPU o CPU | Falcon-LLM License 2.0 | Hugging Face (TII) |
| Otras cuantizaciones GGUF de Falcon3-7B | 7B | Depende de la build | GGUF / llama.cpp, CPU y GPU | Falcon-LLM License 2.0 | Comunidad |

La comparación con alternativas de otros fabricantes para NPU Hexagon no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Contexto muy reducido (1024 tokens) frente a las versiones originales del modelo base; inadmisible para tareas que requieran ventanas largas.
- Rendimiento de generación bajo (2,94 tokens/s), lo que limita la interactividad en respuestas extensas.
- Formato propietario QNN: no es portable a GPU NVIDIA, AMD, Apple ni CPU convencional; requiere hardware Qualcomm compatible.
- La cuantización W4A16 puede degradar la calidad respecto al modelo en precisión completa; no se publican métricas de calidad que lo cuantifiquen.
- Licencia Falcon-LLM License 2.0: es necesario revisar los términos de TII antes de cualquier uso comercial; el repositorio incluye un archivo NOTICE.
- Proyecto comunitario independiente, sin respaldo ni soporte de Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Riesgo de alucinación inherente a los modelos de 7B, agravado por la cuantización y el contexto corto.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Falcon3-7B-Instruct-QC
- Modelo base: https://huggingface.co/tiiuae/Falcon3-7B-Instruct
- Licencia Falcon-LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card del repositorio)
