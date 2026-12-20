# Xylolabs/Mistral-7B-Instruct-v0.2-QC

## Resumen

Mistral-7B-Instruct-v0.2-QC es una versión cuantizada y empaquetada como binarios de contexto QNN del modelo Mistral-7B-Instruct-v0.2 de Mistral AI, publicada por Xylolabs. El objetivo no es otro que ejecutar un decoder de 7.000 millones de parámetros sobre la NPU Hexagon de Qualcomm, en lugar de sobre GPU o CPU convencionales, mediante el backend onnxruntime-qnn.

El modelo mantiene la arquitectura original de Mistral-7B-Instruct-v0.2 (decoder transformer de 32 capas con Grouped-Query Attention) y la adapta a un esquema de cuantización W4A16 con caché KV en UINT8 y una longitud de contexto fijada en 1024 tokens. El repositorio ocupa 7,6 GB e incluye los binarios QNN junto con un script de inferencia (`run_qnn_llm.py`).

Su relevancia radica en que demuestra la viabilidad de desplegar un LLM de 7B en hardware móvil o de borde con NPU Hexagon, con cifras medidas de 65,66 tokens/s en prefill y 2,72 tokens/s en generación sobre un QCS6490 DragonWing. Es un proyecto comunitario independiente, no afiliado a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer de 32 capas con Grouped-Query Attention (GQA), derivado de Mistral-7B-Instruct-v0.2 |
| Parametros totales | 7,24 mil millones (modelo base Mistral-7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (fijada en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + caché KV en UINT8 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (Qualcomm Hexagon NPU), cargados via onnxruntime-qnn |
| Tamano del repositorio | 7,6 GB |
| Libreria | onnxruntime |
| Modelo base | mistralai/Mistral-7B-Instruct-v0.2 (commit f34bdf28eac2) |
| Hardware objetivo | NPU Qualcomm Hexagon (HTP v68, modo burst) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-Instruct-v0.2: un transformer decoder de 32 capas con Grouped-Query Attention, entrenado originalmente por Mistral AI. Esta ficha no reentrena el modelo, sino que lo cuantiza y lo compila a binarios de contexto QNN para la NPU Hexagon de Qualcomm.

La cuantización aplicada es W4A16 (pesos en 4 bits, activaciones en 16 bits) con caché KV en UINT8, y el contexto se fija en 1024 tokens. La model card menciona un esquema "3-PD Multi-PD" para el pipeline de decodificación. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens vistos ni si hubo fases de RLHF o DPO, ya que esos datos corresponden al modelo base y no se detallan en esta ficha.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Mistral-7B-Instruct-v0.2.
- Razonamiento y respuesta a instrucciones, al ser una variante Instruct.
- Generación de código y matemáticas básicas, según las capacidades del modelo base.
- Ejecución en NPU Hexagon mediante onnxruntime-qnn, con modo burst y perfil de memoria bajo (396 MB RSS medidos).
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en esta ficha.
- No se documenta soporte de visión ni audio.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Inferencia en dispositivos de borde con NPU Qualcomm: el modelo está empaquetado como binarios QNN para Hexagon, por lo que se usa en placas como QCS6490 DragonWing para ejecutar un LLM local sin GPU dedicada.
- Asistentes embebidos en dispositivos móviles o industriales: con 396 MB de RSS y 3,6-3,7 GB de binarios, cabe en dispositivos con memoria limitada para tareas de respuesta a instrucciones en inglés.
- Prototipado de pipelines onnxruntime-qnn: sirve como referencia para validar el backend QNN con un modelo de 7B antes de portar modelos propios.
- Generación de texto de baja latencia en prefill: los 65,66 tokens/s en pp128 permiten procesar prompts cortos con rapidez en el dispositivo.
- Evaluación de cuantización W4A16 + KV UINT8: útil para medir el impacto de la cuantización agresiva en calidad y velocidad sobre NPU.
- Escenarios offline o con requisitos de privacidad: al ejecutarse localmente en el dispositivo, evita el envío de datos a la nube.
- No es adecuado para contextos largos (más de 1024 tokens) ni para aplicaciones multilingües, dada la ventana fijada y el soporte solo en inglés.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 3,73 GB / 3,61 GB | 65,66 | 2,72 | 396 MB / 55,9 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68), probado en QCS6490 DragonWing.
- VRAM/RAM: los binarios QNN ocupan 3,61-3,73 GB según el modo (AR=1 / AR=64); el RSS medido en inferencia es de 396 MB.
- No está pensado para GPU convencional (A100, H100, RTX 4090); requiere NPU Hexagon compatible con onnxruntime-qnn.
- Despliegue: onnxruntime + onnxruntime-qnn + numpy + tokenizers + huggingface-hub, con el script `run_qnn_llm.py`.
- Throughput medido: 65,66 tokens/s en prefill (pp128) y 2,72 tokens/s en generación (tg32).
- Temperatura medida: 55,9 °C en el dispositivo de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.2-QC (este) | 7,24B | 1024 | Binarios QNN | Apache-2.0 | NPU Hexagon |
| mistralai/Mistral-7B-Instruct-v0.2 | 7,24B | 32K | safetensors | Apache-2.0 | GPU/CPU |
| Mistral-7B-Instruct-v0.2 en GGUF (comunidad) | 7,24B | 32K | GGUF | Apache-2.0 | CPU/GPU |

La diferencia clave frente al modelo base y a las cuantizaciones GGUF es el backend: esta ficha está específicamente compilada para NPU Hexagon, con contexto reducido a 1024 tokens y cuantización W4A16 + KV UINT8. No se dispone de comparativas de calidad frente a otras cuantizaciones en la información proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, muy inferior a los 32K del modelo base.
- Soporte solo en inglés según la model card.
- Dependencia estricta de hardware Qualcomm Hexagon; no se ejecuta en GPU o CPU genéricas.
- La cuantización W4A16 + KV UINT8 puede degradar la calidad respecto al modelo en precisión completa; no se han publicado evaluaciones de calidad.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- Licencia Apache-2.0 heredada del modelo base; revisar NOTICE para atribuciones.
- No se documentan capacidades de tool calling, agentes ni modo thinking en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.2-QC
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Repositorio de assets y utilidades (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio del modelo.
