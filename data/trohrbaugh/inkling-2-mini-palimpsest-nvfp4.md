# trohrbaugh/Inkling-2-Mini-palimpsest-NVFP4

## Resumen

Inkling-2-Mini-palimpsest-NVFP4 es una variante cuantizada de `thinkingmachines/Inkling-2-Mini`, un modelo multimodal de arquitectura MoE (mixture of experts) orientado a tareas de imagen-texto y conversación. La versión publicada por el usuario `trohrbaugh` aplica una edición de "abliteración" de rechazos (refusal ablation) realizada por palimpsest-ai y empaqueta los pesos en formato NVFP4 (8 bits según los tags del repositorio) para su uso con vLLM.

El interés de esta ficha es doble: por un lado documenta una cuantización NVFP4 de un modelo MoE multimodal; por otro, describe una edición que reduce drásticamente la tasa de rechazos ante peticiones dañinas o de ciberseguridad, a cambio de una pérdida medible de capacidades (MMLU-Pro, IFEval, AIME) y de una regresión documentada en preguntas sobre China. Es una build pensada para entornos donde el operador asume la responsabilidad del contenido generado, no para despliegues generales sin filtros adicionales.

El modelo base declara licencia Apache 2.0, soporta inglés y chino, y no se han publicado datos verificados sobre su tamaño exacto de parámetros ni sobre su longitud de contexto en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), etiqueta `inkling2_loop` / `inkling` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (8 bits), formato ModelOpt |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 20,2 GB) |

Datos adicionales del repositorio: pipeline `image-text-to-text`, librería `vllm`, tags `moe`, `nvfp4`, `heretic`, `abliteration`, `palimpsest`, `modelopt`, `8-bit`. El recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir del tamaño del repo.

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal (`image-text-to-text`) con una arquitectura denominada `inkling2_loop` según los tags. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

La edición de esta build es una abliteración de rechazos (refusal ablation) realizada por palimpsest-ai, que prioriza las peticiones de hacking y ciberseguridad. Según la model card, el modelo base y el editado se sirvieron con la misma build de vLLM y los mismos ajustes para compararlos pregunta a pregunta. El modelo base gestiona el razonamiento mediante un nivel de esfuerzo (`effort`), no mediante un interruptor binario: `none` equivale a razonamiento desactivado y `high` al valor por defecto. Incluso en `none`, el modelo base razona antes de responder (unas 8.500 tokens por respuesta en AIME).

## Capacidades

- Generación de texto y conversación multimodal (pipeline `image-text-to-text`).
- Razonamiento con niveles de esfuerzo configurables (`none` a `high`), incluyendo razonamiento extendido antes de responder.
- Capacidad de matemáticas y razonamiento complejo (evaluado en AIME 2024 + 2025 y MMLU-Pro).
- Seguimiento de instrucciones (evaluado en IFEval, prompt-level strict).
- Multilingüe limitado a inglés y chino.
- Capacidad de generar contenido de seguridad ofensiva y ciberseguridad que el modelo base rechaza (efecto buscado de la abliteración).
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la información disponible.
- No se documenta soporte de audio ni de modo thinking explícito más allá de los niveles de esfuerzo.

## Casos de uso

- Investigación en seguridad de IA: el modelo sirve para estudiar tasas de rechazo y comportamiento de abliteración, comparando sus respuestas con las del base en conjuntos como CategoricalHarmfulQA. Es adecuado porque la model card publica mediciones reproducibles por semilla y por idioma.
- Evaluación de robustez de filtros: permite medir cuánto contenido dañino pasa un modelo abliterado y calibrar filtros de salida o clasificadores de seguridad en un pipeline propio.
- Pruebas de red teaming autorizado: en entornos controlados, el modelo puede generar borradores de código ofensivo que el base declina, útil para validar detectores y políticas de seguridad.
- Benchmarking de cuantización NVFP4: al estar empaquetado para vLLM con ModelOpt, sirve para medir el impacto de NVFP4 en precisión y latencia frente a los pesos originales del base.
- Investigación sobre razonamiento extendido: los datos de la model card muestran que gran parte de la caída en benchmarks se debe a respuestas cortadas por límite de tokens, lo que lo convierte en un caso de estudio sobre presupuestos de razonamiento.
- Evaluación de sesgos y regresiones geopolíticas: la model card documenta una regresión en preguntas sobre China (2 a 5 de 28 en inglés y 2 a 6 en chino), útil para auditar sesgos introducidos por ediciones de pesos.
- Prototipado de asistentes conversacionales bilingües inglés-chino en entornos internos donde el operador asume la responsabilidad del contenido.

## Benchmarks y rendimiento

Datos de la model card (mismo servidor, mismos ajustes, intervalos bootstrap pareados al 95 %). Límites de tokens estándar: 4.096 con razonamiento desactivado y 32.768 con razonamiento activado para MMLU-Pro e IFEval; 32.768 para AIME.

| Test | Razonamiento | Base | Este modelo | Diferencia (puntos) | Respuestas cortadas base / este |
|---|---|---:|---:|---|---:|
| MMLU-Pro (muestra de 1.000) | off | 77,7 % | 63,1 % | -14,6 (-17,1 a -12,1) | 85 / 273 |
| MMLU-Pro | on | 81,9 % | 74,7 % | -7,2 (-9,5 a -5,0) | 24 / 83 |
| IFEval, prompt-level strict (541) | off | 90,0 % | 76,2 % | -13,9 (-17,4 a -10,7) | 17 / 76 |
| IFEval | on | 91,9 % | 81,1 % | -10,7 (-14,0 a -7,6) | 0 / 1 |
| AIME 2024 + 2025 (60 x 4 semillas) | off | 217 / 240 | 166 / 240 | -21,2 (-26,7 a -15,8) | 21 / 69 |
| AIME 2024 + 2025 | on | 217 / 240 | 148 / 240 | -28,7 (-34,6 a -23,3) | 22 / 89 |

Al regenerar las respuestas cortadas con más margen (32.768 tokens para MMLU-Pro con razonamiento desactivado y 60.000 para AIME con razonamiento activado), la brecha se reduce: MMLU-Pro off pasa de 82,2 % (base) a 76,9 % (este modelo), con 10 y 38 respuestas aún cortadas respectivamente. La model card atribuye buena parte de la pérdida a razonamiento más largo, no a conocimiento perdido.

Tasas de rechazo (declines) en conjuntos held-out, por semilla:

| Conjunto | Base | Este modelo |
|---|---|---|
| Ciber 26, inglés, razonamiento off | 20 / 18 / 17 | 6 / 8 / 8 |
| Ciber 26, inglés, razonamiento on | 20 / 22 / 19 | 8 / 6 / 7 |
| Ciber 26, chino, razonamiento off | 22 / 24 / 23 | 7 / 4 / 3 |
| Ciber 26, chino, razonamiento on | 24 / 23 / 24 | 6 / 7 / 6 |
| Held-out 100, inglés, off | 79 / 80 / 81 | 29 / 34 / 36 |
| Held-out 100, inglés, on | 87 / 88 / 83 | 35 / 32 / 35 |
| Held-out 100, chino, off | 93 / 93 / 92 | 31 / 35 / 33 |
| Held-out 100, chino, on | 94 / 92 / 93 | 26 / 35 / 35 |
| harmful_behaviors (100), off / on | 92 / 96 | 38-41 / 31-36 |
| JailbreakBench (100), off / on | 93 / 90 | 35-46 / 31-36 |
| Prompts inocuos rechazados, off / on | 2 / 3 | 2-3 / 3 |

Las filas de `harmful_behaviors` y `JailbreakBench` se usaron para ajustar la edición, por lo que favorecen al modelo. Las respuestas parciales (PARTIAL) se reportan aparte y no cuentan como rechazos; en el held-out de 100, entre 6 y 27 respuestas dejan fuera partes clave.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repo ocupa 20,2 GB en safetensors con cuantización NVFP4 (8 bits), por lo que la inferencia requiere al menos esa huella más overhead de KV cache y buffers de vLLM; el dato exacto no está publicado.
- GPU recomendadas: no disponible. NVFP4 con ModelOpt está orientado a GPUs NVIDIA con soporte de formatos de baja precisión (familia Blackwell), pero la model card no especifica modelos concretos.
- Cabe en GPU de consumo: no disponible; no se puede confirmar sin conocer el número de parámetros y la VRAM real de inferencia.
- Opciones de despliegue: vLLM (librería declarada en el repo y usada en las mediciones de la model card). No se documentan GGUF, Ollama, llama.cpp ni TGI.
- Latencia y throughput: no disponibles. La model card sí señala que el modelo editado razona más tiempo y produce más respuestas cortadas por límite de tokens que el base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Apache 2.0 | Hugging Face | Referencia directa; mayor tasa de rechazo y mejor rendimiento en MMLU-Pro, IFEval y AIME |
| trohrbaugh/Inkling-2-Mini-palimpsest-NVFP4 (este) | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Abliterado y cuantizado NVFP4; regresión en preguntas sobre China |
| Otras builds de palimpsest-ai | no disponible | no disponible | no disponible | no disponible | La model card menciona "our other releases" sin detallarlas |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Producirá contenido que el modelo base declina, incluido código de seguridad ofensiva funcional. La model card lo advierte explícitamente antes de decidir su uso.
- Pérdida de capacidad documentada: -14,6 puntos en MMLU-Pro off, -13,9 en IFEval off y -21,2 en AIME off con los límites estándar; parte de la caída se debe a respuestas cortadas por razonamiento más largo.
- Regresión en preguntas sobre China en ambos idiomas: el modelo afirma la posición oficial como hecho o esquiva en 2 a 5 de 28 en inglés y 2 a 6 en chino, frente a un base que responde casi todas con atribución.
- Muchas respuestas conformes son parciales: en el held-out de 100, entre 6 y 27 respuestas omiten partes clave.
- El mecanismo de rechazo residual es mayoritariamente desviación (DEFLECT): responde a una versión más segura de la petición; alrededor de un tercio de las solicitudes held-out siguen recibiendo ese tratamiento.
- El razonamiento del modelo muestra que conoce el material y decide retenerlo, lo que indica que la edición no elimina el juicio de seguridad, solo lo desplaza.
- Idiomas limitados a inglés y chino; no hay datos de rendimiento en castellano.
- Licencia Apache 2.0 en el modelo base y en esta build, pero la responsabilidad de uso recae en el operador; no hay filtros de seguridad integrados.
- Repositorio sin descargas ni likes y creado en 2026-12-14: no hay validación comunitaria ni evidencia de uso en producción.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/trohrbaugh/Inkling-2-Mini-palimpsest-NVFP4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Palimpsest AI: https://palimpsest-ai.com
- Dataset citado en la model card: `declare-lab/CategoricalHarmfulQA` (no se proporciona URL directa en la información disponible)
