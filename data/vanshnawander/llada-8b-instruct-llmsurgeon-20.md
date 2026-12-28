# vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-20

## Resumen

LLaDA-8B-Instruct-LLMSurgeon-20 es un checkpoint derivado de GSAI-ML/LLaDA-8B-Instruct, un modelo de lenguaje de 8.015 millones de parametros basado en difusion enmascarada (masked diffusion LM) en lugar de la generacion autorregresiva clasica. El checkpoint ha sido podado mediante la tecnica Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024) por el usuario vanshnawander, eliminando (poniendo a cero, manteniendo la forma densa) filas y columnas de todas las capas lineales del decodificador hasta alcanzar el 20% de esos pesos (medido 0.2000).

La poda se realizo en fp32 y el modelo se guardo en BF16, con verificacion de recarga. La curvatura KFAC empleada corresponde al propio objetivo de difusion enmascarada del modelo (t ~ U(eps, 1), entropia cruzada sobre tokens enmascarados dividida por t), adaptando asi LLM Surgeon a modelos de difusion enmascarada. La calibracion utilizo las mismas 128 ventanas de WikiText-2 de 2048 tokens (semilla 42) que los baselines SparseGPT, SinkAware y SliceGPT.

El interes de este checkpoint es metodologico: sirve como baseline reproducible para comparar tecnicas de poda estructurada sobre modelos de difusion de lenguaje, un paradigma alternativo al transformer autorregresivo. No es un modelo pensado para produccion, sino para investigacion sobre compresion y eficiencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion enmascarada (masked diffusion LM), capas lineales del decodificador podadas al 20% |
| Parametros totales | 8.015.581.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en BF16; poda en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), con codigo personalizado (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo base es LLaDA-8B-Instruct, un transformer de difusion enmascarada de 8.000 millones de parametros. A diferencia de los LLM autorregresivos, genera texto mediante un proceso de denoising iterativo sobre tokens enmascarados. Sobre ese modelo se aplico Structured LLM Surgeon: se eliminan filas y columnas de cada capa lineal del decodificador usando curvatura KFAC, con un umbral global y un calendario lineal de 40 pasos hasta el 20% de esos pesos.

La adaptacion clave respecto al LLM Surgeon original esta en la funcion de perdida: la curvatura se calcula sobre el objetivo de difusion enmascarada del propio modelo (t muestreado uniformemente en (eps, 1), entropia cruzada sobre tokens enmascarados dividida por t). La calibracion emplea 128 ventanas de WikiText-2 de 2048 tokens con semilla 42, identicas a las usadas por los baselines SparseGPT, SinkAware y SliceGPT, lo que permite comparaciones controladas. El checkpoint se podo en fp32 y se guardo en BF16, con verificacion de recarga.

La model card menciona ademas un checkpoint fine-tuned de SliceGPT con adaptadores LoRA, con orden de entrenamiento wikitext2 -> c4 -> alpaca, enlazado como modelo relacionado.

## Capacidades

- Generacion de texto mediante difusion enmascarada (decodificacion iterativa no autorregresiva).
- Razonamiento y generacion de codigo heredados del modelo base LLaDA-8B-Instruct, aunque degradados por la poda al 20% de los pesos lineales.
- Capacidad de instrucciones (variante Instruct del modelo base).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en compresion de modelos: el checkpoint sirve como baseline reproducible de poda estructurada sobre difusion enmascarada, con calibracion y semilla documentadas, para comparar frente a SparseGPT, SinkAware y SliceGPT.
- Estudio de robustez de la difusion enmascarada: permite analizar como degrada el proceso de denoising iterativo cuando se elimina el 20% de los pesos lineales del decodificador.
- Evaluacion de tecnicas de recuperacion: el checkpoint enlazado con adaptadores LoRA y orden wikitext2 -> c4 -> alpaca permite medir cuanto rendimiento se recupera tras la poda.
- Reproduccion de experimentos academicos: las settings estan documentadas en pruning_statistics.json y la calibracion es identica a la de los baselines, lo que facilita replicar resultados.
- Analisis de curvatura KFAC en objetivos de difusion: util para validar si la curvatura del objetivo de difusion enmascarada es una buena aproximacion para la poda estructurada.
- Docencia y formacion: ejemplo practico de pipeline de poda (calibracion, umbral global, calendario lineal de 40 pasos, guardado en BF16 con verificacion de recarga).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la medida de poda (0.2000, es decir, el 20% de los pesos lineales del decodificador) y la verificacion de recarga del checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos (8.015 millones de parametros x 2 bytes), mas overhead de activaciones y del proceso de denoising iterativo.
- El tamano del repositorio en el Hub es de 16.0 GB, coherente con pesos BF16.
- GPU recomendadas: A100 40 GB, H100, o GPUs consumer de 24 GB (RTX 4090) para BF16 con margen limitado; cuantizacion a 8 bits o 4 bits reduciria el requisito, pero no hay formatos cuantizados publicados en la informacion disponible.
- Cabe en GPU consumer de 24 GB en BF16 con overhead reducido; en GPUs de 16 GB requeriria cuantizacion no disponible en este repo.
- Opciones de despliegue: carga via `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el codigo personalizado de difusion enmascarada limita el soporte en motores de inferencia estandar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LLaDA-8B-Instruct-LLMSurgeon-20 | 8.015.581.184 (lineales podadas al 20%) | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| GSAI-ML/LLaDA-8B-Instruct (base) | 8.000 millones aprox. | no disponible | no disponible | Hugging Face, modelo base de referencia |
| LLaDA-8B-Instruct-LLMSurgeon-20-LoRA | no disponible | no disponible | no disponible | Hugging Face, checkpoint con adaptadores LoRA |

La comparativa con alternativas de poda (SparseGPT, SinkAware, SliceGPT) se menciona en la model card como baselines con la misma calibracion, pero no se proporcionan sus resultados numericos en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion: es un baseline de poda, no un modelo optimizado para produccion; el 20% de los pesos lineales del decodificador esta a cero, lo que degrada la calidad respecto al modelo base.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que verificar la licencia del modelo base GSAI-ML/LLaDA-8B-Instruct antes de cualquier despliegue.
- Requiere `trust_remote_code=True` y codigo personalizado de difusion enmascarada, lo que complica la integracion en motores de inferencia estandar y aumenta la superficie de riesgo de seguridad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la poda agresiva puede incrementarlo.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo.
- Cero descargas y cero likes en el Hub: no hay evidencia de validacion por parte de la comunidad.
- El checkpoint se guardo en BF16 tras podar en fp32; no hay formatos cuantizados publicados (GGUF, AWQ, GPTQ) para reducir requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-20
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
- Checkpoint con LoRA: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-20-LoRA
- Paper de referencia LLM Surgeon (van der Ouderaa et al., ICLR 2024): no disponible en la informacion proporcionada
- Repositorio o demo adicionales: no disponibles en la informacion proporcionada
