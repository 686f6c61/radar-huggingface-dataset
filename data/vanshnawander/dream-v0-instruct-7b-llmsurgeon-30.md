# vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-30

## Resumen

Dream-v0-Instruct-7B-LLMSurgeon-30 es un checkpoint derivado del modelo de difusion de texto Dream-org/Dream-v0-Instruct-7B (aproximadamente 7.615 millones de parametros), publicado por el usuario vanshnawander. Se trata de un experimento de poda estructural (pruning) que aplica la metodologia LLM Surgeon (van der Ouderaa et al., ICLR 2024) sobre el modelo base, eliminando el 30 % de los pesos de las capas lineales de cada bloque decoder.

El resultado es un modelo de difusion de texto con arquitectura reducida en densidad efectiva, pero que conserva el shape denso completo: las filas y columnas podadas se rellenan con ceros en lugar de eliminarse fisicamente. La curvatura utilizada para el criterio de poda es la del propio objetivo de masked diffusion, adaptado del formalismo original de LLM Surgeon.

Su relevancia es fundamentalmente de investigacion: sirve como referencia baseline para comparar estrategias de compresion en modelos de difusion para lenguaje (junto con SparseGPT, SinkAware y SliceGPT, todos ellos evaluados sobre las mismas ventanas de calibracion de WikiText-2). No es un modelo orientado a despliegue productivo, sino a estudios de eficiencia y recuperacion mediante fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para lenguaje tipo masked diffusion LM (basada en transformer decoder), derivado de Dream-v0-Instruct-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE; la poda elimina 30 % de pesos en capas lineales decoder, con shape denso conservado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion; pesos salvados en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors, con custom_code requerido (trust_remote_code=True) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Dream-v0-Instruct-7B, un modelo de difusion de texto con objetivos de masked diffusion donde se predice el token enmascarado con `t ~ U(eps, 1)` y cross-entropy sobre los tokens enmascarados normalizada por `t`. Sobre esta base se ha aplicado la poda estructurada LLM Surgeon: se eliminan (a ceros) filas y columnas de todas las capas lineales del decoder segun curvatura KFAC, con umbral global y un schedule lineal de 40 pasos hasta llegar al 30 % de esos pesos (0.3000 medido).

La adaptacion respecto al LLM Surgeon original se limita al criterio de perdida: la curvatura se calcula respecto al objetivo de masked diffusion del propio modelo, no sobre un objetivo de language modeling auto-regresivo estandar. La calibracion utiliza las mismas 128 ventanas de 2048 tokens de WikiText-2 (seed 42) que los baselines SparseGPT, SinkAware y SliceGPT. La poda se realizo en fp32 y el checkpoint se guardo en BF16 con recarga verificada. Como paso adicional, se ha publicado un checkpoint de recuperacion mediante fine-tuning con adaptadores LoRA (ver enlace), entrenado en el orden `wikitext2 -> c4 -> alpaca`.

## Capacidades

- Generacion de texto mediante proceso de difusion (masked diffusion), heredada del modelo base Dream-v0-Instruct-7B.
- Capacidad esperada de instrucciones (Instruct) del modelo base; el checkpoint con poda puede degradar significativamente esta capacidad.
- No hay informacion sobre soporte de tool calling o function calling en la model card.
- No hay informacion sobre agentes, razonamiento multistep ni modos de razonamiento.
- No hay informacion sobre capacidades multilingues.
- Capacidades experimentales de recuperacion con LoRA disponible en un checkpoint aparte.

## Casos de uso

- Investigacion en compresion de modelos de difusion: uso del checkpoint como baseline LLM Surgeon (30 %) para comparar metricas de perplejidad, calidad de generacion o evaluacion de tareas frente a SparseGPT, SinkAware y SliceGPT.
- Estudio de recuperacion tras poda: comparacion entre el modelo podado y el checkpoint recuperado con LoRA entrenado en `wikitext2 -> c4 -> alpaca` para medir la perdida recuperable.
- Reproducibilidad de experimentos: el repositorio incluye `pruning_statistics.json`, lo que permite replicar exactamente los criterios de poda y la calibracion.
- Analisis de sensibilidad a la poda por capa: comparando curvaturas KFAC entre modelos de difusion y modelos autoregresivos.
- Benchmarking de formatos de pesos comprimidos: con shape denso y ceros explícitos, es util para validar kernels que se benefician de sparse-aware matmul.
- Docencia y formacion: ejemplo didactico de aplicacion de poda estructurada con curvatura KFAC a un modelo de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada. La model card cita que se compartio la calibracion (128 x 2048 WikiText-2, seed 42) y las cifras del schedule de poda (30 %, medido 0.3000), pero no incluye valores de MMLU, HumanEval, GSM8K ni perplejidad de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15.2 GB (tamano del repo) mas overhead; en fp16 seria del mismo orden.
- GPU recomendadas: A100 40GB/80GB o H100 para inferencia comoda; RTX 4090 (24 GB) podria ser suficiente en BF16 pero con margen limitado para contexto largo y batch pequeno.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) y GPUs de 24 GB o superiores; en GPUs de 16 GB requeriria cuantizacion (no disponible oficialmente).
- Opciones de despliegue: `transformers.AutoModel.from_pretrained(..., trust_remote_code=True)` segun la model card. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Poda | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B (base) | ~7.6B | no disponible | sin poda | no disponible | Hugging Face |
| Dream-v0-Instruct-7B-LLMSurgeon-30 (este) | 7.615.616.512 (30 % podado en lineales decoder) | no disponible | 30 % | no disponible | Hugging Face |
| Baselines SparseGPT / SinkAware / SliceGPT sobre Dream-v0-Instruct-7B | ~7.6B | no disponible | tecnicas alternativas | no disponible | no disponible en esta ficha (citados como comparaciones en la model card) |

No se dispone de datos numericos de rendimiento para establecer comparativas cuantitativas.

## Limitaciones y advertencias

- Checkpoint experimental de investigacion: la poda al 30 % en capas lineales del decoder puede degradar de forma notable la calidad de generacion y el seguimiento de instrucciones.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del repositorio.
- Licencia no disponible: no se puede asumir uso comercial sin consultar los terminos del modelo base Dream-org/Dream-v0-Instruct-7B.
- Idiomas no disponibles en metadatos (el modelo base es predominantemente ingles).
- La poda se aplica con shape denso (ceros explicitos), por lo que no se obtiene ahorro de memoria si no se usan kernels sparse-aware.
- Riesgo de alucinacion desconocido y potencialmente agravado por la poda.
- El modelo utiliza un proceso de difusion, no una generacion autoregresiva estandar; el pipeline y el uso deben adaptarse en consecuencia.
- Calibracion limitada a 128 ventanas de WikiText-2, lo que puede introducir sesgos hacia el dominio de calibracion.
- No se han publicado benchmarks publicos para el modelo base en esta informacion, por lo que la perdida real frente al modelo original no es cuantificable con los datos disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-30
- Checkpoint de recuperacion LoRA: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-30-LoRA
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Paper LLM Surgeon (van der Ouderaa et al., ICLR 2024): no disponible en la informacion proporcionada
- Repositorio LLM Surgeon: no disponible en la informacion proporcionada
