# zyMaViewer/Recurrent-TinyLlama-3T-DFlash2

## Resumen

Recurrent-TinyLlama-3T-DFlash2 es un modelo borrador (draft) de decodificación especulativa entrenado para acelerar la inferencia del modelo objetivo smcleish/Recurrent-TinyLlama-3T-train-recurrence-32, un transformer recurrente de TinyLlama con 32 iteraciones de bucle. Lo desarrolla el usuario zyMaViewer y se publica junto al proyecto LoopAhead. No es un modelo generativo autonomo: su funcion es proponer tokens que el modelo objetivo verifica en profundidad, reduciendo el coste por token generado.

Tecnicamente es un draft DFlash2 de cinco capas y 268,7 millones de parametros que propone siete tokens en paralelo tras un token ancla (bloque de tamano 8). Comparte los embeddings de tokens y la cabeza de lenguaje del objetivo, y consume caracteristicas extraidas de cinco capas concretas del target recurrente (indices 1, 66, 131, 196 y 261 sobre 264 capas desenrolladas).

Su relevancia es doble: por un lado, demuestra que la decodificación especulativa es aplicable a transformers con bucles (looped/recurrent transformers), una arquitectura que rompe los supuestos habituales de los drafts convencionales; por otro, publica ganancias medibles de hasta 4,28x sobre decodificacion autorregresiva en HumanEval+, con una media de 3,36x en cinco benchmarks. La licencia Apache 2.0 y el formato BF16 Safetensors facilitan su integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 draft (transformer de 5 capas) para target recurrente/looped |
| Parametros totales | 268.673.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (limite de contexto usado en entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, 0,537 GB) |

## Arquitectura y entrenamiento

El draft es un transformer de cinco capas con tamano oculto 2048, kernel de convolucion 2 y group size 16, mas un selector de candidatos de rango 256 y top-k 16. Opera en bloques de tamano 8: un token ancla seguido de siete propuestas generadas en paralelo, que el target de profundidad completa verifica. Comparte embeddings de tokens y cabeza de lenguaje con el objetivo, y se alimenta de caracteristicas de cinco capas del target recurrente (salidas del decodificador en indices 1, 66, 131, 196 y 261 de las 264 capas desenrolladas que resultan de 32 bucles sobre el modelo base).

El entrenamiento parte de 20.000 prompts de Alpaca, CodeAlpaca y el split de entrenamiento de GSM8K, con 256 prompts de validacion disjuntos; el target congelado genera las continuaciones (temperatura 0, semilla 1234, EOS normal, limites de generacion/contexto de 1.024/2.048 tokens) y las respuestas fuente se descartan. SpecForge entrena el draft durante 16.000 actualizaciones AdamW con batch efectivo 8, learning rate 0,0006, 4% de warmup, clipping de gradiente 1,0 y 512 anclas. La funcion de perdida combina token loss (`lk_lambda`), selector loss (coeficiente 1) y ponderacion D-PACE (alpha 0,5). La validacion cada 1.000 pasos selecciona el paso 15.000 por maximo `eval/simulated_acc_len`.

## Capacidades

- Generacion especulativa de tokens: propone siete tokens por bloque tras un ancla, verificados por el target recurrente.
- Aceleracion de decodificacion autorregresiva sobre transformers con bucles (looped/recurrent transformers).
- Aprovechamiento de caracteristicas internas del target (extraccion de cinco capas concretas).
- Integracion con SGLang, incluyendo verificacion nativa y CUDA Graph.
- No soporta tool calling, function calling ni razonamiento multi-paso de forma autonoma.
- No tiene capacidades multimodales (vision, audio) ni modo thinking.
- Capacidad multilingue limitada al ingles (unico idioma declarado).

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar el par target + draft en SGLang para reducir el coste por token en tareas de generacion de codigo, donde se observa la mayor ganancia (4,28x en HumanEval+).
- Servicio de generacion de codigo asistida: usar el draft para tareas tipo HumanEval+/MBPP+ con verificacion del target, manteniendo la calidad del modelo de referencia mientras se multiplica el throughput.
- Razonamiento matematico interactivo: acelerar respuestas en cargas de trabajo tipo GSM8K y MATH500 (3,00x y 2,76x respectivamente) en asistentes de resolucion de problemas.
- Evaluacion de arquitecturas recurrentes: servir como componente de referencia para investigar decodificacion especulativa en transformers con bucles, replicando la receta de LoopAhead.
- Reduccion de latencia en entornos con GPU consumer: el bajo peso del draft (0,5 GB) permite desplegarlo junto al target en una unica RTX 3090, como en la evaluacion publicada.
- Investigacion en decodificacion especulativa: punto de partida para experimentar con tamanos de bloque, selectores de candidatos y extraccion de caracteristicas en modelos looped.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy en RTX 3090, EOS normal y paradas por tarea, limites de 1.024/2.048 tokens. HumanEval+ usa 164 prompts; el resto, 128. La referencia autorregresiva usa cinco prompts por tarea en el mismo backend y GPU. Speedup y MAT promediados por igual entre tareas; MAT = tokens decodificados / pasos de verificacion.

| Benchmark | Speedup sobre AR | MAT |
|---|---:|---:|
| HumanEval+ | 4,28x | 5,01 |
| MBPP+ | 3,95x | 4,49 |
| MATH500 | 2,76x | 3,48 |
| BBH | 2,83x | 3,69 |
| GSM8K | 3,00x | 3,46 |
| Media | 3,36x | 4,03 |

## Requisitos de hardware

- VRAM estimada: el draft ocupa 0,537 GB en BF16; el target recurrente (TinyLlama con 32 bucles) anade su propio peso y estado de activaciones, no cuantificado en la informacion disponible.
- GPU recomendadas: RTX 3090 es la GPU usada en la evaluacion publicada; no se documentan resultados en A100, H100 ni otras GPU.
- Cabe en GPU consumer: si, el draft es ligero; el conjunto target + draft se valido en una RTX 3090.
- Opciones de despliegue: SGLang con el ejemplo `examples/dflash2/serve.py` de LoopAhead (verificacion nativa y CUDA Graph). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos de latencia ni tokens por segundo; solo los speedups relativos de la tabla anterior.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Se trata de un draft especulativo especifico para un target recurrente concreto, por lo que la comparacion directa con drafts convencionales (por ejemplo, EAGLE o Medusa sobre transformers estandar) no esta documentada en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recurrent-TinyLlama-3T-DFlash2 | 268,7 M | 2.048 | 3,36x medio sobre AR | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo borrador: no genera texto de forma autonoma; requiere el target smcleish/Recurrent-TinyLlama-3T-train-recurrence-32 y un backend compatible (SGLang).
- Solo ingles: unico idioma declarado; el rendimiento en otros idiomas no esta evaluado.
- Contexto limitado: entrenado y evaluado con un maximo de 2.048 tokens de contexto y 1.024 de generacion.
- Sesgos: hereda los sesgos de los datos del target y de los prompts de entrenamiento (Alpaca, CodeAlpaca, GSM8K); no se documenta ninguna mitigacion.
- Riesgo de alucinacion: las propuestas del draft son verificadas por el target, pero la calidad final depende del target; no se publican tasas de aceptacion por token.
- Datos de rendimiento acotados: los speedups se midieron en una unica GPU (RTX 3090) y con una unica ejecucion de throughput por tarea; la extrapolacion a otros hardware no esta validada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el target tienen sus propias condiciones que deben revisarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zyMaViewer/Recurrent-TinyLlama-3T-DFlash2
- Modelo objetivo: https://huggingface.co/smcleish/Recurrent-TinyLlama-3T-train-recurrence-32
- Repositorio LoopAhead: https://github.com/whucs21Mzy/loopahead
- Guia de entrenamiento y evaluacion DFlash2: https://github.com/whucs21Mzy/loopahead/blob/main/docs/dflash2.md
- Ejemplo de servicio SGLang: https://github.com/whucs21Mzy/loopahead/tree/main/examples/dflash2
- Blog DFlash 2 (Inco AI): https://inco.ai/blog/dflash2/
- Paper: https://arxiv.org/abs/2611.40037
