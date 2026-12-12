# staccs/lecore-deepseek-v4-flash-hrr

## Resumen

`staccs/lecore-deepseek-v4-flash-hrr` es un artefacto derivado de `deepseek-ai/DeepSeek-V4-Flash-0731` publicado por el usuario staccs. No se trata de un modelo completo, sino de un "overlay" (sidecar) de aproximadamente 1 GiB que, segun la model card, reemplaza unicamente el shard `model-00001-of-00048.safetensors` (correspondiente a `embed.weight`) del checkpoint original. El proposito declarado es inyectar un mecanismo de memoria holografica (HRR, *holographic reduced representations*) que permita recuperar contexto masivo (se mencionan 99M palabras de Wikipedia) mediante un gateway externo llamado leCore.

El autor es explicito sobre el estado del artefacto: la "bake" esta abierta, es decir, el circuito no esta demostrado en los pesos. La propia model card incluye una tabla de compuertas de validacion donde `forward-reads-circuit` figura como `fail` y el resto como `pending`, y afirma que "no hay pesos safetensors/GGUF" en el repositorio. No se han generado tokens a partir de ningun checkpoint de este repositorio segun la documentacion disponible.

Por tanto, esta ficha describe un experimento de investigacion en estado embrionario, no un modelo listo para produccion. Su relevancia es documental: ilustra un intento de extender la memoria de un modelo MoE de gran escala mediante representaciones holograficas y un gateway de gestion de KV, pero sin evidencia publicada de que el mecanismo funcione.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Overlay sobre `DeepseekV4ForCausalLM` (`model_type: deepseek_v4`); el modelo base se describe como MoE, pero no se detallan parametros ni configuracion |
| Parametros totales | No disponible (el repositorio solo contiene un shard de ~0,99 GiB) |
| Parametros activos | No disponible |
| Longitud de contexto | 32768 tokens en la receta de servicio citada (`max_model_len` 32768); el modelo base no se especifica |
| Tipos de cuantizacion | fp8 (safetensors); "HRR gates" segun la model card |
| Idiomas soportados | en (segun tag de la model card); no se detallan mas idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (fp8), 1 archivo de ~0,99 GiB; no incluye GGUF |

## Arquitectura y entrenamiento

El artefacto no contiene un modelo entrenado, sino un unico shard de pesos en fp8 que, segun las instrucciones del autor, debe copiarse sobre el shard `model-00001-of-00048.safetensors` del checkpoint oficial de DeepSeek-V4-Flash-0731. Ese shard corresponde, segun la propia card, a `embed.weight`, es decir, la matriz de embeddings. El resto de la arquitectura (atencion, capas MoE, cabezas) es la del modelo base, que no se documenta en este repositorio.

No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO. La innovacion que se pretende introducir es un mecanismo HRR (holographic reduced representation) gestionado por un gateway externo (leCore) que, mediante cabeceras HTTP como `X-HRR-Thread` y `X-HRR-Sticky`, permitiria aislar hilos de conversacion y controlar la persistencia de memoria. La card menciona tambien *KV spill* (derrame de cache KV) con una estimacion de 6.296.298 tokens derramados en una prueba, pero sin evidencia reproducible en el repositorio. No hay articulo tecnico, paper ni informe de evaluacion adjunto.

## Capacidades

- Generacion de texto: heredada del modelo base DeepSeek-V4-Flash, aunque no verificada en este commit.
- Memoria extendida (declarada): recuperacion de contexto masivo mediante HRR y gateway leCore; sin evidencia de que el circuito este activo en los pesos.
- Aislamiento de hilos: cabecera `X-HRR-Thread` para separar ejecuciones de laboratorio.
- Control de amnesia: cabecera `X-HRR-Sticky: off` para desactivar la persistencia.
- Compatibilidad con clientes OpenAI: el endpoint `https://lecore-front.fly.dev/v1` acepta el modelo `deepseek-v4-flash`.
- Tool calling, agentes, vision, audio, modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles (`en`).

## Casos de uso

- Investigacion sobre memoria en LLM: el artefacto sirve como banco de pruebas para evaluar si un overlay de embeddings puede inyectar representaciones holograficas sin reentrenar el modelo completo. Adecuado por su tamano reducido (~1 GiB) frente a los 156 GB del checkpoint base.
- Experimentos de recuperacion de contexto largo: la card cita una prueba BIND+ASK sobre 99M palabras de Wikipedia; un investigador podria replicar el protocolo para verificar si el mecanismo HRR recupera pasajes concretos.
- Pruebas de arquitecturas de gateway: el uso de cabeceras `X-HRR-Thread` y `X-HRR-Sticky` permite disenar experimentos controlados de persistencia y aislamiento de sesion en un proxy compatible con OpenAI.
- Evaluacion de KV spill: la card reporta `spill_tokens_est=6296298` con `prompt_tokens=2090`; util para estudiar estrategias de derrame de cache KV en despliegues con memoria limitada.
- Docencia y divulgacion: como ejemplo de model card que documenta explicitamente el estado fallido de sus propias compuertas de validacion, resulta util para ensenar buenas practicas de trazabilidad.
- Integracion en pipelines de investigacion con vLLM: la receta de servicio (`--tensor-parallel-size 2 --enable-expert-parallel`) permite desplegar el modelo base parcheado en 2xH200 para experimentos internos.
- No recomendado para atencion al cliente, generacion de codigo en produccion ni aplicaciones comerciales, dado que no hay pesos funcionales ni evidencia de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica estandar. Las unicas cifras reportadas son operativas: `gpu_tokens=938` en la prueba BIND+ASK, `spill_tokens_est=6296298` y `prompt_tokens=2090` en la prueba de KV spill. No son comparables con benchmarks de calidad.

## Requisitos de hardware

- VRAM para el overlay: ~0,99 GiB de pesos; ~1,66 GiB totales segun la tabla de la card. Cabe en cualquier GPU de 24 GB, 36 GB o 128 GB (Strix Halo).
- VRAM para el modelo completo: no disponible; el checkpoint base ocupa ~156 GB en 48 shards, lo que sugiere un modelo de gran escala (probablemente MoE) que requiere multiples GPU.
- GPU recomendadas para el modelo base: 2xH200 en la receta de servicio citada; tambien se mencionan 2xRTX PRO 6000 Blackwell en el entorno de produccion.
- GPU de consumo: el overlay por si solo cabe en una RTX 4090, pero no es funcional sin el resto del checkpoint base.
- Opciones de despliegue: vLLM (`vllm serve` con `--trust-remote-code --tensor-parallel-size 2 --enable-expert-parallel`); TensorFold (ROCm, MLX, MPS) en PRs abiertos, sin tokens generados aun.
- Nota Hopper: los flags oficiales `--moe-backend deep_gemm_mega_moe` y `use_fp4_indexer_cache` son especificos de Blackwell y no se usaron en el servicio del overlay.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| `staccs/lecore-deepseek-v4-flash-hrr` | No disponible (overlay de ~1 GiB) | 32768 en receta citada | MIT | Experimental, compuertas pendientes/fallidas | Pesos parciales, no funcional por si solo |
| `deepseek-ai/DeepSeek-V4-Flash-0731` | No disponible en la informacion | No disponible | MIT | Modelo base oficial | 48 shards, ~156 GB |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos de la misma categoria (mismo tamano o misma tarea de memoria extendida). Las unicas referencias en la card son "Qwencoin" y "Leanify", que el autor descarta explicitamente como nombres aplicables a este repositorio.

## Limitaciones y advertencias

- El repositorio no contiene pesos funcionales: la propia card indica "no safetensors/GGUF weights" y "no weights in this repo yet".
- La compuerta `forward-reads-circuit` figura como `fail`: el checkpoint preparado no tiene mapa de pesos, por lo que no hay evidencia de que el circuito HRR este activo.
- El resto de compuertas (`stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace`, `node-invariant`) estan `pending`, sin ficheros de conformidad (`STOCK-LOAD.json`, `SHA256-CONFORMANCE.json`, etc.).
- No se ha generado ningun token a partir de ningun checkpoint de este repositorio, segun la propia documentacion.
- El autor retira explicitamente afirmaciones de versiones anteriores de la card (fleet bookends, secciones de circuito generadas, presencia de circuitos SHA-256, QWork/1 o Leanify/1 en los pesos).
- El overlay debe aplicarse solo sobre el shard 00001; servir los ficheros como modelo completo de 48 shards es incorrecto.
- El mecanismo HRR requiere un gateway leCore externo; las filas del overlay por si solas "no recuperan 99M palabras".
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible.
- Idiomas: solo se declara ingles; no hay evaluacion multilingue.
- Licencia MIT permite uso comercial del artefacto, pero al depender del modelo base, deben respetarse tambien los terminos de `deepseek-ai/DeepSeek-V4-Flash-0731`.
- El endpoint de produccion (`https://lecore-front.fly.dev/v1`) se describe como servicio operado por terceros; la primera conversacion tras inactividad "puede tardar minutos".
- Fechas y commits: el artefacto se creo el 2026-08-13 y se actualizo el 2026-12-10; el commit de bake es `d4bebccc7cf95a2cbcf4f67047ab3620969c3d22a2a58b9c7c054cc5858bb61c` y el upstream `7872f01b1d1fe23eabc4c98b48bffcef5a386062`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/lecore-deepseek-v4-flash-hrr
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Endpoint compatible con OpenAI: https://lecore-front.fly.dev/v1
- PR de capacidades en leCore: https://github.com/staccDOTsol/leCore/pull/4
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
