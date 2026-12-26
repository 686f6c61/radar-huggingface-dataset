# zouyee/Muse-Glimmer-1.5-30B-DSpine

## Resumen

Muse-Glimmer-1.5-30B-DSpine es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por el usuario zouyee, que acelera la inferencia del modelo objetivo `meta-models/Muse-Glimmer-1.5-30B`. No es un modelo generativo autonomo: es un backbone auxiliar de 5 capas con atencion GQA entrenado por destilacion para proponer tokens que el modelo de 30B verifica en paralelo, reduciendo la latencia de generacion sin cambiar la distribucion de salida del modelo objetivo.

El modelo implementa la arquitectura DSpine (arXiv:2609.36173) en su variante de borrador block-parallel con causalidad adyacente, y se distribuye como checkpoint MLX con soporte nativo para Metal (`is_dspine=1`) a traves del runtime [dmlx](https://github.com/zouyee/dmlx). Es compatible con el contrato de checkpoints de Tencent DSpine (`dspine_mlx` / `sglang_dspine`).

Su relevancia practica es directa para entornos de desarrollo sobre Apple Silicon: ofrece un borrador compacto (repo de 5,6 GB) que puede desplegarse en macOS con MLX para acelerar el modelo de 30B en local. El repo se publico el 26 de diciembre de 2026 con licencia Apache 2.0 y 0 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone causal GQA de 5 capas (borrador DSpine block-parallel) |
| Parametros totales | 2.816.098.048 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE; es un modelo borrador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors/MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx` |
| Modelo objetivo | `meta-models/Muse-Glimmer-1.5-30B` (`target_layer_ids = [1, 13, 25, 37, 49]`) |
| Capas del borrador | 5 capas causales GQA: `H=6656`, `I=19968`, `nh=32`, `nkv=8`, `hd=128` |
| Code bridge | `code_size=1024`, `rank=512`, `head_topk=16`, `block_size=8` |
| Tamano del repo | 5,6 GB |
| Runtime | dmlx (Metal nativo, `is_dspine=1`); compatible con `dspine_mlx` / `sglang_dspine` |

## Arquitectura y entrenamiento

El borrador consta de 5 capas transformer causales con Grouped Query Attention (32 cabezas de consulta y 8 de clave/valor, dimension de cabeza 128, dimension oculta 6656, intermedia 19968). Se conecta al modelo objetivo mediante un puente de codigos (`code_size=1024`, `rank=512`, `head_topk=16`) que procesa propuestas en bloques de 8 tokens (`block_size=8`). Las activaciones del modelo objetivo se extraen de las capas `[1, 13, 25, 37, 49]` de Muse-Glimmer-1.5-30B.

El entrenamiento emplea una destilacion en dos pasadas: la primera con entropia cruzada causal paralela (Pass-1 parallel causal CE) y la segunda con refinamiento teacher-forced exact-sender de ultima escritura (Pass-2 exact-sender teacher-forced last-write refinement CE). No se informa del volumen de tokens, la composicion del dataset ni del uso de RLHF o DPO.

## Capacidades

- Generacion de borradores para decodificacion especulativa sobre `meta-models/Muse-Glimmer-1.5-30B` con bloques de 8 tokens.
- Verificacion acelerada mediante inferencia Metal nativa en Apple Silicon a traves de dmlx.
- Compatibilidad con el contrato de checkpoints DSpine (`dspine_mlx` / `sglang_dspine`), lo que permite su uso en pilas SGLang con backend DSpine.
- Proposicion paralela de tokens en bloque con causalidad adyacente (block-parallel speculative decoding).
- No dispone de capacidades propias de generacion de texto libre, razonamiento, codigo ni tool calling: su salida solo tiene sentido dentro del bucle de decodificacion especulativa del modelo objetivo.
- Soporte multilingue: no disponible (herencia del modelo objetivo, sin datos del borrador).

## Casos de uso

- **Aceleracion de inferencia local en macOS**: desplegar Muse-Glimmer-1.5-30B en un Mac con Apple Silicon usando dmlx y este borrador para reducir la latencia media por token (la decodificacion especulativa produce varios tokens por paso de verificacion).
- **Pilas de inferencia SGLang con DSpine**: si el servidor ya usa `sglang_dspine`, este checkpoint se integra directamente en el bucle de generacion como policy draft sin cambios de contrato.
- **Generacion asistida de codigo interactivo**: en editores o asistentes sobre el modelo objetivo, donde la latencia por token es critica; el borrador amortiza la inferencia del modelo de 30B en cada bloque de 8 tokens candidatos.
- **Evaluacion de la arquitectura DSpine**: sirve como implementacion de referencia para medir el ratio de aceptacion de tokens (acceptance rate) y el speedup frente a un borrador estandar.
- **Entornos de desarrollo con presupuesto de memoria reducido**: el borrador ocupa 5,6 GB, de modo que puede convivir en memoria unificada con el modelo objetivo cuantizado.
- **Investigacion en decodificacion especulativa**: la doble pasada de destilacion (CE paralela y refinement teacher-forced) permite comparar variantes de entrenamiento de borradores con el mismo modelo objetivo y los mismos `target_layer_ids`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entorno objetivo: Apple Silicon con Metal (runtime dmlx; `is_dspine=1`).
- Memoria para el borrador: repo de 5,6 GB; los pesos completos en precision nativa requieren en torno a 5-6 GB adicionales a los del modelo objetivo.
- Modelo objetivo: Muse-Glimmer-1.5-30B; su VRAM/memoria unificada depende de la cuantizacion elegida y no esta documentada en la informacion disponible.
- GPUs: no se documentan GPUs NVIDIA compatibles; el checkpoint es MLX y esta pensado para Apple Silicon (no es GGUF).
- Opciones de despliegue: dmlx ([github.com/zouyee/dmlx](https://github.com/zouyee/dmlx)) y SGLang con backend DSpine (`sglang_dspine`) bajo el contrato `dspine_mlx`. vLLM, llama.cpp, Ollama y TGI no aparecen como soportados.
- Latencia y throughput: no disponibles; dependen del ratio de aceptacion y del modelo objetivo.

## Comparativa con modelos similares

No se dispone de informacion sobre borradores especulativos comparables en la documentacion encontrada.

| Modelo | Tipo | Parametros | Contexto | Licencia |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DSpine | Borrador DSpine (destilado) | 2,82 M (metadatos Hub) | no disponible | Apache 2.0 |
| Muse-Glimmer-1.5-30B | Modelo objetivo | no disponible | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es un borrador: no puede usarse sin el modelo objetivo y sin un runtime que implemente la decodificacion especulativa DSpine.
- El pipeline declarado en el Hub es "no disponible"; la integracion depende del contrato de dmlx/DSpine, no de `transformers` estandar.
- Los metadatos declaran 2,82 mil millones de parametros mientras que el tamano del repo es de 5,6 GB; no se especifica si los pesos estan en bf16, fp16 o cuantizados, lo que hace incierta la estimacion exacta de memoria.
- No se documentan idiomas soportados, contexto ni degradacion de calidad: la fidelidad respecto a la distribucion del modelo objetivo depende del ratio de aceptacion, no informado.
- Dependencia de hardware restringida: no hay soporte anunciado para GPUs CUDA; el uso queda ligado a Apple Silicon y Metal.
- Licencia Apache 2.0 declarada, pero el fichero de licencia y las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` no se detallan en la informacion disponible.
- Repo recien publicado (26 de diciembre de 2026) con 0 descargas y 0 likes: sin validacion de la comunidad.
- La etiqueta `qwen3` aparece en los tags, lo que no se aclara en la model card; no hay confirmacion de que el backbone herede la tokenizacion o el vocabulario de Qwen3.

## Enlaces

- Hugging Face: https://huggingface.co/zouyee/Muse-Glimmer-1.5-30B-DSpine
- Paper DSpine: https://arxiv.org/abs/2609.36173
- Runtime dmlx: https://github.com/zouyee/dmlx
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (referenciado en los metadatos)
