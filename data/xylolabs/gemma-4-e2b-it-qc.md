# Xylolabs/gemma-4-E2B-it-QC

## Resumen

`Xylolabs/gemma-4-E2B-it-QC` es una compilación cuantizada del modelo `google/gemma-4-E2B-it` en forma de binarios de contexto QNN (Qualcomm Neural Network) para ejecución sobre la NPU Hexagon de Qualcomm. No es un modelo entrenado desde cero: es un artefacto de despliegue derivado del modelo base de Google, empaquetado por Xylolabs como proyecto comunitario independiente, no afiliado a Qualcomm.

El modelo base es un decoder híbrido de 35 capas que combina atención deslizante y atención completa, con Per-Layer Embeddings (PLE). La versión QC emplea cuantización W4A16 con PLE en INT8 y una longitud de contexto de 1024 tokens, orientada a inferencia en dispositivos con NPU Hexagon (por ejemplo, la plataforma QCS6490 DragonWing con HTP v68).

Su relevancia radica en que demuestra la ejecución de un modelo de la familia Gemma 4 sobre hardware móvil y de borde con NPU dedicada, con un consumo de memoria RSS de 488 MB y un rendimiento medido de 218,46 tokens/s en prefill (pp128) y 7,52 tokens/s en generación (tg32). El repositorio ocupa 5,6 GB e incluye los binarios QNN, el script de ejecución y la documentación de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido de 35 capas con atención deslizante/completa y Per-Layer Embeddings (PLE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + PLE en INT8 |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (`onnxruntime-qnn`), librería `onnxruntime` |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E2B-it` es un decoder autorregresivo de 35 capas con un esquema híbrido de atención: capas de atención deslizante combinadas con capas de atención completa, lo que reduce el coste computacional y de memoria en secuencias largas. Incorpora Per-Layer Embeddings (PLE), un mecanismo que añade representaciones específicas por capa a la entrada del modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, ya que la model card de este repositorio no los detalla. La versión QC no realiza entrenamiento adicional: es una conversión y cuantización del modelo base (relación `quantized` respecto a `google/gemma-4-E2B-it`, revisión `4adf15748de9`) a binarios QNN para la NPU Hexagon, con cuantización W4A16 y PLE en INT8.

## Capacidades

- Generación de texto autorregresiva en inglés, coreano, chino, japonés y otros idiomas multilingües.
- Razonamiento y respuesta a instrucciones, al derivar del modelo base con sufijo `-it` (instruction-tuned).
- Ejecución en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`, con binarios de contexto precompilados.
- Soporte de contexto de hasta 1024 tokens, adecuado para prompts cortos y conversaciones de pocos turnos.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistentes en dispositivo móvil o de borde: el modelo cabe en 488 MB de RSS y se ejecuta sobre la NPU Hexagon, lo que permite integrar un asistente conversacional local sin depender de la nube en plataformas como QCS6490.
- Clasificación y resumen de textos cortos en aplicaciones IoT: con 1024 tokens de contexto y 218,46 tokens/s en prefill, es viable procesar entradas breves (comandos, titulares, mensajes) en tiempo real.
- Generación de respuestas en aplicaciones de accesibilidad o kioscos: la latencia de generación de 7,52 tokens/s en tg32 es suficiente para respuestas cortas en interfaces de voz o texto en dispositivos empotrados.
- Prototipado de pipelines de inferencia en NPU: el repositorio incluye `run_gemma4_qc.py` y benchmarks, lo que facilita validar el rendimiento de Gemma 4 en hardware Qualcomm antes de desplegar en producción.
- Traducción y asistencia multilingüe en dispositivos: el modelo soporta inglés, coreano, chino y japonés, útil para aplicaciones de traducción o atención al usuario en mercados asiáticos.
- Evaluación comparativa de cuantización W4A16 + INT8 PLE: sirve como referencia para medir la pérdida de calidad y el ahorro de memoria frente al modelo base en tareas de generación de texto.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W4A16 + INT8 PLE | 1.38 GB / 984 MB | 218.46 | 7.52 | 488 MB / 53.6 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores son exclusivamente de rendimiento y consumo en la NPU indicada.

## Requisitos de hardware

- VRAM/RAM estimada: 488 MB de RSS en ejecución según la medición en QCS6490; los binarios ocupan 1,38 GB (AR=1) o 984 MB (AR=64).
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing); no se documenta soporte en GPU NVIDIA ni AMD.
- Compatibilidad con GPU de consumo: no aplica; el artefacto está compilado para QNN y no es un GGUF ni safetensors genérico.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_gemma4_qc.py` incluido en el repositorio. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 218,46 tokens/s en prefill (pp128) y 7,52 tokens/s en generación (tg32) en QCS6490 con `ctx_len=1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-QC | no disponible | 1024 | Binarios QNN (W4A16 + INT8 PLE) | Apache-2.0 | Hugging Face, 68 descargas |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible | Apache-2.0 (según el repositorio QC) | Hugging Face (modelo base) |
| Otras compilaciones QNN de Gemma | no disponible | no disponible | Binarios QNN | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas concretas de la misma categoría (compilaciones QNN para NPU Hexagon); la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Artefacto específico para NPU Qualcomm Hexagon: no es portable a GPU, CPU genérica ni a otros aceleradores sin reconversión.
- La cuantización W4A16 + INT8 PLE puede degradar la calidad respecto al modelo base; no se publican métricas de calidad que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a los modelos de lenguaje de tamaño pequeño, no evaluado en la información disponible.
- Sesgos conocidos: no documentados en la model card.
- Licencia Apache-2.0 heredada de `google/gemma-4-E2B-it`; se debe consultar el archivo `NOTICE` del repositorio para condiciones adicionales.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio tiene 68 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- No se documentan capacidades de tool calling, agentes ni multimodalidad, por lo que no es adecuado para pipelines que las requieran.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-QC
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
