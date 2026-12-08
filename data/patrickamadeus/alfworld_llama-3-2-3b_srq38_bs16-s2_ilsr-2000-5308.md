# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.2000.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.2000.5308` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint intermedio de un proceso de entrenamiento más largo: concretamente, los pesos corresponden al paso 2.000 de un schedule de 5.308 pasos, dentro de una ejecución identificada como `srralfq38_s2` (rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`). El nombre del modelo sugiere que el ajuste se ha realizado sobre el entorno ALFWorld, un benchmark de tareas de agente basadas en texto (manipulación de objetos en un hogar simulado), aunque la model card no lo confirma explícitamente.

Arquitectura y tamaño corresponden al Llama 3.2 3B Instruct original: un transformer decoder-only denso con 3.606.752.256 parámetros (según los safetensors del repo) y una ventana de contexto de 128.000 tokens heredada del modelo base. El ajuste no modifica la arquitectura ni el tokenizador, solo los pesos, por lo que las capacidades lingüísticas subyacentes son las del Llama 3.2 3B Instruct.

La relevancia de este checkpoint es limitada y muy específica: no es un modelo de propósito general listo para producción, sino un artefacto de investigación que documenta un punto intermedio de un experimento de entrenamiento con refuerzo o imitación sobre tareas de agente. Su interés principal radica en la reproducibilidad (el repo incluye `resume/` con la configuración exacta, hashes del dataset y commit de git) y en servir como referencia para quien quiera estudiar la evolución del ajuste paso a paso. No debe confundirse con un modelo final publicado para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, probablemente bf16/fp16); cuantizaciones GGUF/AWQ no publicadas |
| Idiomas soportados | no disponible en la model card; el base Llama 3.2 soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Paso de entrenamiento | 2.000 de 5.308 (schedule completo) |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Run / rama | `srralfq38_s2` / `repro/srreal` |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.2 3B Instruct sin modificaciones: transformer decoder-only con atención por grupos (GQA), normalización RMSNorm pre-norm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con un corpus multilingüe de aproximadamente 9 billones de tokens y posteriormente alineado mediante SFT y RLHF (DPO). Este checkpoint no altera esa arquitectura; solo sustituye los pesos tras un ajuste adicional.

El ajuste fino se ha realizado sobre el entorno ALFWorld (a juzgar por el prefijo del nombre), un benchmark de agentes textuales con tareas de manipulación de objetos en seis tipos de habitaciones. El identificador `ILSR` y la rama `repro/srreal` del repositorio `imagined-experience` apuntan a un experimento de aprendizaje por refuerzo o imitación con recompensas basadas en éxito de tarea. El checkpoint corresponde al paso 2.000 de un schedule de 5.308 pasos, con batch size 16 (`bs16`) y semilla/run `s2`. El repo incluye un directorio `resume/` con la configuración exacta de entrenamiento, hashes del dataset y commit de git, lo que permite reproducir el experimento. No se documentan en la model card ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo RLHF/DPO en esta fase.

## Capacidades

- Generación de texto y razonamiento en inglés (y, por herencia del base, en los ocho idiomas oficiales de Llama 3.2).
- Ejecución de tareas de agente basadas en texto: el ajuste está orientado a ALFWorld, por lo que el modelo debería ser capaz de interpretar observaciones del entorno y emitir acciones válidas (ir a, coger, examinar, calentar, etc.).
- Razonamiento multi-paso dentro de un episodio de agente (planificación de secuencias de acciones para completar una tarea).
- Tool calling / function calling: heredado del base Llama 3.2 Instruct, aunque no se ha validado tras el ajuste.
- Capacidades multilingües: heredadas del base; no verificadas en este checkpoint.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación en aprendizaje por refuerzo para agentes: el checkpoint sirve para estudiar la curva de aprendizaje en el paso 2.000 frente a otros checkpoints del mismo schedule, comparando tasas de éxito en ALFWorld.
- Reproducción de experimentos: gracias al directorio `resume/` con configuración, hashes y commit, un investigador puede reanudar o replicar el entrenamiento desde este punto.
- Evaluación de olvido catastrófico: comparar el rendimiento en tareas generales (MMLU, GSM8K) del base frente a este checkpoint permite medir cuánto se degrada la capacidad general tras el ajuste en tareas de agente.
- Baseline para ajustes posteriores: usar este checkpoint como punto de partida para un fine-tune adicional sobre otro entorno de agente (p. ej., WebShop, ScienceWorld) y comparar con partir del base original.
- Estudio de dinámica de entrenamiento: analizar cómo evolucionan los pesos y las representaciones internas entre el paso 0 y el 2.000 en un schedule de 5.308 pasos.
- Docencia y divulgación: ejemplo concreto de cómo se publican checkpoints intermedios con metadatos de reproducibilidad en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de ALFWorld, MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 9-12 GB para contextos moderados.
- En cuantización de 8 bits: unos 4 GB de pesos; en 4 bits (GGUF Q4_K_M o AWQ): unos 2,5-3 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para bf16 con contexto largo; RTX 3090/4080/4070 Ti para cuantización 8/4 bits.
- Cabe en GPUs de consumo: sí, en RTX 3060 12 GB o superior con cuantización; en bf16 cabe en RTX 4090 (24 GB) con margen para contexto extendido.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF, no publicada), Ollama (requiere GGUF), transformers + accelerate.
- Latencia y throughput: no disponibles; al ser un modelo de 3B, en una RTX 4090 se esperan decenas de tokens por segundo en bf16, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.2000.5308) | 3,6 B | 128k | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k | llama3.2 | Hugging Face, ampliamente usado | Base del anterior; alineado para chat general |
| Qwen2.5-3B-Instruct | 3,1 B | 32k | Apache 2.0 | Hugging Face | Alternativa permisiva con buen rendimiento en código y matemáticas |
| Phi-3.5-mini-instruct | 3,8 B | 128k | MIT | Hugging Face | Alternativa permisiva con razonamiento fuerte en su tamaño |

La comparación directa de rendimiento no es posible porque este checkpoint no publica métricas. Frente al base, la diferencia esperable es una mejora en tareas de agente ALFWorld a costa de posible degradación en capacidades generales; frente a Qwen2.5-3B y Phi-3.5-mini, la licencia llama3.2 es más restrictiva que Apache 2.0 o MIT.

## Limitaciones y advertencias

- Checkpoint intermedio: no es un modelo final; corresponde al paso 2.000 de 5.308, por lo que su rendimiento puede ser subóptimo incluso para la tarea objetivo.
- Sin métricas publicadas: no hay evidencia empírica del rendimiento en ALFWorld ni en tareas generales.
- Riesgo de olvido catastrófico: el ajuste sobre tareas de agente puede degradar capacidades generales de conversación, código o matemáticas del base.
- Sesgos: hereda los sesgos del Llama 3.2 3B Instruct, no auditados en este checkpoint.
- Alucinación: al ser un modelo de 3B, la tasa de alucinación en tareas abiertas es mayor que en modelos de mayor tamaño; no se ha medido tras el ajuste.
- Idiomas: no se ha verificado el soporte multilingüe tras el ajuste; el entrenamiento en ALFWorld es en inglés.
- Licencia llama3.2: impone restricciones de uso comercial (cláusula de 700 millones de usuarios mensuales, requisitos de atribución "Built with Llama", restricciones de uso aceptable). Revisar antes de cualquier despliegue en producción.
- Sin cuantizaciones publicadas: no hay GGUF, AWQ ni GPTQ en el repo, lo que complica el despliegue en hardware de consumo sin conversión manual.
- Reproducibilidad dependiente del repo externo: la configuración exacta vive en `resume/` y en `github.com/patrickamadeus/imagined-experience`; si ese repositorio desaparece, la reproducibilidad se pierde.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.2000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- ALFWorld (benchmark): https://alfworld.github.io/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
