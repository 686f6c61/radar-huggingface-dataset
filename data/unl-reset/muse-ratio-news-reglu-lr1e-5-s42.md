# unl-reset/muse-ratio-news-reglu-lr1e-5-s42

## Resumen

`unl-reset/muse-ratio-news-reglu-lr1e-5-s42` es un checkpoint experimental de tipo "unlearning" (desaprendizaje selectivo) publicado por el usuario `unl-reset` en Hugging Face. Se trata de un fine-tuning del modelo base `muse-bench/MUSE-news_target`, entrenado sobre el dataset `muse-bench/MUSE-News` con una tasa de aprendizaje de 1e-5 durante 14 epocas, y fusionado posteriormente en un unico checkpoint standalone.

El modelo pertenece a la familia de experimentos MUSE (Machine Unlearning Six-way Evaluation), un benchmark orientado a evaluar si un modelo puede olvidar contenido especifico de un corpus de noticias sin degradar su capacidad general. La variante `reglu` hace referencia a una modificacion de la funcion de activacion (ReGLU) aplicada durante el ajuste, y el sufijo `ratio` indica que el entrenamiento empleo alguna forma de ponderacion por ratios de tokens o perdidas.

Con 6.738.415.616 parametros (aproximadamente 6,7 mil millones) y pesos en formato safetensors, el modelo se enmarca en la categoria de LLMs de tamano medio basados en arquitectura Llama. Su relevancia es metodologica mas que de producto: sirve como referencia reproducible para investigar tecnicas de desaprendizaje y sus compromisos entre retencion de conocimiento y eliminacion de informacion sensible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (familia Llama 2, segun licencia y tags) |
| Parametros totales | 6.738.415.616 (~6,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/4-bit no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | muse-bench/MUSE-news_target |
| Dataset de entrenamiento | muse-bench/MUSE-News |
| Libreria | transformers |
| Tamano del repositorio | 13,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `muse-bench/MUSE-news_target`, un checkpoint de la familia Llama 2 de aproximadamente 6,7 mil millones de parametros. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento del modelo base ni de la composicion exacta del dataset `muse-bench/MUSE-News`, mas alla de que se trata de un corpus de noticias disenado para evaluar desaprendizaje.

El ajuste se realizo con una tasa de aprendizaje de 1e-5 y 14 epocas, segun indica la model card. La variante `reglu` sugiere el uso de una activacion ReGLU (ReLU con compuerta lineal) en lugar de la SwiGLU estandar de Llama, un cambio habitual en experimentos de edicion de pesos y desaprendizaje para alterar la dinamica de las capas feed-forward. El checkpoint se fusiono en un unico conjunto de pesos standalone.

La model card advierte explicitamente de que la seleccion del checkpoint se hizo de forma retrospectiva sobre el benchmark, sin split de validacion independiente, y que el modelo "no garantiza la eliminacion de ningun dato especifico". Esto es relevante para interpretar los resultados: el checkpoint esta optimizado para las metricas del propio benchmark MUSE, lo que puede inflar el rendimiento aparente en tareas de olvido.

## Capacidades

- Generacion de texto autoregresiva en el estilo de la familia Llama 2.
- Razonamiento y comprension de lenguaje natural heredados del modelo base.
- Capacidad de generar codigo y matematicas basicas (no verificada en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el modelo base Llama 2 esta orientado principalmente a ingles).
- Capacidad especial: checkpoint disenado para desaprendizaje selectivo de contenido del corpus MUSE-News, con evaluacion de retencion de conocimiento general.

## Casos de uso

- Investigacion en desaprendizaje automatico: el modelo sirve como punto de partida reproducible para comparar tecnicas de unlearning (ratio, reglu, distintas tasas de aprendizaje) sobre el benchmark MUSE-News, evaluando el compromiso entre olvido y retencion.
- Reproduccion de experimentos academicos: al estar publicados los hiperparametros (lr 1e-5, 14 epocas, dataset MUSE-News), permite replicar y contrastar resultados en articulos sobre machine unlearning.
- Estudio de edicion de pesos: la variante ReGLU permite analizar como cambia la representacion interna de un Llama 2 de 6,7B al sustituir la activacion estandar, util para investigacion en interpretabilidad.
- Evaluacion de riesgos de privacidad: puede emplearse como caso de estudio para medir si un modelo realmente olvida informacion sensible de noticias, y para disenar pruebas de extraccion de datos.
- Linea base para comparativas de retencion: util como referencia frente a otros checkpoints MUSE (distintas tasas de aprendizaje o variantes) para medir degradacion en tareas generales.
- Prototipado de pipelines de desaprendizaje en entornos de investigacion: integrable con `transformers` y text-generation-inference para servir el modelo y ejecutar evaluaciones automatizadas sobre el corpus MUSE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se cumple el umbral de retencion ("Retain threshold satisfied: True") y que la seleccion se hizo retrospectivamente sobre el benchmark, pero no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni de las metricas especificas de MUSE (memorizacion, extraccion, olvido).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 13-14 GB (2 bytes por parametro para 6,7B, mas overhead de activaciones y KV cache).
- VRAM estimada en cuantizacion 8-bit: aproximadamente 7-8 GB.
- VRAM estimada en cuantizacion 4-bit: aproximadamente 4-5 GB.
- GPU recomendadas: A100 40GB/80GB, H100, L40S, RTX A6000 para fp16 sin cuantizar.
- GPU de consumo: cabe en RTX 4090 (24 GB) en fp16; en RTX 3090/4080 (16-24 GB) en fp16 o 8-bit; en GPUs de 8-12 GB solo con cuantizacion 4-bit.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama (requiere conversion a GGUF, no publicada por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unl-reset/muse-ratio-news-reglu-lr1e-5-s42 | ~6,7B | no disponible | Desaprendizaje sobre MUSE-News (ReGLU) | llama2 | Hugging Face |
| muse-bench/MUSE-news_target | ~6,7B (modelo base) | no disponible | Modelo base del benchmark MUSE | no disponible | Hugging Face |
| Llama 2 7B (meta-llama/Llama-2-7b-hf) | ~6,7B | 4096 tokens | LLM generalista | llama2 | Hugging Face |
| Mistral 7B v0.1 | ~7,2B | 8192 tokens | LLM generalista | Apache 2.0 | Hugging Face |

La comparativa con Llama 2 7B y Mistral 7B es pertinente por tamano y arquitectura, pero el modelo analizado no compite en capacidades generales: su proposito es servir como checkpoint de investigacion en desaprendizaje, por lo que las metricas relevantes son las del benchmark MUSE y no las de tareas generales.

## Limitaciones y advertencias

- La model card declara explicitamente que "este modelo experimental no garantiza la eliminacion de ningun dato especifico": no debe usarse como solucion de cumplimiento o privacidad en produccion.
- Seleccion retrospectiva sobre el benchmark y ausencia de split de validacion independiente: el rendimiento en olvido puede estar sobreajustado a las metricas de MUSE y no generalizar a otros corpus.
- Sesgos conocidos: heredados del modelo base Llama 2 y del corpus de noticias MUSE-News; no se documentan analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: presente como en cualquier LLM de ~7B; no se han publicado evaluaciones especificas.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el modelo base Llama 2 esta orientado principalmente a ingles.
- Restricciones de licencia: licencia Llama 2 Community License, con condiciones de uso comercial, atribucion y politicas de uso aceptable de Meta; revisar antes de cualquier despliegue.
- Caveat de produccion: checkpoint experimental con 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad; no recomendado para entornos productivos.
- El tag `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints, pero no hay evidencia de pruebas de robustez o latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-reglu-lr1e-5-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
- Repositorio MUSE benchmark (referencia del proyecto, no enlazado en la informacion proporcionada): no disponible
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
