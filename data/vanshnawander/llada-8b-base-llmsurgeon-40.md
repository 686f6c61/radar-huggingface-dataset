# vanshnawander/LLaDA-8B-Base-LLMSurgeon-40

## Resumen

LLaDA-8B-Base-LLMSurgeon-40 es un checkpoint podado del modelo base GSAI-ML/LLaDA-8B-Base, publicado por el usuario vanshnawander el 28 de diciembre de 2026. Se trata de un experimento de compresion estructurada reproducible, no de un modelo nuevo: aplica sobre LLaDA-8B-Base el metodo Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024), con base en curvatura KFAC, umbral global y un calendario lineal de 40 pasos hasta alcanzar el 40 % de pesos eliminados en las capas lineales del decodificador (valor medido: 0,4000 aproximadamente).

El modelo parte de un checkpoint concreto de LLaDA-8B-Base (commit 0f2787f2d87eac5eed8a087d5ecd24277e6255b2), un modelo de lenguaje de difusion enmascarada de 8.015.581.184 parametros. La adaptacion clave del metodo consiste en calcular la curvatura sobre el propio objetivo de difusion enmascarada del modelo (t ~ U(eps, 1), entropia cruzada sobre tokens enmascarados dividida por t), en lugar de sobre una perdida autorregresiva. La calibracion usa las mismas 128 ventanas de 2048 tokens de WikiText-2 (semilla 42) que los baselines SparseGPT, SinkAware y SliceGPT.

Su relevancia es metodologica: sirve como referencia reproducible de un baseline de poda estructurada sobre una arquitectura de difusion, y viene acompanado de un checkpoint fine-tuned con SliceGPT y adaptadores LoRA para evaluar la recuperacion tras la poda. No esta pensado como un modelo listo para produccion, sino como material de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion enmascarada (masked diffusion LM), LLaDA |
| Parametros totales | 8.015.581.184 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (los baselines usan ventanas de calibracion de 2048 tokens) |
| Tipos de cuantizacion | no disponible; el checkpoint se guarda y publica en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, con codigo personalizado (trust_remote_code=True) |

## Arquitectura y entrenamiento

La arquitectura base es LLaDA, un transformer de difusion enmascarada de 8.015.581.184 parametros. Este checkpoint es un derivado podado con Structured LLM Surgeon: las filas y columnas de todas las capas lineales del decodificador se eliminan poniendolas a cero, manteniendo la forma densa del tensor. El criterio de seleccion es la curvatura KFAC del propio objetivo de difusion enmascarada del modelo, con un umbral global y un calendario lineal de 40 pasos hasta retirar el 40 % de esos pesos (medido: 0,4000).

La calibracion emplea las mismas 128 ventanas de 2048 tokens de WikiText-2 (semilla 42) usadas por los baselines SparseGPT, SinkAware y SliceGPT, lo que permite comparaciones directas. La poda se realizo en fp32 y el modelo resultante se guardo en BF16, con recarga verificada. Los detalles completos de ajustes estan en `pruning_statistics.json`. Adicionalmente, la model card enlaza un checkpoint fine-tuned con SliceGPT y adaptadores LoRA con orden de entrenamiento wikitext2 y luego c4.

No se dispone de datos sobre el entrenamiento original de LLaDA-8B-Base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto no autorregresiva mediante difusion enmascarada, heredada de LLaDA-8B-Base.
- Razonamiento y generacion de secuencias como modelo base (sin ajuste instruct observado).
- Codigo y matematicas: no confirmado en la informacion disponible; depende del modelo base.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible, los idiomas no estan declarados.
- Cualquier capacidad especial: no disponible.

## Casos de uso

- Estudio de compresion de modelos de difusion: el checkpoint sirve como baseline reproducible de poda estructurada al 40 % con KFAC, permitiendo comparar contra SparseGPT, SinkAware y SliceGPT bajo la misma calibracion (WikiText-2, 128 ventanas de 2048 tokens, semilla 42).
- Investigacion sobre adaptacion de poda autorregresiva a difusion: permite validar que la curvatura calculada sobre el objetivo de difusion enmascarada (CE sobre tokens enmascarados dividida por t) produce degradaciones controladas frente a usar una perdida autoregresiva.
- Evaluacion de recuperacion tras poda: combinado con el checkpoint fine-tuned con SliceGPT y LoRA (wikitext2 → c4), sirve para medir cuanto rendimiento se recupera tras el fine-tuning.
- Experimentos academicos y replicacion de papers: al referenciar el commit exacto de LLaDA-8B-Base y publicar los ajustes en `pruning_statistics.json`, permite reproducir la experiencia en un entorno de investigacion.
- Analisis de robustez de la calibracion: util para medir la sensibilidad del metodo a la semilla (42) y al conjunto de calibracion en modelos de difusion.
- Punto de partida para tecnicas de relleno de ceros o reempaquetado: como las filas y columnas se eliminan manteniendo la forma densa, el checkpoint facilita experimentar con reordenacion de pesos, sparsity estructurada y kernel de inferencia dispersos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la metrica de poda efectiva (0,4000 del 40 % objetivo) y la verificacion de recarga del checkpoint, sin metricas de perplexidad ni evaluaciones en tareas.

## Requisitos de hardware

- VRAM estimada: en BF16, 8.015.581.184 parametros equivalen a unos 16 GB de pesos; en practica se necesita algo mas con el cache de activaciones. En cuantizaciones de 8 bits se situaria en torno a 8 GB y en 4 bits en torno a 4-5 GB, aunque no se publican ficheros cuantizados.
- GPU recomendadas: A100 40/80 GB, H100 o similares para inferencia en BF16 sin restricciones; en GPUs de consumo, solo modelos con 24 GB o mas de VRAM (RTX 3090, RTX 4090) pueden cargar el checkpoint en BF16.
- Consumer GPU: no cabe en GPUs de 8 o 12 GB salvo que se aplicase cuantizacion adicional, no disponible en el repositorio.
- Opciones de despliegue: transformers con `AutoModel.from_pretrained(repo_id, trust_remote_code=True)`. No hay indicios de soporte de vLLM, TGI, llama.cpp u Ollama; ademas, el tag `custom_code` obliga a ejecutar codigo remoto del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-8B-Base-LLMSurgeon-40 | 8.015.581.184 | no disponible | sin benchmarks publicados | no disponible | Hugging Face |
| GSAI-ML/LLaDA-8B-Base | aproximadamente 8.000 millones | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Baselines SparseGPT / SinkAware / SliceGPT sobre LLaDA | misma escala | no disponible | no disponible en esta ficha | no disponible | mencionados en la model card |
| Checkpoint fine-tuned con SliceGPT y LoRA | misma escala | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base de investigacion sin ajuste instruct documentado: no es esperable un comportamiento de asistente ni seguimiento de instrucciones.
- La poda elimina el 40 % de las filas y columnas de las capas lineales del decodificador, lo que degrada la calidad respecto al modelo original; no se reportan metricas que cuantifiquen esa perdida.
- La licencia no esta declarada en el repositorio, por lo que no se puede confirmar si se permite uso comercial. El uso queda sujeto a la licencia del modelo base LLaDA-8B-Base, no disponible en esta ficha.
- Requiere `trust_remote_code=True`: carga codigo arbitrario del repositorio, con riesgo de seguridad si procede de terceros.
- Las capacidades multilingues no estan declaradas, y los idiomas soportados son desconocidos.
- La cuantizacion no esta publicada: el checkpoint esta en BF16 y no hay ficheros GGUF ni de cuantizacion reducida.
- Es una publicacion de terceros (usuario vanshnawander) sobre un modelo de otro autor; conviene verificar los ajustes de poda en `pruning_statistics.json` antes de reutilizarlo.
- Las filas y columnas se anulan manteniendo la forma densa, por lo que el modelo no obtiene ahorro de memoria real en inferencia aunque el numero efectivo de pesos sea menor.
- La curva de decodificacion de un modelo de difusion enmascarada no es la estandar autoregresiva; los pipelines existentes de `generate` de transformers pueden requerir adaptaciones especificas para LLaDA.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Base-LLMSurgeon-40
- Checkpoint fine-tuned con SliceGPT y LoRA: https://huggingface.co/vanshnawander/LLaDA-8B-Base-LLMSurgeon-40-LoRA
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Base
- Paper de Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024): no se incluye enlace en la informacion proporcionada.
