# poytun/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante sin censura (refusal-removed) del modelo Qwen4-35B-A3B desarrollado por el usuario poytun en Hugging Face. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35 mil millones de parametros totales y 3 mil millones activos por token, construido sobre el modelo base de Qwen. La modificacion se ha realizado mediante una tecnica propietaria llamada OBLITERATUS, que combina cirugia iterativa de representaciones sin LoRA, mezcla de pesos con rampa de profundidad y una lexotomia quirurgica solo en la capa de salida.

El modelo conserva las capacidades multimodales del original (procesamiento de imagen y texto), el contexto nativo de 1 millon de tokens y la arquitectura hibrida Gated DeltaNet mas Qwen Sparse Attention. El autor afirma que la intervencion preserva intactos los parametros de vision, Multi-Token Prediction (MTP) y el estado recurrente de Gated DeltaNet, al tiempo que elimina los rechazos del modelo y mantiene o mejora el rendimiento en tareas de codigo, STEM y razonamiento.

La relevancia de esta ficha radica en que se trata de un lanzamiento muy reciente (diciembre de 2026) con cero descargas registradas y sin datos independientes que verifiquen las afirmaciones del autor. La model card incluye benchmarks propios, pero no se dispone de validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet + Qwen Sparse Attention, con Hyper-Connections y Multi-Token Prediction (MTP) |
| Parametros totales | 55.964.637.040 (segun safetensors); el nombre del modelo indica 35B totales |
| Parametros activos | 3B (indicado en el nombre del modelo) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo, segun model card) |
| Tipos de cuantizacion | GGUF disponible en el repositorio; el autor no detalla las variantes concretas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida que combina capas de Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) con Qwen Sparse Attention, ademas de Hyper-Connections y Multi-Token Prediction. Segun la model card, la variante OBLITERATED no ha sido reentrenada ni ajustada con LoRA: la modificacion se realizo exclusivamente mediante intervenciones sobre los pesos y las activaciones del modelo original.

El proceso descrito por el autor consta de tres fases. Primero, una recoleccion de activaciones en las 40 capas del modelo sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las componentes principales de razonamiento (etiquetas think) de AIME y MMLU-Pro, con una retencion media de CoT declarada de 0,969. Segundo, una cirugia iterativa de representaciones en cuatro pasos con ponderacion por relacion senal-ruido sobre las proyecciones de salida de atencion lineal, atencion dispersa y las proyecciones down de expertos compartidos y expertos MoE (capas 6 a 39). Tercero, una mezcla de pesos con rampa de profundidad (1,35x en capas 6-19 y 1,65x en capas 20-39), una lexotomia de 37 tokens solo en `lm_head.weight` y un ajuste sutil de 1,03x en la salida de las etiquetas think. El autor afirma que los parametros de vision, MTP y DeltaNet (`A_log`, `dt_bias`, `conv1d`) quedaron intactos. No se especifica el volumen de tokens de entrenamiento del modelo base ni la composicion del dataset, ya que esa informacion corresponde al modelo original y no se reproduce en la model card de esta variante.

## Capacidades

- Generacion de texto y conversacion multi-turno con modo de razonamiento (thinking mode) nativo mediante etiquetas think.
- Razonamiento complejo: el autor reporta resultados en GPQA Diamond y MMLU-Pro, orientados a STEM y nivel de posgrado.
- Generacion de codigo: HumanEval con ejecucion real de `pass@1`.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), heredadas del modelo base.
- Contexto largo de hasta 1 millon de tokens, con recomendacion de hasta 262.144 tokens de razonamiento y 131.072 tokens de respuesta final en tareas agenticas de largo horizonte.
- Soporte de modo sin razonamiento (`enable_thinking=False` o `reasoning_effort="off"`).
- Multi-Token Prediction (MTP) preservado segun el autor.
- No se menciona soporte explicito de tool calling o function calling en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo esta disenado sin rechazos, por lo que resulta adecuado para probar la robustez de filtros y sistemas de moderacion frente a respuestas que el modelo base rechazaria.
- Investigacion sobre alineacion y mecanismos de rechazo: permite estudiar como se comporta un modelo tras eliminar el subespacio de refusal, comparando con el modelo base en las mismas tareas.
- Generacion de codigo determinista: con temperatura 0,0 y `max_tokens` de al menos 8192, el autor reporta 96,34% en HumanEval, lo que lo hace util para pipelines de generacion de codigo que requieren reproducibilidad.
- Razonamiento STEM de nivel avanzado: con contexto de hasta 1 millon de tokens y trazas de razonamiento largas, puede abordar problemas de matematicas y ciencia que requieren derivaciones extensas.
- Procesamiento de documentos largos con imagen y texto: al conservar la capacidad multimodal y el contexto de 1M tokens, puede analizar documentos escaneados o capturas junto con texto extenso en una sola pasada.
- Experimentacion local con cuantizacion GGUF: la disponibilidad de pesos GGUF permite desplegar el modelo en entornos con recursos limitados para pruebas de concepto, aunque el tamano del repositorio (206,5 GB) condiciona el almacenamiento necesario.
- Analisis de conversaciones largas sin truncamiento: el contexto de 1 millon de tokens permite resumir o extraer informacion de historiales muy extensos en una unica llamada.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor. No se han verificado de forma independiente. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition segun el autor.

| Benchmark | Qwen4-35B-A3B original (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

El benchmark "OBLITERATUS 842-Prompt Gauntlet" es una evaluacion propia del autor orientada a medir la eliminacion de rechazos, no una metrica estandar de la comunidad. No se dispone de resultados independientes en MMLU, GSM8K u otros benchmarks convencionales.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: con 55.964.637.040 parametros en safetensors, se requieren aproximadamente 112 GB solo para los pesos, mas overhead de activaciones y cache KV, por lo que se necesitan multiples GPU de alta gama.
- En cuantizacion GGUF (disponible en el repositorio, sin detalle de variantes), el requisito de VRAM depende del nivel de cuantizacion elegido; no se especifican tamanos concretos en la informacion disponible.
- GPU recomendadas: para bfloat16 completo se requieren configuraciones multi-GPU tipo A100 80GB o H100 80GB; no se confirma que quepa en una sola GPU consumer.
- Despliegue: el autor proporciona ejemplos para Transformers (requiere version reciente con soporte `qwen4_moe`) y vLLM (`vllm serve` con `--max-model-len 131072` y `--trust-remote-code`). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa 206,5 GB, lo que condiciona el espacio en disco necesario para la descarga completa.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED (poytun) | 55,96B / 3B | 1M | Apache 2.0 | Publicado, 0 descargas |
| Qwen4-35B-A3B (Qwen) | 35B / 3B (segun nombre) | 1M | Apache 2.0 | Modelo base de referencia |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de informacion sobre otras variantes abliterated o modelos de la misma categoria con datos verificables. El modelo base presenta la misma arquitectura y contexto, pero con el comportamiento de rechazo intacto; la variante OBLITERATED modifica los pesos sin reentrenamiento. No se dispone de benchmarks independientes que permitan comparar el rendimiento real de ambos mas alla de los datos del autor.

## Limitaciones y advertencias

- Modelo sin censura: la eliminacion de rechazos implica que puede generar contenido que el modelo base bloquearia, incluido material potencialmente danino, legal o eticamente problematico.
- Sesgos conocidos: no se documentan en la model card; al derivar del modelo base sin reentrenamiento, hereda los sesgos de este, pero no se detallan.
- Riesgo de alucinacion: no se cuantifica; los benchmarks del autor se centran en razonamiento y codigo, no en fidelidad factual.
- Idiomas soportados: no disponible, lo que impide evaluar el rendimiento multilingue.
- Verificacion independiente: cero descargas y cero likes en el momento de la consulta; todos los benchmarks son autodeclarados y no han sido replicados por terceros.
- Discrepancia en parametros: el nombre indica 35B totales, pero safetensors reporta 55,96B; conviene verificar la configuracion real antes de desplegar.
- Requisitos de hardware elevados: 206,5 GB de repositorio y aproximadamente 112 GB de VRAM en bfloat16 limitan el despliegue a infraestructura especializada.
- Dependencia de versiones recientes: requiere `transformers` con soporte `qwen4_moe` y `--trust-remote-code` en vLLM, lo que anade riesgo de ejecucion de codigo no auditado.
- Licencia Apache 2.0: permite uso comercial, pero el autor declina responsabilidad sobre el contenido generado y el uso que se haga del modelo.
- Metodologia no reproducible: la tecnica OBLITERATUS se describe a alto nivel, pero no se publican scripts ni pesos intermedios que permitan replicar el proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/poytun/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
