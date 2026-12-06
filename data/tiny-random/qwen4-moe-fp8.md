# tiny-random/qwen4-moe-fp8

## Resumen

`tiny-random/qwen4-moe-fp8` es un checkpoint de depuracion publicado por el usuario `tiny-random`, no un modelo entrenado. Se trata de una reinicializacion aleatoria a escala minima de la arquitectura del modelo `Qwen/Qwen4-35B-A3B-FP8`, pensada para validar pipelines de carga, procesado multimodal e inferencia distribuida sin necesidad de descargar los 60,17 GB del checkpoint original. El repo ocupa 0,1 GB y contiene un unico `model.safetensors` de 37,9 MB con 20.579.939 parametros totales.

La relevancia es puramente de ingenieria: reproduce fielmente la topologia del Qwen4 MoE FP8 (vocabulario, IDs especiales, embeddings no atados, tabla PLE, capas de atencion hibridas linea/QSA, vision encoder y MTP) pero con dimensiones reducidas, de modo que los equipos pueden probar integraciones con Transformers y SGLang en una sola GPU o incluso en TP=4 con hardware modesto. El modelo base declarado es `Qwen/Qwen4-35B-A3B-FP8`, un MoE multimodal de texto, imagen y video con 35B parametros totales y aproximadamente 3B activos.

No debe usarse para inferencia real: los pesos son aleatorios y la salida no tiene valor semantico. Su utilidad es verificar kernels block-FP8, el procesador remoto, el enrutado de expertos y el pipeline image-text-to-text antes de pasar a produccion con el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoE (transformer MoE hibrido con atencion lineal y QSA, vision encoder y MTP) |
| Parametros totales | 20.579.939 (checkpoint tiny); modelo base: 35B |
| Parametros activos | 8 expertos enrutados de 32 por token (top-k 8); total activo del base no disponible |
| Longitud de contexto | no disponible (el ejemplo de SGLang usa `--context-length 2048`) |
| Tipos de cuantizacion | FP8 E4M3 con bloques 32x32 y escalas F32 en expertos y tabla PLE; resto de proyecciones en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (un unico `model.safetensors`) |

## Arquitectura y entrenamiento

El checkpoint replica la arquitectura Qwen4MoE del base con 8 capas de backbone y hidden size 32 (frente a 40 capas y 2.048 del original). Mantiene el ciclo de atencion de 3 capas lineales mas 1 QSA (dos ciclos completos), con 16 cabezas Q y 2 KV de dimension 64, y atencion lineal con 4 cabezas clave y 8 valor de dimension 32. El bloque MoE conserva 32 expertos enrutados con top-k 8 e intermediate size 128, mas un experto compartido de 128. La tabla PLE (product lookup embedding) se reduce a 9.216 filas y 1 columna en FP8, con escala por tensor en BF16 y 128 shards, preservando el layout de hash del modelo original salvo `ngram_vocab_size_base`, que baja de 10.000.000 a 512. El vocabulario (248.320 tokens) y los embeddings no atados se mantienen identicos al base.

La innovacion tecnica del repo esta en la adaptacion del esquema de cuantizacion: los bloques FP8 pasan de 128x128 a 32x32 porque la rejilla original no divide las particiones reducidas de expertos. Segun la model card, con SGLang Triton fallan hidden sizes 8 y 16 (`K >= 32`), expert width 64 produce un shard TP=4 de 16 filas rechazado por block-N 32, y width 96 genera un shard de 24 filas igualmente rechazado; hidden 32 con expert width 128 es la geometria mas pequena verificada que pasa con TP=4. El vision encoder se reduce a 2 capas, hidden 64 y salida 32, manteniendo patch 16, patch temporal 2 y merge 2. El modulo MTP conserva 1 capa QSA con fusion HC y embeddings compartidos. No hay datos de entrenamiento: los pesos son aleatorios y no se aplico RLHF ni DPO.

## Capacidades

- Generacion de texto multimodal: el pipeline declarado es `image-text-to-text` y el ejemplo oficial procesa simultaneamente una imagen y un video de 4 frames.
- Procesamiento de video: soporta `VideoMetadata` con indices de frames y `do_sample_frames=False`, con patch temporal 2.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no disponible; el checkpoint aleatorio no permite evaluar estas capacidades.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Soporte de decodificacion especulativa via MTP: si, el modulo MTP con 1 capa QSA esta presente en la arquitectura.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con infraestructura tipo Inference Endpoints.

## Casos de uso

- Validacion de pipelines de carga en Transformers: sirve para comprobar que la version de Transformers soporta `Qwen4MoeForConditionalGeneration` y el procesador remoto con `trust_remote_code=True`, sin descargar 60 GB.
- Pruebas de integracion con SGLang: permite verificar el arranque del servidor con `--moe-runner-backend triton`, `--fp8-gemm-backend triton` y TP=4 en una maquina con 4 GPUs pequenas, antes de desplegar el modelo completo.
- Depuracion de kernels block-FP8: util para validar el camino Triton de expertos con bloques 32x32 y escalas F32, aislando problemas de compilacion o de sharding de pesos.
- Test de procesadores multimodales: el ejemplo oficial construye entradas con imagen y video, lo que permite comprobar `apply_chat_template`, `VideoMetadata` y el formateo de frames en CI.
- Verificacion de topologia MoE: con 32 expertos y top-k 8 se puede instrumentar el enrutado, medir balance de carga y comprobar que los shards TP=4 se reparten correctamente.
- Pruebas de regresion en CI/CD: al pesar 37,9 MB, el checkpoint cabe en cualquier runner y permite ejecutar tests de humo de la arquitectura en cada actualizacion de la libreria.
- Validacion de la tabla PLE y del layout de hash: util para comprobar que la carga de los 128 shards y la reduccion de `ngram_vocab_size_base` no rompen el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El checkpoint es de inicializacion aleatoria, por lo que cualquier metrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 para los 20,6M de parametros, mas el overhead del procesador y del vision encoder reducido; el repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con soporte BF16 y FP8 para el camino Triton (A100, H100, L40S, RTX 4090). El ejemplo de SGLang se verifico con TP=4.
- Cabe en GPU de consumo: si, en cualquier RTX con al menos 4 GB, e incluso en CPU para pruebas de carga.
- Opciones de despliegue: Transformers (verificado con snapshot 5.27.0 y paquete `kernels`), SGLang (rama `qwen4` en el commit `b69214f35e86050e9e7663fefb0836c2b630b323`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un modelo aleatorio de 20M de parametros, las cifras no serian representativas del base de 35B.
- Nota de entorno: en hosts con driver anterior a CUDA 13 (por ejemplo nodos R535) es necesario anteponer una libreria de compatibilidad CUDA 13 en `LD_LIBRARY_PATH`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Proposito |
|---|---|---|---|---|---|
| tiny-random/qwen4-moe-fp8 | 20,6M (tiny) | no disponible | texto, imagen, video | no disponible | Depuracion de la arquitectura Qwen4 MoE FP8 |
| Qwen/Qwen4-35B-A3B-FP8 | 35B (A3B) | no disponible | texto, imagen, video | no disponible | Modelo base real cuantizado en FP8 |
| Otros checkpoints `tiny-random` de Qwen | variable | no disponible | segun base | no disponible | Pruebas de integracion de otras arquitecturas |

La comparativa se limita al ecosistema Qwen4 porque no se dispone de datos de benchmarks ni de especificaciones cerradas de alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no ha sido entrenado; cualquier salida es ruido y no debe interpretarse como respuesta.
- No apto para produccion: no usar para atencion al cliente, generacion de codigo ni ninguna tarea con valor semantico.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base `Qwen/Qwen4-35B-A3B-FP8`.
- Idiomas no declarados: no hay garantia de cobertura linguistica.
- Dependencias fragiles: requiere una build de Transformers con soporte nativo Qwen4 MoE FP8 (probada con snapshot 5.27.0), el paquete `kernels` y `trust_remote_code=True`.
- SGLang no incluye `qwen4_moe` en main; hay que fijar la rama `qwen4` al commit indicado.
- Geometria FP8 adaptada: los bloques 32x32 son una modificacion deliberada del checkpoint tiny y no representan el esquema 128x128 del base; los resultados de rendimiento no son extrapolables.
- El limite de 30 MB por archivo safetensors se supera por las dos matrices de tokens BF16 de 248.320 filas (31.784.960 bytes), por lo que el repo no cumple esa preferencia.
- Riesgo de alucinacion: total, al no existir conocimiento aprendido.
- Sesgos: no evaluables en un checkpoint sin entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiny-random/qwen4-moe-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio SGLang (rama `qwen4`, commit `b69214f35e86050e9e7663fefb0836c2b630b323`): https://github.com/sgl-project/sglang
- Documentacion de Transformers: https://huggingface.co/docs/transformers
