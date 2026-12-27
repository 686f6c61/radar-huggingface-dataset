# tiny-random/glm-5.4

## Resumen

`tiny-random/glm-5.4` es un checkpoint diminuto con inicializacion aleatoria derivado de `zai-org/GLM-5.4`, publicado por el usuario `tiny-random` el 27 de diciembre de 2026. No es un modelo entrenado: la model card lo declara explicitamente como un modelo de juguete para pruebas y depuracion ("testing and debugging") de la arquitectura GLM-5.4 y de las herramientas que la soportan (Transformers, vLLM, SGLang).

Su interes no esta en las capacidades, que son inexistentes al no haber recibido entrenamiento, sino en que reproduce fielmente la topologia del modelo original a escala minima: mantiene el patron de capas con bucles (`glm_loop`), la mezcla de expertos (MoE), el indexador DSA, la capa MTP y la cuantizacion MXFP8 E4M3 con escalas UE8M0 compartidas, ademas de la modalidad multimodal texto + imagen + video a texto.

El repo ocupa unos 28,81 MB en un unico `model.safetensors` y el Hub declara 18.068.370 parametros de pesos completos, muy por debajo de los 751,23B elementos F8_E4M3 del checkpoint fuente (780,24 GB en 282 ficheros). Es util, por tanto, para validar integraciones y detectar errores de forma barata antes de ejecutar el modelo grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-5.4 (`glm_loop`), transformer con regiones en bucle, MoE y capa MTP; multimodal texto + imagen + video a texto |
| Parametros totales | 18.068.370 (metadatos del Hub); desglose de tensores: 10,43M BF16, 48 F32, 7,64M F8_E4M3, 238,66K U8 |
| Parametros activos | no disponible (el repo no publica cifra agregada; por configuracion: 16 expertos enrutados, 8 por token, 1 compartido) |
| Longitud de contexto | no disponible (la configuracion solo especifica ventana deslizante de 128 en las regiones de bucle e indexer DSA con top-k 2048) |
| Tipos de cuantizacion | MXFP8 E4M3 con bloques 1x32 y escalas U8 UE8M0; exclusiones en BF16; bias del router en FP32; tamano minimo de anchura 32 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, 28,81 MB) |

## Arquitectura y entrenamiento

La arquitectura replica el esquema de GLM-5.4 con las mismas reglas de construccion pero dimensiones reducidas. Hay 6 capas fisicas en lugar de 78: preludio de 3, region de bucle de 2 repetida 2 ciclos y coda de 1, frente a preludio 26, bucle 28 x 2 y coda 24 en el original. Se mantienen 3 capas densas y 3 MoE (una de ellas MTP), 8 cabezas Q y 8 KV, dimensiones QK NoPE/RoPE/value de 64/64/64 (frente a 192/64/256), rangos LoRA de Q y KV de 128 y 512, anchura de residuo 32, MLP denso 128 y expertos de 128. El enrutado usa 16 expertos con 8 activos por token y 1 compartido, y el indexador DSA conserva 32 cabezas, dimension 128 y top-k 2048, con el mismo patron de comparticion (completo en las tres primeras capas y despues cada cuatro). El vocabulario es de 154.880 entradas con matrices de tokens sin atar.

El encoder de vision se recorta a profundidad 2, oculto 128, 2 cabezas e intermedio 256; conserva los parches de 14, el factor temporal 2, el merge 2 y la resolucion de imagen 448. La model card documenta que la anchura minima de 32 es un requisito del cuantizador MXFP8 y que las anchuras TP=4 legales por debajo de 32 (4, 8, 12, 16, 20, 24 y 28) fallan en `model.language_model.layers.0.self_attn.q_a_proj.weight`. No hay datos de entrenamiento: los pesos son aleatorios, sin pretraining, RLHF ni DPO.

## Capacidades

- No tiene capacidades aprendidas: al ser un modelo con inicializacion aleatoria, la generacion de texto es incoherente y no debe usarse en tareas reales.
- Conserva la interfaz multimodal completa: acepta texto, imagen y video en el mismo prompt y produce texto (`image-text-to-text`), segun el ejemplo de la model card con `AutoProcessor` y `AutoModelForImageTextToText`.
- Soporta plantilla de chat conversacional y el procesado de metadatos de video (`VideoMetadata` con `total_num_frames`, `fps` y `frames_indices`).
- Reproduce los mecanismos de inferencia del modelo grande: regiones en bucle, ventana deslizante de 128, indexador DSA con top-k 2048 y decodificacion especulativa mediante capa MTP.
- No dispone de tool calling, razonamiento multi-paso, modo pensamiento ni capacidades multilingues verificables.

## Casos de uso

- Pruebas de integracion de Transformers: validar que `AutoModelForImageTextToText` y `AutoProcessor` cargan el checkpoint, aplican la plantilla de chat y ejecutan `generate` con entradas combinadas de texto, imagen y video en pocos segundos y con menos de 1 GB de VRAM.
- Depuracion de kernels MXFP8: comprobar el comportamiento de los cuantizadores de bloque 1x32 con escalas UE8M0 y reproducir el error de anchura no divisible por 32 en shards TP=4 antes de portar cambios al modelo de 751B.
- Validacion de despliegue TP=4 en vLLM y SGLang: el repo documenta los backends verificados y los fallos conocidos (SGLang requiere SM100+ para MXFP8 nativo; `lora_marlin` falla con `AttributeError` sobre `full_attention_layer_ids`), por lo que sirve como test de regresion barato de esas rutas.
- Desarrollo de kernels y adaptadores: un modelo de 18M parametros con la misma topologia permite iterar sobre `experts_implementation="eager"`, `--mm-encoder-tp-mode data` y graficos CUDA sin reservar nodos de 4xH800.
- Formacion de equipos y demos de arquitectura: inspeccionar el grafo de capas (preludio, bucle, coda, MTP) con `print(model)` para explicar el diseno `glm_loop` sin cargar 780 GB de pesos.
- Integracion continua: incluir el checkpoint en tests automaticos de subida y descarga del Hub, verificando el tamano de 28,81 MB y la coherencia de los tensores BF16, F32, F8_E4M3 y U8.
- Validacion de pipelines multimodales: comprobar que las resoluciones de 448 px, el factor temporal 2 y el merge 2 se propagan correctamente desde el preprocesador hasta el encoder de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo de inicializacion aleatoria, las metricas de calidad (MMLU, HumanEval, GSM8K u otras) no serian significativas.

Los unicos datos de ejecucion documentados son de compatibilidad: Transformers con 1xH800 y vLLM con TP=4 sobre 4xH800 (SM90) procesan entradas de texto, imagen, video y combinadas; la ruta vLLM emplea una compilacion desde el PR #77220 (commit `f7cfc345b990792972fa1fbde2c08fbc2e52ae18`), `HUMMING_MAX_PARALLEL_BUILD_WORKERS=1`, 39 capas densas `HummingMxfp8LinearKernel` y 3 `HummingIndexedExperts`.

## Requisitos de hardware

- VRAM estimada: el conjunto de pesos ocupa 28,81 MB; con activaciones y cache el modelo cabe holgadamente por debajo de 1 GB en BF16, y aun menos en MXFP8.
- GPU recomendadas: cualquier GPU con soporte de BF16 para Transformers. La cuantizacion MXFP8 se documento con exito en H800 (SM90) bajo vLLM TP=4 y 1xH800 en Transformers.
- GPU de consumo: cabe en cualquier RTX con 8 GB o mas; no se han publicado pruebas en SM80/SM89, donde MXFP8 nativo no esta soportado (SGLang exige SM100+ para `--quantization mxfp8`).
- Opciones de despliegue: Transformers (`AutoModelForImageTextToText`, `attn_implementation="sdpa"`, `dtype=torch.bfloat16`); vLLM a partir del PR #77220 con override publico ModelOpt MXFP8 y `--mm-encoder-tp-mode data`; SGLang no verificado en SM90 y con fallos documentados. No hay ficheros GGUF publicados, por lo que llama.cpp u Ollama no son opciones directas.
- Latencia y throughput: no disponibles. Los unicos ajustes de rendimiento recomendados son `experts_implementation="eager"` en Transformers, para evitar logits NaN de los kernels agrupados FP8 con matrices K=32/128, y graficos CUDA junto con atencion optimizada por defecto en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Uso previsto |
|---|---|---|---|---|---|
| `tiny-random/glm-5.4` | 18.068.370 | no disponible (ventana 128 en bucle, top-k DSA 2048) | `glm_loop` MoE multimodal escalada | no disponible | Pruebas y depuracion |
| `zai-org/GLM-5.4` (modelo base) | 751,23B F8_E4M3 (780,24 GB, 282 ficheros) | no disponible | `glm_loop` MoE multimodal, 78 capas fisicas | no disponible | Inferencia real |
| Otros checkpoints aleatorios de la familia `tiny-random` | no disponible | no disponible | reproduccion a escala de sus modelos fuente | no disponible | Pruebas y depuracion |

El modelo no compite con modelos de su tamano en calidad: frente a modelos entrenados de ~20M parametros, la diferencia es que este nunca ha visto datos y su unico valor es estructural. La comparativa relevante es contra `zai-org/GLM-5.4`, del que reproduce la topologia con 780,24 GB menos de pesos y el mismo formato de cuantizacion.

## Limitaciones y advertencias

- Pesos aleatorios: no genera texto, codigo ni descripciones utiles; cualquier salida debe tratarse como ruido. No usar en produccion.
- La licencia no esta disponible en el Hub; al derivar de `zai-org/GLM-5.4`, las condiciones de uso comercial dependen de la licencia del modelo base, que tampoco se indica en la informacion consultada.
- La tarjeta advierte de un defecto concreto en Transformers: los kernels FP8 agrupados de expertos producen logits NaN con matrices K=32/128; se requiere `experts_implementation="eager"`.
- La anchura del residuo (32) es el minimo legal de MXFP8; anchuras TP=4 menores fallan en `q_a_proj.weight`, y las de 128 obligarian a matrices de tokens BF16 de 79.298.560 bytes.
- SGLang no esta verificado en SM90: `--quantization mxfp8` exige capacidad 100 o superior, `--moe-runner-backend lora_marlin` falla con `AttributeError` sobre `full_attention_layer_ids` en el PR #60922, y DeepGEMM rechaza la forma `(128, 32)`.
- En vLLM la ruta MXFP8 requiere una compilacion concreta (PR #77220, commit `f7cfc345b990792972fa1fbde2c08fbc2e52ae18`, CUDA 13.0, GCC 14.3, `TORCH_CUDA_ARCH_LIST=9.0`), con dependencias preinstaladas y una libreria de compatibilidad CUDA 13 al principio de `LD_LIBRARY_PATH` para drivers anteriores a CUDA 13.
- El problema de exclusion de FP8 en dos cabezas de vision obliga a usar `--mm-encoder-tp-mode data`, porque 2 cabezas no se dividen con TP=4.
- La model card no documenta sesgos, riesgos de alucinacion, idiomas ni contexto maximo, por lo que no hay cobertura de esos puntos mas alla de su naturaleza aleatoria.

## Enlaces

- Modelo en el Hub: https://huggingface.co/tiny-random/glm-5.4
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- PR de vLLM #77220: https://github.com/vllm-project/vllm/pull/77220
- PR de SGLang #60922: https://github.com/sgl-project/sglang/pull/60922
