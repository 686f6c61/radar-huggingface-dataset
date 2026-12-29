# zouyee/Muse-Glimmer-1.5-30B-DSpine

## Resumen

Muse-Glimmer-1.5-30B-DSpine es un modelo borrador (draft model) de decodificacion especulativa que Zouyee ha destilado a partir del modelo objetivo `meta-models/Muse-Glimmer-1.5-30B` (familia Qwen3). No se distribuye como modelo generalista, sino como el componente auxiliar que propone varios tokens en paralelo para que el modelo grande los verifique, reduciendo el numero de pasos de decodificacion autoregresiva.

La innovacion principal es su arquitectura DSpine de bloque causal adyacente en paralelo: cinco capas GQA con un puente de codigo de `code_size=1024`, `rank=512`, `head_topk=16` y `block_size=8`, entrenado integramente con destilacion on-policy sobre el chat template del modelo objetivo en dos pasadas.

Es relevante ahora porque Apple ha estandarizado su stack de inferencia sobre Metal y MLX, y este checkpoint encaja en el contrato de checkpoint de DSpine (`dspine_mlx` / `sglang_dspine`), lo que permite desplegar decodificacion especulativa en Apple Silicon con aceleracion nativa (`is_dspine=1`) y sin necesidad de GPU NVIDIA. Su licencia Apache 2.0 facilita su integracion en pipelines comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal GQA (modelo borrador de 5 capas) con bloque causal adyacente DSpine en paralelo |
| Parametros totales | 2.816.098.048 (2,8 mil millones segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato MLX); el repo pesa 11,3 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo borrador cuenta con 5 capas causales de atencion GQA con `H=6656`, `I=19968`, `nh=32`, `nkv=8` y `hd=128`. Para alinearse con el modelo objetivo, extrae caracteristicas de las capas `[1, 13, 25, 37, 49]` de `meta-models/Muse-Glimmer-1.5-30B` y las inyecta mediante un puente de codigo con espacio latente de 1024 dimensiones, rank 512, top-16 por cabeza y bloques de 8 tokens. Este puente es lo que permite proponer bloques completos de tokens en lugar de uno a uno.

El entrenamiento es enteramente on-policy: el borrador genera autoregresivamente con el chat template del modelo objetivo, y se aplica una destilacion en dos pasadas. La primera pasada usa cross-entropy causal en paralelo; la segunda refina con cross-entropy con teacher forcing exacto del emisor sobre la ultima escritura (`last-write refinement`). El pipeline de destilacion y el runtime Metal son obra del repositorio `dmlx` del autor, y la arquitectura DSpine se describe en el paper arXiv:2609.36173.

## Capacidades

- No es un modelo de lenguaje generalista: su funcion es generar borradores de tokens para acelerar la decodificacion del modelo objetivo `Muse-Glimmer-1.5-30B` bajo decodificacion especulativa.
- Genera bloques paralelos de hasta 8 tokens por paso (`block_size=8`), que el modelo objetivo verifica en una sola pasada.
- Requiere el modelo objetivo y su chat template; no soporta generacion autonoma util para tareas de texto, codigo o matematicas.
- Soporte de tool calling y function calling: no disponible (heredado, en su caso, del modelo objetivo, no del borrador).
- Soporte de agentes y razonamiento multi-paso: no disponible a nivel del borrador.
- Capacidades multilingues: no disponible.
- Capacidades especiales: inferencia nativa en Metal para Apple Silicon via MLX (`is_dspine=1`); compatibilidad con el contrato de checkpoint de Tencent DSpine (`dspine_mlx` y `sglang_dspine`).

## Casos de uso

- Aceleracion de inferencia local en Mac: desplegar el modelo objetivo con este borrador para reducir la latencia por token en equipos con Apple Silicon, aprovechando la integracion nativa con Metal y MLX.
- Servicio de chat de baja latencia en produccion: integrar el borrador en una pila `sglang_dspine` para servir el modelo objetivo con decodificacion especulativa y mejorar el throughput sin cambiar el modelo servido.
- Prototipado de aplicaciones sobre el modelo objetivo: validar en local las tareas del modelo base (generacion, chat) con un coste de inferencia mas bajo antes de mover el sistema a GPUs de servidor.
- Evaluacion de arquitecturas de destilacion: usar el checkpoint como referencia para experimentar con block-parallel speculative decoding y comparar tasas de aceptacion frente a borradores de una sola capa.
- Investigacion en optimizacion para Apple Silicon: estudiar el comportamiento de `is_dspine=1` y el puente de codigo en MLX para construir variantes de modelos de decodificacion especulativa.
- Despliegues en entornos con presupuesto de memoria ajustado: sustituir un borrador de mayor tamano por este checkpoint de 2,8 mil millones de parametros cuando el objetivo es reducir la huella de memoria total del sistema de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 11,3 GB en precision de almacenamiento, y la cuantizacion permitira reducir la huella en funcion del formato elegido en MLX.
- GPU recomendadas: Apple Silicon (serie M) con aceleracion Metal via MLX, segun los tags del modelo. Compatibilidad con GPU NVIDIA a traves de `sglang_dspine`, no verificada en la informacion disponible.
- Cupo en GPU de consumo: no disponible; el modelo esta disenado principalmente para Apple Silicon, por lo que su ejecucion en GPU de consumo NVIDIA depende de si la pila `dspine_mlx`/`sglang_dspine` la soporta.
- Opciones de despliegue: MLX (native Metal, `is_dspine=1`) mediante el runtime `dmlx`; `dspine_mlx`; `sglang_dspine`. Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros modelos borradores destructibles comparables (modelos DSpine equivalentes o borradores especulativos para la misma familia) con los que establecer una comparacion con datos.

## Limitaciones y advertencias

- El modelo es un borrador especulativo, no un modelo generalista; su salida no es util si se usa sin el modelo objetivo `Muse-Glimmer-1.5-30B`.
- No es un modelo instructivo: no se han documentado capacidades de seguimiento de instrucciones, tool calling ni agentes.
- La longitud de contexto y los idiomas soportados no estan documentados; el comportamiento multilingue y de contexto largo no puede garantizarse a priori.
- La calidad de la decodificacion especulativa depende de la tasa de aceptacion frente al modelo objetivo; esta no esta publicada, por lo que la ganancia de rendimiento real no puede cuantificarse.
- El runtime MLX y la arquitectura DSpine estan vinculados a un ecosistema concreto (Apple Silicon y el contrato `dspine_mlx`/`sglang_dspine`); la portabilidad a otras pilas de inferencia no esta garantizada.
- La licencia Apache 2.0 permite uso comercial sin restricciones conocidas, pero debe verificarse la compatibilidad con la licencia del modelo objetivo `meta-models/Muse-Glimmer-1.5-30B` en el momento de usarlos conjuntamente.
- El modelo tiene muy pocas descargas y ningun "like" en el Hub, y se publico el 26 de diciembre de 2026; el nivel de validacion por la comunidad es minimo.
- Riesgo de alucinacion: no disponible como dato del borrador; al delegar la decodificacion en el modelo objetivo, el riesgo de alucinacion se hereda de este.

## Enlaces

- Hugging Face: https://huggingface.co/zouyee/Muse-Glimmer-1.5-30B-DSpine
- Repositorio de la pipeline de destilacion y runtime Metal: https://github.com/zouyee/dmlx
- Paper de la arquitectura DSpine: https://arxiv.org/abs/2609.36173
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (referencia en los metadatos del Hub)
- Pila de inferencia compatible: `dspine_mlx` / `sglang_dspine` (contrato de checkpoint de Tencent DSpine, sin URL concreta en la informacion proporcionada)
