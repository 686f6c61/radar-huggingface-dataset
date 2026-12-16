# Xylolabs/granite-3.1-2b-base-QC

## Resumen

`granite-3.1-2b-base-QC` es una distribucion cuantizada del modelo base `ibm-granite/granite-3.1-2b-base` de IBM, publicada por Xylolabs y empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. No es un modelo nuevo: es una conversion del checkpoint original (`bcf4e33e7deb`) a formato ONNX Runtime con el proveedor de ejecucion `onnxruntime-qnn`, pensada para ejecutar inferencia de texto directamente sobre hardware Qualcomm (por ejemplo, el SoC QCS6490 DragonWing con Hexagon HTP v68).

El valor de esta ficha esta en el empaquetado para edge: pesos en W4A16 con cache KV en UINT8 y una longitud de contexto fijada en 1024 tokens. El repositorio ocupa 2.9 GB e incluye binarios de aproximadamente 1.39 GB (`AR=1` mas cabeza) y 1.30 GB (`AR=64`), lo que permite desplegar un LLM de 2B parametros en un dispositivo embebido sin GPU dedicada.

Es relevante ahora porque muestra una via practica de llevar modelos abiertos con licencia Apache-2.0 a NPUs de bajo consumo, con metricas publicadas de prefill y decodificacion sobre hardware concreto. La contrapartida es que el contexto se limita a 1024 tokens y el artefacto esta atado a la pila QNN de Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de granite-3.1-2b-base); empaquetado como binarios de contexto QNN sobre ONNX Runtime |
| Parametros totales | 2B (modelo base); no se detalla el desglose por capa en la informacion disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en los binarios QNN) |
| Tipos de cuantizacion | W4A16 para pesos y UINT8 para la cache KV |
| Idiomas soportados | Ingles, coreano y multilingue (segun etiquetas del repo) |
| Licencia | Apache-2.0 (heredada de ibm-granite/granite-3.1-2b-base) |
| Formato de pesos | Binarios de contexto QNN (`.bin`) consumidos via `onnxruntime-qnn`; no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `ibm-granite/granite-3.1-2b-base` de IBM: un transformer decoder-only de 2B parametros orientado a generacion de texto. Esta publicacion no reentrena ni modifica los pesos en terminos de conocimiento; aplica cuantizacion W4A16 y compila el grafo a binarios de contexto QNN para la NPU Hexagon. La cache KV se almacena en UINT8 y el contexto se fija en 1024 tokens, lo que reduce la huella de memoria a cambio de recortar la ventana respecto al modelo original.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias de esta conversion mas alla del propio pipeline de cuantizacion y empaquetado QNN. El repositorio incluye un script `run_qnn_llm.py` como punto de entrada de inferencia.

## Capacidades

- Generacion de texto autoregresiva en ingles, coreano y otros idiomas etiquetados como multilingues.
- Ejecucion sobre NPU Hexagon mediante `onnxruntime-qnn`, con modos `AR=1` (autoregresivo token a token) y `AR=64` (procesamiento por bloques de 64 tokens).
- Prefill y decodificacion medidos sobre hardware Qualcomm QCS6490.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.
- No se documenta soporte de vision, audio ni agentes multi-paso.
- Capacidad de contexto limitada a 1024 tokens en esta distribucion.

## Casos de uso

- Asistente de texto en dispositivos embebidos: el modelo puede ejecutarse en la NPU Hexagon de un SoC QCS6490 con unos 1.3-1.4 GB de binarios, gestionando prompts cortos y respuestas generativas sin depender de la nube.
- Clasificacion y etiquetado de texto en edge: con 1024 tokens de contexto es adecuado para tareas de resumen corto, extraccion de entidades o categorizacion de mensajes en dispositivos con recursos limitados.
- Prototipado de inferencia QNN: sirve como referencia para validar pipelines `onnxruntime-qnn` antes de portar modelos mayores o de integrar el modelo en una aplicacion movil o IoT.
- Generacion de texto en coreano e ingles en dispositivos locales: util para aplicaciones de traduccion o asistencia basica en mercados donde el coreano es idioma principal.
- Benchmarking de NPUs Qualcomm: los datos publicados (126.49 tokens/s en `pp128` y 8.85 tokens/s en `tg32`) permiten comparar el rendimiento de distintas configuraciones de HTP y modos de ejecucion.
- Educacion e investigacion en cuantizacion W4A16: el repositorio documenta el proceso de conversion y los binarios resultantes, lo que facilita estudiar el impacto de la cuantizacion en un modelo de 2B.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1.39 GB (`AR=1` + head) / 1.30 GB (`AR=64`) | 126.49 | 8.85 | 142 MB / 51.2 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son de rendimiento de inferencia, no de capacidad del modelo.

## Requisitos de hardware

- VRAM/RAM estimada: los binarios QNN ocupan aproximadamente 1.30-1.39 GB; el RSS medido en QCS6490 es de 142 MB durante la ejecucion.
- GPU/NPU recomendadas: NPU Hexagon HTP v68 (Qualcomm QCS6490 DragonWing); el artefacto esta orientado a la pila QNN de Qualcomm.
- No esta disenado para GPU de consumo (RTX 4090, etc.) en este formato; para esas plataformas habria que usar el modelo base en safetensors o una conversion GGUF.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para estos binarios.
- Latencia y throughput: 126.49 tokens/s en prefill (`pp128`) y 8.85 tokens/s en decodificacion (`tg32`) sobre QCS6490 con `ctx_len=1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.1-2b-base-QC | 2B | 1024 tokens | Binarios QNN (ONNX Runtime) | Apache-2.0 | Hugging Face |
| ibm-granite/granite-3.1-2b-base | 2B | No disponible en esta ficha | Safetensors (modelo original) | Apache-2.0 | Hugging Face |
| Otros modelos 2B cuantizados para edge | No disponible | No disponible | GGUF / ONNX | Variable | No disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de otras conversiones QNN equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto reducido a 1024 tokens: no apto para tareas que requieran ventanas largas (documentos extensos, conversaciones multi-turno largas).
- Artefacto atado a hardware Qualcomm Hexagon y a `onnxruntime-qnn`; no es portable a GPU o CPU sin reconversion.
- No se han publicado evaluaciones de calidad (benchmarks academicos) para esta cuantizacion; el impacto de W4A16 en la precision del modelo base no esta cuantificado en la informacion disponible.
- Sesgos y riesgo de alucinacion heredados del modelo base; no se documentan medidas especificas de mitigacion en esta publicacion.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no esta afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/granite-3.1-2b-base-QC
- Modelo base: https://huggingface.co/ibm-granite/granite-3.1-2b-base
- Revision del modelo base referenciada: https://huggingface.co/ibm-granite/granite-3.1-2b-base/tree/bcf4e33e7debde263041db41869f9cdbeaae3f01
- Repositorio de assets y utilidades del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Aviso de licencia y marcas: NOTICE dentro del repositorio de Hugging Face
