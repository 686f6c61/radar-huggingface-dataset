# Zoli2k/Qwen3.8-Flash-Next-DSpark-FP8-DGX-Spark

## Resumen

Qwen3.8-Flash-Next-DSpark-FP8-DGX-Spark es un modelo borrador (draft model) para decodificacion especulativa, cuantizado en FP8 por bloques de 128x128 (E4M3FN) por el usuario Zoli2k a partir de `shadowpa0327/Qwen3.8-Flash-Next-DSpark`. Su proposito no es generar texto de forma autonoma, sino acelerar la inferencia de un modelo objetivo de 125B parametros con 5B activos (`azampatti/Qwen3.8-Flash-Next-125B-A5B-INT4-AutoRound`) sobre una unica NVIDIA DGX Spark con GB10 y 121 GiB de memoria unificada LPDDR5X.

El paquete incluye, ademas de los pesos del borrador, recetas de `sparkrun`, modulos de runtime para vLLM y kernels Triton que implementan una cascada de SuffixDecoding residente en L2 y una proyeccion fusionada para la variante Orca. El autor reporta una reduccion de latencia por paso de decodificacion de 61,8-62,2 ms a 53,0-54,4 ms (un 14% menos) ampliando la anchura de especulacion de K=5 a K=7, con 6 GiB adicionales de RAM unificada liberada.

Es relevante ahora porque ataca el cuello de botella real de los sistemas DGX Spark: el ancho de banda de memoria LPDDR5X (~273 GB/s), no la capacidad de computo. Al reducir el checkpoint borrador de ~5,03 GB a 870,5 MB y sustituir el borrador secuencial de 5 pasos por un unico forward paralelo de 5 capas, se consiguen 98-133 tok/s en un solo flujo y 160,6 tok/s agregados con 4 flujos concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador DSpark de 5 capas densas con cabeza Markov y cabeza de confianza, ejecutado sobre el target Qwen4Exp mediante decodificacion especulativa (Eagle3-like) |
| Parametros totales | 664.569.857 (aproximadamente 664,6 M, segun metadatos del Hub) |
| Parametros activos | no disponible (el checkpoint borrador es denso; el modelo objetivo asociado es MoE 125B/A5B) |
| Longitud de contexto | 262.144 tokens en la configuracion de servido reportada (`max_model_len=262144`), condicionada por el modelo objetivo y el presupuesto de KV cache |
| Tipos de cuantizacion | FP8 por bloques 128x128 (formato E4M3FN) en 21 proyecciones densas; BF16 para `qkv_proj`, `markov_head`, `confidence_head` y pesos de RMSNorm |
| Idiomas soportados | no disponible |
| Licencia | other (incluye avisos de Apache-2.0 y de pesos del modelo base en el archivo NOTICE) |
| Formato de pesos | safetensors (`model.safetensors`, 870,5 MB); libreria declarada `vllm` |

## Arquitectura y entrenamiento

El componente cuantizado es el borrador DSpark, una red densa de 5 capas que el autor describe con 21 proyecciones densas cuantizables: `fc`, `layers.0..4.self_attn.o_proj` y `layers.0..4.mlp.{gate,up,down}_proj`. Estas se han convertido de BF16 (917,5 MB) a FP8 por bloques (458,9 MB), una reduccion de 2,00x, manteniendo un SQNR de al menos 31,54 dB y una similitud coseno de al menos 0,99965 en todos los tensores. La ejecucion se delega en el kernel nativo de Blackwell `B12xFp8BlockScaledMMKernel`. Se preservan en BF16 `qkv_proj` (con prefijo `start_layer_id=48` sobre `model.layers.48..52.self_attn.qkv_proj`), `markov_head`, `confidence_head` y los pesos de normalizacion para no degradar la fidelidad del borrador.

Frente al borrador MTP BF16 top-10 secuencial de 5 pasos incluido de serie (~3,05 GB de trafico por paso y ~5,03 GB residentes), este paquete usa un forward paralelo unico de 5 capas mas una proyeccion Markov W2 con `dspark_draft_topk=64`, lo que reduce el trafico a unos 224 KB por paso frente a unos 890 MB. Sobre ese borrador se anade una cascada SuffixDecoding (`suffix_cascade.py`, activada con `VLLM_SUFFIX_CASCADE=1`) con dos kernels Triton sin sincronizacion con CPU: uno de ~0,008 ms y otro que parchea logits one-hot en las posiciones con coincidencia de sufijo (`match_len >= 6` en cualquier punto o `>= 5` dentro de la salida generada, sobre los ultimos 8.192 tokens); el autor la declara 100% sin perdidas bajo rechazo muestral probabilista por bloques. Para la variante Orca se sustituyen 96 proyecciones FP32 por paso y cuatro operaciones de PyTorch por un kernel Triton en sitio (de 2,28 ms a 0,61 ms, 1,67 ms ahorrados por paso). Los parches `patch_b12x.py` implementan `SupportsEagle3`/`EagleModelMixin` en `Qwen4ExpModel`, `Qwen4ExpForCausalLM` y `Qwen4ExpForConditionalGeneration`, capturando la media de las cuatro ramas de hyper-connection antes de las capas (2, 13, 24, 35, 46).

No se aportan datos sobre el corpus de entrenamiento del borrador ni sobre fases de RLHF o DPO: el repositorio es una conversion de cuantizacion del modelo base `shadowpa0327/Qwen3.8-Flash-Next-DSpark`.

## Capacidades

- Aceleracion de decodificacion especulativa del modelo objetivo Qwen3.8-Flash-Next-125B-A5B en variantes INT4-AutoRound base y Orca-abliterated.
- Verificacion probabilistica por bloques sin perdidas, con rechazo muestral que garantiza la misma distribucion que una decodificacion sin especulacion.
- Anchura de especulacion configurable, validada hasta K=7 (frente a K=5 del MTP de serie).
- Captura de estados ocultos auxiliares para borradores tipo Eagle3 en modelos con arquitectura Qwen4Exp de cuatro ramas de hyper-connection.
- Cascada SuffixDecoding en GPU para reutilizacion de sufijos de prompt y salida, sin sincronizacion con CPU.
- Proyeccion fusionada en Triton para la direccion de rechazo de modelos Orca (variante abliterated).
- No realiza generacion de texto de forma autonoma, ni tool calling, ni razonamiento, ni vision, ni capacidades multilingues: estas capacidades residen en el modelo objetivo.

## Casos de uso

- Servido de codigo en un unico DGX Spark: el paquete reporta 59,1 tok/s en `code_gen` (350 tokens, modo thinking, temperatura 0,6) frente a 54,3 tok/s del MTP BASELINE, con 3,16 tokens aceptados por paso; adecuado cuando no hay GPU de centro de datos disponible y el ancho de banda LPDDR5X es el limite.
- Edicion de ficheros en agentes: en la carga `code_edit_copy` el pack mide 70,2 tok/s con 3,80 tokens aceptados por paso, rendimiento cercano al baseline (72,9 tok/s con 4,53), lo que permite ejecutar bucles agente-herramienta con contexto compartido.
- Razonamiento matematico en modo thinking: los datos de decodificacion especulativa cubren math y structured JSON con ventana de 262.144 tokens, util para pipelines que requieren salida estructurada con presupuesto de latencia ajustado.
- Inferencia multi-tenant moderada: con 4 flujos concurrentes el pack alcanza 160,6 tok/s agregados, suficiente para un servicio interno de desarrollo con pocos usuarios simultaneos.
- Evaluacion y ajuste de modelos abliterated: los modulos `flashnext-int4-b12x-orca-dspark` y el kernel fusionado `orca_triton.py` permiten comparar fidelidad y rendimiento entre variantes Orca y base bajo la misma pila de servido.
- Reproduccion de la cuantizacion: el script `scripts/quantize_dspark_fp8.py` (Python/NumPy puro) permite regenerar los pesos FP8-block y auditar SQNR y similitud coseno antes de desplegar.
- Prototipado de decodificacion especulativa en vLLM: los parches `patch_b12x.py` sirven como referencia de implementacion de `SupportsEagle3` sobre modelos Qwen4Exp con captura de estados ocultos en las capas 2, 13, 24, 35 y 46.

## Benchmarks y rendimiento

Medidos por el autor en una unica NVIDIA DGX Spark (GB10 `sm_121a`, 121 GiB LPDDR5X unificada, `vllm 0.1.dev21830+g8244d1c44.d20261102`, CUDA 13.0, PyTorch 2.13.0) sirviendo `azampatti/Qwen3.8-Flash-Next-125B-A5B-INT4-AutoRound` en variante Orca con `max_model_len=262144`, `kv_cache_bytes=20g` y `block_size=1632`.

| Metrica | MTP baseline (K=5, BF16 top-10) | Este pack (FP8-block DSpark K=7 + cascada + Orca fusionado) | Delta |
|---|---:|---:|---:|
| Tamano del checkpoint borrador | ~5,03 GB (`draft-k10`) | 870,5 MB | -4,16 GB |
| RAM unificada disponible en carga | 11 GiB | 17 GiB (carga de modelo 68,83 GiB) | +6 GiB |
| `step_ms` target + borrador | 61,8-62,2 ms (K=5) | 53,0-54,4 ms (K=7) | -14% |

| Carga | Modo | MTP baseline (K=5) | Este pack (K=7) | Aceptados de media por paso | `step_ms` | Aceptacion por posicion [1..7] |
|---|---|---:|---:|---:|---:|---|
| `code_gen` (350 tok) | Thinking, t=0,6 | 54,3 tok/s (3,37) | 59,1 tok/s | 3,16 | 53,2 ms | [0,77; 0,58; 0,36; 0,22; 0,12; 0,07; 0,05] |
| `code_edit_copy` (350 tok) | Thinking, t=0,6 | 72,9 tok/s (4,53) | 70,2 tok/s | 3,80 | no disponible | no disponible |

Ademas, el autor menciona 98-133 tok/s en un solo flujo y 160,6 tok/s agregados con 4 flujos concurrentes. No se han publicado en la informacion disponible resultados de benchmarks academicos como MMLU, HumanEval o GSM8K para este paquete.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el checkpoint borrador ocupa 870,5 MB; la carga completa del modelo objetivo mas el borrador se reporta en 68,83 GiB, con 17 GiB de RAM unificada libre y `kv_cache_bytes=20g`.
- GPU objetivo: NVIDIA DGX Spark con GB10 (`sm_121a`) y 121 GiB de memoria unificada LPDDR5X; los kernels FP8 por bloques dependen de Blackwell y del kernel `B12xFp8BlockScaledMMKernel`, por lo que no son portables a arquitecturas anteriores.
- No cabe en GPU de consumo: el modelo objetivo de 125B en INT4 y un presupuesto de 20 GiB de KV cache exceden la VRAM de cualquier RTX; el borrador por si solo (870,5 MB) si cabreria, pero no tiene sentido sin el modelo objetivo.
- Opciones de despliegue: vLLM (imagen `ghcr.io/spark-arena/dgx-vllm-eugr-nightly-b12x:latest`), recetas `sparkrun` incluidas en `recipes/`, modulos de runtime en `mods/`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: `step_ms` de 53,0-54,4 ms con K=7; 59,1 tok/s en `code_gen`, 70,2 tok/s en `code_edit_copy`, 98-133 tok/s en un flujo y 160,6 tok/s con 4 flujos concurrentes.
- Requisitos de software: CUDA 13.0 y PyTorch 2.13.0 segun el entorno medido; kernels Triton propios.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento servido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este pack (DSpark FP8-block + cascada + Orca fusionado) | Borrador especulativo cuantizado | 664,6 M | 262.144 (via target) | 53,0-54,4 ms/paso en GB10 | other | Hugging Face (repo Zoli2k) |
| `shadowpa0327/Qwen3.8-Flash-Next-DSpark` (base sin cuantizar) | Borrador especulativo BF16 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| MTP BF16 top-10 de serie (K=5) | Borrador especulativo del target | ~5,03 GB residentes | 262.144 (via target) | 61,8-62,2 ms/paso en GB10 | segun licencia del target (`other`) | Incluido con el modelo objetivo |
| `azampatti/Qwen3.8-Flash-Next-125B-A5B-INT4-AutoRound` | Modelo objetivo MoE cuantizado INT4 | 125B totales, 5B activos | 262.144 | 54,3-72,9 tok/s con borrador de serie | no disponible | Hugging Face |

## Limitaciones y advertencias

- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 26 de diciembre de 2026: es una publicacion muy reciente y sin validacion independiente.
- Todos los datos de rendimiento son reportados por el autor y estan atados a una pila concreta (imagen nightly de vLLM, CUDA 13.0, PyTorch 2.13.0, `sparkrun`): cualquier actualizacion de versiones puede invalidar las ganancias.
- Depende de kernels Triton y de parches de runtime (`patch_b12x.py`, `suffix_cascade.py`, `orca_triton.py`) que modifican vLLM; su mantenimiento frente a versiones futuras de vLLM no esta garantizado.
- La licencia es `other` con avisos de Apache-2.0 y de pesos del modelo base; es imprescindible revisar el archivo `NOTICE` y la licencia original de Qwen antes de cualquier uso comercial.
- En `code_edit_copy` el pack es ligeramente mas lento que el MTP de serie (70,2 frente a 72,9 tok/s), por lo que no es una mejora universal en todas las cargas.
- Riesgo de alucinacion: al ser un borrador especulativo, su salida siempre pasa por verificacion del modelo objetivo, por lo que el riesgo de alucinacion recae en el target y no en este checkpoint; cualquier fallo en el parcheo de logits one-hot de la cascada de sufijos debe validarse por el usuario.
- La cuantizacion introduce un error acotado (SQNR >= 31,54 dB, coseno >= 0,99965) que puede reducir la tasa de aceptacion si se combina con anchuras K mas altas o con endpoints de temperatura altos.
- No se documentan idiomas soportados ni sesgos conocidos del borrador.
- Requiere hardware Blackwell GB10; no hay soporte documentado para CUDA en arquitecturas Ampere, Ada o Hopper.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Zoli2k/Qwen3.8-Flash-Next-DSpark-FP8-DGX-Spark
- Modelo base: https://huggingface.co/shadowpa0327/Qwen3.8-Flash-Next-DSpark
- Modelo objetivo servido: `azampatti/Qwen3.8-Flash-Next-125B-A5B-INT4-AutoRound` (referenciado en la model card; no se proporciona URL completa)
- Paper referenciado en las etiquetas: https://arxiv.org/abs/2411.04975
- Imagen de contenedor usada en las mediciones: `ghcr.io/spark-arena/dgx-vllm-eugr-nightly-b12x:latest` (referenciada en la model card; no se proporciona URL completa)
