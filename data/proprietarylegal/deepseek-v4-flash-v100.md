# ProprietaryLegal/DeepSeek-V4-Flash-V100

## Resumen

DeepSeek-V4-Flash-V100 es una receta de despliegue y un conjunto de parches para ejecutar el modelo DeepSeek-V4-Flash (284 000 millones de parametros totales, unos 13 000 millones activos) sobre tarjetas NVIDIA V100-SXM2-32GB de 32 GB mediante llama.cpp. Lo publica ProprietaryLegal (PLI Labs), el brazo de investigacion de Proprietary Legal, y su autor es Nick Mermiges, Esq. El repositorio no contiene pesos del modelo: contiene notas, parches, instrucciones de compilacion y mediciones realizadas el 7 de julio de 2026.

El interes tecnico principal es doble. Por un lado, documenta por primera vez, segun el autor, mediciones publicadas de este modelo en GPU Volta (sm70), una generacion de hardware de 2017 que no suele recibir soporte optimizado. Por otro, identifica y explica un fallo de llama.cpp que provocaba respuestas incoherentes cuando la cache K se cuantizaba a `q8_0`: la rotacion aplicada a una cache KV cuantizada sacaba a DeepSeek-V4 de su atencion dispersa y lo llevaba a un camino alternativo con matematicas incorrectas. El fallo se reporto el 7 de julio de 2026 (issue #25382) y llama.cpp lo corrigio el mismo dia (PR #25202).

Los pesos utilizados son los ficheros GGUF de unsloth (`unsloth/DeepSeek-V4-Flash-GGUF`), en cuantizacion `UD-Q4_K_XL` (144 GiB repartidos en cinco shards). El modelo base, DeepSeek-V4-Flash, es de DeepSeek y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion dispersa (sparse attention), segun la model card; detalles internos no disponibles |
| Parametros totales | 284 000 millones (284B) |
| Parametros activos | unos 13 000 millones (13B), lo que implica mezcla de expertos |
| Longitud de contexto | 8192 tokens en la configuracion medida (`-c 8192`); maximo nativo no disponible |
| Tipos de cuantizacion | `UD-Q4_K_XL` (144 GiB, 5 shards) medido; `UD-Q8_K_XL` referenciado en un informe de terceros; `q8_0` para cache KV (no recomendado sin el fix); `f16` para cache KV (recomendado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y parches de PLI Labs; modelo base Apache-2.0/MIT segun la model card) |
| Formato de pesos | GGUF (no se incluyen pesos en este repositorio) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4-Flash emplea atencion dispersa, un mecanismo que el repositorio describe como sensible a la rotacion de la cache KV: cuando llama.cpp cuantiza la cache K a `q8_0`, aplica una rotacion que en este modelo desvia la ejecucion hacia un camino alternativo de respaldo con matematicas erroneas, produciendo texto incoherente con el endpoint `/health` aun respondiendo como sano. El parche raiz desactiva esa rotacion para este modelo; el parche `patches-rotation-aware/` la implementa correctamente, con un coste aproximado del 6,8 % en velocidad de decodificacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo RLHF, DPO u otras fases de ajuste. El repositorio tampoco describe innovaciones de entrenamiento del modelo base; su aportacion es de inferencia: soporte en sm70, gestion de cache KV cuantizada, pruebas de division por capas (`-sm layer`) y un experimento inacabado de paralelismo tensorial (`-sm tensor`), que falla con un assert al iniciar la generacion. llama.cpp incorpora soporte de paralelismo tensorial para este modelo desde el 24 de agosto de 2026 (PR #26490), aunque el autor no lo ha probado en V100.

## Capacidades

- Generacion de texto en ingles, con redaccion juridica verificada en las pruebas del autor (pantalla de redaccion legal: 6 de 6 respuestas correctas).
- Recuperacion exacta de informacion en contexto: en una prueba con un prompt de unos 7000 tokens, el modelo reprodujo palabra por palabra una frase contenida en el prompt.
- Razonamiento de largo alcance dentro de la ventana configurada (8192 tokens en las mediciones).
- Ejecucion en hardware Volta (V100) mediante llama.cpp con FlashAttention activado y cache KV en `f16`.
- Capacidades de tool calling y function calling: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Redaccion juridica asistida en equipos propios: el autor valida el modelo en una prueba de redaccion legal (6 de 6 respuestas superadas) sobre GPU V100 ya amortizadas, lo que permite usarlo en entornos on-premises sin enviar documentos de clientes a la nube.
- Recuperacion de citas exactas sobre contratos extensos: con 8192 tokens de contexto y recuperacion literal verificada en un prompt de unos 7000 tokens, es adecuado para localizar y reproducir clausulas concretas de un documento cargado en contexto.
- Despliegue en centros de datos con hardware antiguo: organizaciones con granjas de V100-SXM2-32GB pueden servir un modelo de 284B (13B activos) sin renovar a A100/H100, usando la receta de compilacion con CUDA 12.6 y `CMAKE_CUDA_ARCHITECTURES=70`.
- Procesamiento por lotes de documentos legales con throughput moderado: con lectura de prompts a 205-209 tok/s y generacion de 12,9 tok/s en un solo flujo, es adecuado para tareas asincronas donde la latencia no es critica.
- Escaneo y triaje de expedientes: la ejecucion de capa dividida (`-sm layer`) permite repartir un GGUF de 144 GiB entre ocho tarjetas, habilitando pipelines internos de clasificacion y extraccion sin salida a internet.
- Entornos sujetos a requisitos de residencia de datos: al ser Apache-2.0 y ejecutarse integramente en local con llama.cpp, encaja en casos con requisitos estrictos de confidencialidad.
- Bancos de pruebas de inferencia en Volta: el repositorio y sus parches sirven para validar cuantizacion de cache KV y FlashAttention en sm70, por ejemplo en laboratorios de I+D que investigan el comportamiento de atencion dispersa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las mediciones del autor, con llama-bench, 3 ejecuciones, reparto por capas, FlashAttention activo, cache KV en f16 y 245 W por tarjeta, son las siguientes:

| Prueba | Resultado |
|---|---|
| Generacion, un flujo, 8x V100 (prueba de 64 tokens) | 12,9 tok/s (con `-b 2048 -ub 1024`) |
| Lectura de prompt de 8K tokens | 205-209 tok/s |
| Generacion, prueba de 128 tokens, 8 tarjetas | 12,2 tok/s |
| Generacion, prueba de 128 tokens, 10 tarjetas | 11,5 tok/s |
| Generacion, prueba de 128 tokens, 14 tarjetas | 7,8 tok/s |
| Pantalla de redaccion legal | 6 de 6 |
| Recuperacion de frase exacta en prompt de ~7000 tokens | Superada |

Un informe de terceros (issue #1 de Aion-Builders) con `UD-Q8_K_XL`, build 10216 de llama.cpp y 250 W por tarjeta reporta 24,2 tok/s en un flujo y hasta 441 tok/s en lectura; el autor no lo ha replicado.

## Requisitos de hardware

- VRAM estimada: los pesos `UD-Q4_K_XL` ocupan 144 GiB, por lo que se necesitan al menos 8 tarjetas de 32 GB (8x V100-SXM2-32GB) para almacenar los pesos con resto para cache KV y buffers.
- GPU recomendadas: el esqueleto de la receta es V100-SXM2-32GB; la documentacion no detalla otras GPU, aunque llama.cpp compilado con soporte CUDA puede ejecutarse en otras arquitecturas NVIDIA.
- Compatibilidad consumer: no cabe en GPU de consumo con 24 GB (RTX 4090, por ejemplo) en la cuantizacion medida; no se han publicado pruebas en esas tarjetas.
- Opciones de despliegue: llama.cpp con `llama-server`, compilado con `-DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=70`; se requiere la rama `ds4-volta-fix` o el build oficial con los parches equivalente del PR #25202.
- Parametros recomendados: `-ngl 999 -sm layer -fa 1 -b 2048 -ub 1024 -c 8192 --cache-type-k f16 --cache-type-v f16`.
- Throughput y latencia: 12,9 tok/s de generacion en un flujo y 205-209 tok/s de lectura de prompt en 8x V100; el parche de rotacion correcta anade un 6,8 % de coste en decodificacion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion disponible. La tabla siguiente recoge unicamente los datos verificables del modelo base y su referencia de cuantizacion:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash (base) | 284B totales / ~13B activos | no disponible | no disponible | Apache-2.0/MIT segun la model card | safetensors (base), GGUF (unsloth) |
| DeepSeek-V4-Flash `UD-Q4_K_XL` (este repositorio) | 284B / ~13B | 8192 en mediciones | 12,9 tok/s en 8x V100 | Apache-2.0 | GGUF |
| DeepSeek-V4.1-Flash-1214 (sucesor citado) | no disponible | no disponible | no disponible en esta ficha | no disponible | EXL3 / NVFP4 |

## Limitaciones y advertencias

- El repositorio no contiene pesos: hay que descargar los GGUF de `unsloth/DeepSeek-V4-Flash-GGUF` por separado y verificar los hashes LFS de los cinco shards antes de servir.
- Sin el parche o con un llama.cpp antiguo, usar `--cache-type-k q8_0` produce texto incoherente con el endpoint sano; la alternativa es usar cache KV en `f16`.
- El parche de rotacion correcta tiene una unica prueba de funcionamiento y el autor indica que no hay prueba concluyente; el parche de paralelismo tensorial no llega a generar texto.
- La receta esta marcada como superseded: para DeepSeek-V4.1-Flash-1214 en V100 el autor remite a repositorios posteriores (V-8 y V-12).
- El rendimiento de generacion empeora al anadir tarjetas en la configuracion medida: 12,2 tok/s con 8 frente a 7,8 tok/s con 14 en la prueba de 128 tokens.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; las pruebas del autor son funcionales (redaccion legal y recuperacion literal), no de fiabilidad factual.
- Sesgos: no disponibles en la informacion proporcionada.
- Idiomas: no disponibles; las pruebas reportadas son en ingles.
- Licencia: Apache-2.0 para los parches y textos, con llama.cpp bajo MIT; el modelo base figura como Apache-2.0/MIT en la model card, pero hay que verificar la licencia en el repositorio de DeepSeek antes de uso comercial.
- No es asesoramiento legal.

## Enlaces

- Repositorio de la receta en Hugging Face: https://huggingface.co/ProprietaryLegal/DeepSeek-V4-Flash-V100
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- GGUF de unsloth: https://huggingface.co/unsloth/DeepSeek-V4-Flash-GGUF
- Repositorio GitHub con benchmarks y herramientas: https://github.com/ProprietaryLegal/deepseek-v4-flash-v100
- Informe de noviembre de 2026 sobre DeepSeek-V4.1-Flash-1017 en V100: https://github.com/ProprietaryLegal/deepseek-v4-flash-v100/blob/main/docs/v4.1-flash-1cat-vllm-2026-11-01.md
- Sucesor V-8: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4
- Sucesor V-12: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-DeepSeek-V4.1-Flash-1214-NVFP4-12x32GB-PP3xTP4
- Rama de parches: https://github.com/Mermiges/llama.cpp/tree/ds4-volta-fix
- Rama de rotacion correcta: https://github.com/Mermiges/llama.cpp/tree/ds4-rotation-aware
- Rama de paralelismo tensorial: https://github.com/Mermiges/llama.cpp/tree/ds4-tensor-parallel
- Issue #1 con mediciones de terceros: https://github.com/ProprietaryLegal/deepseek-v4-flash-v100/issues/1
- Issue de llama.cpp #25382: https://github.com/ggml-org/llama.cpp/issues/25382
- PR de llama.cpp #25202: https://github.com/ggml-org/llama.cpp/pull/25202
- Issue de llama.cpp #26423: https://github.com/ggml-org/llama.cpp/issues/26423
- PR de llama.cpp #26490 (paralelismo tensorial): https://github.com/ggml-org/llama.cpp/pull/26490
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal: https://proprietarylegal.ai
