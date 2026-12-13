# staccs/Qwen3.5-9B-Qwencoin

## Resumen

Qwen3.5-9B-Qwencoin es un repositorio publicado por el usuario staccs que se presenta como un "open bake" (un proceso de cuantizacion y modificacion de pesos) sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo entrenado desde cero, sino de una publicacion derivada que incluye pesos en cuantizacion Q4_K_M para llama.cpp y safetensors en bfloat16, con un total de 9.653.104.368 parametros segun los metadatos de safetensors.

El elemento mas relevante es que la propia model card declara el bake como "OPEN" y retira explicitamente las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 integrados en los pesos. La tabla de comprobacion (gate) del repositorio marca como fallidos los apartados de carga estandar y de lectura del circuito por el forward pass, y deja pendientes las pruebas de identidad del modelo base y de conformidad. En otras palabras, el autor reconoce que no hay evidencia de que los pesos modificados ejecuten los circuitos que el nombre del repositorio sugiere.

Por tanto, esta ficha debe leerse como la de un artefacto experimental y no verificado, no como la de un modelo listo para produccion. La arquitectura declarada es la familia Qwen3_5ForConditionalGeneration (model_type qwen3_5), con pipeline image-text-to-text, licencia apache-2.0 heredada del modelo base y compatibilidad con llama.cpp en compilaciones HIP, Vulkan y Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (model_type: qwen3_5), transformer multimodal con capas de atencion lineal tipo Gated DeltaNet y SwiGLU |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,38 GiB de pesos, 5,63 GiB totales); safetensors en bfloat16 (17,98 GiB en 4 archivos) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (terminos upstream de Qwen/Qwen3.5-9B preservados) |
| Formato de pesos | safetensors (bfloat16) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo base declarado es Qwen/Qwen3.5-9B, de la familia Qwen3_5ForConditionalGeneration, que segun la model card combina un host Gated DeltaNet + SwiGLU con capas adicionales de atencion lineal. El pipeline es image-text-to-text, lo que implica capacidad multimodal de entrada (imagen y texto). El repositorio derivado no aporta datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; toda esa informacion pertenece al modelo base y no se detalla aqui.

El trabajo de staccs consiste en un "bake": una construccion que, segun la model card, deberia anadir tensores de circuito (sha256, qwork, leanify) sobre los pesos base sin renombrar, redimensionar ni reescalar los tensores originales. Sin embargo, la propia tabla de gate indica que la construccion no ha producido tensores ejecutables ("a construction that produced no tensors is not a bake") y que no existe manifiesto `qwencoin-circuits.json` que cubra el archivo `model-qwencoin-circuits.safetensors` incluido en el repo. La model card tambien senala que el config declara Qwen3_5ForConditionalGeneration mientras la receta nombra Qwen3_5ForCausalLM, lo que provoca el fallo de la fila `stock-loader`. No hay evidencia de innovaciones tecnicas verificadas (decodificacion especulativa, atencion lineal efectiva, etc.) mas alla de la arquitectura heredada del base.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.5-9B.
- Entrada multimodal imagen-texto segun el pipeline declarado (image-text-to-text).
- Soporte de tool calling mediante la sintaxis nativa de la familia (`qwen_hermes`/`qwen35_xml`), segun la seccion `tool-slot` de la model card; el autor indica que las llamadas sha256(hex) y leanify(fragment) deberian emitirse en ese slot, pero no esta verificado.
- Razonamiento multi-paso y uso como agente: no confirmado en los pesos de este commit; la model card lo plantea como objetivo del bake, no como capacidad demostrada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible.
- Capacidades de circuito (sha256, qwork, leanify): declaradas como pendientes y no verificadas; la fila `forward-reads-circuit` figura como fail.

## Casos de uso

- Evaluacion de artefactos de cuantizacion: usar el GGUF Q4_K_M (5,63 GiB totales) para probar el pipeline de llama.cpp en hardware de 24 GB o 36 GB y comparar la salida con el base en bfloat16; util para validar que la cuantizacion no degrada tareas de texto e imagen.
- Despliegue en equipos con memoria limitada: el tamano Q4_K_M permite ejecutar el modelo en una GPU consumer de 24 GB o en un equipo Strix Halo de 128 GB, lo que facilita prototipos locales de asistentes multimodales.
- Investigacion sobre "bakes" y modificacion de pesos: el repositorio documenta un proceso de construccion fallido con una tabla de gate explicita, lo que lo convierte en un caso de estudio sobre verificacion de artefactos y trazabilidad de commits.
- Pruebas de compatibilidad de tool calling: si se confirma la sintaxis qwen_hermes/qwen35_xml en el base, el modelo puede integrarse en pipelines que requieran function calling estructurado, aunque en este commit no esta verificado.
- Analisis de riesgos de supply chain de modelos: util para equipos que evaluan repositorios derivados antes de adoptarlos, ya que la model card expone explicitamente las afirmaciones retiradas y los fallos de conformidad.
- Benchmarking de cargadores alternativos: la model card menciona TensorFold (ROCm, MLX, MPS) con PRs abiertos; el repositorio sirve para probar la carga de la familia qwen3_5 en esos backends cuando los PRs se fusionen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,63 GiB totales con Q4_K_M; alrededor de 18 GiB con safetensors en bfloat16 (sin contar overhead de activaciones y KV cache).
- GPU recomendadas: segun la model card, el Q4_K_M cabe en 24 GB y en 36 GB; tambien en Strix Halo de 128 GB. Para bfloat16 se requiere al menos una GPU de 24 GB con margen o una A100/H100 para contexto largo.
- Cabe en GPU consumer: si, con Q4_K_M en tarjetas de 24 GB (por ejemplo, RTX 4090) y en equipos con memoria unificada de 36 GB o mas.
- Opciones de despliegue: llama.cpp en compilaciones HIP, Vulkan y Metal; el runtime de indice de flota usa llama.cpp estandar con arch qwen35. TensorFold (ROCm, MLX, MPS) esta en PRs abiertos y, segun el autor, ningun checkpoint ha generado tokens aun con esos cargadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/Qwen3.5-9B-Qwencoin | 9.653.104.368 | no disponible | apache-2.0 | Hugging Face, 1495 descargas | Bake no verificado; gate con fallos |
| Qwen/Qwen3.5-9B (base) | no disponible en esta ficha | no disponible | apache-2.0 | Hugging Face (modelo oficial) | Modelo base oficial; referencia para comparar |
| Alternativas de 9B multimodales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El bake esta declarado como "OPEN" y las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos han sido retiradas por el propio autor para este commit.
- La fila `stock-loader` del gate falla: el config declara Qwen3_5ForConditionalGeneration y la receta nombra Qwen3_5ForCausalLM, lo que puede impedir la carga estandar.
- La fila `forward-reads-circuit` falla: no hay weight map en el checkpoint preparado y la construccion no produjo tensores ejecutables.
- Las pruebas de identidad del base, conformidad SHA-256, conformidad Leanify y conformidad Node estan pendientes; no hay evidencia de que los circuitos funcionen.
- No hay `qwencoin-circuits.json` que cubra el archivo `model-qwencoin-circuits.safetensors` incluido en el repo.
- No se han publicado datos de sesgos, alucinacion ni limitaciones de idioma para este artefacto; se heredan los del base Qwen3.5-9B, no documentados aqui.
- Licencia apache-2.0 heredada; se preservan los terminos y restricciones de uso aceptable del modelo upstream, pero no se detallan en la informacion disponible.
- Para produccion: no recomendado sin una verificacion independiente del forward pass y de la conformidad de los circuitos; el propio autor indica que "a card does not make a bake; the forward pass does".

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.5-9B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Commit upstream: c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Commit del bake: 2d039e55e8172f48bff44e53a1847ed3a973809b0549e44de1def9becf0e2388
