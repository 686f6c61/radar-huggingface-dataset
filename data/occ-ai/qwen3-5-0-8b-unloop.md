# occ-ai/Qwen3.5-0.8B-Unloop

## Resumen

Qwen3.5-0.8B-Unloop es un ajuste fino (fine-tune) del modelo Qwen3.5-0.8B de Alibaba Qwen, desarrollado por occ-ai (OCC AI) con el objetivo específico de eliminar bucles de razonamiento y reducir la verbosidad improductiva en la generación. El modelo parte de la arquitectura Qwen3.5 multimodal (pipeline image-text-to-text) con 873.438.784 parámetros y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El problema que aborda es concreto y medible: los modelos de razonamiento pequeños tienden a entrar en repeticiones de frases y a agotar el límite de tokens sin llegar a una respuesta útil. Según la model card, sobre 6.000 prompts del dataset Antidoom-mix seleccionados por inducir bucles, el fine-tune reduce las respuestas con bucle un 87,8 % y las respuestas que alcanzan el límite de tokens un 73,5 %. Además, emplea de media un 49,5 % menos de tokens de salida en siete benchmarks, elevando la puntuación media de 19,5 a 24,7.

Es relevante ahora porque demuestra que un ajuste con DPO dirigido a un fallo concreto (el bucle) puede mejorar simultáneamente eficiencia y calidad en modelos de menos de mil millones de parámetros, un rango donde el desperdicio de tokens degrada especialmente la experiencia en despliegues locales y de borde. La familia Unloop incluye además versiones de 2B, 4B y 9B, todas con variante GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado; cuantizaciones concretas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-0.8B, un transformer multimodal que acepta entrada de imagen y texto y produce texto, con modo de razonamiento (thinking) activable. El ajuste fino no altera la arquitectura base; se aplica sobre los pesos originales mediante optimización directa de preferencias (DPO).

La innovación metodológica es LoopScore, una métrica propia que cuenta frases repetidas e identifica el punto donde comienza el bucle, incluyendo repeticiones no contiguas (frases que reaparecen con otro texto entre medias). Con esa detección, el entrenamiento corta la respuesta en el inicio del bucle y aplica DPO para preferir una continuación que avance hacia la respuesta. La evaluación se realizó en BF16 con thinking activado, comparando el modelo base y el fine-tune con sus respectivos ajustes de muestreo recomendados. Según la model card, LoopScore detecta bucles en el 25,12 % de las respuestas del modelo base frente al 2,35 % del detector `find_inner_repetition` de LiquidAI (Antidoom), lo que justifica su uso como señal de entrenamiento más amplia. No se detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset de preferencias.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo thinking y etiquetas think.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Razonamiento eficiente en tokens: menor tendencia a bucles y a agotar el límite de tokens.
- Menor sensibilidad a los parámetros de muestreo que el modelo base; funciona sin presence penalty.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en local: el modelo cabe en GPUs de consumo y su reducción de bucles evita respuestas que se repiten o se cortan por límite de tokens, lo que mejora la experiencia en chatbots desplegados en portátiles o mini-PC.
- Razonamiento en dispositivos de borde: con menos de mil millones de parámetros y una variante GGUF, es adecuado para inferencia en CPU o GPU integrada donde el coste por token es crítico; el 49,5 % menos de tokens de salida se traduce directamente en menor latencia y consumo.
- Generación de resúmenes y respuestas cortas: al preferir continuaciones que llegan a la respuesta, reduce el relleno en tareas de extracción y síntesis donde la concisión importa.
- Procesamiento de documentos con imagen: al conservar la entrada multimodal de Qwen3.5, puede describir o extraer información de capturas y figuras en pipelines de digitalización.
- Evaluación y depuración de prompts: útil como referencia de un modelo que no entra en bucle, para comparar el comportamiento de otros modelos sobre los mismos prompts de Antidoom-mix.
- Prototipado rápido de agentes con presupuesto de tokens ajustado: el menor consumo de tokens de salida abarata las llamadas en cascada dentro de flujos multi-paso, aunque el soporte explícito de tool calling no está documentado.

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16, thinking activado, cada modelo con su muestreo recomendado):

| Metrica | Base | Unloop | Reduccion relativa |
|---|---|---|---|
| Respuestas con bucle (LoopScore) | 25,12 % | no disponible en el extracto | 87,8 % |
| Respuestas que alcanzan el limite de tokens | no disponible | no disponible | 73,5 % |
| Tokens de salida (media, 7 benchmarks) | referencia | -49,5 % | 49,5 % |
| Puntuacion media (7 benchmarks) | 19,5 | 24,7 | +5,2 puntos |

Los valores absolutos de las dos primeras filas no aparecen completos en la información disponible; solo se dispone de los porcentajes de reducción. No se detallan los siete benchmarks concretos ni los resultados individuales por prueba.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, alrededor de 3-4 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 1 GB de pesos; en 4 bits, alrededor de 0,5-0,6 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. En cuantización GGUF puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs dedicadas modernas e incluso en iGPU con cuantización agresiva.
- Opciones de despliegue: transformers (librería declarada), llama.cpp/Ollama y servidores compatibles con GGUF; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Unloop | 873 M | no disponible | Anti-bucle, razonamiento eficiente | Apache 2.0 | Hugging Face + GGUF |
| Qwen3.5-0.8B (base) | 873 M | no disponible | Modelo multimodal original | Apache 2.0 (heredada) | Hugging Face |
| Qwen3.5-2B-Unloop | no disponible | no disponible | Anti-bucle, misma familia | Apache 2.0 | Hugging Face + GGUF |
| Qwen3.5-4B-Unloop | no disponible | no disponible | Anti-bucle, misma familia | Apache 2.0 | Hugging Face + GGUF |

La comparación más directa es con el modelo base: mismo tamaño y licencia, pero el fine-tune reduce bucles un 87,8 % y usa un 49,5 % menos de tokens de salida con una puntuación media superior. Frente a las versiones mayores de la familia Unloop (2B, 4B, 9B), este modelo es la opción de menor huella de memoria, a costa de capacidad de razonamiento. No se dispone de datos de benchmarks frente a otros modelos de tamaño similar fuera de la familia.

## Limitaciones y advertencias

- El ajuste DPO se centró en bucles; puede haber degradado capacidades no evaluadas, ya que solo se reportan siete benchmarks agregados sin desglose.
- Riesgo de alucinación inherente a un modelo de 0,8B: la mejora en eficiencia de tokens no garantiza mayor veracidad factual.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingüe equiparable al del modelo base sin verificación.
- Longitud de contexto no especificada en la información disponible; conviene consultar la model card del Qwen3.5-0.8B base.
- El modo thinking y las etiquetas think requieren gestión explícita en el prompt; el comportamiento sin thinking no está evaluado en la model card.
- La evaluación se hizo con los ajustes de muestreo recomendados por cada modelo; usar otros parámetros puede alterar los resultados reportados.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio y las condiciones del modelo base.
- El repositorio tiene pocas descargas (440) y likes (9); es un fine-tune reciente con validación externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/occ-ai/Qwen3.5-0.8B-Unloop
- Version GGUF: https://huggingface.co/occ-ai/Qwen3.5-0.8B-Unloop-GGUF
- Coleccion Qwen3.5-Unloop: https://huggingface.co/collections/occ-ai/qwen35-unloop
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- GitHub de OCC AI: https://github.com/optimal-cognitive-core
- Dataset Antidoom-mix: https://huggingface.co/datasets/LiquidAI/antidoom-mix-v1.0
- Repositorio Antidoom (detector de LiquidAI): https://github.com/Liquid4All/antidoom
- Licencia: https://huggingface.co/occ-ai/Qwen3.5-0.8B-Unloop/blob/main/LICENSE
