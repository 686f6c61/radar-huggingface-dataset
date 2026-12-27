# yujiepan/glm-5.4-tiny-random

## Resumen

`yujiepan/glm-5.4-tiny-random` es un checkpoint de juguete (18.068.370 parámetros según los metadatos del Hub) inicializado de forma aleatoria, construido por el usuario yujiepan a partir de la arquitectura de `zai-org/GLM-5.4`. No es un modelo entrenado: su propósito declarado es servir de banco de pruebas para depurar la implementación de la arquitectura GLM-5.4 (`glm_loop`), el pipeline multimodal y las rutas de cuantización MXFP8 en Transformers, vLLM y SGLang.

El interés técnico reside en que replica las decisiones estructurales del modelo grande a escala mínima: bucle de capas (`prelude` / `loop` / `coda`), mezcla de expertos con expertos compartidos, atención dispersa con indexador DSA, sliding window, capas MTP y codificador de visión. De este modo se pueden validar kernels, sharding por tensor parallelism y restricciones de forma de las operaciones MXFP8 sin necesidad de un clúster de GPUs ni de pesos de cientos de gigabytes.

Es relevante ahora porque el checkpoint original de GLM-5.4 ocupa 780,24 GB repartidos en 282 ficheros safetensors, lo que hace inviable la depuración rápida. Esta versión reducida cabe en 28,81 MB (un único `model.safetensors`) y permite reproducir errores de integración concretos, como los límites de anchura divisibles por 32 que impone el cuantizador MXFP8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GLM-5.4 (`glm_loop`), transformer con regiones de bucle, MoE y atención dispersa con indexador DSA |
| Parámetros totales | 18.068.370 (metadatos del Hub); el repositorio base declara 2,76 B en BF16, 751,23 B en F8_E4M3 y 23,48 B en U8 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la ventana deslizante del bucle es de 128) |
| Tipos de cuantización | MXFP8 E4M3 1x32 con escalas U8 UE8M0, exclusiones en BF16 y sesgo del router en FP32; la carga de ejemplo usa BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, 28,81 MB) |
| Modalidades | texto + imagen + vídeo como entrada, texto como salida (pipeline `image-text-to-text`) |
| Capas físicas de texto | 6: prelude 3, loop 2 × 2 ciclos, coda 1 |
| Capas densas / MoE | 3 densas / 3 MoE, más una capa MTP MoE (capa física 6) |
| Ancho residual / MLP denso / experto | 32 / 128 / 128 |
| Cabezas Q / KV | 8 / 8 |
| Dimensiones QK NoPE / RoPE / value | 64 / 64 / 64 |
| Rangos Q LoRA / KV LoRA | 128 / 512 |
| Indexador DSA (cabezas / dimensión / top-k) | 32 / 128 / 2048 |
| Expertos enrutados / por token / compartidos | 16 / 8 / 1 |
| Codificador de visión | profundidad 2, hidden 128, 2 cabezas, intermedio 256; salida 32, proyección 64 |
| Parche / temporal / merge / tamaño de imagen | 14 / 2 / 2 / 448 |
| Vocabulario | 154.880, matrices de tokens sin atar (untied) |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo reproduce el esqueleto de GLM-5.4 en versión reducida. El bloque de texto se organiza en tres regiones: un `prelude` de 3 capas físicas, una región de bucle con 2 capas físicas recorridas 2 veces (4 ciclos efectivos de cómputo) y una `coda` de 1 capa, frente a las 78 capas físicas del original (prelude 26, loop 28 × 2, coda 24). El ancho residual es 32 y el MLP denso 128, con 3 capas densas iniciales seguidas de capas MoE de 16 expertos enrutados, 8 activos por token y 1 compartido; el original usa 256 expertos enrutados con 8 activos y 1 compartido, y 3 capas densas frente a 75 MoE.

La atención mantiene los mismos hiperparámetros de forma que el modelo grande en los componentes clave: KV LoRA de rango 512, anchura RoPE de 64, indexador DSA de 32 cabezas × 128 con top-k 2048, ventana deslizante de 128 en la región de bucle y compuertas de amortiguación (`damp gates`) una por ciclo. El indexador se comparte con la misma cadencia: completo en las tres primeras capas y después cada cuarta. Las 8 cabezas Q/KV y la anchura de 64 por cabeza (NoPE y value) se reducen desde las 64 cabezas y dimensiones 192/64/256 del original. Se incluye una capa MTP (multi-token prediction) adicional como capa física 6.

El checkpoint se almacena con la misma precisión que el original: MXFP8 E4M3 en bloques 1x32 con escalas U8 UE8M0, exclusiones en BF16 para determinados tensores y sesgo del router en FP32. Las dos matrices de tokens de 154.880 filas sin atar suman 19.824.640 bytes en BF16. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO: el modelo es explícitamente de inicialización aleatoria y su único objetivo es el test y la depuración.

## Capacidades

- Generación de texto autoregresiva con la pila `glm_loop`.
- Procesamiento de entradas multimodales: imagen, vídeo (con `VideoMetadata` y muestreo de fotogramas) y combinaciones de texto, imagen y vídeo en un mismo mensaje.
- Plantilla de chat conversacional mediante `apply_chat_template` del procesador.
- Predicción multi-token (capa MTP) presente en la arquitectura.
- Atención dispersa con indexador DSA y top-k configurable a nivel de arquitectura.
- Inferencia en Transformers con `attn_implementation="sdpa"` y en vLLM con tensor parallelism 4 (verificado en H800 SM90).
- No dispone de capacidades entrenadas: al estar inicializado aleatoriamente, no razona, no genera código útil ni responde con coherencia. Las capacidades listadas son estructurales, no funcionales.

## Casos de uso

- Depuración de la implementación `glm_loop` en Transformers: permite ejecutar el grafo completo (prelude, bucle, coda, MTP) en una sola GPU con 28,81 MB de pesos y detectar errores de forma o de configuración antes de pasar al checkpoint de 780,24 GB.
- Validación de integraciones de vLLM: el autor verificó la ruta TP=4 con `--mm-encoder-tp-mode data` sobre 4×H800 (SM90), lo que sirve como test de regresión de PRs de cuantización MXFP8.
- Comprobación de restricciones de forma para MXFP8: el checkpoint reproduce el fallo `MXFP8 input width w is not a multiple of 32` con anchuras 4, 8, 12, 16, 20, 24 y 28, y confirma que 32 es la anchura mínima legal.
- Test de kernels de expertos: obliga a usar `experts_implementation="eager"` para evitar logits NaN en los kernels agrupados FP8 de Transformers con matrices K=32/128, por lo que sirve para reproducir y corregir ese comportamiento.
- Pruebas de pipeline multimodal: entradas de imagen 56×56 y vídeo de 4 fotogramas a 2 fps permiten validar el troceado 14/2/2/448 y la proyección de visión sin carga de memoria.
- Integración continua de servidores de inferencia: al caber en 28,81 MB, se puede incluir en suites de CI que arranquen vLLM o Transformers y verifiquen que el modelo emite tokens sin excepciones.
- Evaluación de SGLang en SM90: documenta el error `The quantization method mxfp8 is not supported for the current GPU. Minimum capability: 100` y el fallo de `GlmLoopTextConfig` sin `full_attention_layer_ids`, útil como caso de prueba para esas rutas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al tratarse de un modelo con pesos inicializados aleatoriamente, las métricas de calidad (MMLU, HumanEval, GSM8K y similares) no son aplicables.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en BF16 para los 18.068.370 parámetros; el fichero de pesos ocupa 28,81 MB, por lo que la inferencia cabe en cualquier GPU consumer, e incluso en CPU.
- GPU verificadas: 1×H800 para Transformers y 4×H800 (SM90) para vLLM con TP=4.
- GPU consumer: sí, cualquier RTX con soporte de BF16; no se han publicado pruebas específicas en RTX 4090.
- Backends de despliegue: Transformers (`AutoModelForImageTextToText`, `sdpa`, `device_map="cuda"`), vLLM (PR #77220, commit `f7cfc345b990792972fa1fbde2c08fbc2e52ae18`, compilado desde fuente con CUDA 13.0, GCC 14.3 y `TORCH_CUDA_ARCH_LIST=9.0`), y SGLang con reservas.
- Notas de despliegue en vLLM: requiere el override público de ModelOpt MXFP8 (39 capas densas `HummingMxfp8LinearKernel`, 3 `HummingIndexedExperts`, con fallback de activaciones W8A16 registrado), `HUMMING_MAX_PARALLEL_BUILD_WORKERS=1`, `--mm-encoder-tp-mode data` porque 2 cabezas de visión no son divisibles por TP=4, y atención optimizada con CUDA graphs por defecto.
- SGLang: no verificado en SM90. La ruta nativa `--quantization mxfp8` exige SM100 o superior; la alternativa `--moe-runner-backend lora_marlin` falla por el atributo ausente `full_attention_layer_ids`; y DeepGEMM rechaza la forma `(128, 32)` porque requiere N % 64 == 0 y K % 128 == 0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yujiepan/glm-5.4-tiny-random | 18.068.370 | no disponible (ventana de bucle 128) | texto, imagen, vídeo → texto | no disponible | Hugging Face, safetensors 28,81 MB |
| zai-org/GLM-5.4 | no disponible (2,76 B BF16, 751,23 B F8_E4M3, 23,48 B U8 en el checkpoint) | no disponible | texto, imagen, vídeo → texto | no disponible | Hugging Face, 282 ficheros safetensors, 780,24 GB |

No se dispone de información sobre otros modelos comparables de la misma categoría (checkpoints aleatorios de depuración de arquitecturas GLM) en la documentación proporcionada.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: las salidas carecen de sentido. No debe usarse para generación, evaluación de calidad ni ninguna tarea productiva.
- Licencia no disponible: no se puede confirmar si se permite el uso comercial. El modelo deriva de `zai-org/GLM-5.4`, cuya licencia tampoco figura en la información disponible.
- Idiomas no disponibles: no hay datos sobre cobertura lingüística.
- Restricción de anchura MXFP8: las anchuras residuales deben ser múltiplos de 32; anchuras menores fallan en `model.language_model.layers.0.self_attn.q_a_proj.weight`.
- Kernels de expertos FP8: con matrices K=32/128 es necesario `experts_implementation="eager"` para evitar logits NaN.
- Tensor parallelism: 2 cabezas de visión impiden TP=4 en el codificador visual, de ahí `--mm-encoder-tp-mode data`.
- SGLang no está verificado en SM90 y presenta fallos conocidos en las rutas de cuantización MXFP8 y en la configuración `GlmLoopTextConfig`.
- vLLM exige compilar un PR concreto desde fuente y una biblioteca de compatibilidad de CUDA 13 en `LD_LIBRARY_PATH` para drivers anteriores a CUDA 13.
- El tamaño del repositorio figura como 0.0 GB en los metadatos del Hub, mientras que la model card indica 28,81 MB para `model.safetensors`; existe una discrepancia menor en la metadata.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yujiepan/glm-5.4-tiny-random
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- vLLM PR #77220: no disponible (el commit citado es `f7cfc345b990792972fa1fbde2c08fbc2e52ae18`)
- SGLang PR #60922: no disponible (referenciado en la model card)
- Paper, blog o demo: no disponible
