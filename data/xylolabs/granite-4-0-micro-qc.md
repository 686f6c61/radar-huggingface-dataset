# Xylolabs/granite-4.0-micro-QC

## Resumen
`Xylolabs/granite-4.0-micro-QC` es una version cuantizada del modelo `ibm-granite/granite-4.0-micro` de IBM, empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse en la NPU Hexagon de Qualcomm. El proyecto lo mantiene Xylolabs como iniciativa comunitaria independiente, sin afiliacion con Qualcomm Incorporated. El modelo resuelve el problema de desplegar un LLM de generacion de texto en hardware de borde con NPU Qualcomm, evitando la inferencia en CPU o GPU.

Tecnicamente es un decodificador GQA de 40 capas con cuantizacion W4A16 (pesos en 4 bits, activaciones en 16 bits) y KV cache en UINT8, con una longitud de contexto configurada de 1024 tokens. El repositorio ocupa 4,0 GB e incluye los binarios para los modos de ejecucion autoregresiva `AR=1` y `AR=64`. Se distribuye bajo licencia Apache-2.0 heredada del modelo base.

Su relevancia actual radica en que demuestra la viabilidad de ejecutar modelos de la familia Granite 4.0 en plataformas DragonWing/Hexagon (por ejemplo, QCS6490) con un consumo de memoria de 334 MB y temperaturas de 50,8 °C, lo que abre la puerta a despliegues en dispositivos empotrados y edge computing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador GQA (Grouped Query Attention) de 40 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP); repo de 4,0 GB |

## Arquitectura y entrenamiento
El modelo es una cuantizacion del `ibm-granite/granite-4.0-micro` (commit `56111ae135df`) realizada para el backend `onnxruntime-qnn` de Qualcomm. La arquitectura subyacente es un transformer decoder con atencion GQA de 40 capas, cuantizado a W4A16 con KV cache en UINT8 para reducir el footprint de memoria y aprovechar las unidades de computo de la NPU Hexagon (HTP v68 en el hardware de referencia).

No se dispone de informacion sobre el proceso de entrenamiento del modelo base en la documentacion proporcionada (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO). La innovacion tecnica destacable de esta ficha es el empaquetado especifico para NPU Qualcomm con dos variantes de ejecucion (`AR=1` y `AR=64`) que permiten balancear latencia y throughput segun el caso de uso, con tamanos de binario de 1,89 GB y 1,64 GB respectivamente.

## Capacidades
- Generacion de texto autoregresiva en ingles y coreano.
- Ejecucion optimizada en NPU Qualcomm Hexagon mediante ONNX Runtime QNN Execution Provider.
- Dos modos de ejecucion: `AR=1` (autoregresivo token a token, binario de 1,89 GB) y `AR=64` (procesamiento en bloques de 64, binario de 1,64 GB).
- Inferencia con contexto limitado a 1024 tokens.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidades multilingues limitadas a los idiomas declarados (en, ko).

## Casos de uso
- Asistentes conversacionales en dispositivos empotrados: el modelo puede gestionar conversaciones de hasta 1024 tokens de contexto en hardware DragonWing/Hexagon con solo 334 MB de RSS, adecuado para dispositivos IoT o terminales de bajo consumo.
- Generacion de texto en edge computing: integrable en aplicaciones de kiosco, automocion o industrial donde no hay GPU dedicada pero si una NPU Qualcomm, con un throughput de 5,33 tokens/s en `tg32`.
- Procesamiento de prompts cortos en local: con `pp128` de 82,25 tokens/s, es viable para tareas de clasificacion, resumen o extraccion de informacion sobre entradas breves.
- Prototipado de pipelines ONNX Runtime QNN: sirve como referencia para desarrolladores que quieran portar otros modelos Granite o transformers a NPU Qualcomm usando el script `run_qnn_llm.py`.
- Aplicaciones en coreano o ingles en dispositivos de borde: util para interfaces de voz o texto en esos idiomas donde la privacidad exige inferencia local.
- Evaluacion comparativa de cuantizacion W4A16: util para investigadores que estudien el impacto de la cuantizacion 4 bits en modelos de la familia Granite sobre aceleradores especializados.

## Benchmarks y rendimiento
Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,89 GB / 1,64 GB | 82,25 | 5,33 | 334 MB / 50,8 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- NPU Qualcomm Hexagon (HTP v68 en el hardware de referencia QCS6490 DragonWing); no se documenta soporte para GPU o CPU generica en esta ficha.
- Memoria: 334 MB de RSS en el benchmark de referencia con `ctx_len=1024`.
- Binarios: 1,89 GB (`AR=1`) o 1,64 GB (`AR=64`), mas el resto del repo hasta 4,0 GB.
- No cabe en GPU consumer estandar porque el formato es QNN especifico de Qualcomm; para ejecucion en GPU/CPU habria que usar el modelo base `ibm-granite/granite-4.0-micro` en otro formato.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repo.
- Throughput medido: 82,25 tokens/s en prefill (`pp128`) y 5,33 tokens/s en generacion (`tg32`).

## Comparativa con modelos similares
No se dispone de datos comparativos en la informacion proporcionada. Como referencia estructural, el modelo base `ibm-granite/granite-4.0-micro` (IBM, Apache-2.0) es la alternativa directa para ejecucion en GPU/CPU en lugar de NPU Qualcomm, pero no se han facilitado cifras de parametros, contexto ni benchmarks de ese modelo en esta ficha.

## Limitaciones y advertencias
- Contexto muy limitado (1024 tokens), lo que restringe tareas que requieran ventanas largas.
- Solo soporta ingles y coreano; no hay soporte documentado para castellano.
- El formato QNN es especifico de NPU Qualcomm Hexagon, por lo que no es portable a otras plataformas sin reconversion.
- La cuantizacion W4A16 y el KV cache UINT8 pueden degradar la calidad respecto al modelo base en tareas sensibles a precision.
- Riesgo de alucinacion inherente a modelos de generacion de texto; no se documentan mitigaciones especificas.
- Proyecto comunitario independiente: no cuenta con soporte oficial de Qualcomm ni de IBM.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y el archivo NOTICE.
- No se documentan sesgos conocidos en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/granite-4.0-micro-QC
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro/tree/56111ae135df9c53a78c99028e7bc24035a9e979
- Benchmarks detallados: BENCHMARKS.md (referenciado en el repo)
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: LICENSE (Apache-2.0) y NOTICE en el repositorio
