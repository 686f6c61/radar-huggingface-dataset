# staccs/DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF es una cuantizacion GGUF del modelo base `rumplestilzken/DeepSeek-V4.1-Flash-1017-abliterated`, publicada por el usuario staccs. Se trata de una variante "abliterated" (sin los mecanismos de rechazo alineados) de un modelo de la familia DeepSeek con arquitectura MoE, distribuida en un unico fichero de pesos de 103,43 GB (96,32 GiB) bajo la etiqueta de cuantizacion propietaria `lecore-vq11cal`.

La relevancia de esta publicacion es limitada y muy especifica: no es un modelo oficial de DeepSeek ni una cuantizacion estandar (no es GGUF convencional compatible con llama.cpp), sino un artefacto experimental que requiere un servidor parcheado (`ds4-server` del repositorio `staccs/ds4-winhip`) y unos shards adicionales de aproximadamente 203 GB denominados "Engram". El autor indica explicitamente que los loaders para ROCm, MLX y MPS estan en pull requests abiertos y que todavia no se ha generado ningun token desde esos checkpoints.

El modelo cuenta con 106.804.403.562 parametros totales segun los safetensors del modelo base. La model card no documenta la longitud de contexto nativa, el numero de parametros activos ni la composicion del dataset de entrenamiento. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun tags del repositorio); detalles no disponibles |
| Parametros totales | 106.804.403.562 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado a 2k y 16k en la model card) |
| Tipos de cuantizacion | lecore-vq11cal (vector quantization propietaria); tamano 96,32 GiB de pesos, 96,95 GiB totales |
| Idiomas soportados | en (segun model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (no compatible con llama.cpp estandar) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como MoE, pero no proporciona detalles sobre el numero de expertos, el enrutamiento, la dimension oculta ni el numero de capas. El modelo base es una variante "abliterated" de DeepSeek-V4.1-Flash-1017, es decir, una version en la que se han eliminado (ablated) las direcciones de activacion asociadas al rechazo, producida por el usuario rumplestilzken. No se documenta el proceso de entrenamiento original de DeepSeek-V4.1-Flash ni el dataset utilizado.

La innovacion tecnica de esta publicacion concreta es el esquema de cuantizacion `lecore-vq11cal`, una vector quantization calibrada que el autor compara con una version anterior sin calibrar (`lecore-vq10sh12`). Segun la model card, la calibracion mejora la perplejidad de 3,615 a 2,821 y la concordancia top-1 con el modelo fuente de 74,5% a 80,5% a contexto de 2k. El autor menciona ademas un fichero `model-qwencoin-circuits.safetensors` sin manifiesto asociado y un estado de "bake" abierto, lo que indica que el artefacto no se considera finalizado.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Razonamiento y modo thinking: la model card menciona etiquetas think y recomienda desactivar el razonamiento (`reasoning_effort: "none"` o `thinking: {"type":"disabled"}`) para uso con agentes.
- Uso como agente: la model card incluye configuracion para Hermes Agent con API compatible con OpenAI en `http://127.0.0.1:8008/v1`.
- Tool calling: implicito por la integracion con frameworks de agentes y la advertencia sobre bucles en turnos largos de herramientas; no se detalla el formato.
- Capacidades multilingues: no disponibles; solo se declara ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Experimentacion con cuantizacion extrema: investigadores que quieran evaluar el esquema `lecore-vq11cal` frente a la version sin calibrar pueden reproducir las metricas de perplejidad y KL publicadas usando WikiText-2.
- Investigacion sobre modelos abliterated: el modelo permite estudiar el comportamiento de un modelo sin mecanismos de rechazo en tareas de generacion libre, con las cautelas eticas correspondientes.
- Despliegue local en hardware de gran memoria: con 128 GB de memoria unificada (por ejemplo, Strix Halo con Radeon 8060S) el autor reporta que el modelo cabe y funciona mediante `ds4-server`.
- Pruebas de agentes en local: la configuracion de Hermes Agent con endpoint compatible con OpenAI permite montar un agente multi-turno sin depender de la nube, aunque con throughput bajo (14-17 tok/s de decodificacion).
- Evaluacion de estabilidad de sampling: util para estudiar el efecto de temperatura, top_p y min_p en modelos MoE cuantizados con tokens reservados en el tokenizador.
- Reproduccion de investigacion sobre cuantizacion vectorial: el repositorio incluye metricas detalladas (junk mass, escape mass, Jaccard top-p) que sirven como referencia para comparar futuros esquemas.

## Benchmarks y rendimiento

La model card incluye metricas de fidelidad frente al modelo fuente (teacher) sobre WikiText-2, no benchmarks de tareas estandar:

| Metrica | 2k contexto | 16k contexto |
|---|---:|---:|
| Perplejidad | 2,821 | 2,950 |
| KL media vs fuente | 0,592 | 0,591 |
| KL mediana vs fuente | 0,046 | 0,093 |
| Concordancia top-1 con fuente | 80,5% | 78,4% |
| Masa basura en ids reservados (media) | 1,91e-07 | 2,46e-07 |
| Masa basura en ids reservados (max) | 8,34e-05 | 8,92e-05 |
| Masa de escape fuera del top-50 de la fuente | 0,0340 | 0,0315 |
| Jaccard del conjunto top-p 0,95 vs fuente | 0,683 | 0,624 |

Como referencia, la version sin calibrar `lecore-vq10sh12` obtenia PPL 3,615, KL media 0,797, KL mediana 0,195 y top-1 74,5% a 2k. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 96,95 GiB totales para la cuantizacion `lecore-vq11cal`; no cabe en GPU de 24 GB ni de 36 GB; si cabe en 128 GB de memoria unificada (Strix Halo, Radeon 8060S).
- GPU recomendadas: el autor solo reporta mediciones en Radeon 8060S (gfx1151) con HIP SDK 7.2 y 128 GB de memoria unificada. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU de consumo actual con menos de 96 GB de VRAM; requiere memoria unificada de 128 GB o superior.
- Software de despliegue: exclusivamente `ds4-server` del repositorio `staccs/ds4-winhip`; no funciona con llama.cpp estandar. Los loaders para ROCm, MLX y MPS estan en pull requests abiertos y sin validar.
- Requisitos adicionales: aproximadamente 203 GB de shards "Engram" adicionales; `DS4_CUDA_COPY_MODEL=1` requiere un limite de commit de Windows superior a unos 100 GB.
- Latencia y throughput: medidos en la build anterior vq10sh12 sobre Radeon 8060S: prefill 135-190 tok/s, decodificacion 14-17 tok/s. El arranque tarda unos 6 minutos hasta la primera respuesta (copia de pesos mas 110 s de warm-up de kernels). Se sirve una peticion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Este modelo (lecore-vq11cal) | 106,8B | no disponible | lecore-vq11cal, 96,95 GiB | MIT | ds4-server unicamente |
| rumplestilzken/DeepSeek-V4.1-Flash-1017-abliterated | 106,8B | no disponible | fp8 / sin cuantizar | MIT | segun modelo base |
| staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF | 106,8B | no disponible | lecore-vq10sh12 | MIT | ds4-server |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado el comportamiento de rechazo, por lo que puede generar contenido inapropiado o danino sin filtros; requiere evaluacion etica y legal antes de cualquier uso.
- No es compatible con llama.cpp estandar ni con la mayoria de herramientas GGUF; depende de un servidor parcheado y de shards adicionales de ~203 GB.
- Los loaders para ROCm, MLX y MPS no han generado ningun token todavia segun el autor.
- Estado "bake open": el artefacto no se considera finalizado y el fichero `model-qwencoin-circuits.safetensors` no tiene manifiesto asociado.
- Riesgo de alucinacion y de degeneracion: con temperatura 1,0 sin truncar y prompts de 14k o mas se produce "word salad" con tokens reservados; se recomienda temperatura 0 o 0,6-0,7 con top_p 0,95 y min_p 0,05.
- Bucles de repeticion en turnos largos de herramientas si no se fija un limite de tokens de salida (se observo un bucle de 19,5k tokens y 22 minutos).
- Solo se declara soporte de ingles; no hay datos sobre otros idiomas.
- La licencia MIT se aplica al artefacto publicado, pero el modelo base y los datos de entrenamiento originales pueden tener condiciones adicionales no documentadas aqui.
- Un unico likes y 3168 descargas indican una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF
- Modelo base: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1017-abliterated
- Build anterior sin calibrar: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF
- Servidor de inferencia: https://huggingface.co/staccs/ds4-winhip
- Pull requests de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
