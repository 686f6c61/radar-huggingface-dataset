# vanshnawander/LLaDA-8B-Base-LLMSurgeon-30

## Resumen

LLaDA-8B-Base-LLMSurgeon-30 es un checkpoint experimental derivado de GSAI-ML/LLaDA-8B-Base, el modelo de difusion de gran escala (LLaDA, Large Language Diffusion Models) de 8B parametros desarrollado por el grupo GSAI-ML. El autor del checkpoint, vanshnawander, ha aplicado una pasada de poda estructurada basada en LLM Surgeon (van der Ouderaa et al., ICLR 2024) hasta eliminar aproximadamente el 30 % de los pesos lineales de cada capa decodificadora (0,3000 medido), manteniendo la forma densa al poner a cero las filas y columnas seleccionadas en lugar de reducir tensores.

El resultado es un baseline de pruning para modelos de lenguaje de difusion mascarada (masked diffusion LMs), con la curvatura KFAC calculada respecto al objetivo de difusion mascarada del propio modelo (t ~ U(eps, 1), entropia cruzada sobre tokens enmascarados dividida por t). Sirve como punto de referencia reproducible frente a otros metodos de poda (SparseGPT, SinkAware, SliceGPT) sobre la misma arquitectura LLaDA.

Es relevante para la comunidad de compresion de modelos porque documenta de forma publica los ajustes de poda, la calibracion y los resultados de recuperacion, aunque las descargas y la evaluacion publica del checkpoint son practicamente nulas (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion mascarada (LLaDA), con capas lineales decodificadoras podadas manteniendo forma densa |
| Parametros totales | 8.015.581.184 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16; admite cuantizaciones estandar de transformers/GGUF no documentadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 16,0 GB), con codigo personalizado (trust_remote_code) |

## Arquitectura y entrenamiento

El checkpoint parte de GSAI-ML/LLaDA-8B-Base en el commit 0f2787f2d87eac5eed8a087d5ecd24277e6255b2. LLaDA es un modelo de difusion mascarada: en lugar de autoregresion token a token, predice tokens enmascarados de forma iterativa bajo un proceso de difusion con nivel de ruido t ~ U(eps, 1) y entropia cruzada sobre los tokens enmascarados normalizada por t. La poda se adapto a esta arquitectura unicamente en la funcion de perdida empleada para la curvatura, de modo que la sensibilidad de los pesos se estima respecto al objetivo de difusion mascarada y no al de un LM autoregresivo.

LLM Surgeon calcula KFAC sobre 128 ventanas de 2048 tokens de WikiText-2 (seed 42, las mismas que los baselines SparseGPT, SinkAware y SliceGPT), aplica un umbral global y ejecuta un calendario lineal de 40 pasos hasta eliminar el 30 % de las filas y columnas de cada capa lineal decodificadora. La poda se realizo en fp32 y el resultado se guardo en BF16; el autor indica que la recarga fue verificada. Los ajustes estan en pruning_statistics.json. Ademas, el nodo slicegpt-recovery del README menciona un merge de un checkpoint SliceGPT con adaptadores LoRA (LLaDA-8B-Base-LLMSurgeon-30-LoRA) entrenados en orden wikitext2 -> c4, pero no se detallan hiperparametros ni metricas de entrenamiento.

## Capacidades

- Generacion de texto mediante muestreo difusivo de tokens enmascarados (no autoregresivo).
- Razonamiento y generacion de codigo heredados de LLaDA-8B-Base, siempre que la poda del 30 % no haya degradado estas capacidades (no hay evaluacion publicada).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidad especial: modelo base de difusion, adecuado para experimentos de decodificacion paralela y para reanudar entrenamiento.

## Casos de uso

- Investigacion en compresion de modelos: usar este checkpoint como baseline de poda estructurada al 30 % para comparar con SparseGPT, SinkAware o SliceGPT bajo el mismo conjunto de calibracion (WikiText-2, 128 ventanas de 2048 tokens).
- Estudios de robustez de la difusion mascarada frente a poda: evaluar como se degrada el muestreo difusivo cuando se eliminan filas y columnas lineales, comparando curvas de perdida por nivel de ruido t.
- Punto de partida para recuperacion (fine-tuning): reanudar entrenamiento sobre el checkpoint podado, en la linea del merged LoRA indicado en el README (wikitext2 -> c4), para medir la recuperacion de calidad.
- Prototipado de decodificacion paralela: emplear el modelo base para experimentos de generacion no autoregresiva en entornos de investigacion, aunque con la advertencia de que no hay evaluaciones publicadas.
- Benchmarks reproducibles de pruning: validar implementaciones propias de LLM Surgeon comparando los pesos podados con los ajustes documentados en pruning_statistics.json.
- Estudio de adaptacion de metodos de poda a LM de difusion: reutilizar la perdida de difusion mascarada como proxy de curvatura en experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la tasa de poda medida (0,3000, es decir, 30 % de pesos lineales) y la verificacion de recarga del checkpoint; no se han facilitado cifras de MMLU, HumanEval, GSM8K ni de perplejidad antes o despues de la poda.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 16 GB solo de pesos, mas activaciones y bucle de muestreo difusivo; no disponible una medicion empirica publicada.
- En cuantizacion de 8 bits se estiman aproximadamente 8-9 GB de VRAM; en 4 bits, aproximadamente 5-6 GB (estimaciones orientativas, no verificadas por el autor).
- GPU recomendadas: A100 40GB/80GB o H100 para experimentacion sin cuantizar y generacion con muchas muestras; RTX 4090 (24 GB) para BF16 con ventanas moderadas; consumer GPU de 16 GB o inferior solo con cuantizacion.
- Cabe en consumer GPU (por ejemplo, RTX 4090) en BF16 con contexto reducido; en GPUs de 8-12 GB requiere cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers.AutoModel.from_pretrained con trust_remote_code=True (codigo personalizado de LLaDA). vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint; el pipeline de difusion mascarada no es compatible con los motores autoregresivos habituales sin adaptacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-8B-Base-LLMSurgeon-30 (este) | 8,02B (30 % de lineales podadas) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| GSAI-ML/LLaDA-8B-Base | 8,0B | no disponible en esta ficha | referencia completa de LLaDA | no disponible | Hugging Face |
| Baselines SparseGPT / SinkAware / SliceGPT sobre LLaDA-8B-Base | 8,0B | no disponible | no disponible | no disponible | mencionados en la model card |

No se dispone de comparativas cuantitativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiene aproximadamente el 30 % de sus pesos lineales decodificadores puestos a cero; no hay evaluacion publicada de la degradacion real en tareas de generacion o razonamiento.
- La licencia no aparece en la ficha del Hub: no se puede garantizar el uso comercial sin consultar por separado la licencia del modelo base GSAI-ML/LLaDA-8B-Base.
- No se informan los idiomas soportados ni la longitud de contexto; conviene asumir limitaciones de longitud similares a LLaDA-8B-Base, que no se documentan aqui.
- Riesgo de alucinacion no cuantificado; la poda puede amplificarlo al alterar las distribuciones de salida del muestreo difusivo.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo personalizado del repositorio y añade superficie de riesgo en produccion.
- El nodo slicegpt-recovery sugiere mezcla con adaptadores LoRA, pero los datos de entrenamiento no estan documentados; no se puede replicar el proceso con la informacion disponible.
- Al ser un baseline de investigacion con 0 descargas, no hay validacion comunitaria ni issues conocidos; su uso en produccion seria prematuro.

## Enlaces

- [vanshnawander/LLaDA-8B-Base-LLMSurgeon-30](https://huggingface.co/vanshnawander/LLaDA-8B-Base-LLMSurgeon-30)
- [Adaptadores LoRA y modelo mergeado: LLaDA-8B-Base-LLMSurgeon-30-LoRA](https://huggingface.co/vanshnawander/LLaDA-8B-Base-LLMSurgeon-30-LoRA)
- [Modelo base: GSAI-ML/LLaDA-8B-Base](https://huggingface.co/GSAI-ML/LLaDA-8B-Base)
- [LLM Surgeon (van der Ouderaa et al., ICLR 2024)](https://arxiv.org/abs/2312.17223)
