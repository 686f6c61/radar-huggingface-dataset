# vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-40

## Resumen

LLaDA-8B-Instruct-LLMSurgeon-40 es una variante podada del modelo de difusión enmascarada LLaDA-8B-Instruct (GSAI-ML), publicada por el usuario vanshnawander en Hugging Face. La poda se ha realizado con el método Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024) aplicado como baseline: se eliminan filas y columnas de las capas lineales de cada decoder, usando curvatura KFAC y un umbral global, con un esquema lineal de 40 pasos hasta alcanzar el 40 % de reducción efectiva (0,4000 medido).

El modelo conserva la forma densa original (las filas y columnas podadas se han puesto a cero, no eliminado físicamente), de modo que el checkpoint mantiene 8.015.581.184 parámetros y 16 GB de tamaño en el repositorio. El interés de este modelo es investigador: sirve como referencia de poda estructurada para modelos de lenguaje de difusión enmascarada, un paradigma alternativo a los transformers autorregresivos, y permite comparar curvas de calidad frente a baselines como SparseGPT, SinkAware o SliceGPT.

La arquitectura subyacente es un transformer de 8B con objetivo de difusión enmascarada; la adaptación de LLMSurgeon se limita a la función de pérdida (la curvatura se calcula sobre el objetivo de difusión enmascarada del propio modelo). El calibrador y la metodología se comparten con los otros baselines (128 ventanas de 2048 tokens de WikiText-2, semilla 42).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con objetivo de difusion enmascarada (LLaDA), podado estructuradamente con KFAC |
| Parametros totales | 8.015.581.184 (metadatos Hub); forma densa retenida, 40 % de filas/columnas de capas lineales del decoder puestas a cero |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint almacenado en BF16; pesos podados en fp32 antes de guardar) |
| Idiomas soportados | No disponibles (heredados de LLaDA-8B-Instruct; la model card no los detalla) |
| Licencia | No disponible |
| Formato de pesos | safetensors; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo base LLaDA (Large Language Diffusion with mAsking) es un transformer de 8B parámetros entrenado con un objetivo de difusión enmascarada: en lugar de predecir tokens de forma autorregresiva, se enmascaran tokens con una tasa t ~ U(eps, 1) y el modelo reconstruye los tokens enmascarados con entropía cruzada normalizada por t. La variante LLaDA-8B-Instruct del autor original incorpora fine-tuning de instrucciones para alinear el modelo con conversaciones y tareas guiadas.

La poda aplicada por vanshnawander es la implementación de LLMSurgeon adaptada solo en el cálculo de curvatura, que se obtiene de la función de pérdida propia de la difusión enmascarada del modelo (no de una pérdida autorregresiva). Se usan 128 ventanas de 2048 tokens de WikiText-2 con semilla 42 como conjunto de calibración, y un esquema lineal de 40 pasos hasta eliminar el 40 % de las filas y columnas de las capas lineales del decoder (0,4000 medido). El modelo se podó en fp32 y se guardó en BF16, con recarga verificada. No se ha realizado posteriormente un proceso de recuperación (recovery fine-tuning) de la calidad perdida durante la poda.

## Capacidades

- Generacion de texto con decodificacion por difusion: el modelo produce secuencias mediante iteraciones de denoising paralelo, no de forma autorregresiva.

- Razonamiento e instrucciones conversacionales: hereda el fine-tuning de instrucciones de LLaDA-8B-Instruct.

- Generacion de codigo y matematicas basicas: capacidades no cuantificadas en la model card para esta variante podada.

- Tool calling / function calling: no confirmado; depende de las capacidades heredadas del base y no hay documentacion al respecto en la model card.

- Agentes y razonamiento multistep: no documentado.

- Multilingue: no documentado (los idiomas del base no se enumeran).

- Capacidad especial relevante para investigadores: es un checkpoint de referencia reproducible para estudiar el impacto de la poda estructurada en modelos de difusion enmascarada (comparando con SparseGPT, SinkAware y SliceGPT bajo el mismo calibrador).

## Casos de uso

- Investigacion academica sobre compresion de modelos de difusion enmascarada: el checkpoint permite reproducir el baseline LLMSurgeon al 40 % con el mismo calibrador que otros baselines y medir la degradacion en tareas downstream sin entrenar desde cero.

- Benchmarking de poda: sirve como punto de comparacion para nuevos metodos de podida (KFAC, SVD, magnitud) en arquitecturas LLaDA, al fijar un protocolo reproducible (128 x 2048 de WikiText-2, seed 42).

- Estudio de robustez de la difusion enmascarada: permite evaluar si la naturaleza paralela del denoising amortigua la perdida de calidad frente a la poda, en contraste con transformers autorregressivos.

- Experimentos en entornos con VRAM limitada: al conservar la forma densa, el modelo no ahorra memoria en inferencia estandar, pero permite comparar el efecto de una "poda logica" (matrices con ceros) antes de aplicar poda fisica y reempaquetado.

- Validacion de pipelines de poda y cuantizacion: sirve como caso de prueba para pipelines que convertan checkpoints podados a GGUF o a formatos cuantizados, verificando que las capas con ceros no rompen la inferencia.

- Docencia en eficiencia de LLMs: es un ejemplo concreto y reproducible de poda estructurada con KFAC aplicada a un modelo no autorregressivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la medida interna de reduccion (0,4000, es decir, el 40 % de las filas y columnas de las capas lineales del decoder puestas a cero) y no incluye evaluaciones de perplejidad, MMLU, HumanEval u otras tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: al conservarse la forma densa (8.015.581.184 parametros), el checkpoint requiere al menos ~16 GB en BF16/F16 y ~8 GB en cuantizacion 8 bits, aunque las filas y columnas podadas estan a cero (no reducen el consumo sin reempaquetado).

- GPU recomendadas: A100 40 GB, H100, L40S o A6000 para inferencia en BF16; RTX 4090 (24 GB) puede cargar el modelo en BF16 o cuantizado.

- Cabe en consumer GPU: si, en GPUs de 24 GB o mas (RTX 4090, RTX 3090) en BF16, y en GPUs de 12-16 GB si se cuantiza (aunque el repositorio no publica variantes cuantizadas).

- Opciones de despliegue: la model card indica `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI; dado que LLaDA no es un modelo autorregresivo estandar, su soporte en vLLM o llama.cpp no esta confirmado.

- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Observaciones |
|---|---|---|---|---|---|
| LLaDA-8B-Instruct-LLMSurgeon-40 | 8,015 B (forma densa, 40 % podado en la practica) | No disponible | Poda estructurada KFAC (LLMSurgeon, 40 pasos) | No disponible | Baseline de referencia de este repositorio |
| GSAI-ML/LLaDA-8B-Instruct (base) | 8 B | No disponible | Sin poda | No disponible | Modelo original de difusion enmascarada con fine-tuning de instrucciones |
| Baselines SparseGPT / SinkAware / SliceGPT sobre LLaDA-8B-Instruct | 8 B | No disponible | Metodos comparados en el mismo protocolo de calibracion | No disponibles | Mencionados en la model card como comparaciones; sus checkpoints no se listan aqui |

No se dispone de modelos alternativos de la misma categoria (8B con difusion enmascarada podada) con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un baseline de investigacion sin fine-tuning de recuperacion posterior a la poda: es esperable una degradacion apreciable de la calidad, no cuantificada en la model card.

- La poda es "logica" (filas y columnas puestas a cero con forma densa): no reduce el numero de parametros reales ni la VRAM en el formato del repositorio; el ahorro solo se obtendria tras un reempaquetado fisico.

- Riesgo de alucinacion: inherente a los modelos de lenguaje de 8B, agravado por la poda; no hay evaluaciones publicadas de fidelidad.

- Licencia no disponible: no se puede confirmar si se permite uso comercial ni en que condiciones; debe consultarse la licencia de GSAI-ML/LLaDA-8B-Instruct.

- Soporte de longitud de contexto, idiomas y capacidades de tool calling no documentados en esta model card.

- Requiere `trust_remote_code=True`: se ejecuta codigo personalizado del repositorio, con el riesgo de seguridad asociado.

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-40
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
- Paper de LLMSurgeon (van der Ouderaa et al., ICLR 2024): no disponible en la informacion proporcionada
- Paper de LLaDA: no disponible en la informacion proporcionada
- Repositorio del autor: no disponible en la informacion proporcionada
