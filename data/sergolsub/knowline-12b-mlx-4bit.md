# sergolsub/knowline-12B-MLX-4bit

## Resumen

KnowLine-12B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo PelaAI/KnowLine-12B-Gen1, publicada por el usuario sergolsub. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución optimizada para Apple Silicon mediante la librería `mlx_lm`, pensada para ejecutarse en equipos Mac con memoria unificada. El modelo original tiene 11.959.730.224 parámetros (aproximadamente 12 mil millones) y una arquitectura identificada en los tags como `gemma4_unified`.

La particularidad de este modelo no es la generación de texto libre, sino su modo de decisión: incorpora cabeceras específicas (`decision_config.json`, `joint_config.json`) que permiten clasificar entradas en tres tipos de tarea —`noul` (sí/no), `choice` (selección entre criterios) y `score` (puntuación ordinal)— mediante una API Python dedicada (`KnowLine.decide`). Esto lo orienta a tareas de enrutamiento, triaje y clasificación estructurada más que a conversación abierta.

La relevancia de esta ficha radica en que documenta una conversión cuantizada con métricas de calidad explícitas (KL respecto al bf16 original, precisión en el conjunto de evaluación del autor) y con requisitos de hardware medidos en una Mac mini M4 Pro de 48 GB. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial, aunque con las cautelas habituales sobre datos de entrenamiento no documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4_unified` (según tag de Hugging Face); transformer con cabeceras de decisión |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afines (MLX), derivada de una conversión previa a 8 bits; grupo de cuantización no especificado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base PelaAI/KnowLine-12B-Gen1) |
| Formato de pesos | safetensors en layout MLX (5 shards, 6,8 GB en disco) |

## Arquitectura y entrenamiento

El modelo base es PelaAI/KnowLine-12B-Gen1, del que no se dispone de información sobre datos de entrenamiento, número de tokens, composición del corpus ni si hubo RLHF o DPO. El tag `gemma4_unified` sugiere una arquitectura derivada de la familia Gemma 4, pero no se confirma en la información disponible. Lo que sí se documenta es la existencia de un modo de decisión con cabeceras específicas que permiten emitir respuestas estructuradas (sí/no, elección entre criterios, puntuación ordinal) en lugar de texto libre.

La conversión a 4 bits se realizó en dos pasos: primero una cuantización a 8 bits y después una requantización afín a 4 bits con el mismo tamaño de grupo, sin reentrenamiento ni cambios de arquitectura. El autor reporta que la pérdida de calidad respecto al bf16 original es medible pero moderada: la perplejidad de calibración pasa de 1,894 (bf16) a 1,904 (4 bits), y la KL media de las probabilidades de decisión respecto al original es de 4,67e-02 nats (p95 de 1,57e-01, máximo de 6,66e-01 sobre 100 filas). No se realizó auditoría de KL a nivel de peso por tensor.

## Capacidades

- Clasificación de decisión estructurada en tres modos: `noul` (pregunta binaria), `choice` (selección entre criterios con etiquetas) y `score` (puntuación ordinal sobre una lista de niveles).
- Enrutamiento de tickets o incidencias a equipos o categorías mediante el modo `choice`.
- Evaluación de severidad o impacto mediante el modo `score`.
- Respuesta a preguntas de verificación binaria (por ejemplo, si el cliente solicita un reembolso) mediante el modo `noul`.
- Inferencia en Apple Silicon mediante `mlx_lm`, con un cargador Python propio (`knowline_mlx.py`).
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso en la información disponible.
- No se documenta soporte multilingüe explícito.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto de la incidencia y devuelve, mediante el modo `choice`, el equipo responsable (facturación, envíos, etc.) según criterios predefinidos. Es adecuado porque la API `decide` está diseñada exactamente para esta tarea y la latencia medida (1.748 ms de mediana) es compatible con un enrutador en línea.
- Detección de intención de reembolso: con el modo `noul` y una instrucción como "¿el cliente quiere un reembolso?", el modelo responde de forma binaria, lo que permite automatizar la primera capa de atención al cliente sin generar texto libre.
- Priorización de incidencias técnicas: con el modo `score` sobre una escala ordinal (cosmético, molesto, bloqueante), el modelo asigna severidad a errores de sistema, lo que sirve para alimentar colas de trabajo priorizadas.
- Clasificación de correos o formularios entrantes: el modo `choice` con criterios configurables permite etiquetar mensajes en categorías arbitrarias sin reentrenar, útil en bandejas compartidas.
- Enrutamiento en pipelines de soporte interno: integrado en un script Python que llama a `KnowLine.decide` por cada evento, el modelo puede decidir a qué equipo derivar una alerta o una solicitud, con un throughput sostenido de 0,91 decisiones cortas por segundo en la máquina de referencia.
- Despliegue local en estaciones de trabajo Mac: al ocupar 6,8 GB en disco y 8,48 GB de memoria residente máxima, el modelo puede ejecutarse en una Mac mini M4 Pro de 48 GB sin GPU dedicada, lo que facilita prototipado y pruebas de concepto en local antes de mover el servicio a producción.

## Benchmarks y rendimiento

Los datos disponibles provienen del conjunto de evaluación propio del autor, no de benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación tal como se publican.

| Version | Precision | noul | choice | score | PPL calibracion | KL salida vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (bf16) | 86,7% | 95,0% | 80,0% | 80,0% | 1,894 | referencia | 23,92 GB | 1.730 ms |
| 8 bits (MLX) | 87,8% | 95,0% | 84,0% | 80,0% | 1,900 | 5,94e-04 | 12,76 GB | 1.748 ms |
| 4 bits (MLX) | 84,4% | 82,5% | 92,0% | 80,0% | 1,904 | 4,67e-02 | 6,8 GB | 1.748 ms |

| Par de comparacion | Filas | KL media (nats) | p95 | Maximo |
|---|---|---|---|---|
| original → 8 bits | 100 | 5,94e-04 | 2,11e-03 | 1,25e-02 |
| 8 bits → 4 bits | 100 | 4,72e-02 | 1,63e-01 | 7,32e-01 |
| original → 4 bits | 100 | 4,67e-02 | 1,57e-01 | 6,66e-01 |

Mediciones de ejecución en Mac mini M4 Pro de 48 GB con MLX 4 bits: carga en 1,14 s, memoria residente máxima de 8,48 GB, latencia mediana de decisión de 1.748 ms y 0,91 decisiones cortas sostenidas por segundo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,48 GB de pico residente medido en la configuración de referencia (Mac mini M4 Pro, 48 GB).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; la medición oficial se realizó en M4 Pro. No hay datos para A100, H100 ni RTX 4090, ya que el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: en el ecosistema Apple, sí; se ha validado en una Mac mini M4 Pro. No se documenta compatibilidad con GPU NVIDIA de consumo en este repositorio.
- Opciones de despliegue: `mlx_lm` con el cargador incluido `knowline_mlx.py`; también hay scripts auxiliares (`d3_mlx.py`, `decision_config.json`, `joint_config.json`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 1.748 ms por decisión y 0,91 decisiones cortas por segundo en la máquina de referencia; carga del modelo en 1,14 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| sergolsub/knowline-12B-MLX-4bit | ~12B | no disponible | safetensors MLX 4 bits | Apache 2.0 | Decisiones estructuradas en Apple Silicon |
| PelaAI/KnowLine-12B-Gen1 (original bf16) | ~12B | no disponible | safetensors bf16 | Apache 2.0 | Modelo base con cabeceras de decisión |
| sergolsub/knowline-12B-MLX-8bit | ~12B | no disponible | safetensors MLX 8 bits | Apache 2.0 | Misma tarea, mayor fidelidad y tamaño |

No se dispone de información sobre otros modelos comparables de la misma categoría (clasificación estructurada de 12B) en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para decisiones estructuradas, no para generación de texto libre; usarlo como chatbot general no es su propósito documentado.
- La cuantización a 4 bits degrada la precisión en el subconjunto `noul` (82,5% frente a 95,0% en bf16) y reduce la precisión global (84,4% frente a 86,7%), aunque mejora en `choice` (92,0% frente a 80,0%) según la evaluación del autor; estos resultados provienen de un conjunto propio y no de benchmarks estándar.
- La KL de salida respecto al original es de 4,67e-02 nats de media, con un máximo de 6,66e-01 en una fila, lo que indica que algunas decisiones pueden divergir notablemente del modelo bf16.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni idiomas soportados, lo que dificulta evaluar riesgos de alucinación o de sesgo en dominios concretos.
- La licencia Apache 2.0 se hereda del modelo base; si hubiera conflicto, prevalece la licencia del repositorio upstream, por lo que conviene revisarla antes de un uso comercial.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni compatibilidad documentada con vLLM, llama.cpp u Ollama.
- No se ha realizado auditoría de KL a nivel de peso por tensor en este repositorio, por lo que la calidad de la cuantización solo está avalada por métricas de salida.
- El repositorio tiene 62 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/knowline-12B-MLX-4bit
- Modelo base: https://huggingface.co/PelaAI/KnowLine-12B-Gen1
- Versión 8 bits del mismo autor: https://huggingface.co/sergolsub/knowline-12B-MLX-8bit
- Documentación de inferencia incluida en el repo: `INFERENCE.md` (referenciado en la model card)
- Scripts de inferencia y evaluación incluidos: `knowline_mlx.py`, `d3_mlx.py`, `decision_config.json`, `joint_config.json`
