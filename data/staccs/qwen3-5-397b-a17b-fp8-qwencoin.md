# staccs/Qwen3.5-397B-A17B-FP8-Qwencoin

## Resumen

staccs/Qwen3.5-397B-A17B-FP8-Qwencoin es un repositorio derivado del modelo Qwen/Qwen3.5-397B-A17B-FP8, publicado por el usuario staccs. Se trata de una revision de la model card (card revision) sobre el checkpoint cuantizado en FP8 (E4M3) del modelo base, con 403.397.928.944 parametros totales segun los safetensors y un tamano de repositorio de 411,8 GB distribuido en 94 ficheros. La arquitectura declarada es qwen3_5_moe, correspondiente a la familia Qwen3_5MoeForConditionalGeneration, y el pipeline es image-text-to-text, lo que indica capacidades multimodales de entrada imagen-texto.

El autor presenta el repositorio como un "open bake" experimental: un intento de incorporar circuitos ejecutables (sha256, qwork, leanify) en los pesos del modelo. La propia model card reconoce que el estado del bake es abierto y que la compuerta de validacion no esta superada: la fila forward-reads-circuit figura como fail, y el resto de filas de conformidad (sha256-trace, leanify-trace, node-invariant, stock-loader, base-identity) estan pendientes. Es decir, no hay evidencia de que los tensores de circuito se ejecuten en el forward pass del modelo.

Por tanto, este repositorio debe evaluarse como una variante cuantizada en FP8 del modelo Qwen3.5-397B-A17B, sin garantias de que las modificaciones experimentales del autor esten operativas. La licencia es apache-2.0, heredada del modelo base, y el formato de pesos es safetensors en FP8. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe, clase Qwen3_5MoeForConditionalGeneration) |
| Parametros totales | 403.397.928.944 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP8), 378,3 GiB en 94 ficheros |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), identificado por el model_type qwen3_5_moe y la clase Qwen3_5MoeForConditionalGeneration de la libreria transformers. El pipeline image-text-to-text confirma que el modelo acepta entradas multimodales de imagen y texto. El checkpoint es una cuantizacion FP8 (E4M3) del modelo Qwen3.5-397B-A17B, con pesos almacenados en 94 ficheros safetensors que suman 378,3 GiB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card del repositorio derivado no los detalla. El autor indica que la construccion de circuitos no ha pasado la compuerta de validacion: no hay conversion de esta familia que haya superado el gate, no existe manifiesto qwencoin-circuits.json y el fichero model-qwencoin-circuits.safetensors no esta cubierto por ningun manifiesto. La fila forward-reads-circuit falla porque el checkpoint preparado no tiene mapa de pesos. El autor tambien senala que la cuantizacion de tensores de circuito en potencias de dos y enteros rompe la exactitud de bits, por lo que recomienda mantenerlos sin cuantizar.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el tag conversational.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Razonamiento y generacion de codigo, capacidades heredadas del modelo base Qwen3.5-397B-A17B (no verificadas en este repositorio).
- Soporte de tool calling segun la sintaxis nativa qwen_hermes/qwen35_xml descrita por el autor, con el formato `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`.
- Capacidades de agente y razonamiento multi-paso, heredadas del modelo base (no verificadas).
- Capacidades multilingues: no disponible.
- Modo thinking: la model card no lo menciona de forma explicita para este repositorio; no disponible.
- Circuitos experimentales (sha256, qwork, leanify): declarados pero no operativos; la compuerta de validacion no esta superada.

## Casos de uso

- Evaluacion de modelos multimodales a gran escala: el modelo acepta entradas de imagen y texto, lo que permite probar pipelines de vision-lenguaje en entornos de investigacion con GPUs de gran memoria, aunque el tamano de 378,3 GiB en FP8 exige hardware de centro de datos.
- Generacion de codigo asistida: al heredar las capacidades del modelo base Qwen3.5, puede integrarse en asistentes de programacion y revision de codigo, siempre que se valide su comportamiento real en este checkpoint.
- Investigacion sobre cuantizacion FP8: el repositorio sirve como referencia para estudiar el comportamiento de un MoE de mas de 400.000 millones de parametros cuantizado en E4M3 y comparar con el checkpoint original.
- Experimentacion con tool calling: el autor documenta la sintaxis nativa de llamadas a herramientas, lo que permite probar integraciones de agentes que emitan llamadas estructuradas.
- Analisis de reproducibilidad de "bakes" experimentales: el repositorio incluye una lista de trabajo y una compuerta de validacion que puede usarse como caso de estudio de metodologia de publicacion de modificaciones de pesos.
- Despliegue en vLLM o transformers para inferencia multimodal: el autor indica que el modelo funciona en transformers y vLLM con safetensors, sin GGUF cuantizado en el repositorio.
- Fine-tuning o destilacion sobre el checkpoint FP8: utilizable como punto de partida para adaptaciones, aunque el tamano limita el ajuste a infraestructuras con multiples GPUs de 80 GB o superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 378,5 GiB en FP8, segun la tabla del autor (378,3 GiB de pesos mas overhead).
- No cabe en GPUs de 24 GB ni de 36 GB, segun la propia tabla del autor.
- No cabe en un sistema de 128 GB de memoria unificada (Strix Halo), segun la tabla del autor.
- GPU recomendadas: se requiere un conjunto de GPUs de centro de datos (por ejemplo, multiples A100/H100 de 80 GB) para alojar los 378,5 GiB; el numero exacto de GPUs no esta especificado en la informacion disponible.
- Opciones de despliegue: transformers y vLLM con safetensors. No hay GGUF cuantizado en el repositorio. Los loaders para TensorFold (ROCm, MLX, MPS) estan en pull requests abiertos y, segun el autor, aun no se ha generado ningun token desde ningun checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen3.5-397B-A17B-FP8-Qwencoin | 403.397.928.944 | no disponible | apache-2.0 | safetensors FP8 | Hugging Face, 146 descargas |
| Qwen/Qwen3.5-397B-A17B-FP8 (base) | no disponible | no disponible | no disponible | safetensors FP8 | Hugging Face |
| Qwen/Qwen3.5-397B-A17B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo base y a su version sin cuantizar, ya que no se dispone de datos de benchmarks ni de especificaciones completas de alternativas en la informacion proporcionada. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El estado del bake es abierto: la compuerta de validacion no esta superada y la fila forward-reads-circuit figura como fail. No hay evidencia de que los circuitos experimentales (sha256, qwork, leanify) se ejecuten en el forward pass.
- El autor retira explicitamente las afirmaciones previas sobre circuitos en los pesos; la model card actual no garantiza ninguna funcionalidad adicional sobre el modelo base.
- No hay manifiesto qwencoin-circuits.json y el fichero model-qwencoin-circuits.safetensors no esta cubierto por ningun manifiesto, lo que impide verificar su contenido.
- La cuantizacion FP8 puede romper la exactitud de bits de los tensores de circuito, segun advierte el propio autor.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion especifico, limitaciones de contexto o idioma para este repositorio.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-397B-A17B, no disponible en la informacion proporcionada.
- El repositorio tiene 0 likes y 146 descargas, lo que sugiere una validacion comunitaria muy limitada.
- El autor advierte que no es un modelo que encuentre demostraciones que no pudiera ya proponer, no es un verificador de ingles, no es un procedimiento de decision sobre axiomas, no es Mathlib ni tacticas compiladas en pesos, y no es Solana, custodia, consenso ni una nueva cadena.
- El chat template no esta disponible upstream, segun la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.5-397B-A17B-FP8-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Pull request TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- Pull request TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- Pull request TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
