# Xylolabs/granite-3.3-2b-instruct-QC

## Resumen

`Xylolabs/granite-3.3-2b-instruct-QC` es una version cuantizada y empaquetada como binarios de contexto QNN del modelo `ibm-granite/granite-3.3-2b-instruct` de IBM, preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm. No es un modelo nuevo: es una distribucion de inferencia especifica para hardware, con pesos en formato W4A16 (4 bits de peso, 16 bits de activacion) y cache KV en UINT8, con una longitud de contexto de 1024 tokens.

El paquete resuelve un problema concreto de despliegue: permitir que un LLM de 2.000 millones de parametros se ejecute en plataformas Qualcomm (como el SoC QCS6490 Dragonwing con Hexagon HTP v68) sin necesidad de GPU dedicada, usando el runtime `onnxruntime-qnn`. Para desarrolladores de edge computing, IoT industrial y dispositivos embebidos, esto habilita generacion de texto en local con un consumo de memoria muy reducido (141 MB de RSS medidos en el benchmark del autor).

Es relevante ahora porque la cuantizacion W4A16 combinada con binarios QNN precompilados reduce la friccion de llevar modelos de lenguaje a NPUs especializadas, un nicho donde hasta hace poco dominaban los runtimes de CPU con modelos GGUF. El modelo base es un transformer de 2B con licencia Apache-2.0, lo que facilita su uso comercial en productos embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base: granite-3.3-2b-instruct); empaquetado como binarios QNN para Hexagon NPU |
| Parametros totales | 2B (segun el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + cache KV en UINT8 |
| Idiomas soportados | en, ko, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios QNN (context binaries) para onnxruntime-qnn; libreria `onnxruntime` |

## Arquitectura y entrenamiento

El modelo subyacente es `ibm-granite/granite-3.3-2b-instruct` (commit `707f574c6205`), un transformer decoder-only de 2.000 millones de parametros entrenado por IBM. La model card de esta distribucion no describe el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO); esa informacion corresponde a la model card original de IBM, no incluida aqui.

La innovacion de esta ficha concreta esta en el empaquetado: los pesos se cuantizan a W4A16 y se compilan como binarios de contexto QNN para la Hexagon Tensor Processor (HTP v68) de Qualcomm. Esto implica que el modelo no se ejecuta con un runtime generico, sino con `onnxruntime-qnn`, que descarga las operaciones a la NPU. La cache KV se almacena en UINT8 para reducir la huella de memoria, y el contexto queda fijado en 1024 tokens, lo que limita el razonamiento de largo alcance. El repositorio ocupa 2,9 GB en total, aunque los binarios activos en ejecucion pesan 1,37 GB (AR=1) o 1,28 GB (AR=64).

## Capacidades

- Generacion de texto en ingles, coreano y multilingue (segun los tags del modelo base).
- Razonamiento y respuesta a instrucciones (variante `instruct`).
- Generacion de codigo y matematicas (capacidades heredadas del modelo base; no se detallan en esta model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: si, con enfasis en ingles y coreano.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion en NPU Hexagon de Qualcomm mediante `onnxruntime-qnn`.

## Casos de uso

- **Asistentes en dispositivos embebidos**: el modelo cabe en 1,28-1,37 GB de memoria y se ejecuta en la NPU Hexagon de un SoC QCS6490, por lo que puede integrarse en terminales industriales, kioscos o dispositivos IoT que necesiten generacion de texto local sin conexion a la nube.
- **Procesamiento de lenguaje en el edge con privacidad**: al ejecutarse completamente en el dispositivo (RSS de 141 MB medidos), los datos no salen del hardware, lo que es adecuado para entornos sanitarios, industriales o de defensa donde no se permite enviar texto a servidores externos.
- **Generacion de respuestas en tiempo casi real para prompts cortos**: con `pp128` de 127,12 tokens/s y `tg32` de 9,08 tokens/s en QCS6490, es viable para consultas de menos de 1024 tokens donde la latencia de prefill importa mas que la de generacion.
- **Traduccion y asistencia multilingue ingles-coreano**: los tags de idioma incluyen `en`, `ko` y `multilingual`, lo que lo hace apto para aplicaciones de soporte o documentacion en esos idiomas.
- **Prototipado de pipelines de IA en hardware Qualcomm**: sirve como referencia para validar el flujo `onnxruntime-qnn` + binarios QNN antes de escalar a modelos mayores o a otros SoC de la familia Dragonwing.
- **Integracion en aplicaciones de escritorio o moviles con NPU**: al no requerir GPU dedicada, puede embeberse en aplicaciones que ya corren sobre plataformas Qualcomm con Hexagon, aprovechando el acelerador que ya esta presente en el dispositivo.

## Benchmarks y rendimiento

Medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,37 GB / 1,28 GB | 127,12 | 9,08 | 141 MB / 50,8 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite a un archivo `BENCHMARKS.md` del repositorio para el desglose completo de precision y detalles, no incluido en esta ficha.

## Requisitos de hardware

- **VRAM / memoria**: los binarios QNN ocupan 1,37 GB (AR=1) o 1,28 GB (AR=64); el RSS medido en ejecucion es de 141 MB.
- **GPU recomendadas**: no aplica; el modelo esta disenado para la NPU Hexagon de Qualcomm (HTP v68 en QCS6490 Dragonwing). No se proporcionan requisitos para GPU NVIDIA o AMD.
- **Consumer GPU**: no disponible; el empaquetado QNN no esta pensado para GPUs de consumo.
- **Opciones de despliegue**: `onnxruntime` + `onnxruntime-qnn` con Python (`run_qnn_llm.py`), `numpy`, `tokenizers` y `huggingface-hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput estimados**: `pp128` = 127,12 tokens/s y `tg32` = 9,08 tokens/s en QCS6490 DragonWing con `ctx_len=1024`; temperatura de 50,8 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.3-2b-instruct-QC | 2B | 1024 | Binarios QNN / onnxruntime-qnn | Apache-2.0 | Hugging Face (0 descargas) |
| ibm-granite/granite-3.3-2b-instruct | 2B | no disponible en esta ficha | safetensors (modelo base) | Apache-2.0 | Hugging Face |
| Alternativas de 2B en GGUF para CPU | ~2B | variable | GGUF / llama.cpp | variable | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- **Contexto muy limitado**: `ctx_len=1024` restringe tareas que requieran documentos largos, conversaciones multi-turno extensas o razonamiento sobre muchas fuentes.
- **Dependencia de hardware Qualcomm**: el modelo solo se ejecuta en NPU Hexagon mediante `onnxruntime-qnn`; no es portable a GPU o CPU sin reconvertir.
- **Riesgo de alucinacion**: inherente a un modelo de 2B; no se han publicado evaluaciones de fidelidad en esta ficha.
- **Idiomas**: el soporte se centra en ingles y coreano; el rendimiento en castellano no esta garantizado por los tags.
- **Licencia**: Apache-2.0 permite uso comercial, pero el autor incluye un archivo `NOTICE` que debe respetarse.
- **Marca y afiliacion**: proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- **Madurez**: 0 descargas y 0 likes en el momento de la consulta; el proyecto es reciente (creado el 16 de diciembre de 2026) y no cuenta con validacion de la comunidad.
- **Cuantizacion W4A16**: puede degradar la calidad respecto al modelo base en tareas de razonamiento o codigo; no se han publicado comparativas de precision en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-2b-instruct-QC
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-2b-instruct
- Commit del modelo base: https://huggingface.co/ibm-granite/granite-3.3-2b-instruct/tree/707f574c6205
- Repositorio del autor (assets y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: `BENCHMARKS.md` dentro del repositorio de Hugging Face (no se proporciona URL directa).
