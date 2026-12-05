# NGARiAI/ngari-ft-distilled-v2

## Resumen

ngari-ft-distilled-v2 es un ajuste fino del modelo Qwen2.5-1.5B-Instruct desarrollado por NGARiAI, una iniciativa de IA soberana y edge AI. Se trata de una segunda pasada de destilación sobre la misma base de 1.500 millones de parametros, con el objetivo declarado de ampliar el corpus de preguntas y respuestas. El modelo se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M, con un tamano de 0,99 GB, y esta pensado para despliegue en entornos de borde y en Ollama.

La relevancia de esta ficha no reside en su rendimiento, sino en su valor como registro de un fallo de entrenamiento. La propia model card documenta que la puntuacion media de evaluacion conversacional cayo de 0,3766 en la version v1 a 0,2717 en esta v2, y que la deteccion de llamadas a herramientas se redujo a 0,00, es decir, el adaptador dejo de emitir tool calls por completo. El autor publica el checkpoint precisamente como evidencia de la regresion, no como un modelo recomendado para produccion.

El modelo ha quedado marcado como superseded desde el 29 de noviembre de 2026, y el autor redirige a la version vigente, ngari-ft-distilled. Con 220 descargas y cero likes, su interes es fundamentalmente documental para quien investigue procesos de destilacion, evaluacion de adaptadores o el fenomeno de degradacion de capacidades en ajustes finos sobre modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (1,54 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se listan otras variantes |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1,54 mil millones de parametros, sin modificaciones estructurales segun la model card: el autor indica que la base permanece "unmodified except for the adapter or full fine-tune described above". El modelo se ha sometido a una segunda pasada de destilacion sobre el mismo corpus, con la intencion de ampliar el conjunto de datos de QA. Los datos de entrenamiento estan publicados en el repositorio de datasets NGARiAI/ngari-datasets, y la receta de entrenamiento se encuentra en el subdirectorio `training/` del mismo repositorio.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable no es de arquitectura sino de gobernanza: el autor publica el checkpoint fallido junto con los ficheros de evaluacion por ejemplo (`ngari-ft-distilled-v2_chat_eval.json` y `ngari-ft-distilled-v2-q4_K_M_tool_eval.json`), de modo que la regresion queda trazada con los nombres de campo originales del evaluador. Esta practica de publicar resultados negativos con evidencia reproducible es el rasgo distintivo del proyecto Open Source Saturday.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a preguntas, aunque con calidad degradada respecto a la version v1 segun la evaluacion del propio autor.
- Soporte de tool calling o function calling: tecnicamente presente en la base, pero inoperante en este checkpoint, con una tasa de deteccion de herramientas registrada de 0,00.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma declarada.
- Sin soporte declarado de vision, audio ni modo de razonamiento extendido (thinking mode).
- Sin soporte declarado de agentes o razonamiento multi-paso; la degradacion del tool calling hace inviable cualquier flujo agentico.

## Casos de uso

- Investigacion de regresiones en ajuste fino: el modelo sirve como caso de estudio reproducible de como una segunda pasada de destilacion puede degradar la puntuacion conversacional (de 0,3766 a 0,2717) y anular por completo la capacidad de emitir tool calls. Apropiado para quien analice estabilidad de adaptadores.
- Auditoria de pipelines de evaluacion: los ficheros de evaluacion por ejemplo incluidos en el repositorio permiten verificar que las metricas registradas coinciden con las que reporta la model card, util para validar herramientas de evaluacion propias.
- Docencia sobre publicacion de resultados negativos: el checkpoint ilustra la practica de publicar un modelo fallido con su linaje y su evidencia, en lugar de ocultarlo, como material para cursos de etica y reproducibilidad en IA.
- Pruebas de infraestructura de despliegue GGUF: con 0,99 GB en Q4_K_M, el modelo es util para validar pipelines de carga en Ollama o llama.cpp sin consumir recursos significativos, siempre que no se espere calidad de salida.
- Comparacion de linaje de destilaciones: al compartir base con v1 y con la version vigente, permite aislar el efecto de cada pasada de entrenamiento manteniendo constante el modelo base de 1,54 mil millones de parametros.
- Reproduccion de la receta de entrenamiento: dado que la receta y los datos estan publicados, un investigador puede reentrenar el adaptador y comprobar si reproduce la misma regresion, como test de reproducibilidad.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas internas del autor, no benchmarks estandar de la comunidad:

| Metrica | v1 | v2 (este checkpoint) |
|---|---|---|
| Chat eval avg_score | 0,3766 | 0,2717 |
| Tool detection rate | no disponible | 0,00 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor declara explicitamente que la model card no formula ninguna afirmacion de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con la cuantizacion Q4_K_M de 0,99 GB, incluyendo overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM; el modelo cabe holgadamente en GTX 1650, RTX 3050, RTX 4060 y superiores. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: Ollama (etiqueta declarada en los tags), llama.cpp y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Estado |
|---|---|---|---|---|---|
| ngari-ft-distilled-v2 | 1,54 mil millones | no disponible | 0,00 (roto) | apache-2.0 | Superseded, no recomendado |
| ngari-ft-distilled (v1) | 1,54 mil millones | no disponible | no disponible | apache-2.0 | Version vigente segun el autor |
| Qwen2.5-1.5B-Instruct | 1,54 mil millones | no disponible en la informacion | soportado en el modelo base | apache-2.0 | Modelo base original |

La comparativa se limita a estos tres modelos porque la informacion proporcionada no incluye datos de benchmarks que permitan situar el modelo frente a alternativas de otros autores. La diferencia practica clave es que el modelo base y la v1 conservan capacidad de tool calling, mientras que esta v2 la ha perdido por completo.

## Limitaciones y advertencias

- Regresion documentada: la puntuacion conversacional cae un 27,9 % respecto a v1 (de 0,3766 a 0,2717) y la deteccion de herramientas se anula (0,00). No debe desplegarse para tool calling bajo ninguna circunstancia.
- Checkpoint obsoleto: marcado como superseded el 29 de noviembre de 2026 y sin mantenimiento; el autor redirige a ngari-ft-distilled.
- Idioma: solo ingles declarado; no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero la degradacion general de la evaluacion conversacional sugiere mayor propension a respuestas incorrectas.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredarian los del modelo base Qwen2.5-1.5B-Instruct.
- Licencia: Apache-2.0 permite uso comercial, pero la calidad del checkpoint hace desaconsejable cualquier uso en produccion.
- Longitud de contexto: no declarada en la model card de este checkpoint; debe consultarse la del modelo base, no confirmada en la informacion disponible.
- El autor advierte explicitamente de que el modelo no es un asistente general ni una mejora sobre v1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NGARiAI/ngari-ft-distilled-v2
- Version vigente: https://huggingface.co/NGARiAI/ngari-ft-distilled
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/NGARiAI/ngari-datasets
- Coleccion Open Source Saturday: https://huggingface.co/collections/NGARiAI/open-source-saturday-6b0a5e2732568212b40439a4
- Programa y reglas: https://ngari.ai/open-source-saturday
