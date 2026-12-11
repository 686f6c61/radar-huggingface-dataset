# zyMaViewer/Recurrent-TinyLlama-3T-DFlash2

## Resumen

Recurrent-TinyLlama-3T-DFlash2 es un modelo borrador (draft) de decodificación especulativa diseñado específicamente para acelerar la inferencia de un modelo objetivo recurrente: smcleish/Recurrent-TinyLlama-3T-train-recurrence-32. Lo desarrolla zyMaViewer y se publica junto al marco LoopAhead, presentado en el artículo "Meet the Future Halfway: Foresight-Guided Speculative Decoding for Looped Transformers" (arXiv:2611.40037). No es un modelo de propósito general: es un componente auxiliar que propone tokens que el modelo objetivo verifica después.

El borrador consta de cinco capas con tamaño oculto 2048 (268.673.664 parámetros) y opera con un tamaño de bloque de 8: un token ancla más siete propuestas generadas en paralelo. Comparte los embeddings de tokens y la cabeza de lenguaje del modelo objetivo, lo que reduce el coste de almacenamiento y alineación. Se distribuye en BF16 safetensors (0,537 GB) con licencia Apache 2.0.

Su relevancia es práctica: la decodificación especulativa sobre transformers recurrentes o con bucles ("looped transformers") es un problema abierto, y este checkpoint demuestra ganancias medias de 3,36× en velocidad sobre decodificación autorregresiva en cinco benchmarks, con un MAT (tokens decodificados por paso de verificación) medio de 4,03. Está pensado para desplegarse con SGLang junto al modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador de 5 capas (DFlash2) para decodificación especulativa sobre objetivo recurrente |
| Parametros totales | 268.673.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (límite de contexto usado en entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 0,537 GB) |

## Arquitectura y entrenamiento

El borrador es un transformer de cinco capas con tamaño oculto 2048 que se acopla a un objetivo recurrente con 32 bucles, lo que da 264 capas desenrolladas. Captura las salidas de cinco capas de características del objetivo (índices basados en cero `[1, 66, 131, 196, 261]`) y comparte con él los embeddings de tokens y la cabeza de lenguaje. Usa convolución con kernel 2 y tamaño de grupo 16, y un selector de candidatos con rango 256 y top-k 16. El bloque de decodificación es de 8 tokens: uno ancla y siete propuestas en paralelo que el objetivo de profundidad completa verifica.

El entrenamiento parte del objetivo congelado, que genera continuaciones para 20.000 prompts de entrenamiento y 256 prompts de validación disjuntos procedentes de Alpaca, CodeAlpaca y el split de entrenamiento de GSM8K; las respuestas originales se descartan. La generación usa temperatura 0, semilla 1234, EOS normal y límites de 1.024/2.048 tokens de generación/contexto. SpecForge entrena el borrador durante 16.000 actualizaciones AdamW con batch efectivo 8, learning rate 0,0006, 4 % de warmup, clipping de gradiente 1,0 y 512 anclas. La función de pérdida combina la pérdida de tokens `lk_lambda`, la pérdida del selector (coeficiente 1) y la ponderación D-PACE (alpha 0,5). La validación cada 1.000 actualizaciones selecciona el paso 15.000 por máximo `eval/simulated_acc_len`.

## Capacidades

- Generación de propuestas especulativas de tokens: propone siete tokens por bloque tras un ancla, que el modelo objetivo verifica.
- Aceleración de inferencia sobre el objetivo recurrente Recurrent-TinyLlama-3T-train-recurrence-32; no está pensado para usarse de forma autónoma.
- Integración con SGLang: carga nativa, verificación y CUDA Graph mediante el ejemplo de servicio incluido.
- Cobertura de dominios de código y matemáticas por la composición del dataset de entrenamiento (Alpaca, CodeAlpaca, GSM8K).
- Capacidades multilingües: solo inglés según la model card.
- No dispone de tool calling, function calling, modo thinking, visión ni audio documentados.

## Casos de uso

- Aceleración de inferencia en producción: desplegar el objetivo recurrente con este borrador en SGLang para reducir la latencia de decodificación, con una ganancia media de 3,36× sobre decodificación autorregresiva.
- Servicio de generación de código de baja latencia: en HumanEval+ y MBPP+ se observan aceleraciones de 4,28× y 3,95× respectivamente, adecuadas para asistentes de autocompletado o revisión de código.
- Razonamiento matemático interactivo: en MATH500 y GSM8K la aceleración es de 2,76× y 3,00×, útil en pipelines de resolución de problemas con muchos tokens de salida.
- Evaluación de razonamiento multi-paso: en BBH la ganancia es de 2,83×, apropiada para experimentos que requieren muchas generaciones largas y costosas.
- Investigación en decodificación especulativa: servir como referencia reproducible para estudiar el acoplamiento entre borradores y transformers recurrentes o con bucles.
- Despliegue en hardware de gama alta de consumo: la evaluación se realizó en una RTX 3090, lo que permite reproducir los resultados en una única GPU de 24 GB junto al objetivo.

## Benchmarks y rendimiento

Evaluación con decodificación greedy en RTX 3090, EOS normal y paradas por tarea, límites de 1.024/2.048 tokens de generación/contexto. HumanEval+ usa 164 prompts; el resto de tareas, 128. La referencia autorregresiva de cada tarea usa cinco prompts en el mismo backend y GPU. La media de speedup y MAT se pondera por igual entre tareas; MAT es el número de tokens decodificados dividido por los pasos de verificación.

| Benchmark | Speedup sobre AR | MAT |
|---|---:|---:|
| HumanEval+ | 4,28× | 5,01 |
| MBPP+ | 3,95× | 4,49 |
| MATH500 | 2,76× | 3,48 |
| BBH | 2,83× | 3,69 |
| GSM8K | 3,00× | 3,46 |
| **Media** | **3,36×** | **4,03** |

## Requisitos de hardware

- VRAM estimada: el borrador ocupa 0,537 GB en BF16; el consumo total lo domina el modelo objetivo recurrente, que debe cargarse junto a él (su tamaño no está documentado en la información disponible).
- GPU de referencia en la evaluación: RTX 3090 (24 GB), suficiente para ejecutar objetivo y borrador según la model card.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para mayor throughput; no se documentan cifras para estas últimas.
- Cabe en GPU de consumo: sí, al menos en RTX 3090 según la evaluación publicada.
- Opciones de despliegue: SGLang con el ejemplo `examples/dflash2/serve.py` del repositorio LoopAhead, pasando `--model-path` del objetivo y `--speculative-draft-model-path` del borrador.
- Latencia y throughput: no se publican valores absolutos de latencia o tokens por segundo; solo los factores de aceleración relativos de la tabla anterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia |
|---|---|---|---|---|
| Recurrent-TinyLlama-3T-DFlash2 | 268,7 M (borrador) | 2.048 | Decodificación especulativa para objetivo recurrente de 32 bucles | Apache 2.0 |
| Modelos borrador DFlash2 genéricos | no disponible | no disponible | Decodificación especulativa para transformers estándar | no disponible |
| Borradores EAGLE / Medusa | no disponible | no disponible | Decodificación especulativa sobre objetivos no recurrentes | no disponible |

No se dispone en la información proporcionada de datos de parámetros, contexto ni rendimiento de alternativas comparables; la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el objetivo Recurrent-TinyLlama-3T-train-recurrence-32 no genera texto válido; debe cargarse siempre junto a él.
- Solo inglés: el soporte multilingüe no está documentado ni entrenado.
- Contexto limitado a 2.048 tokens en entrenamiento y evaluación; no se garantiza comportamiento fuera de ese rango.
- Entrenado con temperatura 0 sobre continuaciones del objetivo; su comportamiento en muestreo estocástico no está evaluado.
- Riesgo de alucinación heredado del objetivo: el borrador solo propone tokens y el objetivo los verifica, por lo que los errores semánticos provienen del objetivo, no del borrador.
- Sesgos: no se documentan análisis de sesgo; el dataset de entrenamiento (Alpaca, CodeAlpaca, GSM8K) puede introducir sesgos de dominio y de idioma.
- Licencia Apache 2.0 permite uso comercial del borrador, pero debe verificarse la licencia del modelo objetivo y del código de SGLang y LoopAhead por separado.
- Las cifras de aceleración dependen del hardware, del backend y de la carga; no deben extrapolarse sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zyMaViewer/Recurrent-TinyLlama-3T-DFlash2
- Modelo objetivo: https://huggingface.co/smcleish/Recurrent-TinyLlama-3T-train-recurrence-32
- Artículo (arXiv:2611.40037): https://arxiv.org/abs/2611.40037
- Código LoopAhead: https://github.com/whucs21Mzy/loopahead
- Guía de entrenamiento DFlash2: https://github.com/whucs21Mzy/loopahead/blob/main/docs/dflash2.md
- Ejemplo de servicio SGLang: https://github.com/whucs21Mzy/loopahead/tree/main/examples/dflash2
- Blog DFlash 2 (Inco AI): https://inco.ai/blog/dflash2/
