# vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-40

## Resumen

Dream-v0-Instruct-7B-LLMSurgeon-40 es una variante podada del modelo de difusion enmascarada Dream-v0-Instruct-7B, publicada por el usuario vanshnawander en Hugging Face. No es un modelo entrenado desde cero, sino un punto de control derivado del checkpoint base Dream-org/Dream-v0-Instruct-7B (commit 05334cb) al que se le han aplicado tecnicas de poda estructurada mediante la metodologia LLM Surgeon (van der Ouderaa et al., ICLR 2024).

El modelo conserva la arquitectura de difusion enmascarada del original pero elimina, mediante puesta a cero con curvatura KFAC, el 40% de las filas y columnas de cada capa lineal del decodificador. La poda se realizo en precision fp32 y el resultado se guardo en BF16, manteniendo las formas densas originales.

Su relevancia es metodologica: sirve como linea base reproducible para comparar estrategias de compresion de modelos de difusion de lenguaje (junto a SliceGPT, SparseGPT y SinkAware) sobre un calendario lineal de 40 pasos calibrado sobre ventanas de WikiText-2. El repositorio tiene 115 descargas y 0 me gusta en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion enmascarada (masked diffusion LM) con poda estructurada LLM Surgeon |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el checkpoint se publica en BF16, recomputado en fp32 durante la poda |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (con codigo personalizado, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo base es un Dream de 7B, es decir, un modelo de lenguaje de difusion enmascarada tipo transformer donde la generacion se realiza mediante denoising iterativo en lugar de decodificacion autoregresiva. La poda aplicada elimina el 40% de filas y columnas en las capas lineales del decodificador, con umbral global y un calendario lineal de 40 pasos (40-shot schedule). Las entradas eliminadas se ponen a cero manteniendo las formas densas originales, por lo que el coste nominal del checkpoint no se reduce en numero de pesos almacenados, pero si el numero de pesos efectivos.

La curvatura KFAC se calcula respecto a la funcion de perdida del propio modelo de difusion enmascarada (t ~ U(eps, 1), entropia cruzada sobre tokens enmascarados dividida por t). La calibracion utilizo las mismas 128 ventanas de 2048 tokens de WikiText-2 con semilla 42 que los baselines SparseGPT, SinkAware y SliceGPT, lo que permite comparaciones justas. La poda se ejecuto en fp32, se guardo en BF16 y se verifico la recarga. Los ajustes estan documentados en `pruning_statistics.json`.

Ademas, la model card enlaza un checkpoint recuperado con LoRA y el modelo fusionado (`Dream-v0-Instruct-7B-LLMSurgeon-40-LoRA`) con orden de entrenamiento wikitext2, c4 y alpaca, indicando un proceso de recuperacion posterior a la poda.

## Capacidades

- Generacion de texto mediante denoising iterativo propio de modelos de difusion enmascarada.
- Razonamiento y generacion de codigo heredados del checkpoint base Dream-v0-Instruct-7B (no verificados tras la poda en la informacion disponible).
- Capacidades de instruccion (Instruct) gracias al ajuste del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explicito de agentes ni de razonamiento multi-paso.
- Capacidades multilingues no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Linea base de investigacion en compresion de modelos de difusion de lenguaje: permite comparar el impacto de la poda estructurada al 40% frente a SparseGPT, SinkAware y SliceGPT bajo la misma calibracion de 128 ventanas de WikiText-2, lo que resulta adecuado para estudios reproducibles de poda.
- Evaluacion de calidad tras poda: sirve para medir la degradacion en perdida de entropia cruzada a distintos niveles t, ya que la curvatura se calculo respecto a la perdida de difusion enmascarada.
- Recuperacion mediante LoRA: el autor proporciona adaptadores y modelo fusionado con orden wikitext2, c4 y alpaca, util para validar si la informacion eliminada por la poda puede recuperarse con ajuste ligero.
- Prototipado de generacion no autoregresiva: permite experimentar con decodificacion por difusion en tareas de texto controlado (por ejemplo, rellenado de huecos o generacion condicionada) sin necesidad de reproducir todo el pipeline de poda.
- Benchmark interno de pipelines de inferencia: como checkpoint de 7.6B parametros en BF16 con formas densas intactas, puede usarse para validar scripts de carga (`trust_remote_code=True`), memoria y verificacion de recarga tras poda.
- Docencia y reproduccion metodologica: util para explicar el metodo LLM Surgeon en clases o talleres, ya que los ajustes y el commit base estan fijados y documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta el porcentaje de pesos podados (0,4000 medido) y los parametros del protocolo de calibracion (128 ventanas de 2048 tokens de WikiText-2, semilla 42, calendario lineal de 40 pasos), sin metricas de perplexidad ni de evaluacion estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB de pesos (el repositorio ocupa 15,2 GB), por lo que se necesita una GPU con al menos 16-24 GB para inferencia completa en BF16 con algo de margen para activaciones.
- En cuantizacion de 8 bits o 4 bits (no documentada por el autor) el peso seria aproximadamente 7,6 GB y 3,8 GB respectivamente; la informacion disponible no incluye checkpoints GGUF ni quantizados.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o GPUs consumer de 24 GB (RTX 3090, RTX 4090) para BF16; GPUs de 16 GB pueden resultar justas por las activaciones y el codigo personalizado.
- No cabe en GPUs consumer de 8-12 GB en BF16 sin tecnicas adicionales de compresion o descarga fuera de GPU.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` es el metodo documentado. No se documenta soporte verificado de vLLM, llama.cpp, Ollama ni TGI; al tratarse de un modelo de difusion con codigo personalizado, la compatibilidad con esos motores no esta garantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B-LLMSurgeon-40 (este) | 7.615.616.512 | no disponible | poda del 40% de pesos en lineales del decodificador; sin benchmarks publicados | no disponible | Hugging Face, 115 descargas |
| Dream-org/Dream-v0-Instruct-7B (modelo base) | approximately 7.6B (no disponible en la informacion) | no disponible | no disponible | no disponible | Hugging Face (modelo base citado) |
| Baselines SparseGPT, SinkAware y SliceGPT sobre Dream | no disponible | no disponible | comparados en el mismo setup de calibracion (128 x 2048, semilla 42); resultados no disponibles | no disponible | no disponibles |

## Limitaciones y advertencias

- La poda elimina el 40% de filas y columnas de las capas lineales del decodificador mediante puesta a cero, pero conserva las formas densas: el checkpoint ocupa el mismo espacio nominal que el modelo base (7.615.616.512 parametros y 15,2 GB en el repositorio) y no produce aceleracion automatica en todos los motores.
- No hay benchmarks publicados que cuantifiquen perdida de calidad; cualquier uso en produccion exigiria evaluacion propia.
- Riesgo de alucinacion y sesgos del modelo base Dream-v0-Instruct-7B tras la poda no evaluado en la informacion disponible.
- La licencia no esta declarada en los metadatos ni en la model card, por lo que no se puede confirmar el uso comercial.
- Requiere codigo personalizado (`trust_remote_code=True`), lo que implica revision de seguridad del codigo antes de ejecutarlo.
- Idiomas soportados y longitud de contexto no documentados.
- La recarga del checkpoint se verifico por el autor, pero no se detalla el conjunto de pruebas de validacion.
- El repositorio tiene muy bajo uso (115 descargas, 0 me gusta), por lo que es un checkpoint de investigacion mas que un modelo listo para produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-40
- Modelo base Dream-org/Dream-v0-Instruct-7B: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B (referenciado en los metadatos y la model card)
- Checkpoint recuperado con LoRA y modelo fusionado: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-40-LoRA
- Metodo LLM Surgeon (van der Ouderaa et al., ICLR 2024): citado en la model card; no se proporciona enlace directo en la informacion disponible.
- Paper de SliceGPT: citado como baseline en la model card; no se proporciona enlace directo en la informacion disponible.
