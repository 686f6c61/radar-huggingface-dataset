# wanquan13346/mopd

## Resumen

`wanquan13346/mopd` es un repositorio de checkpoints intermedios («half_trained») resultantes de un proceso de destilacion on-policy en multiples etapas (multi-stage on-policy process distillation) aplicado sobre el modelo base `Qwen/Qwen2.5-3B-Instruct`. El autor, wanquan13346, publica estos pesos como artefactos de investigacion para experimentos de entrenamiento orientados a agentes de busqueda (search-agent), etiquetados con `sdar`, `hindsight`, `denoised` y `anneal` en los nombres de ejecucion.

No se trata de un modelo final pulido ni de una release de produccion: son estados intermedios de entrenamiento (steps 15, 30, 45, 60, 90 y 120 segun la ejecucion) fusionados desde shards FSDP a `safetensors` en `bfloat16` y verificados byte a byte antes de archivar. El repositorio pesa 68,0 GB porque agrupa diez checkpoints de 6,79 GB cada uno.

Su relevancia es metodologica: documenta una receta de destilacion on-policy por etapas sobre un modelo denso de 3B, una categoria de trabajo creciente para construir agentes de busqueda con modelos pequenos y desplegables en GPU de consumo. La licencia Apache 2.0 y la ausencia de datos de benchmarks lo convierten en material de partida para reproducir o inspeccionar entrenamientos, no en un modelo listo para evaluar por rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-3B-Instruct); sin detalles adicionales en la informacion disponible |
| Parametros totales | Aproximadamente 3B (derivados del modelo base Qwen2.5-3B-Instruct); cifra exacta no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos publicados estan en bfloat16) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), fusionados desde shards FSDP |

## Arquitectura y entrenamiento

Los checkpoints parten de `Qwen/Qwen2.5-3B-Instruct`, un transformer denso de aproximadamente 3B parametros, y se han obtenido mediante un proceso de destilacion on-policy en multiples etapas. Los nombres de las ejecuciones reflejan las variantes exploradas: `official_sdar_ablation_v21_t1_only_a100`, `official_sdar_ablation_v26_t2_only_a100`, `official_v91_stage_hindsight_a100`, `official_v9_stage_hindsight_a100`, `official_sdar_3stage_v8_clean_a100`, variantes `denoised` con parametros `c005_b8_n10z4` y `c005_b8_z8_from60`, y una etapa de `anneal_s90_to150_z8`.

Las ejecuciones se identifican como `a100`, lo que indica entrenamiento en NVIDIA A100. Se documentan etapas de hindsight, denoising y annealing sobre un esquema de tres etapas (`3stage`), con checkpoints intermedios por paso (por ejemplo `hf_step30`, `hf_step60`, `hf_step120`, `hf_step45_from60`, `hf_step15_from90`). Todos los checkpoints listados aparecen como «Verified» con un tamano de 6,79 GB, lo que corresponde a pesos bfloat16 de un modelo de ~3B. No se informa del numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

Las etiquetas del repositorio indican el uso previsto como `search-agent`, es decir, un agente capaz de emitir acciones de busqueda en un bucle de razonamiento, destiladas desde un profesor mediante rollouts on-policy.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen2.5-3B-Instruct, aunque el estado intermedio de los checkpoints no garantiza que se conserven intactos.
- Comportamiento de agente de busqueda (search-agent): la etiqueta del repositorio indica que el entrenamiento persigue la emision de acciones de busqueda dentro de un bucle de razonamiento.
- Razonamiento multi-paso por proceso: el esquema de destilacion se denomina «process distillation» y las ejecuciones incluyen etapas `hindsight`.
- Capacidades de tool calling, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo base Qwen2.5-3B-Instruct es multilingue, pero no se documenta el efecto del ajuste.
- No se documenta un modo de pensamiento explicito ni uso de etiquetas think.

## Casos de uso

- **Investigacion en destilacion on-policy:** usar los checkpoints de distintos pasos y variantes (`t1_only`, `t2_only`, `hindsight`, `denoised`, `anneal`) para estudiar la evolucion del comportamiento de agente de busqueda a lo largo del entrenamiento y comparar recetas de tres etapas.
- **Ablaciones de etapas de entrenamiento:** los pares como `hf_step30`/`hf_step60` de una misma ejecucion permiten medir el efecto de continuar el entrenamiento y detectar sobreajuste o colapso temprano.
- **Base para agentes de busqueda en entornos controlados:** el modelo puede integrarse en un bucle que emite consultas de busqueda y consume resultados, con contexto corto y tareas de recuperacion sencillas, siempre que se valide el rendimiento real antes de usarlo.
- **Reproduccion de pipelines de fusion de shards FSDP:** el repositorio documenta la conversion a `safetensors` bfloat16 y la verificacion byte a byte, util como referencia de procedimiento para entrenamientos propios con FSDP.
- **Comparacion de esquemas de destilacion (`sdar` v21 vs v26, v8 vs v9):** los nombres permiten contrastar familias de experimentos y elegir el checkpoint mas prometedor para evaluaciones posteriores.
- **Prototipado en GPU de consumo:** al ser un modelo de ~3B con pesos bfloat16 de 6,79 GB, cabe en GPUs consumer de 16-24 GB en cuantizacion reducida, lo que permite iterar sobre el comportamiento del agente sin acceso a A100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,2-6,8 GB solo para pesos en bfloat16 por checkpoint; sumar KV cache y activaciones, lo que situa la inferencia practica en torno a 10-14 GB segun contexto y batch.
- Entrenamiento: las ejecuciones se etiquetan como `a100`, por lo que el entrenamiento original se realizo en NVIDIA A100 (40 o 80 GB); no se detalla el numero de GPUs ni la configuracion de FSDP.
- GPU recomendadas para inferencia: A100 o H100 para despliegue con contexto largo o batches grandes; RTX 4090 (24 GB) o A6000 como opciones de una sola GPU para bfloat16 o cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090/4080 (24/16 GB) con bfloat16 y contexto moderado, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama o transformers con `accelerate`, previa conversion a GGUF si se usa llama.cpp/Ollama; los pesos del repo estan en safetensors, por lo que las herramientas GGUF requieren conversion.
- Latencia y throughput: no disponibles; no se han publicado mediciones. Como referencia, un modelo denso de ~3B en A100 suele quedar holgadamente por encima de 100 tokens/s en generacion, pero no hay datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wanquan13346/mopd (estos checkpoints) | ~3B | No disponible | Apache 2.0 | Hugging Face (repo publico, 0 descargas) | Checkpoints intermedios de destilacion on-policy; sin benchmarks |
| Qwen/Qwen2.5-3B-Instruct (base) | ~3B | 32 768 tokens (segun model card publica de Qwen) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo final pulido con evaluaciones publicadas |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32 768 tokens | Apache 2.0 | Hugging Face | Alternativa mas ligera de la misma familia |
| Llama-3.2-3B-Instruct | ~3B | 131 072 tokens | Llama 3.2 Community License | Hugging Face | Mismo rango de tamano; licencia con restricciones de uso |

La comparacion de rendimiento cara a cara no es posible con la informacion disponible, ya que los checkpoints `mopd` no incluyen evaluaciones. El modelo base y las alternativas de la misma familia cuentan con benchmarks publicados por sus autores.

## Limitaciones y advertencias

- Los checkpoints son estados intermedios («half_trained») por diseno; no hay evidencia de que superen al modelo base en capacidades generales.
- Cero descargas y un solo «like» indican que el repositorio no ha sido validado por una comunidad; no existe informacion de problemas reportados.
- No se han publicado benchmarks, evaluaciones de seguridad ni analisis de sesgos.
- Riesgo de alucinacion: no se documenta; al ser checkpoints de destilacion parcial, el comportamiento del modelo base no esta garantizado.
- No se documenta la composicion del dataset de destilacion, por lo que se desconocen posibles sesgos heredados del profesor.
- El estado intermedio puede degradar el seguimiento de instrucciones y las capacidades multilingues del modelo base.
- Licencia Apache 2.0: permisiva para uso comercial, pero los pesos derivan de Qwen2.5-3B-Instruct, que tambien es Apache 2.0.
- El repositorio de 68 GB es pesado; para usar un checkpoint concreto hay que descargar solo la subcarpeta deseada (`huggingface-cli` con filtros), via https o mediante `snapshot_download` con patrones.
- Riesgo de confusion entre checkpoints: diez subdirectorios con nombres similares (`hf_stepX`, `hf_stepY_fromZ`); conviene fijar en la configuracion del despliegue exactamente la ruta elegida y registrar version.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wanquan13346/mopd
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
