# staccs/Qwen4-35B-A3B-abliterated-UD-GGUF-Qwencoin

## Resumen

`staccs/Qwen4-35B-A3B-abliterated-UD-GGUF-Qwencoin` es un repositorio de cuantizaciones GGUF publicado por el usuario staccs a partir del modelo base `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`, una variante "abliterated" (con los mecanismos de rechazo suprimidos) de la familia Qwen4 en configuracion MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. El repositorio se distribuye bajo licencia Apache 2.0 y esta orientado a ejecucion local con llama.cpp en GPUs de consumo y estaciones con memoria unificada.

La model card es inusualmente explicita sobre el estado del artefacto: se declara como "open bake", es decir, un trabajo en curso en el que la supuesta mejora propietaria ("Qwencoin") no esta demostrada en los pesos. La tabla de compuertas (gate) del propio autor marca como fallido el paso `forward-reads-circuit` y como pendientes la mayoria de las verificaciones de integridad, conformance y trazas. El repositorio incluye ademas un fichero `model-qwencoin-circuits.safetensors` sin manifiesto asociado que ningun loader lee.

Por tanto, lo que un desarrollador obtiene realmente al descargar este repo es un conjunto de pesos GGUF cuantizados de un modelo Qwen4 MoE abliterated, no una version "mejorada" con circuitos ejecutables. Es relevante ahora porque Qwen4 ha incorporado soporte nativo en llama.cpp a partir de la build b12971 (PR #33626), lo que permite ejecutar la familia en HIP, Vulkan y Metal, y porque las cuantizaciones dinamicas UD de Unsloth reducen el peso a rangos de 22,8 a 58,0 GiB, haciendo viable el modelo en hardware de 36 GB o en un Strix Halo de 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), clase `Qwen4ExpForCausalLM` (`model_type: qwen4exp`) |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible (la etiqueta `long-context` aparece en los tags, sin cifra) |
| Tipos de cuantizacion | UD-IQ2_XS, UD-Q2_K_XL, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q8_K_XL |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria: gguf / llama.cpp) |
| Tamano del repo | 238,4 GB |
| Pipeline | image-text-to-text (multimodal, segun metadatos) |
| Modelo base | SC117/Qwen4-35B-A3B-abliterated-UD-GGUF |

## Arquitectura y entrenamiento

La familia declarada es `Qwen4ExpForCausalLM` con `model_type: qwen4exp`, una arquitectura de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que en inferencia se traduce en un coste computacional cercano al de un modelo denso de 3B pero con la capacidad de un modelo de 35B. El pipeline declarado es `image-text-to-text`, lo que sugiere soporte multimodal de entrada (imagen y texto), aunque la model card no detalla el codificador visual ni la resolucion de imagen admitida.

El modelo base ha sido sometido a un proceso de "abliteration" por parte de SC117, una tecnica de edicion de pesos que proyecta fuera las direcciones de activacion asociadas al rechazo, eliminando o reduciendo los filtros de seguridad aprendidos durante el ajuste por preferencias. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo original uso RLHF, DPO u otra forma de alineamiento. Tampoco hay datos sobre innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

El repositorio de staccs anade sobre ese base un supuesto "circuit" (Qwencoin, con componentes SHA-256, QWork/1 y Leanify/1) que, segun la propia tabla de compuertas del autor, no esta verificado: el paso `forward-reads-circuit` figura como `fail` porque el checkpoint preparado no tiene mapa de pesos, y el fichero `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto. La construccion declarada es "none: no conversion of this family has passed the gate", y el modo del commit es `card revision (no weights changed)`. No hay plantilla de chat upstream detectada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y modo de pensamiento (la etiqueta `reasoning` aparece en los tags; la model card no detalla el formato de las etiquetas think).
- Procesamiento de imagen y texto combinados (`image-text-to-text`), segun los metadatos del pipeline.
- Contexto largo (etiqueta `long-context`, sin longitud concreta publicada).
- Uso en tareas de red-teaming y evaluacion de seguridad, por su condicion de modelo abliterated.
- Soporte de tool calling: la model card indica explicitamente que "no native tool slot detected upstream" y "no chat template upstream", por lo que no hay slot nativo de herramientas ni plantilla de chat en el modelo base.
- Capacidades de agente multi-paso: no disponible; no hay evidencia en la informacion proporcionada de soporte de agentes ni de razonamiento multi-paso estructurado.
- No se documentan capacidades de audio ni de generacion de imagen.

## Casos de uso

- **Red-teaming y evaluacion de seguridad de LLM**: el modelo es util como generador de respuestas sin filtros para probar la robustez de clasificadores de contenido, guardrails y sistemas de moderacion. Su condicion abliterated permite generar prompts adversarios y respuestas que un modelo alineado rechazaria, lo que acelera la construccion de conjuntos de prueba para evaluar defensas.
- **Generacion de codigo y analisis tecnico en local**: con 3B parametros activos y cuantizaciones de 22,8 a 33,9 GiB, el modelo puede ejecutarse en una estacion de 36 GB y servir como asistente de codigo en entornos sin conexion, donde no se puede enviar codigo propietario a una API externa.
- **Procesamiento de documentos con imagen y texto**: el pipeline `image-text-to-text` permite extraer informacion de capturas, diagramas y documentos escaneados acompanados de instrucciones en texto, integrable en un pipeline de digitalizacion local con llama.cpp.
- **Atencion al cliente multilingue en ingles y chino**: el soporte de en y zh cubre conversaciones multi-turno en esos dos idiomas, aunque la ausencia de plantilla de chat upstream obliga a definir una plantilla propia en el servidor de inferencia antes de exponerlo a usuarios finales.
- **Investigacion sobre edicion de pesos y abliteration**: el repo sirve como material de estudio para comparar el comportamiento de un modelo antes y despues de la supresion de direcciones de rechazo, y para medir el impacto en benchmarks de seguridad y utilidad.
- **Prototipado de agentes con contexto largo en hardware de consumo**: en un Strix Halo de 128 GB se pueden cargar las cuantizaciones Q5_K_XL (40,2 GiB) o Q8_K_XL (58,0 GiB) y mantener sesiones largas con la etiqueta `long-context`, aunque la longitud exacta no esta publicada y debe medirse empiricamente.
- **Despliegue en flotas heterogeneas con llama.cpp**: al soportar HIP, Vulkan y Metal desde la build b12971, el mismo GGUF puede servirse en GPUs AMD, Intel y Apple Silicon, lo que simplifica la distribucion en entornos mixtos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, y la tabla de compuertas del autor no reporta metricas de calidad sino estados de verificacion del proceso de construccion.

## Requisitos de hardware

- **VRAM estimada por cuantizacion** (pesos / total segun la model card):
  - UD-IQ2_XS: 22,79 / 22,95 GiB
  - UD-Q2_K_XL: 25,78 / 25,94 GiB
  - UD-Q3_K_XL: 28,76 / 28,92 GiB
  - UD-IQ4_XS: 29,84 / 29,99 GiB
  - UD-Q4_K_M: 32,77 / 32,92 GiB
  - UD-Q4_K_XL: 33,75 / 33,91 GiB
  - UD-Q5_K_XL: 40,23 / 40,39 GiB
  - UD-Q8_K_XL: 58,01 / 58,17 GiB
- **Compatibilidad con GPU de 24 GB**: ninguna cuantizacion cabe; la tabla del autor marca "no" para 24 GB en todas las filas.
- **Compatibilidad con GPU de 36 GB**: caben desde UD-IQ2_XS hasta UD-Q4_K_XL; no caben Q5_K_XL ni Q8_K_XL.
- **Strix Halo de 128 GB**: caben todas las cuantizaciones, incluida Q8_K_XL.
- **GPU recomendadas**: no disponible; la model card no nombra modelos concretos (A100, H100, RTX 4090). Por tamano, una RTX 4090 de 24 GB no es suficiente para ninguna variante, mientras que una GPU profesional de 40-48 GB o un sistema con memoria unificada de 128 GB si lo son.
- **Opciones de despliegue**: llama.cpp (build >= b12971, PR #33626, con soporte nativo de qwen4) en compilaciones HIP, Vulkan y Metal. TensorFold para ROCm, MLX y MPS esta en PRs abiertos (#4, #5, #6) y, segun el autor, todavia no ha generado ningun token desde ningun checkpoint.
- **Latencia y throughput**: no disponible; no se publican mediciones. Con 3B parametros activos por token, el coste por token deberia aproximarse al de un modelo denso de 3B, pero es una inferencia no verificada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de sus alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-abliterated-UD-GGUF-Qwencoin | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | GGUF | Abliterated; "open bake" sin circuitos verificados; solo en y zh |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B / 3B (no verificado) | no disponible | no disponible | GGUF | Modelo base del anterior; abliterated por SC117 |
| Qwen4-35B-A3B (familia original) | 35B / 3B (no verificado) | no disponible | no disponible | no disponible | Version sin abliterar; no se dispone de ficha en la informacion |

Como alternativas de la misma categoria (MoE de ~30-40B con cuantizaciones GGUF para ejecucion local) cabria considerar otros modelos de la familia Qwen y modelos MoE abiertos comparables, pero no se han proporcionado datos de ninguno de ellos en esta busqueda, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- **Estado del artefacto no verificado**: la propia model card declara `forward-reads-circuit: fail` y la mayoria de compuertas como `pending`. El commit actual es una revision de tarjeta sin cambios en los pesos (`card revision (no weights changed)`), y la construccion declarada es "none". No debe asumirse que el repositorio contenga las mejoras prometidas por el nombre "Qwencoin".
- **Fichero huerfano**: el repo incluye `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra; ningun loader de llama.cpp lo lee, por lo que ocupa espacio sin efecto funcional.
- **Sin plantilla de chat ni slot de herramientas**: la model card indica "no chat template upstream" y "no native tool slot detected upstream". Cualquier despliegue conversacional requerira definir una plantilla propia y no habra function calling nativo.
- **Abliteration y seguridad**: al haberse suprimido las direcciones de rechazo, el modelo puede producir contenido danino, instrucciones peligrosas o texto ofensivo sin filtros. No es apto para exposicion directa a usuarios finales sin una capa de moderacion externa.
- **Sesgos**: no se documentan sesgos especificos, pero al derivar de un modelo entrenado principalmente en ingles y chino, el rendimiento en otros idiomas sera degradado y los sesgos culturales de esos corpus estaran presentes.
- **Idiomas**: solo en y zh; no hay soporte declarado de castellano.
- **Riesgo de alucinacion**: no cuantificado; al no haber benchmarks publicados no se puede estimar su fiabilidad en tareas factuales o matematicas.
- **Contexto**: la etiqueta `long-context` no viene acompanada de una cifra, por lo que la ventana real debe medirse antes de disenar aplicaciones que dependan de ella.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteration pueden arrastrar obligaciones adicionales no detalladas; conviene revisar la ficha de SC117 antes de un despliegue comercial.
- **Hardware**: ninguna cuantizacion cabe en 24 GB de VRAM; el minimo practico es 36 GB o memoria unificada de 128 GB para las variantes de mayor calidad.
- **Soporte de runtime**: TensorFold (ROCm, MLX, MPS) esta en PRs abiertos y no ha generado tokens; solo llama.cpp >= b12971 esta operativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-abliterated-UD-GGUF-Qwencoin
- Modelo base: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- PR de llama.cpp con soporte nativo de qwen4 (referencia PR #33626, build >= b12971): no disponible como URL directa en la informacion proporcionada
- TensorFold PR #4: https://github.com/staccDOTsol/TensorFold/pull/4
- TensorFold PR #5: https://github.com/staccDOTsol/TensorFold/pull/5
- TensorFold PR #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Radio del autor (enlace promocional de la model card): https://fullstacc.fun
- Reproductor embebido: https://fullstacc.fun/embed
- Stream: https://fullstacc.fun/stream
