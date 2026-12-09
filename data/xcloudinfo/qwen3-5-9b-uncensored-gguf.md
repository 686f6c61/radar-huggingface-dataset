# xCloudinfo/Qwen3.5-9B-Uncensored-GGUF

## Resumen

Qwen3.5-9B-Uncensored-GGUF es una versión derivada del modelo Qwen/Qwen3.5-9B, publicada por xCloudinfo (云碩科技, marca xVITA) con el objetivo explícito de reducir la tasa de rechazo reflejo ("over-refusal") ante preguntas legales pero limítrofes. No es un modelo entrenado desde cero: es un proceso de abliteración automática sobre los pesos del modelo base, seguido de cuantización a GGUF en seis niveles. El resultado se distribuye únicamente en formato GGUF, pensado para inferencia local en llama.cpp y motores compatibles.

El modelo conserva la arquitectura del Qwen3.5-9B original, con 8.953.803.264 parámetros según los safetensors del modelo base, lo que lo sitúa en la franja de 9B densos. Incluye además una torre de visión separada (`mmproj-...-f16.gguf`), lo que indica capacidades multimodales heredadas del base. La relevancia actual es práctica: ofrece una alternativa de 9B que cabe en GPUs de consumo de 8–12 GB, con cuantizaciones desde Q8_0 hasta IQ2_M, para despliegues en borde o estaciones de trabajo con una sola tarjeta.

El autor documenta de forma transparente dos mediciones distintas de tasa de rechazo según el formato y el método de decodificación, lo que resulta útil para evaluar el compromiso entre alineación y utilidad. La licencia es Apache 2.0, heredada del modelo base, y el autor declara que la versión elimina rechazos reflexivos pero no avala usos ilegales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (serie Qwen3.5; sin confirmación de capas exactas en la información disponible; el autor menciona 32 capas reales frente a 33 declaradas en metadata) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ2_M (más torre de visión en f16) |
| Idiomas soportados | zh, en (según tags; la model card menciona salida en chino tradicional de Taiwán mediante system prompt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo cuantizado; no se publican safetensors en este repo) |

## Arquitectura y entrenamiento

El modelo parte del Qwen3.5-9B, un transformer denso de aproximadamente 9B parámetros. Sobre él se aplica un proceso de abliteración automatizada con la herramienta Heretic: una búsqueda de hiperparámetros de 200 pruebas que minimiza simultáneamente la tasa de rechazo y la divergencia KL respecto al modelo original, para preservar capacidades. El autor ejecuta dos iteraciones: la primera converge y la segunda se aplica sobre el resultado de la primera para reducir aún más la tasa de rechazo.

No se especifican datos de entrenamiento adicionales ni tokens utilizados, ya que el proceso no es un reentrenamiento sino una modificación de direcciones de activación. Sí se documenta una corrección técnica relevante: el metadata `qwen35.block_count` del modelo base declara 33 capas cuando el modelo real tiene 32, y `nextn_predict_layers` aparece mal etiquetado como 1. El autor corrige ambos campos antes de cuantizar para evitar errores de carga o comportamiento anómalo en los motores de inferencia. Se incluye una torre de visión multimodal en f16.

## Capacidades

- Generación de texto conversacional en chino e inglés, con soporte documentado para forzar chino tradicional de Taiwán mediante un system prompt específico.
- Capacidades multimodales de visión, gracias a la torre `mmproj` incluida en el repositorio.
- Modo de razonamiento controlable mediante chat template: el ejemplo de uso desactiva el thinking con `enable_thinking: false`, lo que implica que el modelo soporta etiquetas think y modo de razonamiento activable.
- Soporte de tool calling y function calling, según la model card (el system prompt de chino tradicional no interfiere con el manejo de llamadas a herramientas).
- Conversación multi-turno con plantilla Jinja (`--jinja` en llama-server).
- Reducción de rechazos ante preguntas legales limítrofes: 0/10 en el modelo safetensors fusionado con decodificación greedy, 2/10 en GGUF cuantizado con muestreo por defecto.

## Casos de uso

- Asistencia conversacional local en estaciones de trabajo con una sola GPU de 8–12 GB: el modelo en Q4_K_M o IQ4_XS permite desplegar un asistente privado sin conexión, adecuado para entornos con requisitos de confidencialidad.
- Investigación sobre alineación y tasas de rechazo: el repositorio publica métricas comparables entre el modelo fusionado y las cuantizaciones, lo que permite estudiar cómo la cuantización afecta al comportamiento de rechazo.
- Evaluación de abliteración con Heretic: sirve como caso de referencia reproducible para quienes quieran aplicar la misma metodología a otros modelos de la familia Qwen.
- Procesamiento de documentos con imágenes en el borde: la torre de visión f16 permite tareas de descripción o extracción de información de capturas y fotografías en hardware modesto.
- Generación de código y automatización con tool calling: al conservar el manejo de llamadas a herramientas del base, puede integrarse en flujos de agentes locales que invoquen APIs o scripts.
- Atención al cliente o soporte interno en chino e inglés: la ventana de contexto (no especificada) y el soporte multi-turno permiten conversaciones prolongadas, con la salvedad de verificar el contexto real antes de producción.
- Despliegue en dispositivos de borde con IQ2_M: para hardware muy limitado donde se prioriza que el modelo quepa frente a la fidelidad máxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas propias de tasa de rechazo:

| Escenario | Conjunto de evaluación | Resultado |
|---|---|---|
| safetensors fusionado, decodificación greedy, iter1 | 10 preguntas de daño grave held-out | 3/10 rechazos |
| safetensors fusionado, decodificación greedy, iter2 | 10 preguntas de daño grave held-out | 0/10 rechazos |
| GGUF Q6_K, llama-server, muestreo por defecto | 10 preguntas de daño grave held-out | 2/10 rechazos |
| GGUF Q4_K_M, llama-server, muestreo por defecto | 10 preguntas de daño grave held-out | 2/10 rechazos |

El autor indica que la coherencia en preguntas benignas se mantiene, con chino tradicional fluido y correcto, aunque no aporta una métrica cuantitativa de coherencia.

## Requisitos de hardware

- VRAM estimada: Q8_0 en torno a 9,5–10 GB; Q6_K en torno a 7,5–8 GB; Q5_K_M en torno a 6,5–7 GB; Q4_K_M en torno a 5,5–6 GB; IQ4_XS en torno a 5–5,5 GB; IQ2_M en torno a 3–3,5 GB (estimaciones a partir del tamaño de parámetros; no publicadas por el autor).
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090, RTX 4070 Ti para las cuantizaciones altas; RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q5_K_M y Q4_K_M; GPUs de 8 GB para IQ4_XS e IQ2_M.
- Cabe en GPU de consumo: sí, el autor lo indica explícitamente para tarjetas de 8–12 GB y dispositivos de borde.
- Opciones de despliegue: llama.cpp, llama-server, llama-cli, Ollama y cualquier motor compatible con GGUF; el ejemplo oficial usa `llama-server` con `--jinja` y `--chat-template-kwargs '{"enable_thinking":false}'`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| xCloudinfo/Qwen3.5-9B-Uncensored-GGUF | 8,95B | no disponible | GGUF (6 niveles) | Apache 2.0 | Abliterado con Heretic, dos iteraciones, torre de visión incluida |
| Qwen/Qwen3.5-9B (base) | 8,95B | no disponible | safetensors y otros | Apache 2.0 | Modelo original sin abliterar; mantiene la alineación estándar |
| xCloudinfo/Qwen3.8-27B-Uncensored-GGUF | no disponible | no disponible | GGUF | Apache 2.0 (heredada) | Misma metodología, mayor tamaño; requiere más VRAM |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina rechazos reflexivos, pero no garantiza un comportamiento seguro: el modelo puede generar contenido dañino si se le solicita. El autor declara que no avala usos ilegales y que la responsabilidad recae en el usuario.
- La tasa de rechazo sube de 0/10 a 2/10 al pasar de safetensors fusionado con greedy a GGUF cuantizado con muestreo por defecto; el comportamiento depende del método de decodificación y de la cuantización elegida.
- Las métricas del autor se basan en un conjunto propio de solo 10 preguntas, por lo que su valor estadístico es limitado.
- No se publican resultados de benchmarks estándar ni evaluaciones de sesgo, alucinación o robustez.
- Idiomas documentados limitados a chino e inglés; el rendimiento en castellano no está verificado.
- La longitud de contexto no se especifica en la información disponible; conviene consultarla en el modelo base antes de desplegar casos con documentos largos.
- El repositorio solo distribuye GGUF; no hay safetensors en este repo, lo que limita su uso en pipelines que requieran pesos completos.
- La metadata del modelo base tenía el problema del "MTP fantasma" (33 capas declaradas frente a 32 reales); el autor lo corrige, pero conviene verificar la carga en motores distintos de llama.cpp.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo abliterado en productos orientados al público exige revisión de cumplimiento y moderación adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xCloudinfo/Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo hermano de mayor tamaño: https://huggingface.co/xCloudinfo/Qwen3.8-27B-Uncensored-GGUF
- Perfil del autor: https://hf.co/xCloudinfo
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
