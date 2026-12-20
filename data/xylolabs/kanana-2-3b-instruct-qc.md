# Xylolabs/kanana-2-3b-instruct-QC

## Resumen

kanana-2-3b-instruct-QC es una compilación cuantizada del modelo kakaocorp/kanana-2-3b-instruct, desarrollada por Xylolabs, que empaqueta el modelo en binarios de contexto QNN para ejecutarse en la NPU Hexagon de Qualcomm. El modelo base es un SLM de 3.000 millones de parámetros de la segunda generación de Kanana de Kakao, entrenado desde cero en clústeres de TPU y ajustado con SFT y RL para instrucciones y razonamiento.

Se trata de un decodificador transformer de 32 capas con atención de grupo (GQA), cuantizado a W4A16 en los pesos con cabeza LM en W8A16 y caché KV en UINT8, con una longitud de contexto de 1024 tokens en esta compilación. Su relevancia radica en ser una alternativa lista para desplegar en hardware Qualcomm DragonWing/Hexagon sin GPU dedicada, lo que facilita la inferencia en dispositivos de borde y sistemas embebidos con requisitos de memoria reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador de 32 capas con GQA (Grouped Query Attention) |
| Parametros totales | 3B (modelo base); tamaño del repo 4.2 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en esta compilación QC (el modelo base soporta hasta 32.768) |
| Tipos de cuantizacion | W4A16 en pesos, W8A16 en LM head, UINT8 en caché KV |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | kanana-open-license |
| Formato de pesos | QNN context binaries (ONNX Runtime QNN), 4 shards en 2 dominios de protección |

## Arquitectura y entrenamiento

El modelo base Kanana-2-3B fue preentrenado desde cero en clústeres de TPU por Kakao y posteriormente refinado mediante supervisión fine-tuning y aprendizaje por refuerzo. La arquitectura es un transformer decodificador de 32 capas con GQA, y la serie Kanana-2 incorpora un tokenizador propio que mejora la eficiencia de tokenización en coreano en más de un 30 % respecto a la generación anterior. El modelo base nativo soporta contextos de hasta 32.768 tokens.

La versión QC de Xylolabs es una compilación cuantizada para la NPU Hexagon de Qualcomm (HTP v68) mediante ONNX Runtime QNN. Los pesos se cuantizan a W4A16 con la cabeza LM en W8A16 y la caché KV en UINT8, divididos en 4 shards distribuidos en 2 dominios de protección. Esta compilación fija el contexto a 1024 tokens, por debajo del máximo del modelo base.

## Capacidades

- Generación de texto y razonamiento en coreano e inglés.
- Instrucciones y seguimiento de tareas tras el ajuste con SFT y RL.
- Razonamiento de múltiples pasos en el modelo base (capacidad heredada).
- Generación de código y matemáticas: no disponible de forma explícita en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a coreano e inglés.
- Capacidades especiales (visión, audio, modo de pensamiento): no disponible en la información proporcionada.

## Casos de uso

- Asistentes en dispositivo para coreano e inglés: el modelo puede ejecutarse en NPU Hexagon con 365 MB de RSS, ideal para aplicaciones de borde que requieren respuestas locales sin conexión a la nube.
- Chat de atención al cliente en coreano: aprovecha la mejora de tokenización coreana (más del 30 % de eficiencia) para gestionar conversaciones cortas con contexto de 1024 tokens en hardware embebido.
- Clasificación y extracción de información en tiempo real: con 5,01 tok/s de decodificación y bajo consumo de memoria, es adecuado para tareas de extracción estructurada en dispositivos con recursos limitados.
- Generación de respuestas en asistentes de voz embebidos: el throughput de prefill de 89,84 tok/s permite procesar prompts rápidos en dispositivos DragonWing.
- Prototipado de aplicaciones de IA en Qualcomm DragonWing: la compilación QNN lista para usar acelera el desarrollo de aplicaciones que necesitan inferencia local en NPU.
- Evaluación comparativa de NPUs: el modelo sirve como referencia de rendimiento para medir el rendimiento de la NPU Hexagon en tareas de generación de texto con W4A16.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024, AR=64 prefill / AR=1 decode, 2-PD Multi-PD):

| Hardware | Precisión | Binarios de decodificación | Prefill (pp128) | Decode (tg32) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + W8 head | 1.946,8 MB | 89,84 tok/s | 5,01 tok/s | 365 MB / 52,8 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia se realiza en NPU Hexagon, no en GPU. El modelo ocupa 4,2 GB en disco y 365 MB de RSS en ejecución.
- GPU recomendadas: no aplica para esta compilación QNN; requiere hardware Qualcomm con NPU Hexagon (HTP v68 o compatible).
- Cabe en GPU consumer: no es el objetivo de esta compilación; está diseñada para NPU.
- Opciones de despliegue: ONNX Runtime con onnxruntime-qnn, Python con numpy y tokenizers; el repositorio incluye run_qnn_llm.py.
- Latencia y throughput estimados: 89,84 tok/s en prefill (pp128) y 5,01 tok/s en decode (tg32) en QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kanana-2-3b-instruct-QC | 3B | 1024 (QC) / 32.768 (base) | kanana-open-license | Hugging Face (QNN) |
| kanana-2-3b-instruct | 3B | 32.768 | kanana-open-license | Hugging Face (pesos) |
| kanana-2-1.3b-instruct | 1.3B | 32.768 | kanana-open-license | Hugging Face (pesos) |
| Modelos similares de 3B en NPU Qualcomm | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La compilación QC limita el contexto a 1024 tokens, muy por debajo de los 32.768 del modelo base.
- Solo soporta coreano e inglés; no hay capacidades multilingües adicionales documentadas.
- El rendimiento de decodificación es bajo (5,01 tok/s), lo que limita su uso en aplicaciones interactivas de tiempo real.
- Riesgo de alucinación inherente a los SLM de 3B; no se han publicado evaluaciones de calidad en la información disponible.
- La licencia kanana-open-license puede imponer restricciones para uso comercial; es necesario revisar LICENSE y NOTICE.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Qualcomm.
- Requiere hardware Qualcomm con NPU Hexagon; no es portable a GPU o CPU sin recompilación.
- No se dispone de información sobre tool calling, agentes o capacidades de visión.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-QC
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Guía de ejecución: https://modelzoo.xylolabs.com/m/kanana-2-3b-instruct-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Blog de Kakao: https://tech.kakao.com/posts/826
- Colección Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
