# Xylolabs/gemma-4-E4B-it-QC

## Resumen

gemma-4-E4B-it-QC es una cuantización y compilación de google/gemma-4-E4B-it realizada por Xylolabs, orientada a la ejecución del decodificador de texto en la NPU Hexagon de Qualcomm mediante los context binaries de QNN. El repositorio distribuye el modelo en formato ONNX/onnxruntime-qnn (no en safetensors ni GGUF) con pesos cuantizados W4A16 e INT8 PLE, un decodificador de 42 capas y una longitud de contexto configurada de 1024 tokens.

Su relevancia es práctica: permite ejecutar un modelo de la familia Gemma 4 en hardware de borde con NPU Qualcomm (por ejemplo, la plataforma QCS6490 DragonWing con Hexagon HTP v68), algo que no es posible con los formatos estándar de inferencia en GPU. El repositorio ocupa 9,4 GB e incluye binarios con distintas configuraciones de atención autoregresiva (AR=1 y AR=64). La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 42 capas (decodificador de texto), compilado para Qualcomm Hexagon NPU con QNN |
| Parametros totales | no disponible (el nombre "E4B" sugiere un modelo de la familia Gemma 4 de tamano ~4B, pero la model card no lo confirma) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + INT8 PLE |
| Idiomas soportados | en, ko, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint google/gemma-4-E4B-it (commit 4ecc2ba63bca). La model card describe un decodificador de texto de 42 capas convertido a context binaries de Qualcomm QNN para la NPU Hexagon, con pesos cuantizados en W4A16 y PLE en INT8. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones arquitectónicas concretas más allá de la propia familia Gemma 4.

El proceso de Xylolabs es de cuantización y compilación para NPU, no de entrenamiento: el repositorio incluye dos binarios según el modo de atención autoregresiva (AR=1 y AR=64), lo que permite elegir entre menor huella de memoria (2,26 GB con AR=64) y mayor tamaño (2,91 GB con AR=1).

## Capacidades

- Generación de texto en inglés, coreano, chino y otros idiomas (etiqueta multilingual).
- Inferencia en NPU Qualcomm Hexagon mediante onnxruntime-qnn, con modo de ejecución `burst`.
- Ejecución con dos configuraciones de atención autoregresiva (AR=1 y AR=64) para ajustar memoria y rendimiento.
- Soporte de contexto de hasta 1024 tokens.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistentes embebidos en dispositivos de borde con NPU Qualcomm: el modelo se ejecuta en la Hexagon HTP v68 con 663 MB de RSS y 47,3 °C en la prueba publicada, lo que lo hace adecuado para dispositivos con restricciones térmicas y de memoria.
- Generación de texto offline en terminales industriales o IoT basados en QCS6490: al no requerir GPU ni conexión a la nube, permite respuestas locales en inglés, coreano y chino.
- Clasificación y resumen de textos cortos en el dispositivo: con 1024 tokens de contexto, encaja en tareas de extracción de información sobre documentos breves o mensajes.
- Prototipado de aplicaciones de voz/texto en plataformas DragonWing: el rendimiento de 68,40 tokens/s en prefill (pp128) y 3,29 tokens/s en generación (tg32) permite integrar el modelo en pipelines de respuesta casi interactiva para salidas cortas.
- Evaluación de cuantización W4A16 en NPU: el repositorio sirve como referencia reproducible para comparar precisión y latencia frente a otras configuraciones de cuantización en el mismo hardware.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache-2.0, puede integrarse en productos comerciales sin las restricciones de la licencia Gemma original, siempre que se respete el NOTICE.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + INT8 PLE | 2,91 GB / 2,26 GB | 68,40 | 3,29 | 663 MB / 47,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 en la prueba publicada, plataforma QCS6490 DragonWing).
- Huella de los binarios: 2,91 GB (AR=1) y 2,26 GB (AR=64).
- Memoria residente medida: 663 MB de RSS durante la inferencia.
- No está pensado para GPU consumer (RTX 4090, etc.) ni para ejecución en CPU con llama.cpp/Ollama: el formato es ONNX/QNN específico de NPU Qualcomm.
- Despliegue: onnxruntime + onnxruntime-qnn, con el script `run_gemma4_qc.py` incluido en el repositorio.
- Rendimiento medido: 68,40 tokens/s en prefill (pp128) y 3,29 tokens/s en generación (tg32).
- Dependencias: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it-QC (este) | no disponible (~4B por nombre) | 1024 | ONNX/QNN (NPU Qualcomm) | Apache-2.0 | Hugging Face, 71 descargas |
| google/gemma-4-E4B-it | no disponible | no disponible | safetensors (modelo base) | Apache-2.0 según este repo | Hugging Face |
| Otras cuantizaciones GGUF de Gemma 4 | no disponible | no disponible | GGUF | Apache-2.0 | no disponible en la información |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, muy por debajo de los modelos de propósito general actuales.
- Solo se documentan capacidades de generación de texto; no hay evidencia de tool calling, agentes ni multimodalidad.
- El formato QNN/ONNX es específico de NPU Qualcomm Hexagon: no es portable a GPU, CPU ni a otros aceleradores sin reconversión.
- El rendimiento de generación (3,29 tokens/s) es bajo para aplicaciones interactivas con respuestas largas.
- No se han publicado benchmarks de calidad, por lo que no hay evidencia objetiva de la degradación introducida por la cuantización W4A16.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- La model card declara Apache-2.0 heredado del modelo base, pero conviene verificar el NOTICE y las condiciones originales de google/gemma-4-E4B-it antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Repositorio con muy poca tracción (71 descargas, 0 likes) y creado en diciembre de 2026; no hay historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-QC
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
