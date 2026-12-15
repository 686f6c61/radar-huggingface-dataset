# psardin/Qwen3.8-27B-opencode-merged-FP8

## Resumen

`psardin/Qwen3.8-27B-opencode-merged-FP8` es una fusión de pesos publicada por el usuario psardin que combina el modelo base `Qwen/Qwen3.8-27B` con el adaptador `harness-hub/Qwen3.8-27B-opencode-adapted`, y que después se ha cuantizado en FP8 mediante la librería `compressed-tensors`. El resultado es un checkpoint multimodal de tipo image-text-to-text, etiquetado con el pipeline `image-text-to-text` y la arquitectura `qwen3_5`, pensado para su uso conversacional con herramientas y flujos de tipo agente (de ahí las etiquetas `harness`, `opencode` y `harness-adapter`).

El interés práctico del modelo radica en que integra en un único conjunto de pesos el conocimiento del modelo base de 27B y el comportamiento de adaptación al entorno opencode, reduciendo el peso del repositorio a 31,3 GB gracias a la cuantización FP8. Está publicado con licencia Apache 2.0 y es compatible con endpoints, por lo que puede desplegarse directamente en infraestructura de inferencia estándar.

La información pública disponible es muy escasa: la model card se limita a una línea descriptiva de la fusión, sin detallar datos de entrenamiento, benchmarks ni composición del dataset. Todos los datos que no aparecen en la información proporcionada se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal, segun tag de arquitectura; detalles internos no disponibles) |
| Parametros totales | 27B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión (merge) de dos checkpoints: el modelo base `Qwen/Qwen3.8-27B` y el adaptador `harness-hub/Qwen3.8-27B-opencode-adapted`. El tag de arquitectura `qwen3_5` y el pipeline `image-text-to-text` indican que se trata de un transformer multimodal capaz de procesar imagen y texto, aunque no se detalla la configuración interna de capas, atención ni el mecanismo de fusión empleado.

Tras la fusión, los pesos se han cuantizado en FP8 usando `compressed-tensors`, lo que explica que el repositorio ocupe 31,3 GB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas más allá de la propia cuantización y de la adaptación al harness opencode.

## Capacidades

- Generación de texto conversacional en formato multi-turno (etiqueta `conversational`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Comportamiento adaptado al entorno opencode mediante el adaptador `harness-adapter`, orientado a tareas de tipo agente y uso de herramientas.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido, tool calling detallado o soporte de audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en terminal: el adaptador opencode sugiere que el modelo está ajustado para integrarse en flujos de trabajo de edición de código desde línea de comandos; se usaría como backend de un agente que interpreta instrucciones y propone cambios sobre un repositorio.
- Automatización de tareas de agente con herramientas: las etiquetas `harness` y `harness-adapter` indican que el modelo puede operar dentro de un arnés de ejecución que orquesta llamadas a herramientas; sería adecuado para pipelines donde el modelo decide qué acción invocar en cada paso.
- Análisis de capturas y diagramas técnicos: al ser image-text-to-text, puede recibir imágenes junto a texto, por ejemplo capturas de errores o diagramas de arquitectura, y devolver explicaciones o código asociado.
- Chat conversacional multi-turno: la etiqueta `conversational` lo habilita para asistentes con historial de conversación, aunque la longitud de contexto no está documentada y debe verificarse antes de desplegarlo en producción.
- Despliegue en infraestructura con aceleración FP8: al estar cuantizado con `compressed-tensors`, es candidato para servidores de inferencia que aprovechen kernels FP8 en GPU con soporte nativo, reduciendo el consumo de memoria frente al checkpoint en precisión completa.
- Evaluación comparativa de adaptadores: al ser una fusión explícita de base y adaptador, sirve como referencia para medir el efecto de la adaptación opencode frente al modelo base sin adaptar en tareas de código y agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 31,3 GB en FP8, por lo que se necesita al menos esa cantidad de memoria más el margen para caché KV y activaciones; la cifra exacta depende de la longitud de contexto, que no está documentada.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño en FP8, encajan GPU de centro de datos con soporte FP8 (por ejemplo, series H100 o L40S), aunque el autor no lo especifica.
- Cabe en GPU de consumo: no disponible; con 31,3 GB de pesos en FP8, las GPU de consumo con 24 GB no podrían cargar el modelo completo sin cuantización adicional.
- Opciones de despliegue: la librería declarada es `transformers` y el modelo es `endpoints_compatible`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| psardin/Qwen3.8-27B-opencode-merged-FP8 | 27B (no verificado) | no disponible | FP8 | Apache 2.0 | Fusion de Qwen3.8-27B con adaptador opencode |
| Qwen/Qwen3.8-27B | 27B (no verificado) | no disponible | no disponible | no disponible | Modelo base sin adaptador |
| harness-hub/Qwen3.8-27B-opencode-adapted | no disponible | no disponible | no disponible | no disponible | Adaptador opencode antes de la fusion |

No se dispone de datos de rendimiento de ninguno de los tres checkpoints en la información proporcionada, por lo que la comparativa se limita a procedencia y formato.

## Limitaciones y advertencias

- La model card es mínima: no documenta datos de entrenamiento, evaluación ni limitaciones conocidas, lo que dificulta valorar su fiabilidad en producción.
- El recuento de parámetros no está verificado por la plataforma; el tamaño real de pesos debe confirmarse antes de planificar el despliegue.
- Al ser una fusión de pesos sin evaluación publicada, existe riesgo de degradación de capacidades respecto al modelo base; se recomienda validar con benchmarks propios.
- La cuantización FP8 puede introducir pérdida de precisión frente al checkpoint original; no hay datos comparativos publicados.
- No se especifican los idiomas soportados, por lo que el rendimiento en castellano no está garantizado.
- La longitud de contexto no está documentada, lo que impide dimensionar la caché KV y evaluar casos de uso con contextos largos.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar las condiciones de los checkpoints de origen (`Qwen/Qwen3.8-27B` y el adaptador) antes de redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/psardin/Qwen3.8-27B-opencode-merged-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador opencode: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
