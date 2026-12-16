# Xylolabs/LFM2.5-350M-QC

## Resumen

LFM2.5-350M-QC es una cuantizacion del modelo base LiquidAI/LFM2.5-350M (commit `9921cd4d82c0`) empaquetada como context binaries de QNN para la NPU Qualcomm Hexagon. El desarrollo corresponde a Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm. El artefacto resuelve un problema muy concreto de despliegue: permitir la ejecucion del modelo en aceleradores Hexagon HTP mediante ONNX Runtime con el proveedor de ejecucion QNN, sin necesidad de recompilar ni reconvertir los pesos en el dispositivo.

El modelo resultante ocupa un espacio muy reducido (0.8 GB en el repositorio, con binarios de 291.9 MB y 358.3 MB segun la variante) y esta pensado para inferencia en el borde, sobre hardware como el QCS6490 DragonWing. La cuantizacion emplea W8A16 con KV cache en UINT8 y una longitud de contexto de 1024 tokens. Es relevante para desarrolladores que quieran integrar generacion de texto en dispositivos con NPU Hexagon, donde las alternativas en formato GGUF o safetensors no aprovechan el acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-350M; la model card no detalla la arquitectura interna) |
| Parametros totales | 350M (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W8A16 para pesos y activaciones, KV cache en UINT8 |
| Idiomas soportados | en, ko, multilingual |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base LiquidAI/LFM2.5-350M ni los datos de entrenamiento, el numero de tokens, la composicion del dataset o si hubo RLHF/DPO. Lo unico documentado es el proceso de cuantizacion: los pesos se convierten a W8A16 con KV cache en UINT8 y se compilan como context binaries de QNN para la NPU Hexagon, con dos variantes de binario segun el tamano de atencion (`AR=1` con head, 358.3 MB, y `AR=64`, 291.9 MB).

La innovacion tecnica destacable es el propio empaquetado para Qualcomm Hexagon HTP v68 en modo `burst`, que permite ejecutar el modelo a traves de `onnxruntime-qnn`. No se dispone de informacion sobre tecnicas de entrenamiento, decodificacion especulativa u otras optimizaciones del modelo base.

## Capacidades

- Generacion de texto en ingles, coreano y multilingue (segun los idiomas declarados).
- Inferencia en NPU Qualcomm Hexagon mediante ONNX Runtime con proveedor QNN.
- Ejecucion en modo `burst` sobre HTP v68 con contexto de 1024 tokens.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.
- No se documentan capacidades de codigo o matematicas especificas.

## Casos de uso

- Asistentes de texto en dispositivos de borde: el modelo puede ejecutarse en la NPU Hexagon de un QCS6490 DragonWing con 124 MB de RSS y 48.9 °C, lo que lo hace adecuado para dispositivos con restricciones termicas y de memoria donde no cabe un modelo mayor.
- Generacion de texto offline en hardware embebido: al empaquetarse como context binaries QNN, se integra en dispositivos sin GPU dedicada que si disponen de NPU Hexagon, evitando la dependencia de un servidor remoto.
- Respuestas cortas en aplicaciones de interfaz: con `ctx_len=1024` y 31.03 tokens/s en `tg32`, es util para respuestas breves en asistentes de voz o comandos de dispositivo.
- Procesamiento por lotes de prompts en el borde: el rendimiento de prefill de 899.86 tokens/s en `pp128` permite procesar prompts de entrada con baja latencia en el propio dispositivo.
- Prototipado de pipelines ONNX Runtime QNN: sirve como referencia funcional para validar la integracion de `onnxruntime-qnn` antes de portar modelos mayores a la misma plataforma.
- Aplicaciones multilingues ligeras en ingles y coreano: los idiomas declarados permiten tareas de generacion de texto en esos idiomas en entornos con recursos limitados.
- Evaluacion de cuantizacion W8A16 con KV UINT8: util como caso de estudio para medir el impacto de la cuantizacion en calidad y rendimiento sobre NPU Hexagon.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 + UINT8 KV | 358.3 MB (`AR=1` + head) / 291.9 MB (`AR=64`) | 899.86 | 31.03 | 124 MB / 48.9 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: 124 MB de RSS medidos en QCS6490 DragonWing durante la inferencia.
- Almacenamiento: binarios de 358.3 MB (`AR=1` + head) o 291.9 MB (`AR=64`); repositorio de 0.8 GB.
- GPU recomendadas: no aplica; el artefacto esta orientado a NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing).
- Cabe en consumer GPU: no disponible; el formato QNN context binary no esta pensado para GPU de consumo.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn` (proveedor QNN), script `run_lfm3_qc.py` incluido en el repositorio.
- Latencia y throughput: 899.86 tokens/s en prefill (`pp128`) y 31.03 tokens/s en generacion (`tg32`) sobre QCS6490 DragonWing en modo `burst`.
- Temperatura medida: 48.9 °C.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El artefacto es una cuantizacion especifica para NPU Hexagon del modelo LiquidAI/LFM2.5-350M; la comparacion natural seria con el modelo base en safetensors o GGUF, pero no se han facilitado metricas de esos formatos.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-350M-QC | 350M | 1024 | ONNX/QNN | lfm1.0 | Hugging Face |
| LiquidAI/LFM2.5-350M (base) | 350M | no disponible | no disponible | lfm1.0 | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para tareas que requieran ventanas largas.
- La cuantizacion W8A16 con KV en UINT8 puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones de calidad.
- Solo se declaran ingles, coreano y multilingue; el rendimiento en castellano no esta documentado.
- La licencia lfm1.0 (LFM Open License v1.0) es "other" y puede imponer restricciones al uso comercial; es necesario revisar el fichero LICENSE y NOTICE del repositorio.
- El artefacto esta atado a hardware Qualcomm Hexagon HTP v68 y al proveedor `onnxruntime-qnn`; no es portable a GPU o CPU sin reconversion.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos no documentados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-350M-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M/tree/9921cd4d82c0e3986887aa4b376f9446729ef8a3
- Repositorio de assets y proyecto Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
- Licencia: LICENSE y NOTICE en el repositorio de Hugging Face
