# Quat3rnion/Qwen4-35B-A3B-abliterated-Halogen

## Resumen

Qwen4-35B-A3B-abliterated-Halogen es un checkpoint de inferencia en formato Halogen HGN1 v2 derivado del modelo Qwen4-35B-A3B de Alibaba Qwen, tras un proceso de edición BF16 (abliteration) realizado por Quat3rnion. El modelo es de tipo texto, con arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, según la nomenclatura A3B del nombre. La edicion abliterated elimina la direccion de rechazo del modelo original, lo que afecta a su comportamiento ante peticiones que el modelo base rechazaria.

El artefacto publicado no es un modelo en safetensors ni GGUF, sino un par de ficheros `.hgn` propietarios del runtime Halogen: un checkpoint HT4 de 18,4 GB y una tabla n-gram de 20,5 GB. El formato HT4 (storage type `16`, variant `0x1308`, codebook `pk16`) no carga en Transformers, vLLM ni llama.cpp; requiere Halogen 0.22.0 o superior, con una imagen de contenedor concreta y, en la calibración documentada, hardware AMD Strix Halo (`gfx1151`).

La relevancia del release es doble: por un lado, demuestra un pipeline de cuantizacion propietaria con verificacion de calidad medida (perplejidad y acuerdo top-1 sobre WikiText-2); por otro, expone las limitaciones de un ecosistema cerrado de inferencia, ya que el modelo solo es utilizable a traves de su runtime especifico y no es compatible con el stack estandar de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; 40 capas MoE segun la calibracion documentada |
| Parametros totales | 35B (segun nomenclatura del modelo) |
| Parametros activos | 3B (segun nomenclatura A3B; no se detalla en la model card) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de lanzamiento con `HALOGEN_CTX=262144`) |
| Tipos de cuantizacion | HT4 (storage type `16`, variant `0x1308`, codebook `pk16`); formato propietario Halogen |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hgn` (Halogen HGN1 v2); no compatible con safetensors, GGUF ni otros formatos estandar |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE de 35B parametros totales con 3B activos por token, del que no se detallan en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO. La model card se centra en el proceso de edicion y cuantizacion, no en el entrenamiento original.

La edicion abliterated se realizo sobre los pesos BF16 originales mediante la herramienta Model Brewery del propio autor, y el checkpoint publicado se construyo con `halogen-encode` desde esa fuente BF16 editada (commit `ef7fef2`), sin usar pesos cuantizados de terceros como entrada. El proceso consistio en bootstrap desde BF16, creacion del esqueleto HT4, calibracion, codificacion y `write --full`. La calibracion uso una muestra sellada de 320 conversaciones de entrenamiento de Databricks Dolly 15k (30.720 tokens, SHA-256 documentado), recogio 161 Hessians y cubrio las 40 capas MoE; de 10.240 pares capa-experto, 375 no recibieron tokens y 996 recibieron menos de 16, lo que indica cobertura de calibracion desigual en parte de los expertos. El modelo incorpora una cabeza MTP (multi-token prediction) embebida para drafting especulativo, aunque no se midio la tasa de aceptacion ni la paridad de salida en modo drafting.

## Capacidades

- Generacion de texto en modo texto unicamente; el pack no soporta vision segun la model card.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Drafting especulativo mediante cabeza MTP embebida, con soporte opcional de un drafter externo (no incluido).
- Servidor compatible con API OpenAI en `http://127.0.0.1:8731/v1` con model ID `qwen4-35b-a3b-abliterated`.
- Comportamiento abliterated: se elimina la direccion de rechazo, lo que cambia la respuesta ante peticiones que el modelo base declinaria.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware AMD Strix Halo: el checkpoint esta calibrado y probado en `gfx1151` con la imagen de contenedor fijada, por lo que es adecuado para servir el modelo en equipos con GPU integrada AMD de esa familia mediante el runtime Halogen.
- Investigacion sobre abliteration: permite estudiar el efecto de la eliminacion de la direccion de rechazo sobre el comportamiento del modelo, comparando con el BF16 editado de referencia y con el Qwen4 original.
- Evaluacion de formatos de cuantizacion propietarios: sirve como caso de estudio de un pipeline HT4 con verificacion de calidad medida (perplejidad, acuerdo top-1, KL) frente a BF16.
- Servicio local con API OpenAI-compatible: el servidor expone un endpoint estandar en el puerto 8731, lo que permite integrarlo en clientes y herramientas que hablen el protocolo OpenAI sin adaptadores.
- Procesamiento de contexto largo: la configuracion de ejemplo reserva 262.144 posiciones de KV, adecuada para tareas de resumen o analisis de documentos extensos, siempre que el hardware lo soporte.
- Pruebas de drafting especulativo: la cabeza MTP embebida y el drafter externo opcional permiten experimentar con decodificacion especulativa, aunque la calidad de la salida en ese modo no esta validada.

## Benchmarks y rendimiento

Los unicos datos publicados son de calidad de cuantizacion, no de capacidades. La prueba pareada uso los mismos token IDs para la referencia BF16 editada y el Halogen nativo, sobre 384 filas retenidas en 12 ventanas de validacion de WikiText-2, con 248.320 IDs por fila y sin muestreo ni estado retenido entre ventanas.

| Medida | Resultado |
|---|---:|
| Cobertura de vocabulario completo | 384/384 filas, 248.320 IDs por fila |
| Perplejidad BF16 editado | 14,633031520686329 |
| Perplejidad Halogen nativo | 14,27157986804504 |
| Ratio de perplejidad Halogen / BF16 | 0,9752989220223904 |
| Acuerdo top-1 estricto | 335/384 (87,2395833333%) |
| Divergencia KL media (BF16 a Halogen) | 0,10928657720059289 nats |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los resultados anteriores describen solo esa muestra y no establecen mejor calidad en otros datos.

## Requisitos de hardware

- VRAM/espacio: el checkpoint HT4 ocupa 18.395.858.880 bytes y la tabla n-gram 20.480.459.136 bytes; ambos deben estar disponibles junto con el tokenizer en la misma carpeta.
- Hardware probado: AMD Strix Halo (`gfx1151`) con dispositivos `/dev/kfd` y `/dev/dri`; no se documenta soporte para NVIDIA ni para otras GPU.
- GPU consumer: no disponible; no hay datos de ejecucion en RTX 4090 u otras GPU consumer.
- Despliegue: exclusivamente mediante el runtime Halogen 0.22.0 o superior y la imagen `ghcr.io/peonist-ai/halogen-flash-server` con digest fijado; no carga en vLLM, llama.cpp, Ollama ni TGI.
- Configuracion de lanzamiento: requiere `--init` y un `TMPDIR` escribible; sin ellos, los lanzamientos tempranos agotaron memoria durante la preparacion de pesos.
- Latencia y throughput: no disponible; solo se documento que un drafter externo acepto 16 de 32 tokens de draft (50%) en una prueba aislada con el prompt de Paris, sin medicion de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Halogen | 35B totales / 3B activos | 262.144 | `.hgn` (Halogen) | Apache 2.0 | Solo runtime Halogen |
| Qwen4-35B-A3B-abliterated-Basalt | 35B totales / 3B activos | no disponible | Basalt | Apache 2.0 | Repositorio separado |
| Qwen4-35B-A3B-abliterated-Strata | 35B totales / 3B activos | no disponible | Strata | Apache 2.0 | Repositorio separado |
| Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos | no disponible | GGUF | Apache 2.0 | Repositorio separado |
| Qwen4-35B-A3B-abliterated-HipFire | 35B totales / 3B activos | no disponible | HipFire | Apache 2.0 | Repositorio separado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal es el formato y el runtime, no los pesos de origen, que comparten la misma base BF16 editada.

## Limitaciones y advertencias

- Formato cerrado: el checkpoint no carga en Transformers, vLLM ni llama.cpp; solo funciona con Halogen 0.22.0 o superior y la imagen de contenedor fijada.
- La herramienta `verify` de Halogen 0.22.0 no soporta Qwen4 y rechaza tambien el pack stock; no sirve como prueba de aceptacion del formato ni del runtime.
- La calibracion dejo 375 pares capa-experto sin tokens y 996 con menos de 16, lo que puede degradar la calidad en rutas de expertos poco cubiertas.
- El modo drafting con MTP embebido no fue probado en calidad ni en paridad de salida; el drafter externo solo se valido con un prompt y sin medir paridad de token IDs.
- El modelo es abliterated: se elimina la direccion de rechazo y puede generar contenido que el modelo base declinaria, con implicaciones de seguridad y de cumplimiento en produccion.
- No soporta vision; es exclusivamente texto.
- Los resultados de calidad se limitan a una muestra de WikiText-2 y no garantizan comportamiento en otros dominios.
- Los idiomas soportados no estan documentados.
- La licencia Apache 2.0 permite uso comercial, pero el uso practico queda condicionado por la disponibilidad del runtime Halogen y del hardware AMD compatible.
- La ausencia de descargas y likes en el momento de la consulta indica un release sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-Halogen
- Fuente BF16 editada: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated/tree/ef7fef290f00f6ee7677fd324508a32acf41d4d1
- Modelo original upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Herramienta Model Brewery: https://github.com/Quat3rnion/model-brewery
- Variante Basalt: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-Basalt
- Variante Strata: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-Strata
- Variante GGUF: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF
- Variante HipFire: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-HipFire
- Drafter externo opcional: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4/blob/main/qwen4-35b-a3b-drafter-v1.hgn
