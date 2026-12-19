# Xylolabs/Mistral-Nemo-Instruct-2407-QC

## Resumen

Mistral-Nemo-Instruct-2407-QC es una cuantización del modelo Mistral-Nemo-Instruct-2407 de Mistral AI, publicada por Xylolabs como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo base es un decoder de 12.200 millones de parámetros con 40 capas y atención GQA, y esta versión lo comprime a W4A16 (pesos de 4 bits, activaciones de 16 bits) con caché KV en UINT8, lo que reduce el peso de los binarios a entre 5,61 GB y 6,26 GB según la configuración de autoregresión.

La relevancia de esta publicación reside en que permite ejecutar un modelo de 12B en hardware de borde con NPU Hexagon (por ejemplo, el SoC QCS6490 DragonWing), un escenario donde normalmente solo caben modelos de 1 a 3B. La ventana de contexto se limita a 1024 tokens y el rendimiento medido es de 42,94 tokens/s en prefill (pp128) y 1,76 tokens/s en generación (tg32), con un consumo de memoria RSS de 660 MB y una temperatura de 50,8 °C. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA, 40 capas (modelo base Mistral-Nemo-Instruct-2407) |
| Parámetros totales | 12.200 millones (12,2B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len de los binarios QNN) |
| Tipos de cuantización | W4A16 (pesos 4 bits, activaciones 16 bits), caché KV en UINT8 |
| Idiomas soportados | Inglés, francés, alemán, coreano (según metadatos del repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN / Qualcomm Hexagon NPU); librería onnxruntime |

## Arquitectura y entrenamiento

El modelo base Mistral-Nemo-Instruct-2407 es un transformer decoder de 40 capas con atención de consultas agrupadas (GQA) y 12,2B de parámetros, desarrollado por Mistral AI en colaboración con NVIDIA. Esta versión de Xylolabs no reentrena el modelo: aplica cuantización de pesos a 4 bits con activaciones en 16 bits (W4A16) y caché KV en UINT8, y compila el grafo a binarios de contexto QNN para la NPU Hexagon (HTP v68). El paquete incluye configuraciones de 5-PD (multi-pipeline decoding) y dos variantes de binario según el factor de autoregresión (AR=1 y AR=64).

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card de esta cuantización solo documenta el proceso de compilación y los benchmarks de ejecución en hardware, no el entrenamiento del modelo original.

## Capacidades

- Generación de texto en inglés, francés, alemán y coreano.
- Razonamiento y respuesta a instrucciones (variante Instruct del modelo base).
- Generación de código y matemáticas (capacidades heredadas del modelo base; no se documentan benchmarks específicos en esta ficha).
- Ejecución en NPU Hexagon de Qualcomm mediante ONNX Runtime QNN, con soporte de decodificación multi-PD (5-PD).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Contexto efectivo limitado a 1024 tokens, lo que restringe tareas que requieran ventanas largas.

## Casos de uso

- Asistente conversacional en dispositivos de borde: el modelo cabe en 5,61-6,26 GB de binarios y 660 MB de RSS, por lo que puede ejecutarse en SoCs con NPU Hexagon (QCS6490 y similares) para atención al cliente o asistentes locales con contexto de hasta 1024 tokens.
- Generación de texto en inglés, francés, alemán y coreano en aplicaciones embebidas: útil para interfaces multilingües en dispositivos sin GPU dedicada, aprovechando la NPU para reducir consumo energético.
- Prototipado de inferencia en NPU para investigadores: permite evaluar el rendimiento de un modelo de 12B cuantizado a W4A16 en hardware Qualcomm antes de decidir un despliegue mayor.
- Resumen y reescritura de documentos cortos: con 1024 tokens de contexto, es adecuado para resúmenes de párrafos, correos o notas, no para documentos extensos.
- Clasificación y extracción de información en flujos locales: tareas de etiquetado o extracción de campos en textos breves que no requieren tool calling.
- Evaluación de pipelines ONNX Runtime QNN: el repo incluye `run_qnn_llm.py`, útil como referencia para integrar modelos cuantizados en aplicaciones con `onnxruntime-qnn`.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precisión | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 6,26 GB / 5,61 GB | 42,94 | 1,76 | 660 MB / 50,8 °C |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: los binarios ocupan 5,61 GB (AR=64) o 6,26 GB (AR=1); el RSS medido en ejecución es de 660 MB.
- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68), probado en QCS6490 DragonWing.
- No cabe en GPU consumer convencional como vía principal: el formato es QNN para NPU, no GGUF ni safetensors estándar; para GPU se requeriría el modelo base o una cuantización GGUF/AWQ aparte.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 42,94 tokens/s en prefill (pp128) y 1,76 tokens/s en generación (tg32) en QCS6490; la latencia de generación es alta para uso interactivo fluido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Nemo-Instruct-2407-QC (este) | 12,2B | 1024 | Binarios QNN (NPU Hexagon) | Apache-2.0 | Hugging Face (Xylolabs) |
| mistralai/Mistral-Nemo-Instruct-2407 | 12,2B | No disponible en esta ficha | Safetensors | Apache-2.0 | Hugging Face (Mistral AI) |
| Otras cuantizaciones GGUF de Mistral-Nemo | 12,2B | Según configuración | GGUF | Apache-2.0 | Comunidad en Hugging Face |

La comparativa con modelos de otros fabricantes de la misma categoría (12B, ejecución en borde) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens: no apto para tareas que requieran ventanas largas (RAG extenso, análisis de documentos largos).
- Rendimiento de generación bajo (1,76 tokens/s en tg32): puede resultar lento para interacción en tiempo real.
- Dependencia de hardware Qualcomm Hexagon: no es portable a GPU NVIDIA/AMD ni a CPU convencional sin reconvertir el modelo.
- Riesgo de alucinación inherente al modelo base; la cuantización W4A16 puede degradar ligeramente la calidad respecto al modelo original en precisión completa.
- Idiomas documentados limitados a inglés, francés, alemán y coreano; el español no figura en la lista de idiomas del repo.
- Licencia Apache-2.0 heredada del modelo base; se recomienda revisar el archivo NOTICE del repo para obligaciones de atribución.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- No se documentan capacidades de tool calling, agentes ni visión en esta cuantización.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Xylolabs/Mistral-Nemo-Instruct-2407-QC
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Repositorio del proyecto (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md dentro del repo de Hugging Face
- Licencia: LICENSE y NOTICE dentro del repo de Hugging Face
