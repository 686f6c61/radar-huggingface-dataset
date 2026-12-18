# Xylolabs/LFM3-1.7B-QC

## Resumen

LFM3-1.7B-QC es una version cuantizada del modelo de lenguaje LiquidAI/LFM3-1.7B, publicada por Xylolabs como proyecto comunitario independiente. Se distribuye en forma de binarios de contexto QNN (Qualcomm Neural Network) para ejecutar inferencia sobre la NPU Hexagon de Qualcomm, con pesos en W4A16, puertas de atencion, LM head y cache KV en 8 bits (UINT8) y una longitud de contexto configurada de 1024 tokens.

El modelo resuelve un problema muy concreto: llevar un LLM de 1.7B parametros a hardware Qualcomm (por ejemplo, la plataforma QCS6490 DragonWing con Hexagon HTP v68) con un consumo de memoria reducido (244 MB de RSS medidos) y una latencia util para aplicaciones embebidas. Es relevante ahora porque permite desplegar generacion de texto en dispositivos edge con NPU dedicada sin depender de GPU ni de servidores externos, usando el runtime onnxruntime-qnn.

La ficha se centra en el artefacto cuantizado publicado (binarios QNN), no en el modelo base LFM3-1.7B de LiquidAI, del que se heredan arquitectura, licencia y capacidades linguisticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-1.7B de LiquidAI; artefacto en formato QNN/ONNX) |
| Parametros totales | 1.7B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len configurado en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits); puertas de atencion, LM head y cache KV en 8 bits (UINT8) |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | Binarios de contexto QNN (ONNX/onnxruntime-qnn); repo de 2.3 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la model card proporcionada. El artefacto es una cuantizacion del modelo base LiquidAI/LFM3-1.7B (commit `f382538cba9c99c6706a608e91c567c7b530b751`), convertida a binarios de contexto QNN para la NPU Hexagon de Qualcomm. La cuantizacion emplea W4A16 para los pesos y UINT8 para puertas de atencion, LM head y cache KV, con una ventana de contexto de 1024 tokens.

La innovacion tecnica destacable de este artefacto no esta en el entrenamiento sino en el empaquetado para inferencia: binarios QNN optimizados para el Hexagon Tensor Processor (HTP v68 en el caso medido), con dos variantes de tamaño (1.005,6 MB con AR=1 y 747,6 MB con AR=64). No se han publicado datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto en ingles, coreano, chino y japones.
- Inferencia sobre NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- Ejecucion en modo `burst` sobre HTP v68 con contexto de 1024 tokens.
- Soporte de dos modos de ejecucion segun el tamaño del binario: AR=1 y AR=64.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Asistentes embebidos en dispositivos con NPU Qualcomm: el modelo puede ejecutarse en plataformas como QCS6490 DragonWing con 244 MB de RSS, lo que permite integrar generacion de texto en dispositivos con memoria limitada sin GPU dedicada.
- Traduccion y generacion multilingue en edge: al soportar ingles, coreano, chino y japones, es adecuado para interfaces de usuario localizadas en dispositivos IoT o industriales que no pueden enviar datos a la nube.
- Procesamiento de texto en entornos sin conectividad: con inferencia local sobre Hexagon, se puede usar en escenarios de campo, automocion o robotica donde la latencia de red o la privacidad impiden el uso de APIs externas.
- Prototipado de pipelines onnxruntime-qnn: sirve como referencia para desarrolladores que quieran validar el flujo de cuantizacion W4A16 y despliegue QNN antes de llevar modelos mayores a NPU Qualcomm.
- Clasificacion y resumen de textos cortos en dispositivos: con contexto de 1024 tokens y un throughput de generacion de 10,51 tokens/s en el hardware medido, es viable para tareas de resumen o extraccion sobre entradas breves.
- Evaluacion comparativa de cuantizacion: los binarios AR=1 y AR=64 permiten medir el compromiso entre tamaño (1.005,6 MB frente a 747,6 MB) y rendimiento (227,44 tokens/s de prefill y 10,51 tokens/s de generacion en `pp128`/`tg32`).

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 1.005,6 MB / 747,6 MB | 227,44 | 10,51 | 244 MB / 59,0 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a un archivo BENCHMARKS.md para el desglose completo de precisiones, que no se ha incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM: 244 MB de RSS medidos en QCS6490 DragonWing con el binario en modo `burst`; el repositorio completo ocupa 2,3 GB.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing). No se documenta soporte para GPU NVIDIA, AMD ni CPU generica en la informacion disponible.
- No cabe en GPU consumer en el sentido habitual: el artefacto esta empaquetado como binarios QNN para Hexagon, no como pesos safetensors o GGUF para CUDA.
- Despliegue: onnxruntime + onnxruntime-qnn + numpy + tokenizers + huggingface-hub. El script de ejemplo es `run_lfm3_qc.py`.
- Latencia y throughput: 227,44 tokens/s en prefill (`pp128`) y 10,51 tokens/s en generacion (`tg32`) sobre QCS6490 DragonWing, con temperatura de 59,0 °C.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la misma plataforma (NPU Qualcomm Hexagon) dentro de la informacion proporcionada. Como referencia de categoria, el modelo base LiquidAI/LFM3-1.7B comparte tamano (1.7B) y licencia (LFM Open License v1.0), pero no se han publicado en esta ficha metricas comparativas con otras alternativas cuantizadas para QNN.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM3-1.7B-QC | 1.7B | 1024 | LFM Open License v1.0 | Binarios QNN (ONNX) | Hugging Face, 157 descargas |
| LiquidAI/LFM3-1.7B | 1.7B | no disponible | LFM Open License v1.0 | no disponible | Hugging Face (modelo base) |
| Alternativas QNN de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en la configuracion publicada; no apto para tareas que requieran ventanas largas.
- Solo se documentan cuatro idiomas (en, ko, zh, ja); no hay soporte declarado de castellano.
- La licencia LFM Open License v1.0 impone condiciones especificas de uso comercial; es necesario revisar LICENSE y NOTICE antes de desplegar en produccion.
- El artefacto esta atado a hardware Qualcomm Hexagon (QNN); no es portable a GPU o CPU sin reconversion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- No se han publicado evaluaciones de sesgos, alucinacion ni calidad linguistica para esta cuantizacion concreta.
- El repositorio tiene pocas descargas (157) y cero likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- Los benchmarks se han medido en un unico hardware (QCS6490 DragonWing); el rendimiento en otras plataformas Hexagon puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751
- Repositorio del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg (activos referenciados en la model card)
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, no incluido en la informacion proporcionada)
- Licencia: LICENSE (LFM Open License v1.0, referenciado en la model card)
- Aviso legal: NOTICE (referenciado en la model card)
