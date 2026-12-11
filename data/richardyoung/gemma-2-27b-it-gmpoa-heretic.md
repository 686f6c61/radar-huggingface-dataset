# richardyoung/gemma-2-27b-it-GMPOA-heretic

## Resumen

`richardyoung/gemma-2-27b-it-GMPOA-heretic` es un fine-tune del modelo `google/gemma-2-27b-it` publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "heretic" o "abliterated": una modificación de los pesos orientada a reducir los mecanismos de rechazo y censura del modelo original, de modo que responda a peticiones que el Gemma-2-27b-it base tiende a declinar. El nombre "GMPOA" no está documentado en la información disponible.

El modelo conserva la arquitectura y el tamaño del Gemma-2-27b-it original: un transformer decoder-only de 27.227.128.320 parámetros (unos 27,2 mil millones), con los pesos distribuidos en safetensors y un repositorio de 54,5 GB. Al derivar del modelo instruct de Google, hereda su ventana de contexto y sus capacidades conversacionales, si bien las modificaciones "heretic" suelen aplicarse sobre las capas de atención y MLP para alterar la dirección de rechazo sin reentrenar el modelo desde cero.

Su relevancia es acotada: se publicó en noviembre de 2026, acumula 2 descargas y 0 likes, y el acceso está restringido (gated), por lo que requiere aceptar condiciones en Hugging Face. Es un modelo de nicho, útil para investigación sobre alineación, edición de pesos y comportamiento de rechazo, no para despliegues de producción convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), derivada de google/gemma-2-27b-it |
| Parametros totales | 27.227.128.320 (27,2 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el Gemma-2-27b-it base soporta 8.192 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser safetensors, admite cuantizacion posterior a GGUF/AWQ/GPTQ por herramientas externas |
| Idiomas soportados | No disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 54,5 GB |
| Libreria | transformers |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 2: un transformer decoder-only con atención multi-cabeza con consultas agrupadas (GQA), normalización RMSNorm, activaciones GeGLU y atención alternada entre local y global (sliding window attention intercalada con atención global completa) para gestionar contextos largos con coste computacional contenido. El modelo base Gemma-2-27b-it fue entrenado por Google con datos mayoritariamente en inglés y posteriormente ajustado con instrucciones y RLHF.

Sobre esa base, este repositorio aplica una modificación de tipo "heretic"/"abliterated". La información disponible no detalla el procedimiento exacto ni el dataset empleado; en la práctica, estas técnicas suelen consistir en identificar la dirección de activación asociada al rechazo (refusal direction) y proyectarla fuera de los pesos de atención o MLP, sin reentrenamiento supervisado completo. No se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo DPO o RLHF adicional.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del Gemma-2-27b-it instruct.
- Razonamiento y respuesta a instrucciones en formato chat.
- Generación de código y matemáticas a nivel del modelo base (no verificado para este fine-tune).
- Respuestas a peticiones que el modelo base rechazaría, por la modificación "heretic"/"abliterated".
- Soporte de tool calling / function calling: no documentado para este fine-tune.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar cómo varía la tasa de rechazo respecto al Gemma-2-27b-it original, sirviendo como contraste en experimentos de interpretabilidad y edición de pesos.
- Evaluación de robustez de filtros de seguridad: útil para probar sistemas de moderación y clasificadores de contenido frente a un modelo con rechazo atenuado.
- Generación creativa sin restricciones temáticas: escritura de ficción, guiones o narrativa que el modelo base podría declinar, en entornos controlados de autoría.
- Red teaming interno: empleo en ejercicios de seguridad ofensiva para identificar vectores de abuso y endurecer defensas en despliegues propios.
- Análisis comparativo de fine-tunes: comparar respuestas y calidad frente al Gemma-2-27b-it base en tareas de benchmark, midiendo la degradación introducida por la edición.
- Prototipado de asistentes conversacionales de dominio específico: punto de partida para ajustes posteriores en nichos donde el modelo base resulta demasiado restrictivo, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 54,5 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda 80 GB o más.
- VRAM estimada en cuantización 8-bit: en torno a 27-30 GB; en 4-bit, en torno a 14-16 GB (estimaciones según tamaño de parámetros, no verificadas para este repositorio).
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; en consumer, RTX 4090 (24 GB) solo con cuantización 4-bit agresiva y contexto reducido.
- Cabe en consumer GPU: únicamente con cuantización 4-bit (RTX 4090, RTX 3090) y ventana de contexto limitada; en fp16 no cabe en GPUs de consumo.
- Opciones de despliegue: transformers, text-generation-inference (tag presente), vLLM, llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| richardyoung/gemma-2-27b-it-GMPOA-heretic | 27,2 B | No disponible | gemma | Gated | Fine-tune heretic, 2 descargas |
| google/gemma-2-27b-it | 27,2 B | 8.192 tokens | gemma | Gated | Modelo base instruct oficial |
| google/gemma-2-9b-it | 9,2 B | 8.192 tokens | gemma | Gated | Versión menor de la misma familia |
| Mistral-7B-Instruct (referencia de tamaño inferior) | 7,2 B | 32.768 tokens | Apache 2.0 | Abierto | Alternativa abierta de menor tamaño |

La comparación de rendimiento con benchmarks no está disponible para este fine-tune.

## Limitaciones y advertencias

- La modificación "heretic"/"abliterated" reduce los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, ofensivo o ilegal; no debe desplegarse sin moderación externa.
- Riesgo elevado de alucinación, como en cualquier modelo de 27 B sin verificación factual.
- La calidad puede degradarse respecto al Gemma-2-27b-it original en tareas que dependen de la alineación (instrucciones, seguridad, coherencia).
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que imponen restricciones de uso y obligaciones de atribución; verificar compatibilidad antes de producción.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado en pipelines.
- Idiomas soportados no documentados; probable herencia del inglés dominante del modelo base.
- Contexto máximo no confirmado para este repositorio; asumir el del modelo base (8.192 tokens) salvo verificación.
- Sin métricas publicadas, sin validación de la comunidad (0 likes, 2 descargas) y sin documentación del proceso de edición: trazabilidad y reproducibilidad limitadas.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/gemma-2-27b-it-GMPOA-heretic
- Modelo base: https://huggingface.co/google/gemma-2-27b-it
- Paper de Gemma 2: https://arxiv.org/abs/2408.00118 (referencia de la familia; no listado en los tags del repositorio)
- Repositorio de transformers: https://github.com/huggingface/transformers
- Text Generation Inference: https://github.com/huggingface/text-generation-inference
