# Xylolabs/LFM2.5-1.2B-Instruct-QC

## Resumen

LFM2.5-1.2B-Instruct-QC es una cuantizacion del modelo LiquidAI/LFM2.5-1.2B-Instruct empaquetada como context binaries de QNN para la NPU Hexagon de Qualcomm. La publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Qualcomm, y su proposito es ejecutar el modelo de 1.2B parametros sobre aceleradores Hexagon HTP (probado en QCS6490 DragonWing, HTP v68) usando onnxruntime-qnn en lugar de GPU.

El modelo base es un decoder hibrido de 16 capas que combina convolucion corta y atencion GQA. La cuantizacion emplea W4A16 para los pesos y KV cache en UINT8, con una longitud de contexto configurada de 1024 tokens. El repositorio ocupa 1.5 GB e incluye binarios de 658 MB (AR=1) y 526 MB (AR=64).

Su relevancia radica en que demuestra inferencia de un LLM de 1.2B en hardware de borde Qualcomm con 475.40 tokens/s en prefill (pp128) y 20.54 tokens/s en generacion (tg32), con un RSS de 130 MB y 51.5 C en el SoC QCS6490. Es una alternativa practica para despliegues on-device en dispositivos con NPU Hexagon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder hibrido de 16 capas (convolucion corta + atencion GQA) |
| Parametros totales | 1.2B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | Binarios QNN context (onnxruntime-qnn); libreria onnxruntime |

## Arquitectura y entrenamiento

El modelo base LFM2.5-1.2B-Instruct de LiquidAI emplea un decoder hibrido de 16 capas que alterna convolucion corta con atencion de queries agrupadas (GQA). Esta combinacion reduce el coste computacional frente a un transformer puramente atencional, algo relevante para despliegue en hardware de borde. La version QC mantiene esa arquitectura y la compila a context binaries de QNN para la NPU Hexagon HTP.

La cuantizacion aplicada es W4A16: pesos en 4 bits y activaciones en 16 bits, con KV cache en UINT8. Los binarios se ofrecen en dos variantes segun el factor de autoregresion: AR=1 (658 MB) y AR=64 (526 MB). La longitud de contexto configurada en los binarios es de 1024 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles, coreano, chino, japones y otros idiomas (etiqueta multilingual).
- Razonamiento y respuesta a instrucciones (variante Instruct del modelo base).
- Ejecucion en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- Inferencia con KV cache cuantizada en UINT8 y contexto de 1024 tokens.
- Soporte de dos modos de autoregresion (AR=1 y AR=64) para ajustar tamano de binario y rendimiento.
- Capacidades de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes on-device en dispositivos con SoC Qualcomm: el modelo se ejecuta en la NPU Hexagon con 130 MB de RSS, lo que permite integrar un asistente conversacional en moviles, tablets o equipos industriales sin depender de la nube.
- Clasificacion y extraccion de texto en el borde: con 475.40 tokens/s de prefill, se pueden procesar prompts cortos y extraer campos estructurados en tiempo real en un dispositivo QCS6490.
- Generacion de respuestas en aplicaciones de IoT industrial: los 20.54 tokens/s de generacion son suficientes para respuestas breves en pantallas o interfaces de voz embebidas.
- Traduccion y atencion multilingue ligera: el modelo soporta en, ko, zh y ja, adecuado para interfaces multilingues en dispositivos de consumo.
- Prototipado de pipelines QNN: los binarios AR=1 y AR=64 permiten evaluar el compromiso entre tamano (658 MB frente a 526 MB) y rendimiento antes de desplegar en produccion.
- Evaluacion de cuantizacion W4A16 en hardware Hexagon: util para investigadores que comparan precision y latencia de tecnicas de cuantizacion en NPU Qualcomm.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 658 MB / 526 MB | 475.40 | 20.54 | 130 MB / 51.5 C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing).
- Memoria: RSS de 130 MB en ejecucion; binarios de 658 MB (AR=1) y 526 MB (AR=64) en disco.
- GPU: no aplica; el despliegue es sobre NPU Hexagon, no sobre GPU NVIDIA o AMD.
- Compatibilidad con GPU consumer: no disponible; el formato QNN context es especifico de Qualcomm.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn, numpy, tokenizers y huggingface-hub. El repositorio incluye run_lfm25_qc.py.
- Latencia y throughput: 475.40 tokens/s en pp128 y 20.54 tokens/s en tg32 en QCS6490 con modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia |
|---|---|---|---|---|
| Xylolabs/LFM2.5-1.2B-Instruct-QC | 1.2B | 1024 | QNN context / NPU Hexagon | LFM Open License v1.0 |
| LiquidAI/LFM2.5-1.2B-Instruct | 1.2B | no disponible | safetensors / GPU o CPU | LFM Open License v1.0 |
| Alternativas de 1.2B en NPU Hexagon | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de calidad para comparar frente a otros modelos de 1.2B en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para tareas que requieran ventanas largas.
- Cuantizacion W4A16 y KV en UINT8: puede degradar la calidad frente al modelo base en tareas de razonamiento o codigo.
- Hardware especifico: los binarios QNN solo se ejecutan en NPU Qualcomm Hexagon; no son portables a GPU o CPU generica.
- Licencia LFM Open License v1.0: es necesario revisar sus terminos antes de uso comercial; el repositorio incluye un fichero NOTICE.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son de Qualcomm Incorporated.
- Riesgo de alucinacion inherente a modelos de 1.2B, agravado por la cuantizacion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Solo se ha validado en QCS6490 DragonWing; el rendimiento en otros SoC Hexagon no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card)
- Licencia: LICENSE y NOTICE (incluidos en el repositorio)
