# Rawhide256/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF de la familia Qwen4, derivada del modelo base Qwen/Qwen4-35B-A3B mediante un proceso de abliteracion (eliminacion de direcciones de rechazo en el espacio de activaciones) y posterior re-cuantizacion dinamica con la herramienta de Unsloth. Lo publica el usuario Rawhide256 bajo licencia Apache-2.0. El modelo conserva la arquitectura MoE del original (35B parametros totales, 3B activos por token) e incorpora vision y decodificacion especulativa multi-token (MTP).

La particularidad tecnica de esta ficha es que solo 78 de las 912 proyecciones de escritura del flujo residual (capas L8-L33) han sido modificadas durante la abliteracion; el resto de tensores permanece byte-identico al modelo oficial de Unsloth. El autor documenta una auditoria blake2b y una sincronizacion de pesos MTP fechada el 7 de diciembre de 2026. El repositorio ocupa 272,4 GB e incluye 9 niveles de cuantizacion.

Es relevante para equipos que necesitan un modelo sin filtros de rechazo para tareas de red-teaming, evaluacion de seguridad o generacion creativa sin restricciones, manteniendo el rendimiento del MoE original y la compatibilidad con llama.cpp. La licencia Apache-2.0 permite uso comercial, aunque la naturaleza "uncensored" exige controles adicionales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision y MTP (multi-token prediction) |
| Parametros totales | 35B (34.531.328 segun safetensors del base) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible (tag long-context, sin cifra) |
| Tipos de cuantizacion | GGUF dinamica Unsloth, 9 niveles (UD) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, al que se anaden 20,5B de parametros por capa de n-gram PLE (probabilistic lookup embedding), vision y prediccion multi-token. La variante abliterated se genera mediante un transplante de tensores directo sobre BF16 sin perdida: se identifican 78 proyecciones de escritura del flujo residual en las capas L8-L33 (26 capas x 3 escritores) y se modifican para eliminar la direccion de rechazo, re-cuantizando despues con la imatrix oficial de Unsloth para restaurar los tipos GGML originales por capa.

El autor documenta que los 834 tensores restantes (de 912) permanecen byte-identicos al modelo oficial, con delta de tamano de 0 bytes y auditoria blake2b sin errores. El 7 de diciembre de 2026 se sincronizaron los pesos MTP oficiales mediante injerto en `blk.40.*` (30/30 coincidentes). No se detalla la composicion del dataset de entrenamiento original ni si hubo RLHF/DPO; esa informacion corresponde a la model card del modelo base, no incluida en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think) segun los tags del modelo.
- Generacion de codigo e integracion con herramientas mediante tool calling.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Soporte de agentes y razonamiento encadenado.
- Multilingue limitado a ingles y chino.
- Sin filtros de rechazo (abliterated/uncensored) para contenido sensible.
- Decodificacion especulativa MTP para acelerar inferencia.
- Contexto largo (tag long-context, sin cifra publicada).

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas que el base rechazaria, util para construir conjuntos de pruebas adversarios y validar clasificadores de contenido antes de desplegarlos.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con temas sensibles donde el modelo base aplicaria filtros, manteniendo coherencia en contextos largos.
- Investigacion sobre alineacion: comparar las respuestas del modelo abliterated con las del base para estudiar que comportamientos dependen de las direcciones de rechazo eliminadas en L8-L33.
- Atencion al cliente en ingles o chino: conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos, con la salvedad de que la ausencia de filtros exige moderacion externa.
- Generacion de codigo en pipelines: integracion via llama.cpp en herramientas de CI/CD para autocompletado y revision, aprovechando el bajo coste de los 3B parametros activos.
- Procesamiento de documentos con imagen: extraccion y resumen de informacion de capturas o PDFs escaneados gracias a la capacidad image-text-to-text.
- Despliegue en hardware consumer: las cuantizaciones UD permiten ejecutar el modelo en equipos con VRAM limitada, util para prototipado local sin GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del nivel UD elegido; el repo completo ocupa 272,4 GB, por lo que las cuantizaciones de 4-5 bits rondarian 20-25 GB y las de 2-3 bits podrian bajar a 12-16 GB (el autor enlaza una variante GSQ-RCO de 12-16 GB).
- GPU recomendadas: A100 80GB o H100 para BF16/F16; RTX 4090 (24 GB) para cuantizaciones de 4 bits; GPUs con 12-16 GB para los niveles mas agresivos.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y tarjetas de 12-16 GB con los niveles UD bajos.
- Despliegue: llama.cpp y Ollama (formato GGUF); vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD (este) | 35B | 3B | no disponible | Apache-2.0 | GGUF |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B | 3B | no disponible | Apache-2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (original) | 35B | 3B | no disponible | Apache-2.0 | safetensors |

La diferencia principal frente al base y al original es la abliteracion de 78 tensores y la re-cuantizacion dinamica; el resto de pesos es identico. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- La abliteracion elimina filtros de rechazo: el modelo puede generar contenido danino, ilegal o sesgado sin advertencia; requiere moderacion externa en produccion.
- Riesgo de alucinacion propio de los modelos generativos, no mitigado por el proceso de abliteracion.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no se especifica en la informacion disponible.
- Solo se distribuye en GGUF; no hay pesos safetensors en este repositorio.
- La licencia Apache-2.0 permite uso comercial, pero el despliegue de un modelo sin filtros puede incumplir politicas de plataformas o normativa sectorial.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha; no hay validacion comunitaria del proceso de abliteracion.
- La sincronizacion MTP y la auditoria blake2b las declara el autor; no hay verificacion independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Rawhide256/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
