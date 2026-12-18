# Xylolabs/DeepSeek-R1-Distill-Llama-8B-QC

## Resumen

DeepSeek-R1-Distill-Llama-8B-QC es una cuantizacion del modelo DeepSeek-R1-Distill-Llama-8B de DeepSeek, preparada por Xylolabs para ejecutarse en las NPU Hexagon de Qualcomm mediante binarios de contexto QNN y ONNX Runtime. El modelo mantiene la arquitectura original de decodificador GQA de 32 capas, pero los pesos se han comprimido a W4A16 con KV cache en UINT8 y una longitud de contexto limitada a 1024 tokens.

Su relevancia radica en que permite ejecutar un modelo de razonamiento de 8B parametros en hardware de borde con NPU Qualcomm (por ejemplo, QCS6490 DragonWing), algo poco habitual en el ecosistema open source, donde la mayoria de despliegues de LLM se orientan a GPU. El repositorio ocupa 8,7 GB e incluye los binarios QNN junto con un script de inferencia (`run_qnn_llm.py`) y documentacion de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA, 32 capas (derivada de Llama) |
| Parametros totales | 8B (heredados del modelo base DeepSeek-R1-Distill-Llama-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 para pesos, KV cache en UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un decodificador transformer de 32 capas con Grouped-Query Attention (GQA), heredada de DeepSeek-R1-Distill-Llama-8B, que a su vez es un destilado de DeepSeek-R1 sobre Llama-8B. El modelo base incorpora capacidades de razonamiento paso a paso mediante etiquetas think en la salida.

Esta version concreta no ha sido reentrenada: Xylolabs ha aplicado cuantizacion W4A16 a los pesos y ha generado binarios de contexto especificos para el Hexagon Tensor Processor (HTP v68) de Qualcomm, empaquetados para el execution provider QNN de ONNX Runtime. La KV cache se almacena en UINT8 para reducir la huella de memoria en el dispositivo. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de destilacion en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento (etiquetas think heredadas del modelo base).
- Razonamiento matematico y logico, con especial enfasis en problemas de varios pasos.
- Generacion de codigo y explicaciones tecnicas.
- Capacidades multilingues limitadas a ingles, chino y coreano.
- Inferencia en NPU Hexagon de Qualcomm mediante ONNX Runtime QNN EP.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se documenta soporte de vision ni audio.

## Casos de uso

- Asistentes en dispositivos de borde con NPU Qualcomm: el modelo puede ejecutarse en hardware como QCS6490 DragonWing sin GPU dedicada, con un consumo de memoria RSS de 504 MB y temperatura de 52 grados, adecuado para dispositivos embebidos.
- Razonamiento matematico en aplicaciones offline: el modelo base esta disenado para resolver problemas paso a paso; con 1024 tokens de contexto es viable para consultas puntuales como calculos o explicaciones breves.
- Generacion de codigo en entornos sin conectividad: al ejecutarse localmente en NPU, permite autocompletado o generacion de fragmentos de codigo en dispositivos aislados.
- Prototipado de pipelines de IA en hardware Qualcomm: los binarios QNN y el script `run_qnn_llm.py` sirven como base para integrar LLM en aplicaciones de robotica, automocion o IoT con SoC Qualcomm.
- Evaluacion de cuantizacion W4A16 en NPU: util para investigadores que comparan precision y throughput entre cuantizaciones en hardware Hexagon.
- Chat multilingue breve en ingles, chino o coreano: con contexto de 1024 tokens, adecuado para conversaciones cortas o consultas de una sola ronda.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4.06 GB / 3.55 GB | 66.68 | 2.51 | 504 MB / 52.0 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el binario ocupa 4,06 GB (AR=1) o 3,55 GB (AR=64); el RSS medido durante la inferencia es de 504 MB en QCS6490.
- GPU recomendadas: no aplica; el modelo esta orientado a NPU Hexagon de Qualcomm (HTP v68).
- Compatibilidad con GPU consumer: no disponible; los binarios QNN son especificos de hardware Qualcomm.
- Opciones de despliegue: ONNX Runtime con el execution provider QNN (`onnxruntime-qnn`), mediante el script incluido `run_qnn_llm.py`.
- Latencia y throughput: 66,68 tokens/s en prefill (pp128) y 2,51 tokens/s en generacion (tg32) sobre QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Plataforma |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Llama-8B-QC | 8B | 1024 | W4A16 + UINT8 KV | MIT | NPU Qualcomm (QNN) |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8B | no disponible | BF16/FP16 | MIT | GPU/CPU (safetensors) |
| DeepSeek-R1-Distill-Qwen-7B | 7B | no disponible | BF16 | MIT | GPU/CPU |

La diferencia principal frente al modelo base es la plataforma de ejecucion (NPU Qualcomm frente a GPU) y la reduccion de contexto a 1024 tokens. No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy reducido (1024 tokens), lo que limita conversaciones largas, documentos extensos y razonamientos que requieran muchas iteraciones.
- La cuantizacion W4A16 puede degradar la precision respecto al modelo base en tareas de razonamiento complejo; no se han publicado evaluaciones de calidad.
- Solo soporta ingles, chino y coreano; no hay soporte documentado de espanol.
- Los binarios QNN son especificos de hardware Qualcomm Hexagon (HTP v68); no son portables a otras plataformas.
- No se documenta soporte de tool calling ni agentes, lo que limita su uso en pipelines automatizados complejos.
- Riesgo de alucinacion inherente a los modelos de 8B destilados, especialmente en contexto corto.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Llama-8B-QC
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Revision del modelo base citada: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B/tree/6a6f4aa4197940add57724a7707d069478df56b1
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
