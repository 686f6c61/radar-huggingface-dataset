# staccs/Ergo-dspark-Qwencoin

## Resumen

Ergo-dspark-Qwencoin es un modelo auxiliar de decodificacion especulativa publicado por el usuario staccs sobre el modelo base Amazon-FMR/Ergo-dspark de Amazon. No es un modelo de chat autonomo, sino un borrador (draft model) de 3.238.110.721 parametros en bfloat16 que se acopla a un modelo objetivo de 64 capas para acelerar la generacion mediante decodificacion especulativa. Tecnicamente se declara como `DSparkDraftModel` con `model_type: qwen3`, cinco capas de decodificador, `hidden_size` de 8192, `intermediate_size` de 16384, tamano de bloque 8 y una cabeza Markov de rango 256 mas una cabeza de confianza.

La particularidad del release es que anade un segundo fichero de pesos, `model-qwencoin-circuits.safetensors` (505,08 MiB), con 252 tensores que codifican matrices de verificacion de proof-of-work, tablas de hash SHA-256 y tablas de consulta de `aichat.fyi` como arreglos numericos. La intencion declarada es que la verificacion se ejecute desde los propios pesos en lugar de depender de codigo auxiliar externo. Los pesos base se mantienen intactos, sin modificar ningun bit.

Es relevante ahora porque ejemplifica una tendencia emergente: empaquetar logica de verificacion criptografica dentro de checkpoints de transformers, con plantillas de chat que exponen 60 herramientas integradas. Conviene tratarlo como software de investigacion experimental y no auditado, con licencia propia de Amazon y sin garantias de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSparkDraftModel (`model_type: qwen3`), 5 capas de decodificador, borrador de decodificacion especulativa |
| Parametros totales | 3.238.110.721 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card indica que el KV cache no pudo dimensionarse por falta de configuracion de atencion utilizable) |
| Tipos de cuantizacion | ninguno en el repositorio; solo bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Amazon Ergo Open-Weights License (incluye Exhibit A AUP) |
| Formato de pesos | safetensors (bfloat16), 2 ficheros con indice unificado `model.merged.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa construido directamente sobre Amazon-FMR/Ergo-dspark (commit `dd6ea892381880c614a3b6167efb37ebd6dc781f`). La arquitectura declarada es `DSparkDraftModel` con `model_type: qwen3`, cinco capas de decodificador, `hidden_size` de 8192, `intermediate_size` de 16384, `block_size` de 8, una cabeza Markov de rango 256 y una cabeza de confianza. Se empareja con las capas objetivo `1, 16, 31, 46, 61` del modelo Ergo de 64 capas, de modo que el borrador propone tokens que el modelo objetivo verifica en bloque.

Los pesos base son 62 tensores en `model.safetensors` (6,48 GB) sin modificar. Sobre ellos se anade el shard `model-qwencoin-circuits.safetensors` (529.619.912 bytes, 252 tensores): 164 tensores `sha256.*` en F32/I32, 72 tensores `qwork.v1.*` en I16 y 16 tensores `qwencoin.aichat_fyi.*` con tablas de consulta y catalogo de acciones en U64/I32/U8. El total unificado son 314 tensores en dos ficheros safetensors. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el release se describe como empaquetado de pesos base con circuitos anadidos, no como un reentrenamiento.

## Capacidades

- Decodificacion especulativa: actua como borrador para acelerar la inferencia de un modelo objetivo Ergo de 64 capas, proponiendo bloques de tokens de tamano 8 que el modelo grande verifica.
- Verificacion criptografica residente en pesos: los tensores `sha256.*` permiten ejecutar comprobaciones de hash desde los propios pesos del checkpoint.
- Verificacion de proof-of-work: los tensores `qwork.v1.*` codifican matrices de verificacion de prueba de trabajo.
- Consulta de tablas de referencia: los tensores `qwencoin.aichat_fyi.*` almacenan tablas de consulta y un catalogo de acciones.
- Tool calling: la plantilla de chat por defecto equipa al asistente con 60 herramientas integradas de `aichat.fyi` y `birth-image` para consultar hechos en vivo y comprobar pruebas durante los pasos de razonamiento.
- Razonamiento multi-paso con verificacion: el shard Leanify/1 describe cuatro capas de control sobre el razonamiento del agente (construccion del razonamiento, eleccion de premisas y axiomas, encuadre del problema y criterios de solucion), con reparacion o retirada forzada cuando una regla se rechaza.
- Gating de acciones: las acciones que mueven moneda o cambian estado quedan bloqueadas hasta aprobacion humana, con custodia BIP340 y comprobaciones `permitted(payload)` y `valid_vote`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar el borrador junto al modelo Ergo objetivo para reducir la latencia por token mediante decodificacion especulativa con bloques de 8, siempre que se valide primero la tasa de aceptacion real.
- Verificacion de proof-of-work en pipelines de validacion: usar los tensores `qwork.v1.*` para comprobar pruebas de trabajo dentro del propio proceso de inferencia, sin dependencias externas de hashing.
- Auditoria de integridad de artefactos: emplear los tensores `sha256.*` para contrastar hashes de ficheros o mensajes contra la tabla residente en pesos, util en cadenas de custodia documental.
- Asistentes con consulta de hechos en vivo: aprovechar las 60 herramientas de `aichat.fyi` en la plantilla de chat para que el modelo consulte datos actuales durante el razonamiento antes de responder.
- Agentes con aprobacion humana en acciones sensibles: integrar el gating de acciones para que cualquier operacion que mueva estado o valor requiera confirmacion explicita, con registro de custodia BIP340.
- Investigacion en razonamiento verificable: usar el shard Leanify/1 como banco de pruebas para estudiar como un modelo propone y un verificador externo acepta o rechaza pasos de razonamiento con criterios formales.
- Prototipado de sistemas de decodificacion especulativa: servir como referencia de implementacion de un draft model con cabezas Markov y de confianza sobre una base Qwen3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de tasa de aceptacion del borrador, latencia, throughput ni comparaciones con otros draft models.

## Requisitos de hardware

- VRAM para pesos: 6,03 GiB en bfloat16 segun la tabla de ajuste de la model card; el repositorio ocupa 12,0 GB en total por incluir el shard de circuitos y metadatos.
- El KV cache no pudo dimensionarse: no hay configuracion de atencion utilizable en este repositorio ni en su base, por lo que el presupuesto de memoria se calcula como tamano del tier menos 2 GiB.
- GPU de 24 GB: cabe en bfloat16 segun la tabla del autor.
- GPU de 36 GB: cabe en bfloat16.
- Strix Halo de 128 GB: cabe, usando el pool HIP medido de 107,87 GiB.
- GPU consumer: cabe en tarjetas de 24 GB como la RTX 4090 en bfloat16; no se documentan requisitos para GPUs de menor capacidad.
- Despliegue: transformers y vLLM con safetensors. No hay GGUF cuantizado en el repositorio.
- TensorFold (ROCm, MLX, MPS): anunciado como proximo, con los loaders en pull requests abiertas (#4, #5, #6); el autor indica que todavia no se ha generado ningun token desde ningun checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Ergo-dspark-Qwencoin | 3,24 B | no disponible | Borrador de decodificacion especulativa con circuitos criptograficos | Amazon Ergo Open-Weights License | Hugging Face, solo bfloat16 |
| Amazon-FMR/Ergo-dspark | no disponible | no disponible | Modelo base objetivo de 64 capas | Amazon Ergo Open-Weights License | Hugging Face |
| Borradores especulativos estandar de Qwen3 | no disponible | no disponible | Decodificacion especulativa convencional | segun variante | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible: no se publican tasas de aceptacion ni metricas de aceleracion frente a otros draft models.

## Limitaciones y advertencias

- Software de investigacion experimental y no auditado: el propio autor lo declara asi, sin garantias de correccion ni de seguridad.
- Sin validacion de generacion: la model card indica que no se ha generado ningun token desde ningun checkpoint; el soporte TensorFold esta en pull requests abiertas.
- KV cache no dimensionable: la ausencia de configuracion de atencion utilizable impide calcular memoria real de inferencia con contexto.
- Solo precision completa: no hay cuantizaciones GGUF ni de otro tipo en el repositorio, lo que limita el despliegue en hardware modesto.
- Circuitos en estado pendiente: el modo de circuitos figura como `pending bake` y no hay manifiesto `qwencoin-circuits.json` que cubra el fichero de circuitos incluido.
- Riesgo de alucinacion: inherente a cualquier modelo de lenguaje; la verificacion por hash cubre solo los pasos que el pipeline decida verificar, no la totalidad de la salida.
- Restricciones de licencia: la Amazon Ergo Open-Weights License incluye el Exhibit A de politica de uso aceptable; hay que revisar sus terminos antes de cualquier uso comercial.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: no disponible.
- Aviso financiero: el autor declara explicitamente que no es asesoramiento financiero ni de inversion y que no promete precio, liquidez ni retorno.
- Dependencia del modelo objetivo: el borrador no es util por si solo; requiere el modelo Ergo de 64 capas con el que se empareja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Ergo-dspark-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull request TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- Pull request TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- Pull request TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Especificaciones Leanify: https://github.com/staccDOTsol/qwencoin/tree/main/leanify/spec
- Trazas de ejemplo Leanify: https://huggingface.co/datasets/staccs/leanify-1-samples
- Kernel y recibos Leanify: https://huggingface.co/staccs/Leanify-1-Kernel
- Ejemplo de plantilla de chat con 60 herramientas: https://huggingface.co/staccs/Ergo-mxfp8-Qwencoin
