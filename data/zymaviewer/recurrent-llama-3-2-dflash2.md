# zyMaViewer/Recurrent-Llama-3.2-DFlash2

## Resumen

Recurrent-Llama-3.2-DFlash2 es un modelo borrador (draft) de decodificacion especulativa desarrollado por el usuario zyMaViewer para acelerar la inferencia del modelo objetivo smcleish/Recurrent-Llama-3.2-train-recurrence-32, un transformer recurrente (looped transformer) basado en la arquitectura de Llama 3.2. No es un modelo autonomo de proposito general: es un componente de un sistema de decodificacion especulativa que propone tokens que el modelo objetivo verifica despues, reduciendo el coste por token generado.

El borrador sigue la receta DFlash2 de Inco AI y se publica junto al framework LoopAhead. Consta de cinco capas con tamano oculto 2048 y 401.842.816 parametros en BF16, y comparte los embeddings de tokens y la cabeza de lenguaje del modelo objetivo, de modo que no duplica esa parte del coste. Tras un token ancla propone siete tokens en paralelo (bloque de tamano 8) que el objetivo de profundidad completa verifica.

Su relevancia es practica: los transformers recurrentes, que reaplican el mismo bloque decenas de veces, son costosos de decodificar de forma autorregresiva. Este borrador consigue aceleraciones medias de 3,49x sobre la decodificacion autorregresiva en la evaluacion publicada, con un MAT (media de tokens aceptados por paso de verificacion) de 4,15, lo que lo convierte en una pieza clave para hacer viable el despliegue en produccion de modelos recurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DFlash2 sobre transformer recurrente (looped transformer) |
| Parametros totales | 401.842.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma independiente; la evaluacion usa limites de generacion/contexto de 1.024/2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), 0,804 GB |

## Arquitectura y entrenamiento

El borrador es una red de cinco capas con tamano oculto 2048 que se acopla al modelo objetivo recurrente. El objetivo aplica 32 bucles sobre un modelo desplegado de 200 capas; el borrador extrae caracteristicas de cinco capas concretas de salida del decodificador (indices basados en cero [1, 50, 99, 148, 197]) y las usa para proponer un bloque de ocho tokens: un ancla mas siete propuestas generadas en paralelo. Incorpora convolucion con kernel 2 y tamano de grupo 16, y un selector de candidatos con rango 256 y top-k 16. Comparte los embeddings de tokens y la cabeza de lenguaje con el objetivo.

El entrenamiento usa el framework SpecForge: el objetivo congelado genera continuaciones para 20.000 prompts de entrenamiento y 256 prompts de validacion disjuntos extraidos de Alpaca, CodeAlpaca y el split de entrenamiento de GSM8K, descartando las respuestas originales. La generacion usa temperatura 0, semilla 1234, EOS normal y limites de 1.024/2.048 tokens. Se realizan 16.000 actualizaciones AdamW con batch efectivo 8, tasa de aprendizaje 0,0006, 4% de warmup, recorte de gradiente a 1,0 y 512 anclas. La funcion de perdida combina la perdida de tokens `lk_lambda`, la perdida del selector (coeficiente 1) y la ponderacion D-PACE (alpha 0,5). La validacion cada 1.000 actualizaciones selecciona el paso 15.000 por maxima `eval/simulated_acc_len`.

## Capacidades

- Generacion de texto como borrador especulativo: propone bloques de ocho tokens (un ancla y siete propuestas) que el modelo objetivo verifica.
- Aceleracion de decodificacion para transformers recurrentes: reduce el numero de pasos de verificacion necesarios por token aceptado.
- Integracion con SGLang: se carga junto al objetivo mediante el ejemplo de servicio de LoopAhead, con verificacion nativa y CUDA Graph.
- Soporte de tareas de codigo, matematicas y razonamiento a traves del objetivo: el borrador fue entrenado con datos de Alpaca, CodeAlpaca y GSM8K.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No soporta tool calling, agentes ni vision de forma nativa; su funcion es exclusivamente la propuesta especulativa.

## Casos de uso

- Servicio de inferencia de bajo coste para modelos recurrentes: desplegar el objetivo Recurrent-Llama-3.2 junto a este borrador en SGLang para reducir el coste por token generado, aprovechando la aceleracion media de 3,49x.
- Generacion de codigo en produccion: usar el sistema combinado en pipelines que requieren baja latencia (por ejemplo, autocompletado o generacion de tests), donde la aceleracion de 4,34x en HumanEval+ resulta especialmente relevante.
- Razonamiento matematico interactivo: servir el modelo en asistentes que resuelven problemas de MATH500 o GSM8K, donde la aceleracion de 2,88x y 2,93x respectivamente mantiene la calidad del objetivo con menor latencia.
- Evaluacion de transformers recurrentes: emplear el borrador como referencia para medir el impacto de la decodificacion especulativa en arquitecturas con bucles, comparando MAT y speedup por tarea.
- Despliegue en GPU de consumo: el borrador ocupa 0,804 GB en BF16, por lo que puede alojarse junto al objetivo en una unica GPU de consumo como la RTX 3090 usada en la evaluacion.
- Investigacion en decodificacion especulativa: reutilizar la receta de entrenamiento (SpecForge, D-PACE, selector de candidatos) para entrenar borradores sobre otros objetivos recurrentes.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy en RTX 3090, EOS normal y paradas por tarea, limites de generacion/contexto de 1.024/2.048. HumanEval+ usa 164 prompts; el resto, 128. La referencia autorregresiva (AR) usa cinco prompts en el mismo backend y GPU. Una ejecucion de throughput DFlash2 por tarea. Speedup y MAT promediados por igual entre tareas; MAT es tokens decodificados dividido por pasos de verificacion.

| Benchmark | Speedup sobre AR | MAT |
|---|---:|---:|
| HumanEval+ | 4,34x | 5,09 |
| MBPP+ | 3,88x | 4,44 |
| MATH500 | 2,88x | 3,55 |
| BBH | 3,43x | 4,32 |
| GSM8K | 2,93x | 3,37 |
| **Media** | **3,49x** | **4,15** |

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,8 GB en BF16 (0,804 GB de pesos).
- VRAM adicional para el objetivo: el checkpoint smcleish/Recurrent-Llama-3.2-train-recurrence-32 debe cargarse junto al borrador; su huella no se detalla en la informacion disponible.
- GPU recomendadas: RTX 3090 (usada en la evaluacion oficial); se espera compatibilidad con A100, H100 y RTX 4090, aunque no se han publicado medidas en estas.
- Cabe en GPU de consumo: si, al menos la RTX 3090, siempre que la VRAM restante aloje el objetivo.
- Opciones de despliegue: SGLang (soporte nativo mediante el ejemplo de LoopAhead); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: speedup medio de 3,49x sobre la decodificacion autorregresiva; no se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Recurrent-Llama-3.2-DFlash2 | 401.842.816 (borrador) | no disponible (evaluado a 2.048) | Borrador especulativo para objetivo recurrente | Apache 2.0 | Hugging Face |
| smcleish/Recurrent-Llama-3.2-train-recurrence-32 | no disponible | no disponible | Objetivo recurrente (32 bucles) | no disponible | Hugging Face |
| Borradores EAGLE/Medusa genericos | variable | depende del objetivo | Borrador especulativo para transformers estandar | variable | Hugging Face |

No se dispone de datos de rendimiento de borradores alternativos sobre el mismo objetivo en la informacion proporcionada, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargarse junto al objetivo smcleish/Recurrent-Llama-3.2-train-recurrence-32; por si solo no genera texto util.
- Solo soporta ingles segun la model card.
- Entrenado exclusivamente con Alpaca, CodeAlpaca y GSM8K: puede tener un rendimiento inferior en dominios alejados de esos datos.
- La aceleracion depende del hardware y del backend: las cifras se midieron en una RTX 3090 con SGLang; no se garantizan en otras configuraciones.
- Riesgo de alucinacion: aunque el objetivo verifica las propuestas, la calidad final depende del objetivo, no del borrador.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse tambien la licencia del objetivo, que no se detalla en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zyMaViewer/Recurrent-Llama-3.2-DFlash2
- Modelo objetivo: https://huggingface.co/smcleish/Recurrent-Llama-3.2-train-recurrence-32
- Repositorio LoopAhead: https://github.com/whucs21Mzy/loopahead
- Ejemplo de servicio DFlash2: https://github.com/whucs21Mzy/loopahead/tree/main/examples/dflash2
- Guia de entrenamiento y evaluacion: https://github.com/whucs21Mzy/loopahead/blob/main/docs/dflash2.md
- Blog DFlash 2 (Inco AI): https://inco.ai/blog/dflash2/
- Paper: https://arxiv.org/abs/2611.40037
