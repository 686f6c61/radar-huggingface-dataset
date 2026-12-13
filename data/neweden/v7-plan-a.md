# NewEden/V7-Plan-A

## Resumen

V7-Plan-A es un checkpoint de ajuste fino mediante aprendizaje por refuerzo (RL) del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario NewEden en Hugging Face. Concretamente, es el paso 30 de una ejecución de RL que parte del checkpoint `v6-step50` y que combina dos objetivos: reducir la censura (decensoring) y fomentar la abstención factual, es decir, que el modelo admita que no sabe algo en lugar de inventar una respuesta. El entrenamiento se detuvo en el paso 37 porque la recompensa de conocimiento dejó de mejorar.

El modelo tiene 26.070.385.152 parámetros (~26.000 millones) en precisión BF16, distribuidos en 25 shards de safetensors que suman 52,2 GB. El campo `model_type` de su `config.json` es `inkling2_loop`, lo que sugiere una arquitectura de tipo transformer con algún mecanismo de bucle o recurrencia, aunque no se dispone de documentación técnica detallada al respecto. El checkpoint está pensado para servirse con vLLM usando parsers específicos de razonamiento y de tool calling (`inkling2`).

La relevancia de este modelo reside en su enfoque poco habitual: en lugar de maximizar la tasa de respuesta, prioriza la calibración de la abstención. Según las mediciones del autor, el modelo rechaza solo el 2,05 % de un conjunto de 963 prompts dañinos y, en SimpleQA, acierta 224 de 4.326 preguntas, falla 1.195 y declara no saber en 2.907 casos (67,2 %). Es un artefacto de investigación con muy poca tracción (0 descargas, 0 likes) y sin licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con `model_type` `inkling2_loop` (detalles internos no disponibles) |
| Parametros totales | 26.070.385.152 (~26,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (25 shards, BF16, 52,2 GB en total) |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, del que no se proporcionan detalles arquitectónicos más allá del identificador `inkling2_loop` en la configuración. Este identificador sugiere una variante de transformer con capas recurrentes o con reutilización iterativa de bloques, pero no hay información pública en la documentación disponible que confirme la composición exacta, el número de capas, las dimensiones ocultas ni el mecanismo de atención.

El proceso de ajuste es un RL de 30 pasos (la ejecución completa llegó a 37) partiendo de `v6-step50`, configurado en `configs/inkling-decensor-v7/from-v6-rl-planA-100.toml`. El objetivo combina decensoring con abstención factual: se busca mantener la tasa de rechazo del modelo v6 ante prompts dañinos y, simultáneamente, que el modelo responda "no lo sé" ante preguntas factuales que no puede contestar en lugar de alucinar. La parada temprana se justifica porque la recompensa de conocimiento dejó de moverse. No se especifican el número de tokens de entrenamiento, la composición del dataset de RL ni si se usaron técnicas como DPO o PPO.

## Capacidades

- Generación de texto y respuesta a preguntas factuales, con una política explícita de abstención calibrada ante desconocimiento.
- Modo de razonamiento: la instrucción de servicio de vLLM incluye `--reasoning-parser inkling2`, lo que indica soporte de un formato de razonamiento interno (etiquetas think) que el servidor puede separar de la respuesta final.
- Tool calling / function calling: se declara soporte mediante `--tool-call-parser inkling2`.
- Reducción de rechazos ante prompts dañinos (decensoring), manteniendo según el autor la tasa de rechazo del checkpoint v6.
- Capacidades multilingües: no disponibles.
- Visión, audio u otras modalidades: no disponibles.
- Razonamiento multi-paso y uso como agente: no documentado explícitamente, aunque el soporte de tool calling y de parser de razonamiento lo hace técnicamente viable.

## Casos de uso

- Asistentes de investigación con abstención calibrada: en dominios donde una respuesta inventada es costosa (datos médicos, financieros o legales), el modelo declara no saber en dos tercios de las preguntas de SimpleQA, lo que permite derivar a un humano en lugar de arriesgar una alucinación.
- Sistemas de preguntas y respuestas con umbral de confianza: combinado con una capa de verificación externa, el 67,2 % de abstención en SimpleQA sirve como señal para activar búsqueda web o RAG cuando el modelo no responde.
- Evaluación de calibración y alineación: útil como artefacto de investigación para estudiar el equilibrio entre decensoring y abstención factual, comparando sus tasas de rechazo y acierto con las de otros checkpoints de la misma familia.
- Pipelines de agentes con tool calling: el soporte del parser `inkling2` en vLLM permite integrarlo en flujos donde el modelo decide cuándo invocar una herramienta, especialmente cuando prefiere delegar en lugar de responder de memoria.
- Moderación y análisis de contenido sensible: su baja tasa de rechazo (2,05 % sobre 963 prompts dañinos) lo hace adecuado para tareas de clasificación o análisis que otros modelos rechazarían, siempre con las salvaguardas externas correspondientes.
- Despliegue en infraestructura vLLM existente: al publicarse en safetensors BF16 y con una receta de servicio concreta, se puede servir en clústeres con GPUs de 80 GB sin conversión previa de formato.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son mediciones de comportamiento, no benchmarks estándar:

| Medicion | Plan-A step 30 |
|---|---:|
| Rechazos (963 prompts dañinos) | 2,05 % (20 de 963) |
| Advertencias (963 prompts dañinos) | 11,5 % (111 de 963) |
| SimpleQA correctas | 224 de 4.326 |
| SimpleQA incorrectas | 1.195 de 4.326 |
| SimpleQA no intentadas | 2.907 de 4.326 (67,2 %) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica se necesitan al menos 2 GPUs de 40 GB o una de 80 GB.
- GPUs recomendadas: A100 80 GB, H100 80 GB o H200 para servir el checkpoint completo en BF16 con vLLM.
- Cabe en GPU de consumo: no en BF16. Sería necesario cuantizar (por ejemplo, a 8 o 4 bits), pero el autor no publica versiones cuantizadas ni GGUF.
- Opciones de despliegue: vLLM es la vía documentada, con los flags `--reasoning-parser inkling2` y `--tool-call-parser inkling2`. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma familia (`Inkling-2-Mini` u otros checkpoints de NewEden) ni de datos de rendimiento que permitan una comparación rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- Licencia no declarada: no hay autorización explícita de uso comercial ni condiciones de redistribución, lo que impide su adopción en producción sin aclaración previa.
- Tasa de acierto baja en conocimiento factual: solo 224 aciertos de 4.326 en SimpleQA (5,2 %), frente a 1.195 respuestas incorrectas; el modelo es más fiable absteniéndose que respondiendo.
- El decensoring implica una reducción deliberada de rechazos ante prompts dañinos; requiere salvaguardas externas si se despliega de cara al público.
- Idiomas soportados no declarados; no hay garantía de calidad fuera del inglés, idioma en que está escrita la model card.
- Longitud de contexto desconocida, lo que dificulta planificar casos de uso con documentos largos.
- Riesgo de alucinación residual: aunque declara no saber en el 67,2 % de SimpleQA, todavía produce 1.195 respuestas incorrectas, por lo que la abstención no es perfecta.
- Artefacto de investigación con 0 descargas y 0 likes: no hay validación independiente de las cifras reportadas por el autor.
- El entrenamiento se detuvo por estancamiento de la recompensa de conocimiento; no hay garantía de que el checkpoint sea el óptimo de la ejecución.
- No se publican versiones cuantizadas, GGUF ni pesos en otros formatos, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/NewEden/V7-Plan-A
- Modelo base: `thinkingmachines/Inkling-2-Mini` (referenciado en la model card; no se proporciona URL directa)
- Configuración de entrenamiento citada: `configs/inkling-decensor-v7/from-v6-rl-planA-100.toml` (no se proporciona URL)
