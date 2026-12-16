# Xylolabs/LFM2-350M-ENJP-MT-QC

## Resumen

LFM2-350M-ENJP-MT-QC es una cuantizacion para NPU Qualcomm Hexagon del modelo LiquidAI/LFM2-350M-ENJP-MT, publicada por Xylolabs. Se distribuye como binarios de contexto QNN (Qualcomm Neural Network) listos para ejecutarse con ONNX Runtime en el backend `onnxruntime-qnn`, orientados a aceleradores Hexagon HTP. El modelo base es un LFM2 de 350 millones de parametros especializado en traduccion ingles-japones (ENJP-MT).

La relevancia de esta publicacion radica en que permite ejecutar un modelo generativo de 350M en hardware de borde con NPU Qualcomm (por ejemplo, la plataforma QCS6490 DragonWing), con un consumo de memoria de 125 MB en RSS y una latencia de generacion de 32,66 tokens/s en modo `burst` con contexto de 1024 tokens. Los pesos se cuantizan a W8A16 con cache KV en UINT8, lo que reduce el tamano del binario a 291,9-358,3 MB.

Es un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm. La licencia heredada del modelo base es LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2-350M-ENJP-MT) |
| Parametros totales | 350M (segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (ctx_len de los binarios QNN) |
| Tipos de cuantizacion | W8A16 con cache KV UINT8 |
| Idiomas soportados | ingles (en), japones (ja) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | binarios de contexto QNN para ONNX Runtime (onnxruntime-qnn) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base LFM2-350M-ENJP-MT mas alla de su identificacion como modelo de generacion de texto de LiquidAI. Esta publicacion concreta no aporta datos sobre el entrenamiento del modelo base, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion es la cuantizacion y empaquetado para NPU Qualcomm Hexagon: los pesos se almacenan en precision W8A16 (activaciones de 16 bits, pesos de 8 bits) y la cache KV en UINT8, con dos variantes de binario segun el factor de autoregresion (`AR=1` con cabeza de salida, 358,3 MB; `AR=64`, 291,9 MB). El despliegue se realiza mediante ONNX Runtime con el proveedor de ejecucion QNN y el modo `burst` del Hexagon HTP v68.

## Capacidades

- Generacion de texto en ingles y japones.
- Traduccion automatica entre ingles y japones (ENJP-MT), segun el modelo base.
- Inferencia en NPU Qualcomm Hexagon mediante ONNX Runtime (`onnxruntime-qnn`).
- Ejecucion en hardware de borde con bajo consumo de memoria (125 MB RSS medidos).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Traduccion EN-JP en dispositivos de borde: el modelo puede integrarse en aplicaciones moviles o embebidas con NPU Qualcomm para traducir texto entre ingles y japones sin conexion a la nube, gracias a su tamano reducido (350M) y a los binarios QNN de menos de 360 MB.
- Asistentes de voz o texto offline en japones: al ejecutarse en Hexagon HTP con 32,66 tokens/s de generacion, es adecuado para respuestas cortas en tiempo real en dispositivos portatiles.
- Procesamiento de texto en camaras o dispositivos IoT con QCS6490: la latencia de prefill de 891,71 tokens/s en `pp128` permite procesar prompts moderados con contexto de 1024 tokens en hardware embebido.
- Prototipado de pipelines ONNX Runtime QNN: sirve como referencia para desarrolladores que quieran desplegar modelos generativos en NPU Qualcomm usando `onnxruntime-qnn` y el script `run_lfm3_qc.py` incluido.
- Traduccion de subtitulos o menus en dispositivos con restricciones termicas: el consumo medido es de 48,9 °C en QCS6490, lo que facilita su integracion en dispositivos sin refrigeracion activa.
- Evaluacion de cuantizacion W8A16 en modelos pequenos: util para investigadores que comparen la calidad de traduccion frente al modelo base en FP16/BF16.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 + UINT8 KV | 358,3 MB (AR=1 + head) / 291,9 MB (AR=64) | 891,71 | 32,66 | 125 MB / 48,9 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, BLEU, etc.) en la informacion disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (medido en QCS6490 DragonWing) con soporte QNN.
- Memoria: 125 MB RSS en ejecucion con `ctx_len=1024`; binarios de 291,9 MB (AR=64) o 358,3 MB (AR=1 + head).
- No es un modelo para GPU consumer (RTX 4090, etc.) en este formato: los binarios QNN estan orientados exclusivamente a NPU Qualcomm.
- Despliegue: ONNX Runtime con `onnxruntime-qnn`, `numpy`, `tokenizers` y `huggingface-hub`. El repositorio incluye el script `run_lfm3_qc.py`.
- Throughput medido: 891,71 tokens/s en prefill (`pp128`) y 32,66 tokens/s en generacion (`tg32`) en QCS6490.
- Temperatura medida: 48,9 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-350M-ENJP-MT-QC (este) | 350M | 1024 | QNN (ONNX Runtime) | LFM Open License v1.0 | Hugging Face (Xylolabs) |
| LiquidAI/LFM2-350M-ENJP-MT | 350M | no disponible | safetensors (modelo base) | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| Otros modelos EN-JP de ~350M | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en los binarios QNN publicados.
- Solo soporta ingles y japones; no hay capacidades multilingues adicionales documentadas.
- Los binarios estan ligados a NPU Qualcomm Hexagon (QNN); no son directamente utilizables en GPU, CPU generica ni otros aceleradores sin reconversion.
- No se han publicado evaluaciones de calidad de traduccion (BLEU, COMET, etc.) para esta cuantizacion W8A16; la degradacion frente al modelo base es desconocida.
- Riesgo de alucinacion propio de un modelo de 350M, especialmente en traducciones largas o dominios especializados.
- La licencia LFM Open License v1.0 impone restricciones de uso comercial que deben revisarse en el archivo LICENSE y NOTICE antes de desplegar en produccion.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Qualcomm. Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2-350M-ENJP-MT-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2-350M-ENJP-MT
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en el repositorio de Hugging Face)
- Licencia: LICENSE y NOTICE en el repositorio de Hugging Face
