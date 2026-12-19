# Xylolabs/granite-3.2-8b-instruct-QC

## Resumen

`Xylolabs/granite-3.2-8b-instruct-QC` es una cuantizacion del modelo `ibm-granite/granite-3.2-8b-instruct` de IBM, publicada por Xylolabs en formato de contextos binarios QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de chips Qualcomm. No es un modelo nuevo: es una redistribucion optimizada para inferencia en dispositivo (edge) de un decoder de 40 capas con atencion GQA, cuantizado en W4A16 con cache KV en UINT8 y una longitud de contexto de 1024 tokens.

El proyecto resuelve un problema concreto: llevar un modelo de 8.000 millones de parametros a hardware movil y embebido con NPU Hexagon (HTP v68 en la placa QCS6490 DragonWing), donde el framework habitual es ONNX Runtime con el execution provider `onnxruntime-qnn`. El repositorio ocupa 9,0 GB e incluye los binarios de contexto QNN junto con un script de ejecucion (`run_qnn_llm.py`).

Es relevante porque permite ejecutar un LLM de 8B en un SoC de bajo consumo (medido a 47,7 °C y unos 393 MB de RSS) sin GPU dedicada, algo poco habitual en el ecosistema de modelos abiertos. La licencia es Apache-2.0, heredada del modelo base de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer de 40 capas con GQA (Grouped Query Attention) |
| Parametros totales | 8B (segun el modelo base `ibm-granite/granite-3.2-8b-instruct`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) con cache KV en UINT8 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (`onnxruntime-qnn`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base de IBM Granite 3.2 8B Instruct: un decoder transformer de 40 capas con atencion GQA. Esta publicacion no entrena ni afina el modelo; aplica cuantizacion post-entrenamiento a W4A16 y convierte el grafo a binarios de contexto QNN compatibles con la NPU Hexagon de Qualcomm (HTP v68). La cache KV se almacena en UINT8 para reducir huella de memoria.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada; esos datos corresponderian a la model card del modelo base de IBM, no a esta cuantizacion. La innovacion tecnica destacable es el propio empaquetado QNN: binarios de contexto con dos variantes de factor de autoregresion (`AR=1` de 4,41 GB y `AR=64` de 4,23 GB) orientadas a distinto regimen de decodificacion.

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento y respuesta a instrucciones, heredados del modelo instruct de IBM Granite 3.2.
- Generacion de codigo y matematicas (capacidades del modelo base; no verificadas en esta cuantizacion).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- No se documenta modo de razonamiento extendido (etiquetas think) ni capacidades de vision o audio.
- Ejecucion en NPU Hexagon via ONNX Runtime con execution provider QNN.

## Casos de uso

- Inferencia en dispositivo movil o embebido: el modelo esta empaquetado como binarios QNN para NPU Hexagon, de modo que puede desplegarse en placas con SoC Qualcomm (por ejemplo QCS6490) sin GPU dedicada, con un consumo medido de 47,7 °C y 393 MB de RSS.
- Asistentes locales sin conexion: al ejecutarse integramente en el dispositivo, es adecuado para aplicaciones de asistencia textual en entornos sin conectividad o con requisitos de privacidad de datos.
- Generacion de texto en ingles y coreano en aplicaciones de borde: el modelo base soporta ambos idiomas, por lo que puede usarse en interfaces de usuario o resumenes en esos dos idiomas.
- Prototipado de pipelines ONNX Runtime QNN: el repositorio incluye `run_qnn_llm.py`, util para validar la integracion de LLMs en el stack `onnxruntime-qnn` antes de llevarlo a produccion.
- Evaluacion de cuantizacion W4A16 en NPU: sirve como referencia para medir el impacto de la cuantizacion de 4 bits en calidad y latencia sobre hardware Hexagon.
- Despliegue en kioscos o dispositivos industriales con SoC Qualcomm: escenarios donde el contexto de 1024 tokens es suficiente para tareas de respuesta corta y generacion acotada.
- Investigacion sobre inferencia de bajo consumo: los datos de throughput (`pp128` 55,75 tokens/s, `tg32` 2,48 tokens/s) permiten comparar estrategias de ejecucion en NPU.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4,41 GB / 4,23 GB | 55,75 | 2,48 | 393 MB / 47,7 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: los binarios de contexto ocupan 4,41 GB (AR=1) y 4,23 GB (AR=64); el RSS medido durante la inferencia es de 393 MB en QCS6490.
- Hardware objetivo: NPU Hexagon de Qualcomm, validado en QCS6490 DragonWing con HTP v68.
- No cabe en GPU consumer convencional en este formato: los binarios son especificos de QNN y no se ejecutan en CUDA ni en llama.cpp.
- Opciones de despliegue: ONNX Runtime con execution provider `onnxruntime-qnn` (paquetes `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers`, `huggingface-hub`).
- Latencia y throughput: 55,75 tokens/s en prefill de 128 tokens (`pp128`) y 2,48 tokens/s en generacion de 32 tokens (`tg32`) en QCS6490 en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-3.2-8b-instruct-QC | 8B | 1024 | QNN (W4A16) | Apache-2.0 | Solo NPU Hexagon |
| ibm-granite/granite-3.2-8b-instruct | 8B | No disponible en la informacion | Safetensors (modelo base) | Apache-2.0 | Modelo original sin cuantizar |
| Otras cuantizaciones GGUF del modelo base | 8B | No disponible en la informacion | GGUF | Apache-2.0 | Ejecutables en CPU/GPU via llama.cpp |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado: 1024 tokens, insuficiente para tareas que requieran ventanas largas.
- Solo ejecutable en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`; no es portable a CUDA, ROCm ni CPU generica en este formato.
- Idiomas restringidos a ingles y coreano; no se documenta soporte de castellano.
- Riesgo de alucinacion inherente al modelo base de 8B, no evaluado en esta cuantizacion.
- La cuantizacion W4A16 puede degradar la calidad respecto al modelo base; no se publican evaluaciones de calidad que lo cuantifiquen.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de licencia y el archivo NOTICE.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no demostrados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.2-8b-instruct-QC
- Modelo base: https://huggingface.co/ibm-granite/granite-3.2-8b-instruct
- Revision del modelo base referenciada: https://huggingface.co/ibm-granite/granite-3.2-8b-instruct/tree/610d8c6ee9c84ce51f6dfd7bc5c0215d95d49695
- Repositorio del proyecto (assets referenciados en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
- Script de ejecucion: `granite-3.2-8b-instruct-qc/run_qnn_llm.py`
