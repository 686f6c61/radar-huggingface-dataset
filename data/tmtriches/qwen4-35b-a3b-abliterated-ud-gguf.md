# TmTriches/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF derivada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario TmTriches (el datasheet interno referencia el identificador SC117). Se trata de una variante "abliterated": se han modificado quirurgicamente 78 proyecciones de escritura del flujo residual en las capas L8-L33 para eliminar el comportamiento de rechazo (refusal) del modelo original, manteniendo el resto de tensores byte-identicos a la version oficial de Unsloth.

El modelo base es un Mixture-of-Experts de 35B parametros totales con 3B activos por token, e incorpora componentes adicionales: un modulo de vision, prediction de n-gramas por capa (PLE) de 20.5B y Multi-Token Prediction (MTP). La cuantizacion emplea el esquema dinamico de Unsloth con imatrix oficial, preservando los tipos GGML por capa del modelo original.

Es relevante para investigadores en seguridad y red-teaming que necesitan un modelo sin rechazos para estudiar comportamientos, y para desarrolladores que quieran desplegar un MoE de 35B en hardware de consumo mediante llama.cpp. La licencia Apache-2.0 permite uso comercial, aunque la naturaleza abliterated implica consideraciones eticas y legales adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con vision, PLE por capa y MTP |
| Parametros totales | 35B (34.531.328 segun safetensors del repo) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | GGUF dinamico UD (9 tiers), tipos GGML por capa preservados |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: 35B parametros totales con 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo capacidad. Incorpora tres componentes adicionales: un modulo de vision (pipeline image-text-to-text), un mecanismo de Prediction de n-gramas por capa (PLE) de 20.5B parametros y Multi-Token Prediction (MTP), que permite decodificacion especulativa nativa para acelerar la generacion.

La variante abliterated aplica una tecnica de "tensor transplant": se identifican exactamente 78 proyecciones de escritura del flujo residual en las capas 8 a 33 (26 capas x 3 escritores) y se modifican desde pesos BF16 sin perdida, re-cuantizando despues con la imatrix oficial de Unsloth a los tipos GGML originales por capa. Los 834 tensores restantes de 912 permanecen byte-identicos al modelo oficial, con auditoria blake2b que reporta 0 errores y un delta de tamano de 0 bytes. El 2026-12-07 se sincronizaron los pesos MTP oficiales mediante injerto in-place de blk.40.* (30/30 coincidentes). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think) segun los tags del modelo.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al modulo de vision del modelo base.
- Generacion de codigo y matematicas (capacidad inferida del modelo base Qwen4; no verificada con benchmarks en la informacion disponible).
- Soporte de contexto largo (etiqueta long-context; longitud exacta no disponible).
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento sin rechazos (uncensored/abliterated): no aplica las politicas de refusal del modelo original.
- Compatible con llama.cpp para inferencia local.
- Decodificacion especulativa mediante MTP del modelo base.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo, al carecer de rechazos, permite a investigadores de seguridad generar y analizar contenido que el modelo original bloquearia, facilitando estudios de robustez y alineacion.
- Investigacion sobre abliteration: sirve como referencia para estudiar el efecto de modificar proyecciones del flujo residual en capas medias sobre el comportamiento del modelo, comparando con el original byte-identico en el resto de tensores.
- Despliegue local de un MoE de 35B: con cuantizaciones dinamicas GGUF y llama.cpp, permite ejecutar un modelo grande en hardware de consumo o estaciones de trabajo sin GPU de datacenter.
- Generacion de codigo en pipelines locales: la naturaleza GGUF y la compatibilidad con llama.cpp permiten integrarlo en flujos de desarrollo offline o con requisitos de privacidad.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite procesar capturas, diagramas o documentos escaneados junto con texto.
- Experimentacion con contexto largo: para tareas de resumen o analisis de documentos extensos, aunque la longitud exacta de contexto no esta documentada.
- Prototipado de agentes y automatizacion: el modelo base soporta razonamiento multi-paso y tool calling (segun capacidades tipicas de Qwen4; no verificado en esta ficha).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del tier de cuantizacion. El repo ocupa 272.4 GB en total (todos los tiers). El datasheet menciona una variante GSQ-RCO de 12-16 GB, lo que sugiere que los tiers mas agresivos caben en GPUs de consumo.
- GPU recomendadas: no disponible de forma explicita. Para los tiers de mayor calidad se requiere probablemente multiples GPUs o GPUs de datacenter (A100/H100); los tiers bajos podrian caber en RTX 4090 o similares.
- Cabe en consumer GPU: si, en los tiers de cuantizacion mas baja (segun la referencia a 12-16 GB de la variante GSQ-RCO).
- Opciones de despliegue: llama.cpp (principal, por formato GGUF); Ollama y otros frontends compatibles con GGUF.
- Latencia y throughput: no disponible. El modelo base incorpora MTP para decodificacion especulativa, lo que puede mejorar el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD (este) | 35B | 3B | no disponible | Apache-2.0 | GGUF |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B | 3B | no disponible | Apache-2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (original) | 35B | 3B | no disponible | Apache-2.0 | safetensors |

La diferencia principal frente al base y al original es la abliteration (sin rechazos) y la cuantizacion dinamica UD. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo: el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros. No es adecuado para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion inherente al modelo base; no hay datos de evaluacion especificos para esta variante.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado.
- La licencia Apache-2.0 permite uso comercial, pero el uso de un modelo abliterated puede conllevar responsabilidad legal segun la jurisdiccion y el caso de uso.
- El proceso de abliteration puede degradar capacidades del modelo original; no se han publicado evaluaciones que cuantifiquen esta degradacion.
- Longitud de contexto no documentada; no asumir valores concretos sin verificar.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia: no hay evidencia de uso en produccion ni validacion comunitaria.
- La sincronizacion MTP y las auditorias blake2b son afirmaciones del autor; no verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/TmTriches/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
