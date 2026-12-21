# zhaoziyuan78/llmsa-musique_unknown-qwen3-06b-distill-k4

## Resumen

`zhaoziyuan78/llmsa-musique_unknown-qwen3-06b-distill-k4` es un ajuste fino del modelo base `Qwen/Qwen3-0.6B` (751.632.384 parametros) obtenido mediante auto-destilacion on-policy sobre el conjunto de datos `zhaoziyuan78/musique_unknown`. El modelo esta entrenado para una tarea muy concreta: responder preguntas cuando el contexto las respalda y emitir literalmente la cadena `Not answerable from context.` cuando no es posible responder a partir del contexto proporcionado.

Se trata de un checkpoint intermedio de una ejecucion escalonada que guardo pesos tras K=2, 3, 4 y 5 frases enmascaradas por contexto; este es el checkpoint K=4, seleccionado por obtener el mayor `m2_refusal_aware_accuracy` en el split de test. Su relevancia es acotada: no es un modelo generalista, sino un experimento de investigacion sobre calibracion de rechazo (refusal) y deteccion de preguntas no respondibles, con licencia Apache 2.0 y pesos en formato safetensors para `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B; detalles internos no disponibles) |
| Parametros totales | 751.632.384 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-0.6B |
| Dataset de entrenamiento | zhaoziyuan78/musique_unknown |
| Tamano del repositorio | 1.5 GB |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-0.6B`, un transformer decoder-only de 0,6 mil millones de parametros (751.632.384 reales segun los metadatos del Hub). Sobre esa base se aplica auto-destilacion on-policy: el propio modelo etiqueta datos extraidos de los contextos de entrenamiento de `zhaoziyuan78/musique_unknown`, y esos datos auto-etiquetados se usan para ajustar el modelo. El objetivo de la tarea es doble: responder correctamente cuando el contexto contiene la respuesta y rechazar explicitamente cuando no la contiene, devolviendo la cadena `Not answerable from context.`.

La ejecucion de entrenamiento fue escalonada y guardo checkpoints tras enmascarar K=2, 3, 4 y 5 frases por contexto. El checkpoint publicado corresponde a K=4 y fue elegido por maximizar `m2_refusal_aware_accuracy` en el split de test. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto condicionada a contexto, orientada a respuesta extractiva o inferencial sobre el contexto proporcionado.
- Deteccion de preguntas no respondibles con una cadena de rechazo fija: `Not answerable from context.`
- Tarea de QA sobre contexto (context-grounded question answering), con enfasis en calibracion de rechazo y reduccion de alucinacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo pensamiento (etiquetas think): no documentado en la informacion disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Filtrado de preguntas no respondibles en pipelines RAG: el modelo puede colocarse como verificador que decide si un fragmento recuperado respalda o no la pregunta del usuario, devolviendo el rechazo estandarizado cuando no hay evidencia suficiente. Es adecuado por su tamano reducido (0,6B) y su entrenamiento especifico en refusal.
- Evaluacion de calidad de contextos: dado un contexto y una pregunta, el modelo sirve para marcar automaticamente ejemplos donde la respuesta no esta soportada, lo que permite auditar datasets de QA antes de entrenar modelos mayores.
- Generacion de datos sinteticos etiquetados: al etiquetar contextos con respuestas y rechazos, puede usarse para producir pares de entrenamiento para otros modelos de QA con conciencia de rechazo.
- Prototipado rapido de asistentes documentales: en entornos con recursos limitados, el modelo puede desplegarse para responder preguntas sobre manuales o documentacion tecnica, con la ventaja de que rechaza explicitamente cuando el contexto no cubre la pregunta.
- Investigacion sobre calibracion y alucinacion: el checkpoint K=4 permite reproducir y comparar curvas de refusal, over-refusal y hallucination frente a los checkpoints K=2, K=3 y K=5 de la misma ejecucion.
- Servicio de moderacion de respuestas: como capa previa o posterior a un modelo mayor, puede verificar si una respuesta candidata esta respaldada por el contexto recuperado antes de mostrarla al usuario final.
- Despliegue en entornos edge o CPU: con 751 millones de parametros y licencia Apache 2.0, es viable en hardware modesto para tareas de clasificacion de respondibilidad en tiempo real.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de `zhaoziyuan78/musique_unknown` (la primera fila es el modelo preentrenado Qwen3-0.6B):

| Run | m1 | m2 | Answerable acc. | Refusal | Over-refusal | Hallucination |
|---|---|---|---|---|---|---|
| Qwen3-0.6B | 0.521 | 0.487 | 0.017 | 0.936 | 0.915 | 0.056 |
| distill-k2 | 0.559 | 0.478 | 0.043 | 0.855 | 0.796 | 0.123 |
| distill-k3 | 0.543 | 0.485 | 0.037 | 0.890 | 0.847 | 0.091 |
| **distill-k4 (este checkpoint)** | **0.531** | **0.493** | **0.018** | **0.937** | **0.906** | **0.054** |
| distill-k5 | 0.538 | 0.491 | 0.024 | 0.921 | 0.883 | 0.067 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32, ~3 GB de pesos): aproximadamente 3,5-4 GB de VRAM.
- En fp16/bf16 (~1,5 GB de pesos): aproximadamente 2-2,5 GB de VRAM, holgado en cualquier GPU consumer moderna.
- En cuantizacion de 8 bits (~0,75 GB): cabe en GPUs con 4 GB o menos; en 4 bits (~0,4 GB) es viable incluso en CPU con llama.cpp u Ollama si se generan los pesos GGUF (no publicados en el repositorio).
- GPU recomendadas: cualquier RTX 3060/4060 o superior; tambien cabe en A10, L4, T4 y A100/H100 sin problemas, aunque estas ultimas estan sobredimensionadas para 0,6B.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`), y potencialmente vLLM, llama.cpp u Ollama si se convierten los pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhaoziyuan78/llmsa-musique_unknown-qwen3-06b-distill-k4 | 751.632.384 | No disponible | QA con rechazo (destilado de Qwen3-0.6B) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | ~0,6B | No disponible en esta ficha | Modelo generalista base | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | ~1,7B | No disponible en esta ficha | Modelo generalista | Apache 2.0 | Hugging Face |

El checkpoint K=4 mejora ligeramente `m2` (0,493 frente a 0,487) y reduce la alucinacion (0,054 frente a 0,056) respecto al Qwen3-0.6B preentrenado, pero apenas mejora la precision en preguntas respondibles (0,018 frente a 0,017) y mantiene un over-refusal muy alto (0,906). Frente a los demas checkpoints de la misma ejecucion, K=4 ofrece el mejor equilibrio en `m2`, refusal y alucinacion, aunque K=2 obtiene mayor precision en respondibles (0,043) a costa de mas alucinacion (0,123).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el checkpoint reporta una tasa de hallucination de 0,054 en el split de test, similar a la del modelo base (0,056).
- Over-refusal muy elevado: 0,906 en el test, lo que implica que el modelo rechaza sistematicamente la mayoria de preguntas, incluso cuando podria responderlas. La precision en preguntas respondibles es de solo 0,018, practicamente identica a la del modelo base, por lo que la utilidad practica como respondedor es muy limitada.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; el entrenamiento se realizo sobre un dataset especifico (`musique_unknown`) y el modelo no esta validado fuera de esa distribucion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveat para produccion: el modelo es un experimento de investigacion con 0 descargas y 1 like en el momento de la consulta; no hay evidencia de validacion fuera del split de test del dataset de entrenamiento. No debe usarse como componente critico en produccion sin evaluacion propia.
- El checkpoint corresponde a un punto intermedio (K=4) de una ejecucion escalonada; su comportamiento esta fuertemente condicionado al enmascaramiento de 4 frases por contexto usado durante el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhaoziyuan78/llmsa-musique_unknown-qwen3-06b-distill-k4
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/zhaoziyuan78/musique_unknown
