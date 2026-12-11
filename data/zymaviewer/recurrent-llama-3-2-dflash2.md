# zyMaViewer/Recurrent-Llama-3.2-DFlash2

## Resumen

Recurrent-Llama-3.2-DFlash2 es un modelo borrador (draft) de decodificación especulativa diseñado para acelerar la inferencia del modelo objetivo `smcleish/Recurrent-Llama-3.2-train-recurrence-32`, un transformer recurrente basado en Llama 3.2. Lo desarrolla zyMaViewer y se publica junto al proyecto LoopAhead, cuyo artículo asociado es "Meet the Future Halfway: Foresight-Guided Speculative Decoding for Looped Transformers" (arXiv:2611.40037). No es un modelo de propósito general: es un componente auxiliar que propone tokens que el modelo objetivo verifica después.

El borrador tiene 401.842.816 parámetros en 5 capas con tamaño oculto 2048, y comparte los embeddings de tokens y la cabeza de lenguaje del modelo objetivo. Emplea la técnica DFlash2, que tras un token ancla propone siete tokens en paralelo (bloque de 8) que el objetivo de profundidad completa verifica. El resultado declarado es una aceleración media de 3,49× sobre decodificación autorregresiva en seis benchmarks, con un MAT (tokens decodificados por paso de verificación) medio de 4,15.

Su relevancia es práctica: los transformers recurrentes o con bucles (looped transformers) repiten capas varias veces, lo que encarece cada paso de decodificación. Un borrador ligero y bien entrenado permite recuperar gran parte del throughput perdido sin cambiar la calidad del objetivo, ya que toda propuesta se verifica. El checkpoint se distribuye en BF16 safetensors (0,804 GB) con licencia Apache 2.0 y está pensado para servirse con SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa DFlash2 sobre transformer recurrente con bucles (modelo objetivo: Llama 3.2 recurrente, 32 bucles, 200 capas desenrolladas) |
| Parametros totales | 401.842.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como spec del borrador; la evaluación usa límites de generación/contexto de 1.024/2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), 0,804 GB |

## Arquitectura y entrenamiento

El borrador es un transformer de 5 capas con tamaño oculto 2048 que comparte los embeddings de tokens y la cabeza de lenguaje del objetivo. Extrae características de cinco capas del objetivo desenrollado (índices cero-based `[1, 50, 99, 148, 197]` sobre 200 capas) y las combina mediante convolución (kernel 2, grupo 16) y un selector de candidatos (rango 256, top-k 16). El bloque de propuesta es de 8 tokens: un ancla más siete propuestas generadas en paralelo, que el objetivo de profundidad completa verifica después.

El entrenamiento parte de un objetivo congelado que genera continuaciones para 20.000 prompts de entrenamiento y 256 prompts de validación disjuntos, extraídos de Alpaca, CodeAlpaca y el split de entrenamiento de GSM8K, descartando las respuestas originales. Se usa temperatura 0, semilla 1234, EOS normal y límites de generación/contexto de 1.024/2.048 tokens. SpecForge entrena el borrador durante 16.000 actualizaciones AdamW con batch efectivo 8, learning rate 0,0006, 4% de warmup, clipping de gradiente 1,0 y 512 anclas. La función de pérdida combina pérdida de tokens `lk_lambda`, pérdida del selector (coeficiente 1) y ponderación D-PACE (alpha 0,5). La validación cada 1.000 pasos selecciona el paso 15.000 por máximo `eval/simulated_acc_len`.

## Capacidades

- Generación de tokens propuestos para decodificación especulativa: produce un ancla y siete propuestas en paralelo por paso.
- Aceleración de inferencia del objetivo recurrente: no genera texto de forma autónoma, sino que asiste al modelo `Recurrent-Llama-3.2-train-recurrence-32`.
- Verificación nativa en SGLang con CUDA Graph, según el ejemplo de carga del autor.
- Cobertura de dominios de código y matemáticas por la composición del dataset de entrenamiento (CodeAlpaca, GSM8K) además de instrucciones generales (Alpaca).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad propia; hereda el comportamiento del objetivo.
- Capacidades multilingües: limitadas al inglés (`en`).
- Capacidades especiales: no dispone de modo thinking, visión ni audio; su función es exclusivamente la propuesta especulativa.

## Casos de uso

- Servicio de inferencia de bajo coste con el objetivo recurrente: desplegar el par objetivo + borrador en SGLang permite reducir el coste por token generado gracias a la aceleración media de 3,49×, útil en entornos con GPU limitada como una RTX 3090.
- Generación de código asistida: con una aceleración de 4,34× en HumanEval+ y 3,88× en MBPP+, es adecuado para autocompletado o generación de funciones en editores e IDE donde la latencia por token es crítica.
- Razonamiento matemático en producción: la aceleración de 2,88× en MATH500 y 2,93× en GSM8K lo hace útil en pipelines de resolución de problemas que requieren cadenas largas de tokens.
- Evaluación de razonamiento multi-paso: la aceleración de 3,43× en BBH permite ejecutar suites de evaluación de razonamiento con menor tiempo de pared, manteniendo las respuestas del objetivo.
- Investigación en decodificación especulativa: sirve como referencia reproducible para estudiar DFlash2, transformers con bucles y estrategias de verificación, con receta de entrenamiento y resultados publicados.
- Prototipado de asistentes conversacionales en inglés: al compartir tokenizer y cabeza con el objetivo, se integra sin cambios en el pipeline de servido para diálogo de contexto medio (hasta 2.048 tokens en la evaluación).
- Despliegue en hardware de consumo: con 0,804 GB en BF16, el borrador añade poca memoria al objetivo y cabe junto a él en GPUs de consumo, según la evaluación realizada en RTX 3090.

## Benchmarks y rendimiento

Evaluación con decodificación greedy en RTX 3090, EOS normal y paradas de tarea, límites de generación/contexto de 1.024/2.048 tokens. HumanEval+ usa 164 prompts; el resto, 128. La referencia autorregresiva usa cinco prompts por tarea en el mismo backend y GPU. La media de speedup y MAT se pondera por igual entre tareas.

| Benchmark | Speedup sobre AR | MAT |
|---|---:|---:|
| HumanEval+ | 4,34× | 5,09 |
| MBPP+ | 3,88× | 4,44 |
| MATH500 | 2,88× | 3,55 |
| BBH | 3,43× | 4,32 |
| GSM8K | 2,93× | 3,37 |
| Media | 3,49× | 4,15 |

No se han publicado en la información disponible resultados de benchmarks de calidad (MMLU, HumanEval en precisión, etc.) para el borrador, ya que su función es la aceleración y no la generación autónoma.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,8 GB en BF16; hay que sumar la del objetivo recurrente, cuyo tamaño no se detalla en la información disponible.
- GPU recomendadas: RTX 3090 es la GPU usada en la evaluación oficial; por tamaño, cualquier GPU con suficiente VRAM para el objetivo más el borrador debería servir.
- Cabe en GPU de consumo: sí, el borrador por sí solo ocupa menos de 1 GB; el requisito real lo marca el objetivo.
- Opciones de despliegue: SGLang con el ejemplo `examples/dflash2/serve.py` del repositorio LoopAhead, que registra el objetivo recurrente completo y el borrador, captura las cinco capas de características y usa verificación nativa con CUDA Graph. Otros backends no están documentados en la información disponible.
- Latencia y throughput: la aceleración medida es de 3,49× de media sobre decodificación autorregresiva (hasta 4,34× en HumanEval+) en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recurrent-Llama-3.2-DFlash2 | 401,8 M | no disponible (eval. 2.048) | Borrador especulativo para objetivo recurrente Llama 3.2 | Apache 2.0 | Hugging Face |
| Objetivo `smcleish/Recurrent-Llama-3.2-train-recurrence-32` | no disponible | no disponible | Modelo generativo recurrente (32 bucles, 200 capas) | no disponible | Hugging Face |
| Borradores EAGLE / Medusa para Llama | no disponible | no disponible | Borradores especulativos para transformers estándar | variable | Hugging Face / repos |

No se dispone de datos comparativos de rendimiento con otros borradores en la información proporcionada; la comparación se limita a la función y licencia.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargarse junto al objetivo `smcleish/Recurrent-Llama-3.2-train-recurrence-32`; sin él no genera texto útil.
- Idioma: solo inglés según la model card; el comportamiento en otros idiomas no está documentado.
- Contexto: la evaluación se limita a 2.048 tokens de contexto y 1.024 de generación; no hay datos sobre rendimiento con ventanas mayores.
- Sesgos: hereda los del objetivo y los de los datasets de entrenamiento (Alpaca, CodeAlpaca, GSM8K); no se documentan evaluaciones de sesgo.
- Alucinación: las propuestas se verifican contra el objetivo, por lo que la calidad final depende del objetivo, no del borrador; aun así, el objetivo recurrente puede alucinar como cualquier LLM.
- Licencia: Apache 2.0 para los pesos del borrador y el código, lo que permite uso comercial; conviene verificar la licencia del objetivo por separado, no disponible en esta información.
- Dependencia de backend: el ejemplo oficial usa SGLang con CUDA Graph; otros entornos de servido no están soportados de forma documentada.
- Madurez: 39 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación reciente, no un componente con historial de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zyMaViewer/Recurrent-Llama-3.2-DFlash2
- Modelo objetivo: https://huggingface.co/smcleish/Recurrent-Llama-3.2-train-recurrence-32
- Artículo (arXiv): https://arxiv.org/abs/2611.40037
- Código LoopAhead: https://github.com/whucs21Mzy/loopahead
- Receta de entrenamiento DFlash2: https://github.com/whucs21Mzy/loopahead/blob/main/docs/dflash2.md
- Ejemplo de servido SGLang: https://github.com/whucs21Mzy/loopahead/tree/main/examples/dflash2
- Blog DFlash 2 (Inco AI): https://inco.ai/blog/dflash2/
