# Tiiny/Qwen4-35B-A3B-Q4_0-QAT

## Resumen

Qwen4-35B-A3B-Q4_0-QAT es un checkpoint de Qwen4-35B-A3B entrenado con quantization-aware training (QAT) por el usuario Tiiny, orientado a producir una cuantizacion GGUF `Q4_0` estricta sin capas de respaldo en mayor precision. El modelo base es un MoE multimodal de Qwen (familia qwen4_moe, pipeline image-text-to-text) con atencion dispersa nativa (QSA) y codificador visual. El QAT se realiza mediante destilacion on-policy contra el modelo BF16 original, simulando la cuantizacion pura `Q4_0` (group_size=32, 4 bits simetricos weight-only) sobre las 391 matrices lineales del modelo de lenguaje, incluida `lm_head`, sin fallback a `Q6_K`/`Q8_0`.

El interes practico es claro: las recetas `Q4_0` habituales mantienen ciertas capas sensibles en mayor precision, lo que infla el tamano y oculta la degradacion real. Este checkpoint demuestra que es posible servir un MoE de ~56.000 millones de parametros totales en 4 bits puros recuperando el 67,5% de la caida de precision que sufre la cuantizacion post-entrenamiento (PTQ), con una diferencia de solo -0,93 puntos porcentuales frente a BF16 en MMLU-Pro.

Los pesos se distribuyen en safetensors BF16 sin cuantizar, pensados para convertirse a GGUF `Q4_0` puro o servirse con cuantizacion weight-only estricta. El modelo conserva el codificador visual y la atencion QSA del modelo base, y desactiva las capas MTP no entrenadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion dispersa Qwen (QSA) y codificador visual; etiqueta qwen4_moe |
| Parametros totales | 55.964.637.075 (~56.000 millones) |
| Parametros activos | no disponible (el nombre indica A3B, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT para GGUF `Q4_0` puro (group_size=32, qmin=0, qmax=15, zero_point=8, escala FP16); pesos distribuidos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF `Q4_0` puro disponible en repo separado |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con atencion dispersa Qwen (QSA) y un codificador visual (`model.visual.*`). El checkpoint QAT preserva esa arquitectura: mantiene en precision completa los componentes no lineales y estructurales (embeddings de tokens, tablas PLE, `conv1d`, normas, routers MoE, hyper-connections, indexadores QSA y el codificador visual), mientras que las 391 matrices lineales del modelo de lenguaje se entrenan bajo simulacion de cuantizacion `Q4_0` pura. Esto incluye proyecciones de atencion lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), atencion completa (`q_proj`, `k_proj`, `v_proj`, `o_proj`), expertos enrutados (`gate_up_proj`, `down_proj`), expertos compartidos (`gate_proj`, `up_proj`, `down_proj`) y la cabeza de salida `lm_head.weight`.

El entrenamiento se basa en destilacion on-policy contra el modelo BF16 original durante 100 pasos, con el objetivo de minimizar la divergencia KL respecto al profesor. La divergencia KL se reduce un 52,6% (de 0,0931 en el paso 1 a 0,0442 en el paso 100). Las capas MTP no entrenadas se desactivan (`mtp_num_hidden_layers: 0`). No se detalla el volumen de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento de alta exigencia, con soporte de `reasoning_effort=high` en la evaluacion.
- Procesamiento multimodal image-text-to-text gracias al codificador visual preservado.
- Razonamiento matematico y de dominio cientifico (MMLU-Pro con 14 materias, incluida Math al 94% en BF16 y QAT).
- Capacidad de servir en 4 bits puros con degradacion minima respecto a BF16.
- Soporte de plantillas de chat de `transformers` / `vLLM` (`tokenizer-compat/chat_template.jinja`) y ficheros de procesador multimodal del modelo base.
- No se confirma en la informacion disponible soporte de tool calling, function calling, agentes multi-paso ni capacidades de audio.

## Casos de uso

- Despliegue de un MoE multimodal en infraestructura con VRAM limitada: al poder servirse en `Q4_0` puro sin fallback de capas, el modelo ocupa aproximadamente una cuarta parte del espacio de pesos BF16, lo que permite alojarlo en un nodo multi-GPU de gama alta en lugar de requerir un cluster mayor.
- Razonamiento de dominio especializado (salud, derecho, fisica, matematicas): el QAT recupera casi por completo la precision BF16 en materias como Law, Physics, History y Psychology, por lo que es adecuado para asistentes de consulta tecnica donde la cuantizacion agresiva degradaria la calidad.
- Evaluacion comparativa de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para medir el impacto de QAT frente a PTQ bajo un protocolo identico (EvalScope, vLLM TP=2/EP=2, seed=42), util en equipos de investigacion que comparan recetas de compresion.
- Servicio de inferencia con vLLM: al incluir plantillas de chat y procesador multimodal, puede desplegarse directamente en vLLM con cuantizacion weight-only estricta para cargas de chat multimodal.
- Generacion de codigo y documentacion tecnica: aunque no hay benchmarks de codigo en la informacion, el modelo conserva el rendimiento BF16 en Computer Science (86% QAT frente a 88% BF16) y puede integrarse en pipelines de asistencia al desarrollo.
- Distribucion en entornos con almacenamiento restringido: el repo GGUF `Q4_0` puro preconvertido permite descargar y ejecutar el modelo con llama.cpp sin necesidad de realizar la conversion y cuantizacion localmente.
- Control de coste en produccion: la eliminacion del bloat de longitud de salida (de 1.858 a 1.307 tokens por pregunta, +0,3% frente a BF16) reduce directamente el coste por consulta en APIs de razonamiento.

## Benchmarks y rendimiento

Evaluacion MMLU-Pro (1.400 preguntas, 14 materias x 100, 0-shot, `reasoning_effort=high`, temperature=1.0, top_p=0.95, top_k=20, max_tokens=16384, seed=42, vLLM TP=2/EP=2).

| Metrica | BF16 | PTQ Pure-Q4_0 | QAT Pure-Q4_0 | QAT vs PTQ |
|---|---:|---:|---:|---:|
| Precision MMLU-Pro | 84,57% | 81,71% (-2,86 pp) | 83,64% (-0,93 pp) | +1,93 pp |
| Concordancia por pregunta con BF16 | 100,00% | 91,14% | 93,07% | +1,93 pp |
| Tokens de salida medios por pregunta | 1.303 | 1.858 (+42,6%) | 1.307 (+0,3%) | -551 tok |

Desglose por materia (100 preguntas por materia):

| Materia | BF16 | PTQ Pure-Q4_0 | QAT Pure-Q4_0 | Delta QAT |
|---|---:|---:|---:|---:|
| Health | 83,0% | 73,0% | 82,0% | -1,0 |
| Law | 73,0% | 66,0% | 73,0% | 0,0 |
| Chemistry | 92,0% | 88,0% | 89,0% | -3,0 |
| Engineering | 79,0% | 75,0% | 77,0% | -2,0 |
| Philosophy | 82,0% | 78,0% | 81,0% | -1,0 |
| Physics | 94,0% | 90,0% | 94,0% | 0,0 |
| Economics | 94,0% | 91,0% | 92,0% | -2,0 |
| Computer Science | 88,0% | 85,0% | 86,0% | -2,0 |
| Business | 87,0% | 85,0% | 86,0% | -1,0 |
| History | 74,0% | 72,0% | 74,0% | 0,0 |
| Math | 94,0% | 94,0% | 94,0% | 0,0 |
| Other | 72,0% | 72,0% | 72,0% | 0,0 |
| Biology | 91,0% | 92,0% | 90,0% | -1,0 |
| Psychology | 81,0% | 83,0% | 81,0% | 0,0 |
| Overall | 84,57% | 81,71% | 83,64% | -0,93 |

No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, MMLU estandar) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~56.000 millones de parametros totales y pesos `Q4_0` puros (4 bits), el peso ocupa aproximadamente 28 GB; sumando el codificador visual, los componentes en precision completa y el KV cache, el despliegue realista requiere del orden de 40-60 GB de VRAM (estimacion a partir del conteo de parametros, no confirmada en la informacion).
- GPU recomendadas: nodos multi-GPU de gama alta (A100 80 GB, H100 80 GB) para servir con vLLM; la evaluacion se realizo con TP=2 y EP=2, lo que sugiere un minimo de 2 GPUs.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en configuracion completa; requeriria offloading a RAM o un esquema multi-GPU con GPUs de 24 GB, no documentado.
- Opciones de despliegue: llama.cpp (con `llama-quantize --pure ... Q4_0`), vLLM con cuantizacion weight-only estricta, y el repo GGUF preconvertido `Tiiny/Qwen4-35B-A3B-Q4_0-QAT-GGUF`.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B-Q4_0-QAT (este) | ~56.000 M | no disponible | 83,64% (Q4_0 puro) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16) | ~56.000 M | no disponible | 84,57% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B PTQ Pure-Q4_0 | ~56.000 M | no disponible | 81,71% | Apache 2.0 | derivado |

No se dispone en la informacion de datos de modelos comparables de otros fabricantes con los que contrastar parametros, contexto y rendimiento; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La evaluacion se limita a MMLU-Pro; no hay datos de codigo, matematicas generativas, vision ni tareas de agente, por lo que el rendimiento en esos dominios es incierto.
- El checkpoint esta pensado para cuantizacion `Q4_0` pura; servirlo en otra precision o con recetas mixtas invalida las garantias de calidad reportadas.
- La degradacion residual de -0,93 pp frente a BF16 no es uniforme: Chemistry (-3,0), Engineering (-2,0), Economics (-2,0) y Computer Science (-2,0) pierden mas que la media.
- Las capas MTP estan desactivadas (`mtp_num_hidden_layers: 0`), por lo que no se dispone de decodificacion especulativa nativa en este checkpoint.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al derivar del modelo base Qwen, hereda los sesgos de este, no analizados aqui.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingue mas alla de la del modelo base.
- El modelo tiene 36 descargas y 0 likes en el momento de la consulta, lo que indica validacion externa muy limitada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de desplegarlo en produccion.
- El repo pesa 111,9 GB en safetensors BF16, lo que exige almacenamiento considerable antes de cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiiny/Qwen4-35B-A3B-Q4_0-QAT
- GGUF `Q4_0` puro preconvertido: https://huggingface.co/Tiiny/Qwen4-35B-A3B-Q4_0-QAT-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://huggingface.co/Tiiny/Qwen4-35B-A3B-Q4_0-QAT/blob/main/LICENSE
