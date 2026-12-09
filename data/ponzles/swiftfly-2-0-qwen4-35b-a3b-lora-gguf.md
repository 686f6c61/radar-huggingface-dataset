# ponzles/Swiftfly-2.0-Qwen4-35B-A3B-LoRA-GGUF

## Resumen

Swiftfly-2.0-Qwen4-35B-A3B-LoRA-GGUF es una adaptacion mediante LoRA del modelo Qwen4-35B-A3B, publicada por el usuario ponzles en Hugging Face. El modelo se distribuye en formato GGUF cuantizado, pensado para su uso en llama.cpp y LM Studio, y esta orientado a generacion de texto con enfasis en razonamiento conciso. La model card lo etiqueta como un merge de Qwen4-35B-A3B y una version previa de Swiftfly (Safasfly/Swiftfly-2.0-Qwen4-35B-A3B).

El modelo base Qwen4-35B-A3B es una arquitectura MoE (mixture of experts) de la familia Qwen, segun los tags del repositorio, con un contexto nativo que la busqueda web asocia a 1 millon de tokens, aunque este dato no aparece confirmado en la model card del autor. La adaptacion Swiftfly anade un ajuste fino orientado a respuestas mas breves y directas, con etiquetas de razonamiento (etiquetas think) segun los tags "reasoning" y "concise".

La relevancia de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes, fue creado y actualizado el mismo dia (8 de diciembre de 2026) y el tamano del repo es de solo 0,1 GB, lo que sugiere que los pesos publicados no corresponden a un modelo de 35B completo sino probablemente a un adaptador LoRA o a una publicacion incompleta. El dato real de parametros en safetensors es de 84.664.320 (unos 84,7 millones), muy inferior a los 35B que sugiere el nombre. Esta discrepancia debe tenerse en cuenta antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) segun tags; transformer con adaptacion LoRA |
| Parametros totales | 84.664.320 en safetensors (segun dato real); el nombre indica 35B-A3B, discrepancia no aclarada |
| Parametros activos | 3B segun el sufijo A3B del nombre (no confirmado en model card) |
| Longitud de contexto | no disponible en la model card; la busqueda web menciona 1 millon de tokens para Qwen4-35B-A3B |
| Tipos de cuantizacion | GGUF (cuantizaciones no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 0,1 GB) |

## Arquitectura y entrenamiento

La model card no proporciona detalles tecnicos sobre la arquitectura interna ni sobre el proceso de entrenamiento. Los tags indican que se trata de una adaptacion LoRA sobre Qwen4-35B-A3B, con un merge con Safasfly/Swiftfly-2.0-Qwen4-35B-A3B. El modelo base Qwen4-35B-A3B es, segun los tags, una arquitectura MoE con 35B parametros totales y 3B activos, aunque esta informacion no se detalla en la documentacion del autor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card incluye principalmente estilos CSS y no contiene secciones tecnicas sustantivas. La busqueda web menciona que Qwen4-35B-A3B incorpora "Engram" y contexto nativo de 1 millon de tokens, pero estos datos corresponden al modelo base y no estan confirmados para esta adaptacion.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation.
- Razonamiento: los tags incluyen "reasoning", lo que sugiere soporte de modo de razonamiento con etiquetas think.
- Respuestas concisas: el tag "concise" indica un ajuste orientado a brevedad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (vision, audio): no disponible.
- Compatibilidad con llama.cpp y LM Studio: si, segun tags y formato GGUF.

## Casos de uso

- Inferencia local en equipos de gama consumer: al distribuirse en GGUF y con un repo de 0,1 GB, puede cargarse en llama.cpp o LM Studio para pruebas rapidas, aunque el tamano real de los pesos publicados no corresponde a un modelo de 35B.
- Prototipado de asistentes concisos: el ajuste "concise" lo hace adecuado para generar respuestas breves en interfaces de chat o resumentes.
- Evaluacion de adaptaciones LoRA: util para investigadores que quieran comparar el efecto del ajuste Swiftfly frente al modelo base Qwen4-35B-A3B.
- Experimentacion con razonamiento: los tags de reasoning permiten probar cadenas de razonamiento en tareas de logica o matematicas basicas, siempre que los pesos publicados sean funcionales.
- Despliegue en entornos con recursos limitados: el formato GGUF permite cuantizaciones agresivas para GPUs con poca VRAM, si bien el tamano real del artefacto (0,1 GB) sugiere que no es un modelo completo.
- Integracion en pipelines de generacion de texto: mediante la API de llama.cpp o LM Studio para tareas de generacion simple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo de 0,1 GB no permite estimar los requisitos de un modelo de 35B.
- GPU recomendadas: no disponible para esta adaptacion concreta. Para un modelo MoE de 35B-A3B en el modelo base, se requeririan GPUs de clase A100 o H100 para precision completa, y RTX 4090 para cuantizaciones GGUF, pero estos datos no estan confirmados para esta publicacion.
- Cabe en consumer GPU: no confirmado; depende de la cuantizacion y del tamano real de los pesos, que no coincide con el nombre del modelo.
- Opciones de despliegue: llama.cpp y LM Studio segun los tags; vLLM y TGI no estan confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swiftfly-2.0-Qwen4-35B-A3B-LoRA-GGUF | 84,7M en safetensors (nombre indica 35B-A3B) | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos (segun nombre) | 1M segun busqueda web | no disponible | Hugging Face |
| Safasfly/Swiftfly-2.0-Qwen4-35B-A3B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Discrepancia critica entre el nombre del modelo (35B-A3B) y los parametros reales en safetensors (84,7M), lo que sugiere que la publicacion puede estar incompleta o contener solo un adaptador.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia, sin evidencia de uso o validacion por la comunidad.
- La model card no contiene informacion tecnica sustantiva (solo estilos CSS), por lo que no se pueden verificar capacidades, entrenamiento ni rendimiento.
- Riesgo de alucinacion: no evaluado; sin benchmarks publicados no es posible estimar la fiabilidad.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto o idioma: no documentadas; los idiomas no estan declarados.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B, que no se detalla en la informacion disponible.
- Para produccion: no se recomienda su uso sin una validacion previa de que los pesos publicados son funcionales y corresponden al modelo anunciado.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Swiftfly-2.0-Qwen4-35B-A3B-LoRA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo previo Swiftfly: https://huggingface.co/Safasfly/Swiftfly-2.0-Qwen4-35B-A3B
- Discusion en r/LocalLLaMA sobre Qwen4-35B-A3B: http://go/v1/ASHDEVrWYDoOaxiSgAEy-5vqaCiTy79l4r5o9IlSgkGZOKqCDmNFktzvdoyx2jMT_Bo1fOQc2j1z_-FKnJo08xoUxu4y5tuGdPqMV2ae6wiXZa3JM_OdoTfsQBQ4t1DaDww0z2sLXvuDs6Xpce7UjO0Dy8cz7nDKtJHx_tdeYE49gaQSd2p2VfKXkxxB6D6Gy3iS8fOyhoNYkDOTiVAZtaJ3S8JkkIJQQgJmawx8mb5lnMg_JJZKTA2tJ9fkzPzXUOiu8zdJiHv4g81GL960qkIqnw8 (enlace de redireccion, no verificable)
