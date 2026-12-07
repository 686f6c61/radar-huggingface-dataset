# zyMaViewer/Recurrent-OLMo-2-DFlash2

## Resumen

Recurrent-OLMo-2-DFlash2 es un modelo borrador (draft model) de decodificación especulativa diseñado para acelerar la inferencia del modelo objetivo smcleish/Recurrent-OLMo-2-0425-train-recurrence-32, un transformer recurrente basado en OLMo 2 que ejecuta 32 bucles sobre una arquitectura de 5 capas desplegadas en 200 capas efectivas. Lo desarrolla el usuario zyMaViewer y se publica junto al proyecto LoopAhead, con una licencia Apache 2.0.

El modelo no es un generador autónomo: es un borrador de cinco capas que propone siete tokens en paralelo tras un token ancla, formando bloques de tamaño 8, y delega la verificación en el modelo objetivo de profundidad completa. Comparte los embeddings de tokens y la cabeza de lenguaje del objetivo, de modo que no duplica esa parte del cómputo. Con 419 millones de parámetros en BF16 (0,838 GB), su función es reducir el número de pasos de decodificación necesarios para producir una secuencia.

Su relevancia radica en que aplica decodificación especulativa a transformers recurrentes o con bucles (looped transformers), una familia donde las técnicas convencionales de drafting encuentran dificultades porque el objetivo reutiliza capas y estados de forma iterativa. El modelo reporta una aceleración media de 3,65x sobre la decodificación autorregresiva en cinco benchmarks, con un MAT (tokens decodificados por paso de verificación) medio de 4,52.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador de 5 capas para decodificación especulativa sobre objetivo recurrente (DFlash2) |
| Parametros totales | 419.013.888 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como límite propio; la evaluación usa límite de contexto de 2.048 tokens |
| Tipos de cuantizacion | BF16 (único formato publicado); no se documentan GGUF, INT8 ni INT4 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), 0,838 GB |
| Capas / tamano oculto | 5 / 2048 |
| Tamano de bloque | 8 (1 ancla + 7 propuestas) |
| Kernel de convolucion / grupo | 2 / 16 |
| Rango del selector de candidatos / top-k | 256 / 16 |
| Capas de caracteristicas (salidas del decoder, base 0) | [1, 50, 99, 148, 197] |
| Bucles del objetivo | 32 |
| Capas desplegadas del objetivo | 200 |
| Libreria de inferencia | SGLang |
| Modelo base | smcleish/Recurrent-OLMo-2-0425-train-recurrence-32 |

## Arquitectura y entrenamiento

El borrador es un transformer de cinco capas con tamaño oculto 2048 que opera sobre las características extraídas en cinco capas concretas del objetivo recurrente (salidas del decoder en índices 1, 50, 99, 148 y 197 de las 200 capas desplegadas). Emplea convoluciones con kernel 2 y grupo 16, y un selector de candidatos de rango 256 con top-k 16 que elige entre las propuestas generadas. Tras un token ancla propone siete tokens en paralelo, y el objetivo de profundidad completa verifica el bloque; comparte con él los embeddings de tokens y la cabeza de lenguaje.

El entrenamiento parte de un objetivo congelado que genera continuaciones para 20.000 prompts de entrenamiento y 256 prompts de validación disjuntos extraídos de Alpaca, CodeAlpaca y el split de entrenamiento de GSM8K, descartando las respuestas fuente. La generación usa temperatura 0, semilla 1234, EOS normal y límites de generación/contexto de 1.024/2.048 tokens. SpecForge entrena el borrador durante 16.000 actualizaciones AdamW con batch efectivo 8, tasa de aprendizaje 0,0006, 4% de warmup, recorte de gradiente en 1,0 y 512 anclas. La función objetivo combina la pérdida de tokens `lk_lambda`, la pérdida del selector (coeficiente 1) y la ponderación D-PACE (alpha 0,5). La validación cada 1.000 actualizaciones selecciona el paso 15.000 por máximo `eval/simulated_acc_len`.

## Capacidades

- Decodificación especulativa: propone bloques de 8 tokens (1 ancla más 7 propuestas) verificados por el modelo objetivo Recurrent-OLMo-2.
- Aceleración de inferencia sobre transformers recurrentes con bucles, no sobre transformers convencionales.
- Integración con SGLang mediante verificación nativa y CUDA Graph.
- Reutilización de los embeddings de tokens y la cabeza de lenguaje del objetivo, sin duplicar esos parámetros.
- Selección de candidatos mediante un selector entrenado (rango 256, top-k 16) que filtra las propuestas antes de la verificación.
- No genera texto de forma autónoma: requiere siempre el checkpoint objetivo cargado junto a él.
- Capacidad multilingüe limitada al inglés según la model card.
- No dispone de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Aceleración de un servicio de generación de código: desplegar el par objetivo más borrador en SGLang para reducir la latencia por token en tareas tipo HumanEval+, donde el modelo reporta 4,32x de aceleración y MAT de 5,13.
- Razonamiento matemático en producción: usar el borrador en pipelines de resolución de problemas tipo GSM8K o MATH500, con aceleraciones de 3,73x y 2,94x respectivamente, para abaratar el coste por consulta en entornos de alto volumen.
- Evaluación de razonamiento de múltiples pasos: integrarlo en un backend que sirva BBH con 2,99x de aceleración y MAT de 4,16, manteniendo la calidad del objetivo al ser este quien verifica cada bloque.
- Investigación sobre decodificación especulativa en transformers recurrentes: servir como referencia reproducible para comparar estrategias de drafting (DFlash2 frente a borradores convencionales) sobre arquitecturas con bucles.
- Reducción de coste en clústeres con GPU limitadas: al ocupar solo 0,838 GB en BF16 y compartir embeddings y cabeza con el objetivo, el borrador añade poca memoria adicional al despliegue del objetivo.
- Prototipado de servidores de inferencia con SGLang: emplear el ejemplo `examples/dflash2/serve.py` del repositorio LoopAhead para levantar el par objetivo-borrador con CUDA Graph y medir el throughput real en el hardware disponible.
- Benchmarking de infraestructura: medir el MAT y la aceleración sobre una RTX 3090 como referencia de hardware consumer antes de escalar a GPUs de datacenter.

## Benchmarks y rendimiento

Evaluación con decodificación greedy en RTX 3090, EOS normal y paradas por tarea, límites de generación/contexto de 1.024/2.048 tokens. HumanEval+ usa 164 prompts; el resto de tareas, 128. La referencia autorregresiva de cada tarea usa cinco prompts sobre el mismo backend y GPU. Se registra una ejecución de throughput DFlash2 por tarea. La aceleración y el MAT se promedian por igual entre tareas; el MAT es el número de tokens decodificados dividido por los pasos de verificación.

| Benchmark | Aceleracion sobre AR | MAT |
|---|---:|---:|
| HumanEval+ | 4,32x | 5,13 |
| MBPP+ | 4,29x | 4,99 |
| MATH500 | 2,94x | 3,84 |
| BBH | 2,99x | 4,16 |
| GSM8K | 3,73x | 4,49 |
| **Media** | **3,65x** | **4,52** |

No se publican resultados de calidad (MMLU, HumanEval en precisión absoluta, etc.) para el par objetivo-borrador en la información disponible; los datos anteriores miden exclusivamente velocidad de decodificación y tasa de aceptación.

## Requisitos de hardware

- VRAM del borrador: 0,838 GB en BF16; debe sumarse a la del modelo objetivo, que no se detalla en la información disponible.
- GPU de referencia en la evaluación: RTX 3090, por lo que el par completo cabe en una GPU consumer de 24 GB.
- GPUs recomendadas: RTX 3090 o superiores para pruebas; A100 y H100 para despliegue en producción con mayor throughput.
- Despliegue: SGLang es el único backend documentado, con ejemplo de servicio en el repositorio LoopAhead y soporte de CUDA Graph. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos (tokens por segundo); solo aceleraciones relativas frente a la decodificación autorregresiva del objetivo.
- El borrador no puede ejecutarse de forma aislada: requiere cargar el checkpoint objetivo smcleish/Recurrent-OLMo-2-0425-train-recurrence-32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recurrent-OLMo-2-DFlash2 (este) | 419 M (borrador) | 2.048 en evaluacion | Borrador especulativo para objetivo recurrente OLMo 2 | Apache 2.0 | Hugging Face, SGLang |
| Borradores EAGLE / Medusa convencionales | variable (tipicamente 100 M - 1 B) | depende del objetivo | Borrador especulativo para transformers estandar | variable | amplia |
| smcleish/Recurrent-OLMo-2-0425-train-recurrence-32 (objetivo) | no disponible | no disponible | Modelo generativo recurrente con 32 bucles | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento de alternativas comparables sobre el mismo objetivo recurrente en la información proporcionada, por lo que la comparación cuantitativa de aceleración queda como no disponible.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: sin el checkpoint objetivo cargado no produce texto.
- Solo soporta inglés según la model card.
- Los pesos se publican únicamente en BF16; no hay versiones cuantizadas para reducir memoria o acelerar en hardware sin soporte BF16.
- Las aceleraciones reportadas (3,65x de media) se midieron en una RTX 3090 con prompts y límites concretos; el rendimiento puede variar en otro hardware, longitudes de secuencia o distribuciones de datos.
- El MAT depende de la tasa de aceptación del selector; en tareas de razonamiento matemático (MATH500, BBH) cae a 3,84 y 4,16, con aceleraciones por debajo de 3x.
- Riesgo de alucinación: al ser un borrador verificado por el objetivo, la calidad final depende del objetivo; no obstante, una tasa de aceptación baja puede degradar el throughput efectivo.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad o seguridad en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo objetivo y de los datos de entrenamiento (Alpaca, CodeAlpaca, GSM8K) citados en la receta.
- Dependencia de la versión de SGLang y del código de LoopAhead; cambios en el objetivo o en la extracción de características de las cinco capas pueden invalidar el borrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zyMaViewer/Recurrent-OLMo-2-DFlash2
- Modelo objetivo: https://huggingface.co/smcleish/Recurrent-OLMo-2-0425-train-recurrence-32
- Repositorio LoopAhead: https://github.com/whucs21Mzy/loopahead
- Guía de entrenamiento y evaluación DFlash2: https://github.com/whucs21Mzy/loopahead/blob/main/docs/dflash2.md
- Ejemplo de servicio SGLang: https://github.com/whucs21Mzy/loopahead/tree/main/examples/dflash2
- Blog DFlash 2 (Inco AI, 2026): https://inco.ai/blog/dflash2/
- Paper: https://arxiv.org/abs/2611.40037
