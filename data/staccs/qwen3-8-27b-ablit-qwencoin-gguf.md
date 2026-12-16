# staccs/Qwen3.8-27B-Ablit-Qwencoin-GGUF

## Resumen

`staccs/Qwen3.8-27B-Ablit-Qwencoin-GGUF` es un repositorio GGUF de terceros publicado por el usuario `staccs` que empaqueta una cuantizacion ternaria (PTQ1_0/TQ1_0) del modelo abliterado `huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF`, derivado a su vez de la base `Qwen/Qwen3.8-27B`. El archivo de pesos principal ocupa 6,16 GiB en un unico GGUF y declara una ventana de contexto de 262.144 tokens. El modelo base tiene 26.895.998.464 parametros segun los metadatos del Hub.

La particularidad del repositorio no reside en los pesos, sino en una capa de archivos auxiliares ("sidecar") que el autor denomina Qwencoin companion stack: safetensors con circuitos, matrices QWork/1, tablas precalculadas, plantilla de chat en Jinja y scripts de verificacion. La propia model card aclara de forma explicita que ninguno de esos archivos es leido por el forward pass de llama.cpp, y que el estado de la "bake" es abierto, con la fila `forward-reads-circuit` del gate en estado `fail`.

Su relevancia es, por tanto, acotada y de caracter experimental: sirve como ejemplo de cuantizacion ternaria agresiva de un modelo de ~27B para ejecucion en memoria reducida (6,16 GiB), pero las afirmaciones sobre circuitos embebidos en pesos no estan verificadas y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia `qwen35` en GGUF; `model_type: qwen3_5`, `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternaria PTQ1_0 / TQ1_0 (`Huihui-Qwen3.8-27B-abliterated-Ternary-Bonsai-PTQ1_0.gguf`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 6.608.603.616 bytes, 6,16 GiB) |

Datos adicionales del repositorio: tamano total del repo 9,6 GB (incluye sidecars de 529.619.912 y 2.510.318.232 bytes); pipeline `text-generation`; libreria `gguf`; creado y actualizado el 2026-12-16.

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.8 (`model_type: qwen3_5`), un transformer denso de ~27B parametros con soporte de contexto largo de 262.144 tokens. El checkpoint original ha sido sometido a un proceso de "abliteration" (eliminacion de mecanismos de rechazo) por parte de `huihui-ai`, sin uso de TransformerLens segun la model card, y posteriormente cuantizado a formato ternario mediante PTQ (post-training quantization) en la variante TQ1_0 de llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO: la model card del repositorio no documenta el entrenamiento del modelo base. Tampoco se detalla ninguna innovacion tecnica verificada en los pesos: los archivos sidecar (circuitos SHA-256, matrices QWork/1 INT16, tablas `aichat.fyi`, warrants Leanify/1) se describen como acompanantes que el forward pass de llama.cpp no lee, y el propio autor marca como fallida la fila `forward-reads-circuit` de su gate de verificacion. La carga del GGUF ternario funciona con soporte estandar TQ1_0 en llama.cpp (commit base `1f1e6cb26a478c772d8d1c1d456f62ecd1a3be6c`), sin necesidad de parche de base rotada.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con plantilla de chat embebida en el GGUF (y una plantilla alternativa `chat_template.jinja` como sidecar).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.8-27B, aunque no verificadas de forma independiente en esta cuantizacion ternaria.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones con historial amplio.
- Modo "abliterated": el modelo ha sido modificado para reducir rechazos, lo que cambia su comportamiento en peticiones sensibles.
- Tool calling: la model card menciona catalogos de herramientas y una plantilla de chat con soporte de herramientas como parte del stack sidecar; no se documenta verificacion del funcionamiento real de function calling en esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma verificada; las afirmaciones sobre circuitos en pesos estan marcadas como pendientes o fallidas en el gate del autor.
- Multilingue: limitado a ingles segun el campo `language` del repositorio.
- Vision y audio: no disponibles.

## Casos de uso

- Inferencia local en equipos con poca VRAM: con 6,16 GiB de pesos en cuantizacion ternaria, el modelo puede cargarse en GPUs consumer de 8-12 GB o en equipos con 24 GB o 36 GB de memoria unificada, lo que permite experimentar con un modelo de ~27B en hardware modesto.
- Procesamiento de documentos largos en ingles: la ventana de 262.144 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo extensas sin trocear el contexto.
- Evaluacion de cuantizacion ternaria: util como banco de pruebas para medir la degradacion de calidad de TQ1_0 frente a cuantizaciones de 4 y 8 bits en tareas de generacion y razonamiento.
- Investigacion sobre abliteration: permite estudiar el efecto de la eliminacion de rechazos de `huihui-ai` en un checkpoint cuantizado, comparando respuestas con el modelo base sin abliterar.
- Despliegue con llama.cpp y llama-server: el archivo carga con el soporte estandar TQ1_0, por lo que puede servirse mediante la API compatible de llama-server con la plantilla de chat embebida o la sidecar.
- Prototipado de pipelines conversacionales en ingles: generacion de respuestas, reescritura y clasificacion de texto en entornos de desarrollo donde el coste de GPU es limitado.
- Analisis de stacks sidecar: los archivos de circuitos, receipts e indices incluidos permiten a investigadores examinar el formato propuesto por el autor, aunque no afecten a la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,16 GiB de pesos en PTQ1_0 ternario; con overhead de contexto y KV cache, el consumo real sera superior, especialmente a 262.144 tokens de contexto.
- GPU recomendadas: el autor indica compatibilidad con equipos de 24 GB, 36 GB y 128 GB (Strix Halo). No se especifican modelos concretos como A100, H100 o RTX 4090.
- GPU consumer: cabe en tarjetas de 8 GB o mas en teoria por tamano de pesos; no hay datos verificados de latencia ni de consumo de KV cache a contexto largo.
- Opciones de despliegue: llama.cpp con soporte TQ1_0 (verificado en el commit base indicado); llama-server con `--chat-template-file chat_template.jinja` para usar la plantilla sidecar. TensorFold (ROCm, MLX, MPS) esta anunciado pero no operativo: los loaders estan en PRs abiertos y no se ha generado ningun token desde esos checkpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| `staccs/Qwen3.8-27B-Ablit-Qwencoin-GGUF` | ~27B | 262.144 | Ternaria PTQ1_0 (6,16 GiB) | Apache 2.0 | Experimental, gate con filas pendientes y fallidas |
| `huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF` | ~27B | no disponible en la informacion | GGUF (upstream) | no disponible en la informacion | Modelo base del que deriva este repo |
| `Qwen/Qwen3.8-27B` | ~27B | no disponible en la informacion | Pesos originales | no disponible en la informacion | Modelo base original |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Las afirmaciones sobre circuitos Qwencoin, Leanify/1, SHA-256 en pesos y QWork/1 en pesos no estan verificadas: el propio gate del autor marca `forward-reads-circuit` como `fail` y varias filas como `pending`.
- Los archivos sidecar no son leidos por el forward pass de llama.cpp; cualquier expectativa de comportamiento basada en ellos es infundada en esta revision.
- El modelo esta abliterado: se han eliminado mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado o danino y complica su uso en produccion sin filtros adicionales.
- Solo soporta ingles segun los metadatos; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad para esta cuantizacion ternaria; la cuantizacion a 1 bit ternario suele degradar el rendimiento en tareas de razonamiento y matematicas.
- La licencia Apache 2.0 del repositorio no necesariamente cubre los pesos derivados del modelo base; conviene revisar las condiciones de `Qwen/Qwen3.8-27B` antes de un uso comercial.
- El repositorio registra 0 descargas y 0 likes, y no hay evidencia de uso en produccion ni de validacion por terceros.
- El soporte en ROCm, MLX y MPS no esta disponible todavia; solo llama.cpp con TQ1_0 esta verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.8-27B-Ablit-Qwencoin-GGUF
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio hermano Qwencoin: https://huggingface.co/staccs/Qwen3.8-27B-Qwencoin
- Repositorio relacionado: https://huggingface.co/staccs/Loyal-6GB-Qwencoin-GGUF
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
