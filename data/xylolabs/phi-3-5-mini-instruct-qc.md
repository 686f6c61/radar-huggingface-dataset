# Xylolabs/Phi-3.5-mini-instruct-QC

## Resumen

Phi-3.5-mini-instruct-QC es una cuantizacion del modelo Microsoft Phi-3.5-mini-instruct preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante los binarios de contexto QNN y el backend onnxruntime-qnn. No es un modelo nuevo, sino un empaquetado especifico de inferencia: un decoder MHA de 32 capas y 3.8B parametros cuantizado a W4A16 con cache KV en UINT8 y una longitud de contexto fijada en 1024 tokens.

Su relevancia es practica: permite desplegar un modelo de 3.8B en hardware de borde con NPU Qualcomm (por ejemplo, la plataforma QCS6490 DragonWing con Hexagon HTP v68) con un consumo de memoria de aproximadamente 442 MB de RSS y un peso de binario de entre 1.93 y 2.02 GB segun el modo de ejecucion. El repo ocupa 4.1 GB e incluye los binarios QNN, el script de ejecucion y la documentacion de benchmarks.

La ficha se centra en lo que aporta el artefacto cuantizado y en sus restricciones de despliegue, que son sustanciales: contexto limitado a 1024 tokens, soporte de idiomas declarado en ingles y coreano, y dependencia de runtime QNN en lugar de los formatos habituales (GGUF, safetensors en PyTorch).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MHA de 32 capas (modelo base Phi-3.5-mini-instruct) |
| Parametros totales | 3.8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en el binario QNN) |
| Tipos de cuantizacion | W4A16 con cache KV en UINT8 |
| Idiomas soportados | Ingles y coreano (segun metadatos del repo) |
| Licencia | MIT (heredada de microsoft/Phi-3.5-mini-instruct) |
| Formato de pesos | Binarios de contexto QNN para Qualcomm Hexagon NPU; libreria onnxruntime |
| Tamano del repo | 4.1 GB |
| Tamano del binario | 2.02 GB (AR=1) / 1.93 GB (AR=64) |
| Runtime | onnxruntime + onnxruntime-qnn |
| Modelo base | microsoft/Phi-3.5-mini-instruct (commit 2fe192450127) |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio: es una cuantizacion post-entrenamiento del checkpoint Phi-3.5-mini-instruct de Microsoft. La arquitectura subyacente es un decoder transformer de 32 capas con atencion multi-cabeza (MHA) y 3.8B parametros, del que no se proporcionan en esta informacion detalles sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica del repo esta en el pipeline de despliegue: los pesos se compilan a binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse en el Hexagon Tensor Processor, con cuantizacion de pesos a 4 bits y activaciones a 16 bits (W4A16), y cache KV en UINT8. Se menciona un esquema "2-PD Multi-PD", que hace referencia a la organizacion de la ejecucion en dos fases (prefill y decode) con multiples instancias, y el benchmark reporta dos variantes de binario segun el factor AR (1 y 64). El contexto queda fijado en 1024 tokens en el binario compilado, lo que implica que no se puede ampliar sin recompilar.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano, con el rendimiento tipico del modelo base Phi-3.5-mini-instruct.
- Razonamiento basico, respuesta a preguntas y generacion de codigo heredados del modelo base; no hay evaluacion especifica en este repo que lo cuantifique.
- Ejecucion en NPU Qualcomm Hexagon mediante onnxruntime-qnn, con modo `burst` en el HTP.
- Soporte de dos modos de ejecucion (AR=1 y AR=64) que intercambian tamano de binario por comportamiento de decodificacion.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- No se documenta capacidad multilingue mas alla de los idiomas declarados (en, ko).

## Casos de uso

- Inferencia en dispositivos de borde con NPU Qualcomm: el binario QNN de 1.93-2.02 GB y 442 MB de RSS encaja en plataformas como QCS6490 DragonWing, permitiendo generacion de texto local sin GPU dedicada.
- Asistentes embebidos con prompts cortos: con ctx_len=1024 y 2.67 tokens/s en generacion, es adecuado para tareas de respuesta breve (clasificacion, extraccion, resumenes muy cortos) donde la latencia por token es aceptable.
- Procesamiento por lotes de prompts en prefill: los 98.77 tokens/s en pp128 permiten digerir prompts de hasta 128 tokens con rapidez relativa, util en pipelines de extraccion de informacion sobre textos cortos.
- Prototipado de aplicaciones onnxruntime-qnn: sirve como referencia funcional para validar el stack QNN antes de portar modelos mayores o propios al Hexagon HTP.
- Escenarios con restriccion termica: el benchmark reporta 45.7 C de temperatura en QCS6490, lo que lo hace apto para dispositivos sin refrigeracion activa.
- Evaluacion comparativa de cuantizacion W4A16: util para medir la degradacion de calidad frente al modelo base en tareas concretas antes de adoptar la cuantizacion en produccion.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT facilita la integracion en productos comerciales cerrados.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 2.02 GB / 1.93 GB | 98.77 | 2.67 | 442 MB / 45.7 C |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion concreta ni comparativas frente a otras cuantizaciones del modelo base.

## Requisitos de hardware

- VRAM/RAM: aproximadamente 442 MB de RSS en ejecucion segun el benchmark; el binario ocupa 1.93-2.02 GB en disco y el repo completo 4.1 GB.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing); no se documenta soporte para otras NPU ni para GPU.
- GPU consumer: no aplica; el artefacto esta compilado para QNN y no se distribuye en GGUF ni safetensors para ejecucion en GPU.
- Despliegue: onnxruntime con el paquete onnxruntime-qnn, mas numpy, tokenizers y huggingface-hub; el repo incluye el script `run_qnn_llm.py`.
- Latencia y throughput: 98.77 tokens/s en prefill de 128 tokens (pp128) y 2.67 tokens/s en generacion de 32 tokens (tg32) sobre QCS6490 en modo burst.
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama ni TGI para este artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-3.5-mini-instruct-QC | 3.8B | 1024 tokens | Binarios QNN, onnxruntime-qnn | MIT | Hugging Face, 0 descargas |
| microsoft/Phi-3.5-mini-instruct | 3.8B | 128K tokens (modelo base) | safetensors, transformers | MIT | Hugging Face, ampliamente usado |
| Otras cuantizaciones de Phi-3.5-mini (GGUF, AWQ, GPTQ) | 3.8B | segun runtime | GGUF / cuantizaciones PyTorch | MIT | Hugging Face |

La diferencia clave frente al modelo base y frente a cuantizaciones GGUF es el contexto: 1024 tokens en el binario QNN frente a los 128K del modelo original, a cambio de ejecucion nativa en NPU Qualcomm con huella de memoria muy reducida. No se dispone de datos de calidad comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en el binario compilado; no es ampliable sin recompilar los binarios QNN.
- Solo soporta ingles y coreano segun los metadatos; el modelo base de Microsoft declara un conjunto mayor de idiomas, por lo que el uso en castellano no esta garantizado ni evaluado.
- No hay benchmarks de calidad publicados para esta cuantizacion W4A16; el riesgo de degradacion respecto al modelo base en razonamiento, codigo o matematicas no esta cuantificado.
- Dependencia exclusiva de hardware Qualcomm Hexagon HTP v68 y del stack onnxruntime-qnn; no es portable a GPU NVIDIA/AMD ni a CPU sin recompilacion.
- Repo con 0 descargas y 0 likes en el momento de la consulta; es un proyecto comunitario sin afiliacion con Qualcomm, lo que implica menor soporte y mantenimiento.
- Riesgo de alucinacion inherente al modelo base Phi-3.5-mini, no mitigado por la cuantizacion.
- El script de ejemplo y la documentacion de benchmarks no detallan limites de concurrencia ni comportamiento bajo carga sostenida.
- La licencia MIT se hereda del modelo base; no se indican restricciones adicionales, pero conviene revisar el archivo NOTICE del repo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Phi-3.5-mini-instruct-QC
- Modelo base: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Commit del modelo base referenciado: https://huggingface.co/microsoft/Phi-3.5-mini-instruct/tree/2fe192450127e6a83f7441aef6e3ca586c338b77
- Repositorio de la herramienta de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks del repo: BENCHMARKS.md (dentro del repositorio de Hugging Face)
