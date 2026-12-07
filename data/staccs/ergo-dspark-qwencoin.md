# staccs/Ergo-dspark-Qwencoin

## Resumen

Ergo-dspark-Qwencoin es un modelo borrador (draft model) de decodificacion especulativa publicado por el usuario staccs sobre el modelo base Amazon-FMR/Ergo-dspark de Amazon. No es un modelo conversacional autonomo, sino un companero de 3.238 millones de parametros en BF16 (arquitectura DSparkDraftModel, `model_type: qwen3`, 5 capas decodificadoras) disenado para acelerar la generacion del modelo insignia Ergo de 1,1 billones de parametros mediante decodificacion especulativa. Se distribuye junto con un shard adicional de "circuitos" criptograficos (Qwencoin) que empaqueta operaciones SHA-256 y matrices de verificacion proof-of-work como tensores.

El interes tecnico reside en dos frentes. Por un lado, el emparejamiento con el modelo objetivo de 64 capas mediante identificadores de capa concretos (1, 16, 31, 46, 61) y un cabezal Markov de rango 256 con cabezal de confianza, orientado a la decodificacion especulativa DSpark. Por otro, el empaquetado de logica de verificacion (hashes, proof-of-work, tablas de consulta) dentro de pesos safetensors, lo que permite verificar los circuitos sin descargar los pesos base completos.

La relevancia es acotada: se trata de software de investigacion experimental y no auditado, con 146 descargas y sin likes, y su utilidad practica depende de desplegarlo junto al modelo Ergo de gran escala. La licencia es la Amazon Ergo Open-Weights License, con restricciones adicionales recogidas en su Exhibit A.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSparkDraftModel (`model_type: qwen3`), 5 capas decodificadoras, hidden_size 8192, intermediate_size 16384, block_size 8, cabezal Markov de rango 256 + cabezal de confianza |
| Parametros totales | 3.238.110.721 (3,24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos base sin cuantizar); el shard de circuitos se distribuye en F32/I32/I16/U64/U8 segun tensor |
| Idiomas soportados | no disponible |
| Licencia | Amazon Ergo Open-Weights License (con Exhibit A, AUP) |
| Formato de pesos | safetensors (`model.safetensors` + `model-qwencoin-circuits.safetensors`, indice unificado `model.merged.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa construido sobre el commit `dd6ea892381880c614a3b6167efb37ebd6dc781f` de Amazon-FMR/Ergo-dspark. Su arquitectura DSparkDraftModel consta de 5 capas decodificadoras con hidden_size de 8192 e intermediate_size de 16384, un block_size de 8, un cabezal Markov de rango 256 y un cabezal de confianza. Se empareja con el modelo objetivo de 64 capas mediante los identificadores de capa 1, 16, 31, 46 y 61. Los pesos base son 62 tensores (6,48 GB) sin modificar (0 bits alterados respecto al modelo original).

Sobre esa base se anade un shard de circuitos de 505,08 MiB (529.619.912 bytes) con 252 tensores: 164 tensores `sha256.*` en F32/I32, 72 matrices `qwork.v1.*` en I16 y 16 tablas de consulta y catalogo de acciones `qwencoin.aichat_fyi.*` en U64/I32/U8. El total unificado son 314 tensores en dos archivos safetensors. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion no esta disponible. La innovacion destacable es el empaquetado de logica de verificacion criptografica (SHA-256 y QWork/1) como tensores residentes en pesos, junto con circuitos Leanify/1 en Lean 4, verificables sin descargar los pesos base completos.

## Capacidades

- Generacion de borradores para decodificacion especulativa: propone tokens candidatos que el modelo objetivo Ergo valida, acelerando la inferencia del modelo grande.
- Verificacion SHA-256 residente en pesos: ejecuta el calculo de hash desde los propios tensores del modelo.
- Verificacion proof-of-work mediante matrices QWork/1 en INT16.
- Consulta de tablas de referencia y catalogo de acciones de aichat.fyi empaquetadas como tensores.
- Uso de plantilla de chat del modelo objetivo con 60 herramientas integradas (aichat.fyi y birth-image) para consultar hechos en vivo y comprobar pruebas durante los pasos de razonamiento.
- Bloqueo de acciones que muevan moneda o cambien estado hasta aprobacion humana.
- Soporte de function calling a traves de la plantilla de chat de 60 herramientas.
- Capacidades multilingues: no disponible.
- Modo de razonamiento: no documentado de forma explicita; la model card menciona comprobaciones durante los pasos de pensamiento.

## Casos de uso

- Aceleracion de inferencia del modelo Ergo de 1,1 billones de parametros: se despliega como borrador DSpark junto al modelo insignia (Ergo-mxfp8-Qwencoin) para reducir la latencia de generacion mediante decodificacion especulativa.
- Verificacion de circuitos sin descargar pesos base: con `uvx qwencoin doctor` se comprueban los circuitos en unos 10 segundos sin bajar los 6,48 GB del modelo base, util para auditoria en integracion continua.
- Servido local con API compatible OpenAI: la ejecucion mediante `uvx qwencoin run` levanta un endpoint `/v1` con dimensionado automatico de RAM/VRAM, adecuado para prototipado en una estacion de trabajo.
- Despliegue con vLLM o SGLang: el modelo se sirve como safetensors crudo y se combina con el algoritmo DSPARK de SGLang para el emparejamiento especulativo con el modelo objetivo.
- Prueba en navegador sin instalacion: mediante aichat.fyi se puede evaluar el comportamiento del modelo y sus herramientas integradas sin infraestructura local.
- Investigacion sobre verificacion criptografica en pesos: el shard de circuitos permite estudiar el empaquetado de operaciones SHA-256 y proof-of-work como tensores numericos dentro de un modelo transformer.
- Integracion en flujos con aprobacion humana: las acciones que mueven moneda o cambian estado quedan bloqueadas hasta validacion, lo que sirve para disenar asistentes con control humano en el bucle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 11 GiB o mas segun la model card (huella base de 6,03 GiB en safetensors mas el shard de circuitos de 505,08 MiB).
- Huella de almacenamiento: 6,48 GB de pesos base mas 505,08 MiB de circuitos; el repositorio ocupa 12,0 GB.
- GPU recomendadas: no disponible de forma especifica; por tamano, cabe en GPUs de consumo con 12-16 GB de VRAM o mas.
- Cabe en GPU de consumo: si, con al menos 11 GiB de memoria disponible.
- Opciones de despliegue: vLLM (`vllm serve`), SGLang (con `--speculative-algorithm DSPARK`), Transformers, y el runner `uvx qwencoin run` con API compatible OpenAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Ergo-dspark-Qwencoin | 3,24B | no disponible | Borrador de decodificacion especulativa | Amazon Ergo Open-Weights License | Hugging Face (146 descargas) |
| Amazon-FMR/Ergo-dspark | no disponible | no disponible | Modelo base del borrador | no disponible | Hugging Face |
| staccs/Ergo-mxfp8-Qwencoin | 1,1T MoE | no disponible | Modelo objetivo insignia (MXFP8) | Amazon Ergo Open-Weights License | Hugging Face |
| staccs/Ergo-Qwencoin | 1,1T MoE | no disponible | Modelo objetivo compacto (MXFP4) | Amazon Ergo Open-Weights License | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental y no auditado: la propia model card lo declara software de investigacion sin auditar.
- No es un modelo conversacional autonomo: su funcion es servir de borrador especulativo junto al modelo Ergo de gran escala; su utilidad aislada es limitada.
- La model card advierte explicitamente de que no constituye asesoramiento financiero ni de inversion, y no promete precio, liquidez ni retorno.
- Riesgo de alucinacion: no evaluado ni documentado; al ser un borrador especulativo, los tokens propuestos dependen de la validacion del modelo objetivo.
- Idiomas soportados y longitud de contexto no documentados, lo que impide garantizar cobertura multilingue o ventanas largas.
- Restricciones de licencia: la Amazon Ergo Open-Weights License incluye el Exhibit A (politica de uso aceptable), que condiciona el uso comercial; debe revisarse antes de produccion.
- Las acciones que muevan moneda o cambien estado requieren aprobacion humana por diseno, lo que limita la automatizacion completa.
- Dependencia de la plantilla de chat y las herramientas del modelo objetivo; cambios en el modelo base pueden romper el emparejamiento de capas.
- Sin likes y con 146 descargas: ecosistema de validacion muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Ergo-dspark-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Variante insignia MXFP8: https://huggingface.co/staccs/Ergo-mxfp8-Qwencoin
- Variante compacta MXFP4: https://huggingface.co/staccs/Ergo-Qwencoin
- Variante BF16: https://huggingface.co/staccs/Ergo-bf16-Qwencoin
- Chat en navegador: https://aichat.fyi/?model=staccs/Ergo-dspark-Qwencoin
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Ergo-dspark-Qwencoin
- Script de arranque: https://aichat.fyi/run.sh
- Licencia: https://huggingface.co/staccs/Ergo-dspark-Qwencoin/blob/main/LICENSE.md
