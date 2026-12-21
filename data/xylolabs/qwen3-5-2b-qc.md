# Xylolabs/Qwen3.5-2B-QC

## Resumen

Xylolabs/Qwen3.5-2B-QC es una distribucion cuantizada y empaquetada para NPU de Qualcomm Hexagon del modelo Qwen/Qwen3.5-2B, un modelo de lenguaje causal de 2.000 millones de parametros desarrollado por Qwen (Alibaba) que combina una arquitectura hibrida de Gated DeltaNet y atencion GQA con RoPE parcial. El paquete, publicado por Xylolabs, no contiene pesos en formato Transformers, sino context binaries de QNN (Qualcomm Neural Network) listos para ejecutarse sobre el acelerador HTP v68 de las plataformas Qualcomm Dragonwing, mediante onnxruntime-qnn.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 2B con ventana de contexto nativa de 262.144 tokens en hardware de borde (edge) con alrededor de 1,2 GB de binarios y menos de 500 MB de RSS, algo impensable con el modelo en precision completa. La cuantizacion aplicada es GPTQ W4A16 con proteccion W8 por canal en proyecciones sensibles, y la cabeza LM se distribuye en dos partes W8A16.

El modelo base es multilingue (la model card de Qwen3.5 declara soporte para 201 idiomas y dialectos; los tags del repo listan en, zh, ko y multilingual) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas, layout 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)); 18 capas DeltaNet + 6 capas Gated Attention |
| Parametros totales | 2B (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE en la variante 2B) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; los context binaries del paquete estan compilados con ctx_len=1024 |
| Tipos de cuantizacion | GPTQ W4A16 con proteccion W8 por canal en proyecciones sensibles; LM head en 2 partes W8A16; estado recurrente UINT16 y KV cache UINT8 |
| Idiomas soportados | en, zh, ko, multilingual (la model card del base declara 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Context binaries QNN (onnxruntime-qnn), 2 binarios con pesos compartidos AR=8 / AR=1, repartidos en 3 dominios de proteccion FastRPC |

Otras especificaciones del modelo base:

| Parametro | Valor |
|---|---|
| Dimension oculta | 2048 |
| Embedding de tokens | 248.320 (padded) |
| Capas | 24 |
| Cabezas DeltaNet | 16 para V y 16 para QK, head dim 128 |
| Cabezas Gated Attention | 8 para Q y 2 para KV, head dim 256 |
| Dimension RoPE | 64 (RoPE parcial) |
| Dimension intermedia FFN | 6144 |
| LM Output | 248.320 (tied con el embedding) |
| MTP | entrenado con multi-steps |
| Tamano del repo | 5,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida que alterna bloques de Gated DeltaNet (atencion lineal con estado recurrente) y bloques de Gated Attention con GQA y RoPE parcial. El layout concreto es 6 repeticiones de tres bloques DeltaNet seguidos de un bloque de atencion, lo que da 18 capas DeltaNet y 6 capas de atencion clasica. Esta combinacion busca reducir el coste de atencion en contextos largos manteniendo la calidad de recuperacion de informacion. El modelo incluye un modulo MTP (multi-token prediction) entrenado con multiples pasos, orientado a decodificacion especulativa.

Segun la model card del base, Qwen3.5 se entreno con fusion temprana de tokens multimodales (vision-lenguaje unificada), con RL a escala en entornos de millones de agentes y con una infraestructura de entrenamiento asincrona. No se detallan en la informacion disponible el numero exacto de tokens de preentrenamiento ni la composicion del dataset.

El paquete de Xylolabs aplica GPTQ W4A16 sobre el modelo base, con proteccion W8 por canal en las proyecciones mas sensibles, y compila el resultado a context binaries QNN para el Hexagon HTP v68. Los pesos se comparten entre las configuraciones AR=8 y AR=1 (batch de especulacion), y el LM head se parte en dos binarios W8A16. El estado recurrente de DeltaNet se almacena en UINT16 y la KV cache en UINT8, lo que explica el reducido consumo de memoria.

## Capacidades

- Generacion de texto autoregresiva en contextos largos (hasta 262.144 tokens en el base; 1024 en los binarios compilados).
- Razonamiento, codigo, matematicas y comprension visual segun las capacidades declaradas del modelo base Qwen3.5 (vision encoder incluido en el base; el paquete QNN es text-generation).
- Soporte multilingue amplio (201 idiomas y dialectos declarados en el base; tags del repo: en, zh, ko, multilingual).
- Capacidad de agentes y razonamiento multi-paso, reforzada por el entrenamiento RL del base en entornos multi-agente.
- Multi-token prediction (MTP) entrenado en el base, util para decodificacion especulativa.
- No se documenta en la informacion disponible soporte explicito de tool calling o function calling en este paquete.
- No se documenta modo thinking ni etiquetas think en la informacion disponible.

## Casos de uso

- Inferencia en dispositivos de borde con NPU Qualcomm: el paquete esta compilado para Hexagon HTP v68 y se ejecuta via onnxruntime-qnn, lo que permite desplegar un LLM de 2B en plataformas Dragonwing sin GPU dedicada.
- Asistentes locales en dispositivos moviles o embebidos: con 484 MB de RSS y 1,2 GB de binarios, el modelo cabe en dispositivos con memoria limitada y puede gestionar conversaciones de hasta 1024 tokens de contexto en la configuracion compilada.
- Prototipado de aplicaciones multilingues: el soporte de en, zh, ko y multilingual permite validar flujos de traduccion o atencion al cliente en varios idiomas antes de escalar a modelos mayores.
- Evaluacion de cuantizacion GPTQ W4A16 en hardware real: el repo incluye script de benchmark (run_qwen3_5_qcs6490.py --bench) para medir prefill y decode en QCS6490.
- Generacion de codigo y tareas de razonamiento en entornos con restricciones de memoria: el base Qwen3.5 declara paridad con Qwen3 en razonamiento, codigo y agentes.
- Investigacion sobre arquitecturas hibridas DeltaNet + atencion: el modelo permite estudiar el comportamiento de capas recurrentes lineales frente a atencion clasica en un modelo de 2B.
- Fine-tuning y desarrollo sobre el modelo base: aunque este repo contiene binarios QNN, el modelo base Qwen/Qwen3.5-2B esta disponible en formato Transformers para adaptacion.

## Benchmarks y rendimiento

Resultados medidos por Xylolabs en QCS6490 DragonWing (Hexagon HTP v68, modo burst, pp128 / tg32, ctx_len=1024, 3-PD weight-shared AR=8/AR=1):

| Hardware | Precision | Binaries (shards+head) | Prefill (pp128) | Decode (tg32) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + W8 head | 1.220,5 MB | 9,40 tok/s (AR=1) / 43,22 tok/s (AR=8) | 7,27 tok/s | 484 MB / 50,4 °C |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para este paquete cuantizado ni para el modelo base Qwen3.5-2B.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 484 MB de RSS medidos en QCS6490 con los binarios de 1.220,5 MB; el repo ocupa 5,4 GB en disco.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing). No se documenta ejecucion en GPU NVIDIA/AMD ni en CPU generica.
- GPU consumer: no aplica; el paquete es especifico para NPU Qualcomm y no esta pensado para RTX 4090, A100 ni H100.
- Opciones de despliegue: onnxruntime + onnxruntime-qnn, con el script run_qwen3_5_qcs6490.py incluido en el repo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete (el modelo base si es compatible con Transformers, vLLM, SGLang y KTransformers).
- Latencia y throughput: prefill de 9,40 tok/s con AR=1 y 43,22 tok/s con AR=8; decode de 7,27 tok/s; temperatura de 50,4 °C en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-QC | 2B | 1024 (binarios QNN); 262.144 en el base | Context binaries QNN | Apache 2.0 | Hugging Face (repo Xylolabs) |
| Qwen/Qwen3.5-2B | 2B | 262.144 | Transformers (safetensors) | Apache 2.0 | Hugging Face |
| Qwen3.5 (familia, otros tamanos) | no disponible en la informacion | 262.144 | Transformers | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de modelos comparables de otros fabricantes en el mismo rango de 2B para NPU Qualcomm.

## Limitaciones y advertencias

- El paquete esta compilado con ctx_len=1024, muy por debajo de los 262.144 tokens nativos del modelo base; para contextos largos seria necesario recompilar los binarios.
- La cuantizacion W4A16 puede degradar la calidad respecto al modelo base en precision completa; no se publican evaluaciones de calidad del paquete cuantizado.
- Dependencia total del hardware Qualcomm Hexagon HTP v68 y de onnxruntime-qnn; no es portable a GPU o CPU sin recompilacion.
- El modelo base es de 2B parametros y la propia model card de Qwen lo orienta a prototipado, fine-tuning especifico y desarrollo, no a produccion de alta exigencia.
- Riesgo de alucinacion inherente a modelos de este tamano; no se documentan mitigaciones especificas en el paquete.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible, aunque el modelo base declara cobertura de 201 idiomas con posible variacion de calidad entre ellos.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-20) sin validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c1636
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-5-2b-qc/
- Benchmarks NPU de Xylolabs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
