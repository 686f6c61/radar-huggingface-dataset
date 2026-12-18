# staccs/Qwen3.5-9B-Qwencoin

## Resumen

staccs/Qwen3.5-9B-Qwencoin es un repositorio de cuantizacion y "open bake" derivado del modelo base Qwen/Qwen3.5-9B, publicado por el usuario staccs. El pipeline declarado es image-text-to-text, con arquitectura etiquetada como `qwen3_5` y clase `Qwen3_5ForConditionalGeneration`, lo que indica un modelo multimodal de la familia Qwen 3.5 con capacidad de procesar imagen y texto. El repositorio incluye pesos en safetensors (bfloat16, 17,98 GiB en 4 archivos) y una cuantizacion GGUF Q4_K_M de 5,38 GiB.

El aspecto mas relevante de esta ficha es que la propia model card del autor retira explicitamente las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 incrustados en los pesos, y declara el estado de la "bake" como abierto. La tabla de compuertas (gate) muestra fallos en `stock-loader` y `forward-reads-circuit`, y estados pendientes en `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant`. Es decir, el repositorio se presenta como un artefacto en progreso, no como un modelo validado.

No se dispone de informacion sobre el numero de parametros reales, la longitud de contexto, los idiomas soportados ni resultados de benchmarks. Cualquier evaluacion de produccion deberia tratar este repositorio con cautela y verificar su contenido frente al modelo base oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen 3.5 (`model_type: qwen3_5`, clase `Qwen3_5ForConditionalGeneration`); la model card menciona Gated DeltaNet + SwiGLU como host de atencion lineal |
| Parametros totales | No disponible (el recuento del repo figura como no verificado; el nombre sugiere 9B pero no hay confirmacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); safetensors en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16, 17,98 GiB en 4 archivos) y GGUF (Q4_K_M, 5,38 GiB) |

## Arquitectura y entrenamiento

La model card identifica el modelo base como Qwen/Qwen3.5-9B y la familia como `Qwen3_5ForConditionalGeneration`, con `model_type: qwen3_5`. Menciona una arquitectura híbrida con capas de atencion lineal Gated DeltaNet combinadas con bloques SwiGLU, lo que es coherente con las familias recientes de Qwen que alternan atencion lineal y atencion completa. El pipeline `image-text-to-text` sugiere que el modelo base incorpora un codificador visual y es capaz de procesar imagenes junto con texto.

No hay informacion en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el proceso de cuantizacion mas alla de indicar Q4_K_M y el uso de llama.cpp con builds HIP, Vulkan y Metal. La model card indica que el repositorio no incluye un manifiesto `qwencoin-circuits.json` que cubra el archivo `model-qwencoin-circuits.safetensors` que acompana al repo, y que la construccion de la "bake" no ha superado la compuerta de validacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el tag `conversational` y el pipeline `image-text-to-text`.
- Procesamiento de imagen y texto combinados (image-text-to-text), aunque no se detallan las tareas concretas de vision soportadas.
- Soporte de tool calling segun la model card, que menciona la sintaxis nativa `qwen_hermes/qwen35_xml` con etiquetas `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`.
- Capacidad de agentes y razonamiento multi-paso inferida del soporte de tool calling, aunque la model card no lo confirma explicitamente.
- Capacidades multilingues: no disponible.
- Capacidades especiales: la model card menciona un "tool slot" para emitir llamadas `sha256(hex)` y `leanify(fragment)`, pero el estado de estas funciones figura como pendiente en la tabla de compuertas, por lo que no deben considerarse operativas.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones que combinan texto e imagenes (por ejemplo, capturas de pantalla o fotos de productos) gracias a su pipeline image-text-to-text, siempre que se valide su calidad frente al modelo base oficial.
- Asistente de documentacion tecnica con imagenes: integrado en un chat de soporte que recibe diagramas o capturas y responde con explicaciones, aprovechando la ventana de contexto del modelo base (no confirmada en este repo).
- Generacion de codigo asistida: el soporte de tool calling con sintaxis qwen_hermes/qwen35_xml permite integrar el modelo en pipelines que invocan funciones externas, aunque la model card advierte que el "tool slot" para sha256 y leanify esta pendiente.
- Prototipado de agentes: el modelo puede usarse como backend de un agente que alterna razonamiento y llamadas a herramientas, con la cautela de que las compuertas de validacion no estan en verde.
- Experimentacion con cuantizacion GGUF: el archivo Q4_K_M de 5,38 GiB permite ejecutar el modelo en GPUs de 24 GB o en equipos con 36 GB o 128 GB (Strix Halo), segun la propia model card, lo que lo hace util para pruebas de despliegue en llama.cpp.
- Evaluacion de tecnicas de atencion lineal: al tratarse de una familia con Gated DeltaNet, el modelo puede servir para estudiar el comportamiento de arquitecturas hibridas en tareas de contexto largo, aunque no hay datos publicados de rendimiento en este repo.
- Investigacion sobre "bakes" y circuitos: el repositorio documenta un intento de incrustar circuitos ejecutables en los pesos; puede interesar a investigadores que estudien tecnicas de edicion de modelos, siempre que se trate como artefacto experimental y no como modelo listo para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica que la cuantizacion Q4_K_M ocupa 5,38 GiB de pesos y 5,63 GiB totales, y que cabe en GPUs de 24 GB, 36 GB y 128 GB (Strix Halo).
- GPU recomendadas: no se especifican modelos concretos; la model card menciona compatibilidad con builds de llama.cpp para HIP, Vulkan y Metal, lo que cubre GPUs AMD, Intel y Apple Silicon, ademas de NVIDIA via llama.cpp.
- Cabe en GPU de consumo: si, segun la model card, en GPUs de 24 GB (por ejemplo, RTX 4090 o similares) con la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (con builds HIP, Vulkan y Metal); TensorFold (ROCm, MLX, MPS) figura como "coming" con PRs abiertos y sin tokens generados aun; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/Qwen3.5-9B-Qwencoin | No disponible (nombre sugiere 9B) | No disponible | apache-2.0 | Hugging Face, 1870 descargas | Bake abierta, compuertas fallidas o pendientes |
| Qwen/Qwen3.5-9B (modelo base) | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face | Modelo oficial de referencia; el repo deriva de el |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables en la informacion proporcionada |

La unica comparacion directa posible es con el modelo base Qwen/Qwen3.5-9B, del que este repositorio es una derivacion cuantizada y experimental. No se dispone de datos de rendimiento de ninguno de los dos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de validacion incompleto: la tabla de compuertas de la model card muestra `stock-loader` y `forward-reads-circuit` como fallidas, y `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` como pendientes. El propio autor declara que "the circuit is not proven in the weights".
- Afirmaciones retiradas: la model card retira explicitamente las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 incrustados en los pesos. No deben asumirse capacidades de ese tipo.
- Inconsistencia de configuracion: la configuracion declara `Qwen3_5ForConditionalGeneration` mientras que la receta nombra `Qwen3_5ForCausalLM`, lo que provoca el fallo de `stock-loader`.
- Archivo sin manifiesto: el repositorio incluye `model-qwencoin-circuits.safetensors` sin un manifiesto `qwencoin-circuits.json` que lo cubra, lo que impide verificar su contenido.
- Sin plantilla de chat upstream: la model card indica "Chat template: none upstream", lo que puede afectar al formato de conversacion en produccion.
- Riesgo de alucinacion: no hay datos especificos; al tratarse de un modelo de lenguaje, existe riesgo general de alucinacion, agravado por la falta de validacion del artefacto.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el estado experimental del repositorio desaconseja su uso en produccion sin validacion previa.
- Caveat para produccion: el repositorio se describe como "card revision (no weights changed)" en el commit de bake, y la construccion figura como "none: no conversion of this family has passed the gate". No debe tratarse como un modelo listo para desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3.5-9B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Radio del autor (enlace promocional de la model card): https://fullstacc.fun
- Resultados de busqueda web: no relevantes (corresponden a un juego de cartas llamado STACCS, sin relacion con el modelo).
