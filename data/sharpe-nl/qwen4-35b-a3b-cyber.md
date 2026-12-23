# sharpe-nl/Qwen4-35B-A3B-Cyber

## Resumen

Qwen4-35B-A3B-Cyber es una variante "abliterated" del modelo Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen. La modificacion ha sido realizada por el usuario sharpe-nl mediante Oathburn, un proceso de abliteracion basado en LoRA que reduce sustancialmente la alineacion de seguridad del modelo original, de modo que este acepta peticiones que el modelo base rechazaria.

El modelo conserva la arquitectura y el conocimiento del Qwen4-35B-A3B original, con 56.823.261.843 parametros totales segun los metadatos del Hub y una ventana de contexto que no se detalla en la informacion disponible. Su relevancia actual radica en su uso como herramienta de investigacion en interpretabilidad, estudio de mecanismos de rechazo, red teaming y evaluacion de robustez, no como modelo de produccion.

La ficha se limita a los datos publicados en el Hub y en la model card; cualquier especificacion no documentada se indica como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen4 (tag `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 113,7 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | text-generation (tags adicionales: image-text-to-text) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts. La informacion disponible no detalla el numero de expertos, el numero de parametros activos por token, la longitud de contexto nativa ni el volumen y composicion del dataset de entrenamiento del modelo base.

La modificacion consiste en una abliteracion mediante LoRA aplicada con Oathburn sobre los pesos originales. La abliteracion es una tecnica que identifica y elimina o atenua las direcciones del espacio de activaciones asociadas al rechazo de peticiones, reduciendo la tendencia del modelo a negarse a responder. No se documenta en la model card el metodo exacto (por ejemplo, si se aplica una proyeccion ortogonal sobre las direcciones de rechazo o un ajuste LoRA supervisado), ni el numero de pasos, dataset o hiperparametros empleados. Tampoco se indica si hubo fases adicionales de RLHF o DPO tras la abliteracion.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento y resolucion de problemas, en la medida en que el modelo base los soporte (no se documentan resultados concretos).
- Generacion de codigo y matematicas: capacidades esperables del modelo base, sin datos verificables en la informacion disponible.
- Capacidad image-text-to-text segun los tags del Hub, aunque la model card no la describe ni la confirma.
- Tool calling y function calling: no documentado explicitamente; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estandar.
- Comportamiento abliterated: el modelo acepta peticiones que el Qwen4-35B-A3B original rechazaria, lo que constituye su diferencia funcional principal.
- Idiomas: no disponible.

## Casos de uso

- Investigacion de interpretabilidad: analizar que direcciones de activacion codifican el rechazo comparando las respuestas del modelo abliterated con las del Qwen4-35B-A3B original sobre el mismo conjunto de prompts.
- Estudio de mecanismos de rechazo: usar el modelo como sujeto de experimentos para localizar y caracterizar las representaciones internas asociadas a la negativa a responder.
- Red teaming y evaluacion de robustez: generar ataques y respuestas adversarias para probar la eficacia de los filtros de seguridad de otros sistemas, siempre en entornos controlados.
- Evaluacion de clasificadores de moderacion: producir contenido que los sistemas de moderacion deberian bloquear, para medir su tasa de deteccion y sus falsos negativos.
- Investigacion de alineacion comparativa: contrastar la calibracion y el comportamiento etico del modelo abliterated frente al base en tareas de evaluacion de seguridad.
- Experimentos de destilacion o ajuste: emplear el modelo como fuente de datos en estudios sobre como se transfieren o se pierden comportamientos de seguridad tras el fine-tuning.
- Analisis de sesgos y toxicidad: medir la distribucion de respuestas nocivas que el modelo produce sin filtros, como linea base para investigacion en seguridad de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni de evaluaciones de seguridad o de tasa de rechazo antes y despues de la abliteracion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56.823.261.843 parametros totales, en precision completa (FP16/BF16) se requeririan aproximadamente 113,6 GB solo para pesos, mas memoria para KV cache y activaciones; en cuantizacion de 8 bits rondaria los 57 GB y en 4 bits los 28-30 GB, estimaciones derivadas del tamano del repo (113,7 GB) y no datos publicados por el autor.
- GPU recomendadas: no documentadas. El tag `dgx-spark` sugiere que el autor apunta a hardware DGX Spark para despliegue local.
- GPU de consumo: con cuantizacion agresiva (4 bits) podria caber en GPUs de 32 GB o superiores, pero no hay confirmacion del autor.
- Opciones de despliegue: transformers (libreria declarada); el tag `endpoints_compatible` indica compatibilidad con endpoints de inferencia estandar. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber | 56.823.261.843 | no disponible | Apache 2.0 | Abliterated con Oathburn; sin benchmarks publicados |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache 2.0 | Modelo base original, con alineacion de seguridad intacta |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | Apache 2.0 (heredada) | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al modelo base y a la categoria generica de variantes abliterated, ya que no se han proporcionado datos de otros modelos concretos.

## Limitaciones y advertencias

- Alineacion de seguridad reducida: el modelo acepta peticiones daninas, poco eticas, ofensivas o ilegales que el Qwen4-35B-A3B original rechazaria. La model card lo declara explicitamente.
- Uso restringido a investigacion legitima: interpretabilidad, seguridad de IA, estudio de mecanismos de rechazo, red teaming y evaluacion de robustez.
- Responsabilidad del usuario: el autor declara que el usuario asume toda la responsabilidad por el uso y por las salidas generadas, y recomienda anadir capas propias de seguridad, moderacion y prevencion de abuso antes de cualquier despliegue.
- Licencia: Apache 2.0 heredada del modelo base; el uso debe cumplir ademas la legislacion aplicable.
- Sin afiliacion con el equipo Qwen: es una modificacion independiente no respaldada por el equipo original.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; al ser un modelo de lenguaje de gran tamano, el riesgo existe y no esta cuantificado.
- Idiomas y contexto: no disponibles, por lo que no se puede garantizar cobertura multilingue ni ventanas largas.
- Sin benchmarks: no hay datos publicados de rendimiento ni de tasa de rechazo antes y despues de la abliteracion.
- Modelo recien publicado (creado el 2026-12-23) con 0 descargas y 0 likes: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/sharpe-nl/Qwen4-35B-A3B-Cyber
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
