# yihsh/WorldCompiler-Checkpoints

## Resumen

WorldCompiler-Checkpoints es un repositorio de checkpoints consolidado del proyecto de investigacion WorldCompiler, presentado en el articulo arXiv:2611.41237 titulado "WorldCompiler: Learn What the View Shows, Execute How the World Changes". El modelo parte de Qwen/Qwen3-VL-8B-Instruct, un modelo de vision-lenguaje de 8.000 millones de parametros desarrollado por Qwen, y lo fine-tunea para tareas de compilacion de estado del mundo a partir de video en streaming.

El proyecto aborda el problema de convertir observaciones visuales continuas (video en streaming) en representaciones de estado ejecutables, es decir, aprender a interpretar lo que muestra una vista y a ejecutar como cambia el mundo. Es relevante porque propone una formulacion de "transaccion completa" sobre el estado del mundo, con checkpoints intermedios y controles emparejados (direct-answer y joint direct+state) que permiten aislar la contribucion de cada componente del entrenamiento.

El repositorio ocupa 180,4 GB e incluye once checkpoints con distintos roles experimentales (backbone de lenguaje/estado, merger visual, formulaciones de objetivo tipadas, parches de codigo Python, etc.), lo que lo convierte en un artefacto de investigacion mas que en un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision-lenguaje (fine-tune de Qwen3-VL-8B-Instruct); detalles internos no disponibles |
| Parametros totales | 8.000 millones (heredados del modelo base Qwen3-VL-8B-Instruct; no se especifica si algun checkpoint anade parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en precision completa; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (licencia personalizada no detallada en la informacion disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3-VL-8B-Instruct, un transformer de vision-lenguaje de 8B parametros. El fine-tuning introduce lo que el autor denomina "surface" visual y de estado: un backbone compartido de lenguaje/estado mas una superficie visual expandida, con un merger visual de 24 tensores ("recent-surface visual merger donor") que actua como donante de capacidades visuales recientes.

El entrenamiento se organiza en fases y variantes experimentales identificables por los alias de checkpoint: un backbone unificado de lenguaje/estado (`v4_expanded_parent`), un padre conjunto visual-IR + parche de codigo en etapa 2 (`v51_stage2_unified_joint`), formulaciones de objetivo alternativas (typed-value, full-transaction), y controles emparejados (`threebench_direct_control`, `threebench_joint_control`) que permiten comparar respuestas directas frente a respuestas con estado explicito. El checkpoint final promovido es `v51_final`, con puntuaciones de 87,01 / 70,09 / 60,29 en las tres metricas del paper (no se detalla a que benchmark corresponde cada cifra). No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Comprension de video en streaming y extraccion de estado del mundo a partir de observaciones visuales continuas.
- Razonamiento visual-lenguaje heredado de Qwen3-VL-8B-Instruct (descripcion de imagenes, respuesta a preguntas visuales).
- Generacion de codigo Python para parches ejecutables (checkpoint `unified_visual_code_seed59`).
- Formulacion de "transacciones" de estado: el modelo puede emitir representaciones de estado tipadas y ejecutables.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo de "estado" explicito frente a respuesta directa (controles emparejados del paper).

## Casos de uso

- Investigacion en world models para video: usar `v51_final` como punto de partida para reproducir o extender los resultados del paper arXiv:2611.41237 en tareas de compilacion de estado a partir de video.
- Analisis de video en streaming para robotica: el modelo puede convertir observaciones continuas en representaciones de estado ejecutables, util para planificacion basada en percepcion.
- Generacion de parches de codigo a partir de observaciones visuales: el checkpoint `unified_visual_code_seed59` combina IR visual con parches Python, adecuado para pipelines que traducen escenas en acciones de codigo.
- Evaluacion comparativa de formulaciones de objetivo: los checkpoints de control (`threebench_direct_control`, `threebench_joint_control`, `threebench_typed_value`, `threebench_full_transaction`) permiten aislar el efecto de cada formulacion en experimentos controlados.
- Destilacion o extraccion de componentes: el `recent_merger_donor` (24 tensores) puede reutilizarse como modulo visual en otros fine-tunes sobre Qwen3-VL.
- Auditoria de entrenamiento: el repositorio companion `yihsh/WorldCompiler-Release` (privado) y los shards de medios (`yihsh/WorldCompiler-Media`) facilitan la trazabilidad de datos y anotaciones.

## Benchmarks y rendimiento

Los unicos datos proporcionados son las puntuaciones agregadas por checkpoint en el paper (tres metricas no identificadas en la model card):

| Checkpoint | Puntuaciones (paper) |
|---|---|
| `v51_final` | 87,01 / 70,09 / 60,29 |
| `v4_expanded_parent` | 86,53 / 69,90 / 60,29 |
| `v29_fixed_input_reference` | 84,17 / 67,06 / 60,26 |
| `v24_native_ost_program` | OVO 64,78 -> 67,58 (mejora reportada) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) ni la identificacion de las tres metricas del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia para un modelo de 8B en safetensors en precision completa (fp16/bf16) se requieren del orden de 16 GB de VRAM, y el repo completo ocupa 180,4 GB en disco.
- GPU recomendadas: no especificadas por el autor. Por tamano del modelo base (8B), cabria en GPUs como RTX 4090 (24 GB) en fp16, y en A100/H100 para despliegues con mayor margen.
- Cabe en consumer GPU: previsiblemente si en RTX 4090 y GPUs de 24 GB o mas, siempre que se cargue un unico checkpoint; no confirmado por el autor.
- Opciones de despliegue: no se documentan en la model card; al ser safetensors sobre Qwen3-VL, seria compatible con frameworks que soporten Qwen3-VL (vLLM, TGI, transformers), pero no hay confirmacion en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldCompiler-Checkpoints | 8B (base Qwen3-VL-8B-Instruct) | No disponible | 87,01 / 70,09 / 60,29 (metricas del paper, no identificadas) | other | Hugging Face (repo publico, 180,4 GB) |
| Qwen/Qwen3-VL-8B-Instruct | 8B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas de video-VLM de 8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Licencia "other": las condiciones exactas no estan detalladas en la model card; es imprescindible revisar el archivo de licencia antes de cualquier uso comercial.
- Solo ingles declarado; el rendimiento en otros idiomas no esta garantizado.
- Es un repositorio de investigacion con once checkpoints experimentales; no hay un unico "modelo final" claramente empaquetado para produccion, y el checkpoint promovido (`v51_final`) convive con controles y donantes.
- Tamano del repositorio de 180,4 GB: requiere planificacion de almacenamiento y descarga selectiva por checkpoint.
- No se documentan tipos de cuantizacion ni formatos GGUF, lo que complica el despliegue en entornos de bajos recursos.
- No se especifican datos de entrenamiento, composicion del dataset ni proceso de alineacion (RLHF/DPO), lo que limita la evaluacion de sesgos y riesgos de alucinacion.
- Las puntuaciones del paper no identifican que benchmarks corresponden a cada cifra, por lo que no son directamente comparables con resultados publicos de otros modelos.
- Los repositorios companion de codigo y anotaciones son privados (`yihsh/WorldCompiler-Release`), lo que restringe la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/yihsh/WorldCompiler-Checkpoints
- Paper: https://arxiv.org/abs/2611.41237
- Dataset de codigo y anotaciones (privado): https://huggingface.co/datasets/yihsh/WorldCompiler-Release
- Dataset de medios derivados (publico): https://huggingface.co/datasets/yihsh/WorldCompiler-Media
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
