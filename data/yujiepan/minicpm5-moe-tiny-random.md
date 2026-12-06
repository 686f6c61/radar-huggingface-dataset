# yujiepan/minicpm5-moe-tiny-random

## Resumen

`yujiepan/minicpm5-moe-tiny-random` es un checkpoint de pruebas de inicializacion aleatoria derivado de `openbmb/MiniCPM5-15B-A2.5B`. No es un modelo entrenado ni utilizable para generacion real de texto: su proposito es servir como banco de pruebas para validar rutas de ejecucion, kernels y configuraciones de despliegue (Transformers, vLLM offline y vLLM serving) de la arquitectura MiniCPM5 MoE sobre hardware real, sin necesidad de cargar los 30 GB del checkpoint original.

El modelo replica fielmente la topologia del modelo base a escala minima: 4 capas (1 densa y 3 con mezcla de expertos), 32 expertos enrutados con top-k 16 y 1 experto compartido, atencion con cabeceras Q/KV de 16/1 y dimension de cabeza 128, gate por cabeza y RoPE completo. El vocabulario fijo de 130.560 filas sin atar domina el checkpoint: con hidden size 1, las dos matrices de tokens en BF16 ocupan 522.240 de los 612.866 bytes de safetensors.

Su relevancia es practica para ingenieros de plataformas de inferencia: permite verificar que un build concreto de Transformers (soporte nativo `minicpm5_moe`, probado con 5.27.0.dev0) o de vLLM (probado con 0.35.0rc1.dev71) ejecuta correctamente el grafo MoE, el enrutamiento sigmoid sin aux-loss con sesgo de correccion en FP32 y el tensor parallelism TP=4 replicando la unica cabeza KV. El tokenizer, la plantilla de chat y la configuracion de generacion se copian byte a byte del modelo fuente, por lo que las rutas de tokenizacion tambien quedan cubiertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE (`minicpm5_moe`) con atencion agrupada y gate por cabeza |
| Parametros totales | 288.121 (288,02K BF16 + 96 F32) |
| Parametros activos | No aplica de forma significativa en el checkpoint tiny; el modelo base declara 15B totales / 2,5B activos |
| Longitud de contexto | No disponible en la model card; los ejemplos de vLLM usan `max_model_len=2048` |
| Tipos de cuantizacion | No disponible (pesos en BF16; sesgo de correccion en FP32) |
| Idiomas soportados | No disponible (el tokenizer copiado del modelo base incluye vocabulario multilingue, con prompts de ejemplo en ingles y chino) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`, 0,6 MB) |

## Arquitectura y entrenamiento

El checkpoint reproduce la arquitectura del modelo base a escala reducida: 4 capas frente a 28 (1 densa y 3 sparse frente a 1 densa y 27 sparse), 32 expertos enrutados frente a 160, top-k 16 en ambos casos y 1 experto compartido. El enrutamiento usa sigmoid sin aux-loss con computo en FP32 y sesgo de correccion, manteniendo el peso del router en BF16 y el sesgo en FP32. La MLP densa baja de 8.192 a 4 y la MLP de experto de 512 a 4; hidden size de 2.048 a 1. La atencion conserva 16 cabeceras Q, 1 cabecera KV, dimension de cabeza 128, gate de salida por dimension de cabeza y RoPE completo.

No hay entrenamiento: los pesos se inicializan aleatoriamente. El autor probo anchos ocultos de 1, 2, 4 y 8, todos validos con vLLM en TP=4 y en Transformers; se retiene el ancho 1 por ser el mas pequeno verificado. La ruta por defecto de GEMM agrupado de Transformers rechaza el stride de experto de este ancho, por lo que el ejemplo selecciona `experts_implementation="batched_mm"`; el MoE fusionado de vLLM no tiene esa restriccion. El tokenizer, la plantilla de chat y la configuracion de generacion se copian byte a byte del modelo fuente fijado.

## Capacidades

- Generacion de texto: solo ejercita la ruta de ejecucion; la salida no tiene significado porque los pesos son aleatorios.
- Verificacion de kernels y rutas MoE en Transformers (ruta `batched_mm`) y vLLM (MoE fusionado nativo).
- Prueba de tensor parallelism: TP=4 replica la unica cabeza KV entre cuatro rangos.
- Prueba de servidor compatible con OpenAI (`vllm serve`) para endpoints `/v1/completions` y `/v1/chat/completions`.
- Validacion de tokenizer y plantilla de chat multilingue (prompts de ejemplo en ingles y chino).
- No soporta de forma verificable tool calling, agentes, vision, audio ni modo de razonamiento: la model card no documenta ninguna de estas capacidades y los pesos aleatorios no las permiten evaluar.

## Casos de uso

- CI/CD de builds de Transformers: cargar el checkpoint en cada PR que toque `minicpm5_moe` y comprobar que los logits son finitos y que la generacion produce el numero de tokens esperado, sin descargar 30 GB.
- Validacion de imagenes de vLLM: ejecutar el ejemplo offline con TP=4 para confirmar que el build incluye `vllm/models/minicpm5_moe` antes de desplegar el modelo real.
- Smoke test de servidores de inferencia: levantar `vllm serve` con `--tensor-parallel-size 4` y verificar respuestas de 8 tokens en `/v1/completions` y `/v1/chat/completions`.
- Pruebas de integracion de tokenizer: al copiarse el `tokenizer.json` (9,89 MB) del modelo base, sirve para validar plantillas de chat y tokenizacion multilingue en pipelines propios.
- Benchmark de arranque y planificacion de memoria: con 0,6 MB de pesos y `gpu_memory_utilization=0.25`, permite medir tiempos de carga y de compilacion de CUDA graphs en un entorno controlado.
- Depuracion de enrutamiento MoE: con 32 expertos y top-k 16 sobre 4 capas, facilita trazar que expertos se activan y verificar el sesgo de correccion sin el coste del modelo completo.
- Pruebas de compatibilidad de hardware: al caber en cualquier GPU, valida drivers, versiones de CUDA y comunicacion entre rangos en configuraciones multi-GPU pequenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un checkpoint con inicializacion aleatoria, cualquier metrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido; la model card solo reporta verificacion de ejecucion en Transformers 5.27.0.dev0 y vLLM 0.35.0rc1.dev71+g0f15915d9.

## Requisitos de hardware

- VRAM: inferior a 1 GB para los pesos (612,87 KB de safetensors); el consumo real lo determina el runtime (CUDA graphs, cache KV, buffers de vLLM).
- GPU recomendadas: cualquiera compatible con BF16; los ejemplos verificados usan TP=4, por lo que se probo en un nodo de 4 GPU.
- GPU de consumo: cabe en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU con Transformers.
- Despliegue: Transformers con soporte nativo `minicpm5_moe` y `experts_implementation="batched_mm"`; vLLM offline y vLLM serving con `trust_remote_code=True`, `dtype=bfloat16` y `--tensor-parallel-size 4`.
- Parametros de servicio verificados: `max_model_len=2048`, `max_num_batched_tokens=512`, `max_num_seqs=4`, `gpu_memory_utilization=0.25`, `disable_custom_all_reduce=True`.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yujiepan/minicpm5-moe-tiny-random` | 288,12K | No disponible (ejemplos a 2048) | Pruebas y depuracion de la arquitectura MiniCPM5 MoE | No disponible | Hugging Face |
| `openbmb/MiniCPM5-15B-A2.5B` | 15B totales / 2,5B activos | No disponible | Modelo real de generacion de texto | No disponible | Hugging Face |
| Checkpoints tiny de otras familias (p. ej. variantes `tiny-random` de Llama o Qwen) | Del orden de millones | Depende del ejemplo | Smoke tests de arquitecturas densas | Segun el autor | Hugging Face |

La comparacion relevante es con el modelo base: este checkpoint no compite en calidad, sino que reduce el coste de validacion de 30,01 GB (6 shards) a 0,6 MB de pesos y unos 10,6 MB de repositorio completo.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: el texto generado no es coherente ni util para produccion.
- No es un modelo entrenado; no se ha aplicado RLHF, DPO ni ajuste alguno.
- La licencia no esta disponible, por lo que no puede asumirse uso comercial.
- Los idiomas soportados no estan documentados; el vocabulario proviene del modelo base y no se ha evaluado su cobertura.
- La ruta por defecto de GEMM agrupado de Transformers falla con hidden size 1; es obligatorio usar `experts_implementation="batched_mm"` o un build de vLLM con MoE fusionado.
- Requiere un build de Transformers con soporte nativo `minicpm5_moe` (probado con 5.27.0.dev0); versiones anteriores no cargaran el modelo.
- El sesgo de correccion del router se mantiene en FP32 mientras el peso va en BF16; mezclar precisiones sin cuidado puede alterar el enrutamiento en pruebas.
- El repositorio incluye un `tokenizer.json` de 9,89 MB que domina el tamano total; conviene tenerlo en cuenta en entornos con cuotas de almacenamiento.
- No debe usarse como referencia de rendimiento del modelo base: la topologia es equivalente, pero el numero de capas y expertos es muy inferior.

## Enlaces

- Hugging Face: https://huggingface.co/yujiepan/minicpm5-moe-tiny-random
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
