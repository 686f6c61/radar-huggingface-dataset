# yujiepan/qwen4-moe-tiny-random

## Resumen

`yujiepan/qwen4-moe-tiny-random` es un checkpoint de inicialización aleatoria (random-init) construido por el usuario yujiepan a partir de la arquitectura de `Qwen/Qwen4-35B-A3B`. No es un modelo entrenado ni utilizable para tareas reales: su propósito es servir como fixture de pruebas para validar la carga de tensores, el runtime de inferencia y el pipeline de multimodalidad de la familia Qwen4 MoE. Con 5.445.851 parámetros reales (frente a los 56,82B en BF16 del modelo fuente) y un único archivo `model.safetensors` de 10,94 MB, reproduce fielmente el contrato de carga del original: clase `Qwen4MoeForConditionalGeneration`, embeddings y cabeza LM sin atar, tabla PLE fragmentada en 128 shards y esquema de pesos `mtp.*`.

La relevancia es puramente de ingeniería: permite a desarrolladores de runtimes (TokenSpeed, SGLang, Transformers) verificar que sus implementaciones aceptan el layout exacto de tensores de Qwen4 MoE sin necesidad de descargar 113,65 GB ni de disponer de GPUs Hopper de gran capacidad. La model card documenta explícitamente que la generación y la aceptación del draft especulativo no son significativas, ya que los pesos son aleatorios.

Arquitectónicamente conserva las innovaciones del modelo fuente en versión reducida: ciclo de atención híbrido (3 capas lineales + 1 QSA), 32 expertos enrutados con top-k 8, Hyper-Connections con rango de mezcla 4, cabezas PLE con órdenes n-grama 2 y 3, y una cabeza MTP (multi-token prediction) con fusión HC. El contexto máximo configurado en los ejemplos de serving es de 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoE (transformer MoE híbrido con atención lineal + QSA, PLE y MTP) |
| Parametros totales | 5.445.851 (5,45M) |
| Parametros activos | no disponible (top-k 8 sobre 32 expertos enrutados) |
| Longitud de contexto | 2.048 tokens (configurado en el ejemplo de serving) |
| Tipos de cuantizacion | BF16 nativo; KV cache NVFP4 soportada por TokenSpeed |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |
| Vocabulario | 248.320 tokens, embeddings sin atar |
| Capas del backbone | 8 |
| Hidden size | 8 |
| Cabezas Q/KV; dim de cabeza | 16/2; 64 |
| Cabezas KV lineales; dim | 4/8; 32 |
| Expertos enrutados / top-k | 32 / 8 |
| Tamano intermedio experto/compartido | 128 / 128 |
| Hyper-Connections / rango de mezcla | 4 / 4 |
| Cabezas QSA / dim / presupuesto / compresion | 4 / 128 / 2.048 / 4 |
| Capas PLE / ordenes n-grama / cabezas por orden | 2 / 2,3 / 8 |
| Filas PLE / columnas embedding / dtype | 9.216 / 1 / BF16 |
| Base de hash PLE | 512 (layout primo oficial) |
| Profundidad vision / hidden / salida | 2 / 64 / 8 |
| Patch vision / temporal / merge | 16 / 2 / 2 |
| MTP | 1 capa QSA, fusion HC, embeddings compartidos |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El checkpoint replica el contrato arquitectónico de Qwen4-35B-A3B con dimensiones drásticamente reducidas. El backbone consta de 8 capas con hidden size 8, frente a las 40 capas y 2.048 de hidden del original. La atención sigue el ciclo híbrido del modelo fuente: tres capas de atención lineal con 4 cabezas clave y 8 de valor (dim 32) seguidas de una capa QSA (Query-Key Sparse Attention) con 4 cabezas de dimensión 128, presupuesto de 2.048 tokens y factor de compresión 4. Se mantienen dos ciclos completos de este patrón. La atención Q/KV estándar usa 16 cabezas Q y 2 KV con dimensión 64, y el M-RoPE intercalado se adapta a esta dimensión dividiendo sus 16 valores rotatorios como `[3, 3, 2]` en lugar de `[11, 11, 10]`.

La capa MoE contiene 32 expertos enrutados (frente a 256) con top-k 8 y tamaño intermedio 128 tanto para expertos enrutados como compartidos. Las Hyper-Connections mantienen 4 conexiones con rango de mezcla 4. El módulo PLE (Probabilistic Lookup Embeddings) conserva los órdenes n-grama 2 y 3, 8 cabezas por orden, el algoritmo de hash/primos y la convolución dilatada, pero reduce la capacidad auxiliar de hash a 9.216 filas con una sola columna de embedding y base de hash 512. La cabeza MTP mantiene una capa QSA con fusión HC y embeddings de token compartidos.

No hay entrenamiento: los pesos son inicialización aleatoria. La model card no reporta tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO porque el modelo no ha sido entrenado. El único "entrenamiento" implícito es el diseño de ingeniería para que el checkpoint cargue con el loader nativo (`Qwen4MoeForConditionalGeneration`) y sea compatible con el runtime Qwen4-Exp de TokenSpeed, incluyendo el draft MTP empaquetado.

## Capacidades

- Carga y ejecución del layout de tensores de Qwen4 MoE: valida el contrato de `Qwen4MoeForConditionalGeneration`, embeddings BF16 sin atar de 248.320 filas, tabla PLE sharded en 128 vías y esquema `mtp.*`.
- Soporte de multimodalidad de entrada: el pipeline declarado es `image-text-to-text` y el processor acepta imágenes (RGB) y vídeo (frames con `VideoMetadata` y timestamps), aunque el gateway de TokenSpeed solo renderiza texto.
- Verificación de decodificación especulativa: incluye cabeza MTP que TokenSpeed puede usar con `--speculative-algorithm MTP` y `--speculative-num-steps 3`.
- Verificación de KV cache cuantizada: soporta el path NVFP4 QSA KV cache de TokenSpeed.
- Compatibilidad con Transformers: implementación nativa en la rama main (probada con snapshot de desarrollo 5.27.0) y fallback con `trust_remote_code=True` para el processor.
- Compatibilidad con TokenSpeed: runtime Qwen4-Exp verificado sobre H20 con backend FlashInfer CUTLASS MoE.
- No soporta tool calling, agentes, razonamiento ni generación de texto coherente: los pesos aleatorios producen salidas sin sentido.

## Casos de uso

- Test de integración de runtimes de inferencia: usar el checkpoint como fixture en CI para verificar que una nueva versión de TokenSpeed, SGLang o Transformers carga correctamente el layout Qwen4 MoE sin descargar 113,65 GB. Es el caso de uso principal y el único documentado por el autor.
- Validación de kernels MoE: comprobar que un backend CUTLASS o FlashInfer agrupa correctamente los 32 expertos con top-k 8 y produce tensores de forma esperada, antes de pasar al modelo completo.
- Pruebas de decodificación especulativa: verificar que el pipeline MTP con 3 pasos y draft graph overlap arranca y ejecuta sin errores de forma, aunque la tasa de aceptación no sea significativa.
- Test de KV cache NVFP4: validar la ruta de cuantización NVFP4 de la cache QSA en TokenSpeed sobre una GPU Hopper, comprobando que el almacenamiento y recuperación de claves/valores no rompe el grafo CUDA.
- Desarrollo del processor multimodal: ejercitar el procesado de imágenes y vídeo (frames, timestamps, patches 16x2, merge 2) contra un checkpoint pequeño que no requiere GPU de gran memoria.
- Verificación del tokenizer y vocabulario: comprobar el manejo de los 248.044 tokens base y 33 tokens especiales, y detectar el fallo de `unknown token id` cuando los pesos aleatorios muestrean una de las 243 filas reservadas (ids 248.077-248.319).
- Pruebas de compatibilidad de drivers y toolchain: el ejemplo de TokenSpeed documenta la necesidad de una librería de compatibilidad CUDA 13 en `LD_LIBRARY_PATH` en nodos con driver R535, lo que convierte al checkpoint en un test útil de ese entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que, al ser un checkpoint de inicialización aleatoria, la generación y la aceptación del draft especulativo no son significativas y no deben interpretarse como métricas de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 10,94 MB en BF16; con overhead de runtime y cache NVFP4, el ejemplo de TokenSpeed usa `--gpu-memory-utilization 0.3` sobre una H20, lo que supone varios GB reservados por el runtime más que por los pesos.
- GPU recomendadas: el ejemplo verificado usa una H20 (SM90) con backend FlashInfer CUTLASS MoE; por tanto, GPU Hopper (H20, H100) son el objetivo documentado. No se documenta funcionamiento en GPUs consumer.
- Cabe en consumer GPU: no hay evidencia documentada. El tamaño de pesos (10,94 MB) cabría en cualquier GPU moderna, pero la ruta verificada requiere SM90 y kernels CUTLASS.
- Opciones de despliegue: TokenSpeed (`tokenspeed serve`, runtime Qwen4-Exp, verificado), Transformers con `Qwen4MoeForConditionalGeneration` (verificado), SGLang con rama `qwen4` que aliasa el tipo al runtime Qwen4Exp (mencionado, no verificado en el ejemplo). vLLM y SGLang main públicos no incluyen aún un modelo `qwen4_moe`.
- Latencia y throughput: no disponibles. La primera ejecución de TokenSpeed compila en JIT el módulo CUTLASS MoE y tarda varios minutos; el resto de métricas no se reportan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yujiepan/qwen4-moe-tiny-random | 5,45M | 2.048 | texto, imagen, vídeo | no disponible | Hugging Face, 51 descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | 56,82B BF16 (35B activos segun nombre) | no disponible | texto, imagen, vídeo | no disponible | Hugging Face |
| Otros checkpoints tiny-random de yujiepan | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación relevante es contra el modelo base: el tiny-random conserva arquitectura, modalidades y contrato de carga, pero reduce capas (40→8), hidden (2.048→8), expertos (256→32), filas PLE (160M→9.216) y profundidad de visión (27→2). No se dispone de información sobre otros checkpoints comparables de la misma familia.

## Limitaciones y advertencias

- Pesos de inicialización aleatoria: el modelo no ha sido entrenado y no produce salidas coherentes. No debe usarse para inferencia real, evaluación de calidad ni producción.
- Generación no significativa: la model card advierte que la generación y la aceptación del draft MTP no son métricas válidas con pesos aleatorios.
- Fallo de token reservado: los pesos aleatorios pueden muestrear una de las 243 filas reservadas del tokenizer (ids 248.077-248.319), lo que provoca un error `unknown token id` en la respuesta. Los tests deben usar prompts cuya continuación greedy permanezca en el vocabulario decodificable.
- Gateway de TokenSpeed solo texto: el renderer de chat del gateway procesa únicamente mensajes de texto, por lo que la ruta de imagen no se ejercita en ese ejemplo; para probar visión hay que usar el ejemplo de SGLang.
- Soporte de runtime limitado: vLLM y SGLang main públicos no incluyen `qwen4_moe`; SGLang requiere la rama `qwen4` y TokenSpeed requiere versiones nightly concretas (`0.1.1.post20261205` y `tokenspeed-kernel 0.1.5.post20261205`).
- Dependencia de toolchain CUDA 13: en nodos con driver R535 es necesario anteponer una librería de compatibilidad CUDA 13 en `LD_LIBRARY_PATH` y, si `CUDA_HOME` apunta a un wheel `nvidia-cu13`, añadir su directorio `lib` a `LIBRARY_PATH` para el enlace JIT de FlashInfer con `libnvrtc`.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución; hay que consultar la licencia del modelo base Qwen4-35B-A3B.
- Idiomas no disponibles: no se declara cobertura lingüística.
- Sesgos y alucinación: no aplica evaluar sesgos de un modelo sin entrenar, pero cualquier salida debe considerarse ruido y no contenido fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yujiepan/qwen4-moe-tiny-random
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- TokenSpeed (runtime verificado): https://lightseek.org/whl/nightly (índice de paquetes nightly citado en la model card)
- Transformers (rama main con soporte Qwen4 MoE): no disponible enlace directo en la información proporcionada
- SGLang (rama `qwen4`): no disponible enlace directo en la información proporcionada
- Paper o blog técnico de Qwen4 MoE: no disponible en la información proporcionada
