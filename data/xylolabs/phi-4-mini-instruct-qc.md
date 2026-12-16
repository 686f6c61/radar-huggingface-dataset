# Xylolabs/Phi-4-mini-instruct-QC

## Resumen

Phi-4-mini-instruct-QC es una versión cuantizada del modelo microsoft/Phi-4-mini-instruct, empaquetada en forma de context binaries de QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo base es un decoder de 32 capas con atención GQA, orientado a generación de texto y razonamiento en un tamaño compacto. Esta variante ha sido producida por Xylolabs y publicada bajo licencia MIT.

El objetivo de esta conversión es permitir la inferencia local sobre hardware Qualcomm (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68) mediante onnxruntime-qnn, con cuantización INT4 en el LM head (W4A16) y KV cache en UINT8, con una longitud de contexto de 1024 tokens. El repositorio ocupa 4,9 GB e incluye binarios precompilados para el runtime QNN junto con un script de ejecución (`run_qnn_llm.py`).

Su relevancia radica en que demuestra un flujo completo de despliegue de un LLM moderno en NPU de bajo consumo, con benchmarks medidos en hardware real (122,77 tokens/s en prefill y 5,99 tokens/s en generación sobre QCS6490). Es un proyecto comunitario independiente, no afiliado a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 32 capas con GQA (heredada de Phi-4-mini-instruct) |
| Parametros totales | no disponible (no se indica el recuento en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | INT4 en LM head (W4A16), KV cache en UINT8; binarios QNN |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | MIT |
| Formato de pesos | Binarios QNN (context binaries) para onnxruntime-qnn; librería onnxruntime |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a microsoft/Phi-4-mini-instruct: un transformer decoder de 32 capas con Grouped Query Attention (GQA), pensado para generación de texto con un equilibrio entre tamaño y capacidades de razonamiento. La información disponible no detalla el número exacto de parámetros totales ni los datos de entrenamiento del modelo base (tokens, composición del dataset, uso de RLHF/DPO), por lo que esos datos se consideran no disponibles en esta ficha.

La innovación de esta variante concreta no está en el entrenamiento sino en el empaquetado y la cuantización: se generan context binaries de QNN para la NPU Hexagon, con el LM head cuantizado a INT4 en esquema W4A16 (pesos de 4 bits, activaciones de 16 bits) y la caché KV en UINT8. El repositorio incluye dos binarios según el factor de autoregresión (`AR=1` de 1,91 GB y `AR=64` de 1,62 GB), lo que permite elegir entre modos de ejecución con distinto compromiso de memoria y rendimiento. La ejecución se realiza con `onnxruntime-qnn` sobre el backend QNN de Qualcomm.

## Capacidades

- Generación de texto autoregresiva en inglés, coreano, chino, japonés y otros idiomas multilingües.
- Razonamiento y resolución de problemas de distinto tipo, heredados de las capacidades del modelo base Phi-4-mini-instruct.
- Generación de código y matemáticas (capacidades del modelo base; no se detallan métricas específicas en esta variante).
- Ejecución en NPU Hexagon mediante onnxruntime-qnn, con binarios precompilados y script de inferencia incluido.
- Soporte de contexto de hasta 1024 tokens.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Inferencia local en dispositivos con NPU Qualcomm: el modelo puede ejecutarse en plataformas como QCS6490 DragonWing usando los context binaries QNN incluidos, con un consumo de memoria reportado de 258 MB RSS y temperaturas de 56,2 °C, adecuado para dispositivos embebidos con restricciones térmicas y de memoria.
- Asistentes de texto en edge computing: gracias a su contexto de 1024 tokens y a la cuantización W4A16, permite generar respuestas en dispositivos de bajo consumo sin depender de la nube.
- Generación de texto multilingüe en inglés, coreano, chino y japonés: útil para aplicaciones de traducción o atención al usuario en esos idiomas dentro de entornos embebidos.
- Prototipado de pipelines de IA en NPU: el repositorio incluye `run_qnn_llm.py` y benchmarks documentados, lo que facilita validar el rendimiento de un LLM en hardware Qualcomm antes de integrarlo en un producto.
- Evaluación de cuantización INT4/W4A16 en producción: el modelo sirve como referencia para medir el impacto de la cuantización en calidad y velocidad (122,77 tokens/s en prefill, 5,99 tokens/s en generación) sobre Hexagon HTP v68.
- Investigación en despliegue de LLMs en dispositivos: al ser un proyecto comunitario con licencia MIT y binarios abiertos, es adecuado para estudios de eficiencia energética, latencia y ocupación de memoria en NPU.

## Benchmarks y rendimiento

Los únicos datos de benchmarks publicados en la información disponible corresponden a la ejecución en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binary (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1.91 GB / 1.62 GB | 122.77 | 5.99 | 258 MB / 56.2 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor remite a `BENCHMARKS.md` para el desglose completo de precisión y detalles.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los binarios QNN ocupan 1,91 GB (`AR=1`) o 1,62 GB (`AR=64`), con un RSS medido de 258 MB durante la ejecución en QCS6490.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon (probado en QCS6490 DragonWing con Hexagon HTP v68); no se documenta soporte para GPU NVIDIA, AMD u otras.
- Cabe en hardware consumer: sí, en plataformas con NPU Qualcomm compatibles con QNN; no se indica compatibilidad con GPU consumer convencionales.
- Opciones de despliegue: onnxruntime con backend `onnxruntime-qnn`; el repositorio incluye el script `run_qnn_llm.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 122,77 tokens/s en prefill (`pp128`) y 5,99 tokens/s en generación (`tg32`) sobre QCS6490 en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-QC | no disponible | 1024 tokens | Binarios QNN (onnxruntime-qnn) | MIT | Hugging Face |
| microsoft/Phi-4-mini-instruct | no disponible en esta ficha | no disponible en esta ficha | Safetensors / transformers | MIT | Hugging Face |
| Otras variantes cuantizadas de Phi-4-mini | no disponible | no disponible | GGUF, ONNX u otras | MIT (heredada) | no disponible |

La comparativa se limita al modelo base y a variantes cuantizadas del mismo; no se dispone de datos de benchmarks de calidad para establecer comparaciones numéricas con alternativas de la misma categoría.

## Limitaciones y advertencias

- La longitud de contexto está limitada a 1024 tokens, muy por debajo de lo habitual en modelos de su categoría; no es adecuado para tareas que requieran contexto largo.
- La cuantización INT4 del LM head y la KV cache en UINT8 pueden degradar la calidad respecto al modelo base en precisión completa; no se publican métricas de calidad que cuantifiquen esa pérdida.
- Los binarios están compilados específicamente para QNN/Hexagon; no son portables a otras plataformas sin reconversión.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fiabilidad en la información disponible.
- Sesgos conocidos del modelo base no documentados en esta ficha.
- Licencia MIT heredada del modelo base; se recomienda revisar el archivo `NOTICE` del repositorio para condiciones adicionales.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-QC
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de assets y herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Aviso de licencia: `NOTICE` dentro del repositorio de Hugging Face
