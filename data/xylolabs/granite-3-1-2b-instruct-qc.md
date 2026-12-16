# Xylolabs/granite-3.1-2b-instruct-QC

## Resumen

`Xylolabs/granite-3.1-2b-instruct-QC` es una cuantizacion del modelo `ibm-granite/granite-3.1-2b-instruct` de IBM, publicada por Xylolabs como binarios de contexto QNN (Qualcomm Neural Network) para ejecucion en la NPU Hexagon de Qualcomm. Los pesos se almacenan en formato W4A16 (4 bits de peso, 16 bits de activacion) con KV cache en UINT8 y una longitud de contexto fija de 1024 tokens.

El modelo resuelve un problema muy concreto: llevar un LLM de 2.000 millones de parametros a hardware Qualcomm de bajo consumo (SoCs como QCS6490 DragonWing) mediante el runtime `onnxruntime-qnn`. No es un modelo nuevo ni un fine-tuning, sino un artefacto de despliegue: el comportamiento linguistico y las capacidades son las del modelo base de IBM, mientras que la aportacion de Xylolabs es el empaquetado, la cuantizacion y los scripts de ejecucion.

Es relevante para desarrolladores que trabajan en inferencia en el borde (edge AI) sobre dispositivos con NPU Hexagon, donde las opciones de despliegue de LLMs siguen siendo escasas y muy dependientes del toolchain del fabricante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base: ibm-granite/granite-3.1-2b-instruct) |
| Parametros totales | 2.000 millones (2B, segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len fijado en los binarios QNN) |
| Tipos de cuantizacion | W4A16 con KV cache UINT8 |
| Idiomas soportados | ingles, coreano, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN (onnxruntime-qnn), repo de 2.9 GB |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion del modelo base `ibm-granite/granite-3.1-2b-instruct` (revision `bbc2aed595bd`), un transformer decoder-only de 2B parametros entrenado por IBM. Xylolabs no aporta datos de entrenamiento propios: el conocimiento del modelo proviene integramente del modelo base de IBM, cuyos detalles de preentrenamiento, datasets y alineacion (SFT/DPO) no se documentan en esta model card.

La innovacion tecnica de esta publicacion es el pipeline de despliegue: pesos cuantizados a 4 bits con activaciones en 16 bits (W4A16), KV cache en UINT8 y compilacion a binarios de contexto QNN para la NPU Hexagon (HTP v68 en el caso medido). El contexto se limita a 1024 tokens, lo que reduce la huella de memoria del KV cache y hace viable la ejecucion en SoC de gama media-baja. El repositorio incluye un script `run_qnn_llm.py` para inferencia directa.

## Capacidades

- Generacion de texto en ingles, coreano y otros idiomas (herencia del modelo base).
- Razonamiento y respuesta a instrucciones (modelo `instruct`).
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base de IBM.
- Capacidades multilingues limitadas a los idiomas declarados (en, ko, multilingual).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido en esta model card.
- No hay capacidades de vision ni audio.
- Ejecucion especifica en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.

## Casos de uso

- Asistentes de voz o texto en dispositivos con SoC Qualcomm: el modelo cabe en la NPU Hexagon con 1,38 GB de binario y 142 MB de RSS, permitiendo inferencia local sin nube en dispositivos de bajo consumo.
- Traduccion y generacion de texto en ingles-coreano en aplicaciones moviles o embebidas, aprovechando el soporte multilingue del modelo base.
- Clasificacion y enrutado de consultas en el borde: con 1024 tokens de contexto es adecuado para prompts cortos de clasificacion o extraccion de intenciones en pipelines embebidos.
- Prototipado de inferencia en NPU para equipos de desarrollo de Qualcomm: el script `run_qnn_llm.py` permite validar rapidamente un LLM sobre QCS6490 DragonWing.
- Generacion de resumenes cortos y respuestas FAQ en kioscos o terminales industriales con NPU Hexagon.
- Evaluacion comparativa de cuantizacion W4A16 en hardware Qualcomm: util como referencia reproducible (pp128 = 125,78 tokens/s, tg32 = 8,76 tokens/s en QCS6490).

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1.38 GB / 1.29 GB | 125.78 | 8.76 | 142 MB / 50.8 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 en la medicion; otros versiones no verificadas).
- VRAM/RAM: binario de 1,38 GB (AR=1) o 1,29 GB (AR=64); RSS en ejecucion de 142 MB segun la medicion.
- GPU recomendadas: no aplica; el artefacto esta compilado para NPU Qualcomm, no para GPU NVIDIA/AMD.
- No cabe en GPU consumer en el sentido habitual: requiere runtime `onnxruntime-qnn` y hardware Hexagon.
- Despliegue: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers`, `huggingface-hub`; script `run_qnn_llm.py`.
- Throughput medido: 125,78 tokens/s en prefill (pp128) y 8,76 tokens/s en generacion (tg32) sobre QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.1-2b-instruct-QC | 2B | 1024 | QNN (W4A16) | Apache-2.0 | Hugging Face |
| ibm-granite/granite-3.1-2b-instruct | 2B | no disponible en esta ficha | safetensors | Apache-2.0 | Hugging Face |
| Otros LLMs 2B en NPU Qualcomm | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria (LLMs de ~2B en NPU Hexagon) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens: insuficiente para tareas que requieran ventanas largas.
- No es un modelo nuevo: hereda sesgos y riesgos de alucinacion del modelo base de IBM.
- Dependencia fuerte del hardware Qualcomm Hexagon y del runtime `onnxruntime-qnn`; no es portable a GPU o CPU sin recompilacion.
- Cuantizacion W4A16 puede degradar ligeramente la calidad respecto al modelo base en punto flotante.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto es independiente y no esta afiliado ni respaldado por Qualcomm.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- El soporte multilingue declarado (en, ko, multilingual) puede ser desigual fuera de ingles y coreano.
- No se documentan capacidades de tool calling ni agentes, por lo que no es adecuado para pipelines que las requieran.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.1-2b-instruct-QC
- Modelo base: https://huggingface.co/ibm-granite/granite-3.1-2b-instruct
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
