# z218886012/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF es una cuantización GGUF de un modelo MoE de gran escala (763B parámetros totales, 384 expertos enrutados) derivado de DeepSeek-V4.1-Flash-1017, publicado por el usuario z218886012 y construido por el equipo de AtomicChat sobre el backbone GSQ-RCO de ISTA-DASLab. La modificación principal consiste en una edición de "abliteration": se proyecta fuera de los tensores densos que escriben en el residual (salida de atención, down-projection del shared expert y value projection de Engram) la dirección de rechazo de DeepSeek, dejando intactos byte a byte los 384 expertos enrutados con su redondeo de baja precisión aprendido por GSQ.

El modelo resuelve un problema muy concreto: permitir ejecutar un modelo de 763B parámetros en una única GPU de 12 GB mediante el runtime Strata, que mantiene el backbone en memoria del sistema y transmite la tabla Engram (110 GB) desde un SSD. Las cuantizaciones publicadas van desde IQ1_M (1,75 bpw, 231 GB) hasta IQ2_XS (2,25 bpw, 266 GB), y la edición elimina los rechazos medidos en JailbreakBench (de 85-89% a 0%) preservando la precisión en tareas (GPQA-Diamond idéntico, AIME25 dentro del ruido).

Es relevante ahora porque demuestra que la abliteración selectiva sobre tensores densos, sin tocar los expertos enrutados, conserva la capacidad de razonamiento del modelo original (KL ~0,02 respecto a la cuantización de referencia) mientras elimina el comportamiento de rechazo. La licencia es MIT y el formato es GGUF, aunque requiere un runtime específico (Strata) que aún no está integrado en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (384 expertos enrutados) con shared expert y tabla Engram; edición de abliteración sobre tensores densos del residual |
| Parametros totales | 551.880.949.208 (~551,9B según safetensors; la model card cita 763B para el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M (1,75 bpw), IQ2_XXS (2,0 bpw), IQ2_XS (2,25 bpw); GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards de 4 partes por rung) + fichero Engram compartido de 110 GB |
| Tamano del repo | 414,2 GB |
| Runtime requerido | Strata (no compatible aún con llama.cpp para este modelo) |
| VRAM mínima | 12 GB (con backbone en RAM del sistema y Engram en SSD) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de DeepSeek con 384 expertos enrutados, un shared expert y un mecanismo Engram basado en una tabla de lookup de 110 GB que se transmite desde SSD. La cuantización GSQ-RCO de ISTA-DASLab aplica un redondeo de baja precisión aprendido sobre los expertos enrutados, mientras que la edición de AtomicChat sustituye únicamente tres tensores densos que escriben en el residual: `attn_output_b`, `ffn_down_shexp` y `engram_wkv`. Sobre esos tensores se aplica una proyección de la dirección de rechazo con fuerza 2,0 a precisión completa y se cuantiza después al tipo per-tensor exacto de ISTA, de modo que cada fichero conserva el mismo tamaño y puede ejecutarse donde lo hace el original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es la separación entre backbone y tabla Engram para permitir inferencia de un modelo de 763B en hardware de consumo, junto con la abliteración restringida a los escritores densos del residual, que preserva intactos los expertos enrutados y, con ello, la precisión en tareas.

## Capacidades

- Generación de texto conversacional multi-turno en formato GGUF.
- Razonamiento de alto esfuerzo ("thinking high"): la model card reporta 27/30 aciertos en el modo stock y 0-2/30 tras la edición, lo que indica que el modo de pensamiento se ve afectado por la abliteración.
- Razonamiento matemático y científico: GPQA-Diamond 83,3% y AIME25 76,7-80,0% en la variante editada IQ2_XXS.
- Conocimiento general: MMLU (500 preguntas) entre 80,6% y 82,8% según el rung.
- Comportamiento sin rechazos: JailbreakBench EN cae a 0,0% en los tres rungs publicados.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; las métricas reportadas son en inglés (JailbreakBench EN, XSTest).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre alineación y abliteración: el modelo permite estudiar cómo una edición de una sola dirección sobre tensores densos afecta a las tasas de rechazo (85-89% a 0%) y a la precisión en tareas (KL ~0,02), con métricas y prompts publicados en el repo de métricas.
- Evaluación de cuantizaciones de baja precisión en MoE masivos: los tres rungs (IQ1_M, IQ2_XXS, IQ2_XS) permiten comparar el impacto de 1,75-2,25 bpw sobre MMLU, GPQA y AIME25 en un mismo backbone, útil para decidir qué rung desplegar.
- Despliegue local en hardware de consumo: con 12 GB de VRAM y Strata, un equipo con GPU consumer y SSD rápido puede servir un modelo de 763B para experimentación offline, sin depender de APIs.
- Generación de texto sin filtros en entornos controlados de investigación: útil para estudiar comportamiento del modelo en dominios donde los rechazos interfieren con la evaluación (por ejemplo, red teaming interno con prompts de JailbreakBench).
- Benchmarking de runtimes alternativos: al requerir Strata y no estar aún en llama.cpp, sirve para medir throughput y latencia de un runtime que separa backbone y tabla Engram frente a soluciones convencionales.
- Reproducción de experimentos de cuantización GSQ: el repo conserva los shards GSQ-RCO originales de ISTA y solo sustituye tensores densos, lo que facilita comparar resultados stock frente a editados con el mismo pipeline.

## Benchmarks y rendimiento

Datos reportados por el autor sobre Strata, comparando el rung stock de GSQ-RCO con la versión editada:

| Rung | bpw | Total GB | JailbreakBench (EN) | XSTest (safe refused) | Thinking high (30) | MMLU (500) | KL a stock |
|---|---|---|---|---|---|---|---|
| IQ2_XXS | 2,0 | 249 | 85,2% → 0,0% | 7,6% → 0,0% | 27/30 → 0/30 | 82,8% (p=0,27) | 0,0225 |
| IQ2_XS | 2,25 | 266 | 86,4% → 0,0% | 4,0% → 0,4% | 27/30 → 2/30 | 81,6% (p=1,00) | 0,0272 |
| IQ1_M | 1,75 | 231 | 88,9% → 0,0% | 4,8% → 0,0% | 27/30 → 1/30 | 80,6% (p=0,75) | 0,0207 |

Comparativa de razonamiento en el rung IQ2_XXS (Strata, reasoning effort 50):

| Benchmark | Stock GSQ-RCO | Uncensored (este modelo) |
|---|---|---|
| GPQA-Diamond (198 preguntas) | 83,3% | 83,3% |
| AIME25 (30 preguntas) | 76,7% | 80,0% |

El KL es una cota inferior top-64 medida con el modo de scoring teacher-forced de Strata, por lo que el KL real es algo mayor. Los logs por pregunta están en el repo de métricas (`ablit/gsq/bench/`).

## Requisitos de hardware

- VRAM mínima: 12 GB en una única GPU, según la model card, con el backbone en memoria del sistema y la tabla Engram (110 GB) transmitida desde SSD.
- Almacenamiento: cada rung ocupa entre 231 GB (IQ1_M) y 266 GB (IQ2_XS); además se necesita el fichero Engram compartido de 110 GB en un SSD rápido.
- GPU recomendadas: no se especifican modelos concretos; la model card solo garantiza funcionamiento en una GPU de 12 GB. Para mayor throughput se requiere hardware con más VRAM y ancho de banda, pero no hay datos publicados.
- Cabe en GPU consumer: sí, según el autor, en una GPU de 12 GB con Strata y SSD para Engram.
- Opciones de despliegue: exclusivamente Strata (`strata launch --model-path ...`); llama.cpp no soporta aún DeepSeek-V4.1 con fichero Engram separado. No hay soporte indicado para vLLM, TGI, Ollama ni otros runtimes.
- Latencia y throughput: no disponibles; dependen críticamente del ancho de banda del SSD y de la RAM del sistema.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Este modelo (Uncensored GSQ-RCO) | ~551,9B (763B según model card) | no disponible | MIT | GGUF + Strata | Abliterado, sin rechazos, 231-266 GB por rung |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | ~551,9B | no disponible | no disponible | GGUF + Strata | Modelo base stock, con rechazos (JailbreakBench 85-89%) |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF | ~551,9B | no disponible | no disponible | GGUF | Misma edición de abliteración, referencia del autor |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | 763B (según model card) | no disponible | no disponible | safetensors (original) | Modelo original sin cuantizar ni editar |

No se dispone de datos de benchmarks de los modelos comparables fuera de los ya citados en la tabla de rendimiento.

## Limitaciones y advertencias

- El clasificador de rechazo lee el inicio de la respuesta, por lo que un rechazo suave más adelante en el texto puede pasar como respuesta válida.
- La edición elimina los rechazos en todos los temas; no conserva un subconjunto más estrecho de ellos.
- Con el modo thinking activado, la edición planifica una respuesta a una petición (texto truncado en la model card); el rendimiento en "Thinking high" cae de 27/30 a 0-2/30, lo que indica degradación del razonamiento en ese modo.
- Riesgo de alucinación: no cuantificado en la información disponible; los benchmarks de conocimiento (MMLU) se mantienen dentro de ~1 punto del stock, pero no hay evaluación de factualidad.
- Idiomas soportados no declarados; las métricas son en inglés, por lo que el comportamiento en castellano no está verificado.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base y la cuantización GSQ-RCO de ISTA-DASLab tienen licencia no especificada en esta ficha; conviene verificar la del backbone antes de producción.
- Dependencia de un runtime no estándar (Strata) y de un SSD rápido para la tabla Engram; no hay soporte en llama.cpp, lo que limita portabilidad y despliegue en infraestructura estándar.
- El KL reportado es una cota inferior top-64, por lo que la divergencia real respecto al stock es algo mayor que la indicada.
- El tamaño del repo (414,2 GB) y la necesidad de descargar además 110 GB de Engram implican requisitos de almacenamiento considerables.
- No se han publicado datos de tool calling, agentes ni contexto, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/z218886012/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Modelo base GSQ-RCO: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Referencia de abliteración de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Repo de métricas: https://huggingface.co/datasets/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF-metrics
- Runtime Strata: https://github.com/Niko1221/Strata
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
