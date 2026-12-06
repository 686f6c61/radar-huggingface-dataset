# yujiepan/qwen4-moe-fp8-tiny-random

## Resumen

`yujiepan/qwen4-moe-fp8-tiny-random` es un checkpoint de juguete (tiny model) inicializado de forma aleatoria, derivado del modelo `Qwen/Qwen4-35B-A3B-FP8`. Lo publica el usuario yujiepan en Hugging Face con el proposito explicito de servir como banco de pruebas para depuracion e integracion de la arquitectura Qwen4 MoE en FP8. No es un modelo entrenado ni utilizable para tareas reales: sus pesos son aleatorios y su unico valor es tecnico, como fixture de pruebas.

El modelo conserva la topologia de la arquitectura original (Qwen4MoE con mezcla de expertos, atencion hibrida de capas lineales y QSA, torre de vision, tabla PLE y cabecera MTP) pero reduce drasticamente las dimensiones: 8 capas en lugar de 40, hidden size de 32 en lugar de 2.048, 32 expertos enrutados en lugar de 256 y una tabla PLE de 9.216 filas en lugar de 160 millones. El resultado son unos 20,6 millones de parametros totales y un unico fichero `model.safetensors` de 37,9 MB.

Su relevancia es acotada pero concreta: permite validar rutas de ejecucion (kernels Triton de block-FP8, servido con SGLang en TP=4, procesador multimodal con `trust_remote_code`) sin necesidad de cargar el checkpoint original de 60 GB. Es, en la practica, un test de integracion empaquetado como modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoE (transformer MoE hibrido con atencion lineal + QSA, torre de vision y cabecera MTP) |
| Parametros totales | 20.579.939 |
| Parametros activos | no disponible (top-k = 8 sobre 32 expertos enrutados en el checkpoint tiny) |
| Longitud de contexto | no disponible (la configuracion de servido de ejemplo usa 2.048) |
| Tipos de cuantizacion | FP8 E4M3 con bloques 32x32 y escalas F32 por experto; resto de proyecciones en BF16; tabla PLE en FP8 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, 37,9 MB) |

## Arquitectura y entrenamiento

El checkpoint replica la arquitectura Qwen4MoE del modelo base pero con dimensiones reducidas. Mantiene el ciclo de atencion de 3 capas lineales mas 1 QSA (dos ciclos en total), con 16 cabezas Q y 2 cabezas KV de dimension 64, y M-RoPE intercalado con reparto `[3, 3, 2]` sobre los 16 valores rotatorios. La capa MoE usa 32 expertos enrutados con top-k 8 y tamano intermedio 128 tanto para expertos como para el experto compartido. Incorpora Hyper-Connections con rango de mezcla 4, una capa MTP con fusion HC y embeddings de token compartidos, y una torre de vision de 2 capas con hidden 64 y salida 32, parches 16x16, parche temporal 2 y merge 2.

La innovacion tecnica del checkpoint esta en la adaptacion de la cuantizacion FP8: los bloques originales de 128x128 no dividen las particiones reducidas de experto, por lo que se adoptan bloques 32x32 con escalas F32. Segun la model card, con hidden 8 y 16 la ruta Triton de SGLang falla por la restriccion `K >= 32`; con ancho de experto 64 el shard TP=4 de gate/up es rechazado por block-N 32; con ancho 96 el shard de 24 filas tambien se rechaza. Hidden 32 y ancho de experto 128 son la geometria minima que pasa TP=4. Se preservan el vocabulario de 248.320 tokens, los ids especiales, los embeddings y cabecera BF16 sin atar, los ordenes n-gram de PLE, el numero de cabeceras y los 128 shards de tabla; solo se reduce la capacidad auxiliar de hash (`ngram_vocab_size_base` de 10.000.000 a 512).

No hay entrenamiento: los pesos son aleatorios. La model card no documenta tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto: la arquitectura la soporta, pero con pesos aleatorios la salida es ruido sin valor semantico.
- Razonamiento, codigo y matematicas: no evaluables en un checkpoint random.
- Vision: pipeline `image-text-to-text` con torre de vision funcional a nivel de forma (imagenes y video como entradas).
- Video: el procesador acepta frames con `VideoMetadata` y `do_sample_frames=False`.
- Tool calling y function calling: la arquitectura base lo contempla; no verificable aqui.
- Agentes y razonamiento multi-paso: no verificable con pesos aleatorios.
- Multilingue: no disponible.
- Capacidades especiales: etiquetas think y modo de razonamiento pertenecen al modelo base; en este checkpoint no son funcionales.

## Casos de uso

- Pruebas de integracion de la arquitectura Qwen4MoE en Transformers: cargar el checkpoint con `Qwen4MoeForConditionalGeneration` y `dtype=torch.bfloat16` para verificar que la clase, el procesador y las formas de tensor son correctas antes de pasar al modelo completo.
- Validacion de kernels Triton de block-FP8: ejecutar la ruta de expertos FP8 con bloques 32x32 y comprobar que no hay errores de forma ni de escalas en `kernels`.
- CI de SGLang: levantar el servidor con `--tp-size 4`, `--moe-runner-backend triton` y `--fp8-gemm-backend triton` para comprobar que el pipeline de servido, las CUDA graphs y el offload de la tabla PLE funcionan en un nodo concreto.
- Pruebas de compatibilidad de driver CUDA: verificar el workaround de `LD_LIBRARY_PATH` con la libreria de compatibilidad CUDA 13 en nodos con driver R535.
- Desarrollo del procesador multimodal: probar `apply_chat_template` con entradas de imagen y video, `VideoMetadata` y decodificacion de salidas sin coste de memoria.
- Regresion de tokenizer y vocabulario: validar que los 248.320 tokens, ids especiales y matrices de embedding/cabecera sin atar se cargan con las formas esperadas.
- Benchmark de arranque y latencia de carga: medir tiempos de carga y memoria en un entorno de 4 GPUs con un checkpoint de 37,9 MB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un checkpoint con pesos aleatorios, cualquier metrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; el checkpoint pesa 37,9 MB en safetensors y se carga en BF16/FP8 segun la ruta. La tabla PLE se mantiene en memoria de host mediante el offload pineado por defecto de SGLang.
- GPU recomendadas: el ejemplo verificado usa TP=4, por lo que se necesitan 4 GPUs; no se especifica modelo concreto en la informacion disponible.
- GPU consumer: cabe en cualquier GPU consumer moderna por tamano, pero la ruta verificada exige TP=4 y kernels Triton de block-FP8, lo que limita el despliegue realista a entornos multi-GPU.
- Opciones de despliegue: Transformers (build con soporte nativo Qwen4 MoE FP8, probado con snapshot de desarrollo 5.27.0), paquete `kernels` para los kernels Triton, y SGLang en la rama `qwen4` (commit `b69214f35e86050e9e7663fefb0836c2b630b323`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| yujiepan/qwen4-moe-fp8-tiny-random | 20,6 M | no disponible | no disponible | Fixture de pruebas de Qwen4 MoE FP8 |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B totales, 3B activos (segun nombre) | no disponible | no disponible | Modelo real multimodal |
| Otros tiny-random de Hugging Face | variable | variable | variable | Pruebas de integracion |

No se dispone de datos de rendimiento comparables porque el checkpoint no esta entrenado. La comparacion relevante es estructural: frente al modelo base, este reduce capas (40 a 8), hidden (2.048 a 32), expertos (256 a 32) y tabla PLE (160 M a 9.216 filas), manteniendo la topologia para pruebas.

## Limitaciones y advertencias

- Pesos aleatorios: las salidas no tienen significado; no usar en produccion, evaluacion ni demostraciones.
- No es un modelo entrenado: no hay datos de entrenamiento, alineacion ni RLHF.
- Licencia no disponible: no se puede asumir uso comercial; hay que consultar la licencia del modelo base `Qwen/Qwen4-35B-A3B-FP8`.
- Idiomas no declarados: no hay garantia de cobertura linguistica.
- Dependencias fragiles: requiere un build de Transformers con soporte Qwen4 MoE FP8 (snapshot 5.27.0), el paquete `kernels`, `trust_remote_code=True` y, para SGLang, una rama concreta con commit fijado.
- Restricciones de geometria: la ruta Triton de block-FP8 impone `K >= 32` y block-N 32; hidden 32 y ancho de experto 128 son el minimo verificado en TP=4.
- Compatibilidad CUDA: en drivers anteriores a CUDA 13 (por ejemplo R535) hay que anteponer la libreria de compatibilidad CUDA 13 en `LD_LIBRARY_PATH`.
- El limite de 30 MB de safetensors se supera por las dos matrices BF16 de 248.320 filas a hidden 32 (31.784.960 bytes); no se modifico el vocabulario para ocultarlo.
- Riesgo de confusion: el nombre sugiere un modelo Qwen4 real; conviene etiquetarlo claramente como fixture en cualquier pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/yujiepan/qwen4-moe-fp8-tiny-random
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- SGLang (rama qwen4, commit fijado): https://github.com/sgl-project/sglang/tree/b69214f35e86050e9e7663fefb0836c2b630b323
- Paquete `kernels` de Hugging Face: no disponible en la informacion proporcionada
- Paper o blog de Qwen4: no disponible en la informacion proporcionada
