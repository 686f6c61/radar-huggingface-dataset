# staccs/Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF-Qwencoin

## Resumen

Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF-Qwencoin es una cuantizacion GGUF extrema del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario staccs. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.896.231.808 parametros totales, comprimido a 3,1 bits por peso para que el archivo principal ocupe 12,99 GiB y pueda ejecutarse en GPUs de consumo con 10 GB de VRAM. El objetivo declarado es ofrecer 256K de contexto dentro de un presupuesto de 9.216 MiB de VRAM, delegando los expertos enrutados a RAM del sistema y manteniendo en GPU la atencion, los expertos compartidos y la cabeza de salida.

La relevancia de esta ficha es doble. Por un lado, demuestra una tecnica de cuantizacion hibrida poco habitual: atencion sensible, expertos compartidos y cabeza de salida en 6,5 bits (AI6.5NL) y 5 bits (AmpInt+), mezcla de expertos enrutados de 80 tensores a 2,5 bits y 40 a 3 bits, embeddings en Q8_0 y normas en BF16. Por otro, el autor etiqueta explicitamente el repositorio como "open bake" y retira las afirmaciones de la model card anterior sobre circuitos verificados, dejando el estado del gate en "pending". Es decir, la cuantizacion existe y es descargable, pero el autor no certifica que el forward pass produzca resultados correctos.

El modelo base es multimodal (pipeline image-text-to-text) y esta pensado para conversacion, con soporte de modo thinking. Requiere un runtime no estandar (llamAmpere v0.8.1+ o builds ATX de llama.cpp) y una tabla de embeddings N-gram externa de 20B de parametros que se descarga aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4MoeForConditionalGeneration), con cabeza MTP integrada y tabla de embeddings N-gram por capa separada |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible (A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 262.144 tokens (256K) segun el autor, en un presupuesto de 9.216 MiB de VRAM |
| Tipos de cuantizacion | ATX-3.1bpw (3,1 bits por peso); layout hibrido: AI6.5NL 6,5 bits, AmpInt+ 5 bits, expertos enrutados 2,5 y 3 bits, Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo unico `Qwen4-35B-A3B-ATX-10GB-3.1bpw.gguf`, 13.949.677.952 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35.896.231.808 parametros totales. La model card del cuantizador menciona "sensitive attention, shared experts, and output head" en 6,5 y 5 bits, una mezcla de expertos enrutados de 80 tensores a 2,5 bits y 40 a 3 bits con ponderacion Hessiana, embeddings de tokens e hiperconexiones en Q8_0, y normas y gates en BF16. Tambien se menciona una cabeza MTP (multi-token prediction) integrada en el archivo, y una tabla de embeddings N-gram por capa de 20B de parametros que el modelo base separa del tronco y que se distribuye como archivo companion aparte.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento del modelo base. El autor indica que la version es "abliterated: no (stock base)", es decir, no se ha aplicado abliteration. La innovacion tecnica destacable de esta publicacion no es el entrenamiento sino la cuantizacion: un esquema ATX de 3,1 bits por peso con asignacion diferenciada de precision por tipo de tensor, disenado para que el modelo quepa en 10 GB de VRAM manteniendo 256K de contexto mediante una KV cache de 4 bits (SJ-KVaRN) y un cache de expertos calientes en VRAM alimentado desde RAM del sistema.

## Capacidades

- Generacion de texto y conversacion multi-turno, con el modelo base etiquetado como conversational.
- Procesamiento de imagen y texto (pipeline image-text-to-text), previa descarga del proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` y uso del flag `--mmproj`.
- Modo thinking del modelo base, con sampling recomendado por el autor: temperature 1.0, top_p 0.95, top_k 20.
- Contexto largo de hasta 262.144 tokens segun la configuracion indicada por el autor.
- Capacidades de codigo, matematicas y razonamiento: no confirmadas explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Servidor compatible con la API de OpenAI (`llama-server` en `http://127.0.0.1:8080`).

## Casos de uso

- Procesamiento de documentos largos en una GPU de 10 GB: con 256K de contexto configurado, el modelo puede ingerir contratos, informes o expedientes completos en una sola pasada, manteniendo los expertos enrutados en RAM y la atencion en VRAM. Es adecuado cuando el requisito es contexto masivo con hardware de consumo.
- Analisis de imagenes y texto combinados: descargando el proyector mmproj, el modelo puede responder preguntas sobre capturas, diagramas o fotografias junto a instrucciones textuales, util para triaje de tickets con adjuntos o revision de documentacion escaneada.
- Asistente conversacional local con API compatible con OpenAI: el servidor llama-server expone un endpoint estandar, lo que permite sustituir un backend remoto por este modelo en prototipos y herramientas internas sin cambiar el codigo cliente.
- Prototipado de aplicaciones sobre hardware modesto: sirve para validar pipelines de agentes, RAG o generacion aumentada antes de escalar a un modelo mayor, aceptando la penalizacion de calidad de una cuantizacion a 3,1 bits.
- Experimentacion con tecnicas de cuantizacion: el layout hibrido (AI6.5NL, AmpInt+, Q8_0, BF16, expertos a 2,5 y 3 bits) y el uso de una tabla N-gram externa con streaming desde NVMe lo convierten en un caso de estudio para investigadores que evaluan el impacto de la precision por tipo de tensor.
- Despliegue en equipos con GPU integrada de gran capacidad (por ejemplo, 128 GB Strix Halo): la tabla del autor confirma compatibilidad con ese perfil, lo que permite ejecutar el modelo con contexto completo sin GPU dedicada.
- Evaluacion comparativa de runtimes: util para medir llama.cpp estandar frente a builds ATX y llamAmpere en terminos de throughput y calidad, dado que el autor distingue explicitamente entre ambos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni metricas de calidad equivalentes. El autor solo aporta datos de tamano y de ajuste en VRAM (12,99 GiB de pesos, 13,15 GiB totales, encaje en 24 GB, 36 GB y 128 GB Strix Halo) y una comparacion de impacto de calidad de la tabla N-gram frente a BF16 (diferencias de KLD de 0,0002 a 0,0008 segun la variante). No hay datos de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada: 12,99 GiB de pesos en el archivo principal; el autor disena la configuracion para un presupuesto de 9.216 MiB en tarjetas de 10 GB, dejando aproximadamente 4,7 GB para el cache de expertos calientes y la KV cache de 256K a 4 bits.
- RAM del sistema: al menos el tamano del archivo (13,95 GB) libre por encima del sistema operativo, ya que los expertos enrutados residen en RAM con `--cpu-moe` y `--moe-cache auto`.
- Almacenamiento: la tabla N-gram se transmite desde SSD NVMe por defecto (21,76 GB en 8 bits, 15,36 GB en 5 bits o 11,52 GB en 4 bits).
- GPU compatibles segun el autor: tarjetas de 10 GB, 24 GB, 36 GB y 128 GB Strix Halo. No se especifican modelos concretos como RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas de 10 GB con la configuracion indicada, y con mas holgura en 24 GB y 36 GB.
- Opciones de despliegue: llama.cpp >= b12971 (PR #33626, soporte nativo qwen4), builds ATX (no son llama.cpp estandar), llamAmpere v0.8.1+ en Linux y Windows, y backends HIP, Vulkan y Metal. TensorFold (ROCm, MLX, MPS) esta anunciado pero sus loaders siguen en PRs abiertos y el autor afirma que aun no se ha generado ningun token desde esos checkpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni de otros modelos comparables de la misma categoria, por lo que no es posible construir una comparativa rigurosa con alternativas.

## Limitaciones y advertencias

- Estado "open bake": el autor retira las afirmaciones de la model card anterior sobre circuitos verificados y deja el gate en "pending". No certifica que el forward pass produzca resultados correctos en este commit.
- Cuantizacion muy agresiva: 3,1 bits por peso con expertos enrutados a 2,5 y 3 bits implica una perdida de calidad no cuantificada en la informacion disponible; no hay benchmarks que la midan.
- Dependencia de un runtime no estandar: requiere llamAmpere v0.8.1+ o builds ATX de llama.cpp; no funciona con llama.cpp estandar segun el autor.
- Dependencia de archivos externos: la tabla N-gram de 20B de parametros se descarga aparte y es obligatoria; el proyector multimodal tambien es un archivo companion separado.
- Repositorio con inconsistencias: el autor senala que el repo incluye un archivo `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre, y que las rutas de descarga de la model card apuntan a `jakeatx/...` en lugar de `staccs/...`.
- Idiomas soportados no declarados: no hay informacion sobre cobertura multilingue.
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe asumirse el riesgo habitual de un modelo de lenguaje, agravado por la cuantizacion extrema.
- Sesgos: no documentados en la informacion disponible.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre la calidad del artefacto cuantizado ni sobre el cumplimiento de la licencia del modelo base en todas las jurisdicciones.
- Rendimiento en produccion no verificado: sin datos de latencia, throughput ni estabilidad en cargas sostenidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla N-gram y proyector multimodal (companions): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- PR de soporte nativo qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
