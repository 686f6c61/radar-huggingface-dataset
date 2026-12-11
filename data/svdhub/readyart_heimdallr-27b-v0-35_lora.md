# svdhub/ReadyArt_Heimdallr-27B-v0.35_LoRA

## Resumen

ReadyArt_Heimdallr-27B-v0.35_LoRA es un adaptador LoRA extraído mediante descomposición en valores singulares (SVD) a rango 128 del modelo completo ReadyArt/Heimdallr-27B-v0.35, que a su vez es un finetune de Qwen/Qwen3.8-27B. Lo publica el usuario svdhub en Hugging Face con licencia Apache 2.0 y un tamaño de repositorio de 1,3 GB, coherente con un adaptador de bajo rango y no con los pesos completos del modelo base.

El propósito del modelo es el roleplay conversacional para adultos: la model card lo etiqueta explícitamente como nsfw, adult-content, explicit, erp, unaligned, mature y dark-fantasy, además de incorporar la etiqueta hrimsline. No se trata de un modelo de propósito general ni de un asistente alineado, sino de un artefacto orientado a personajes y narrativa interactiva sin las salvaguardas habituales de los modelos instruct convencionales.

La relevancia de esta ficha es doble: por un lado, documenta un caso de extracción LoRA por SVD que permite reutilizar el comportamiento de un finetune sobre el modelo base Qwen3.8-27B con un coste de almacenamiento muy reducido; por otro, advierte de que se trata de un modelo marcado como no apto para todas las audiencias y sin datos publicados de benchmarks, idiomas o pipeline. Toda la información técnica disponible proviene de las etiquetas y del README del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) extraída por SVD a rango 128 sobre Qwen/Qwen3.8-27B; la arquitectura del modelo base no se detalla en la información disponible |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen/Qwen3.8-27B (27B según nomenclatura) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA, no un modelo completo. Según el README, se extrajo del finetune ReadyArt/Heimdallr-27B-v0.35 mediante SVD a rango 128, una técnica que aproxima la actualización de pesos del finetune original con dos matrices de bajo rango y permite aplicarla sobre el modelo base Qwen/Qwen3.8-27B. El repositorio ocupa 1,3 GB en safetensors y se carga con la librería peft.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas del finetune original. Las etiquetas sugieren un entrenamiento orientado a diálogo de rol y contenido para adultos (roleplay, conversational, instruct, erp, dark-fantasy), pero no se documentan hiperparámetros, metodología de alineación ni detalles del proceso de extracción SVD más allá del rango empleado.

## Capacidades

- Generación de texto conversacional multi-turno orientada a roleplay e interpretación de personajes.
- Diálogo instructivo según la etiqueta instruct, aunque sin garantías de alineación convencional (etiqueta unaligned).
- Contenido narrativo para adultos y escenarios explícitos, con etiquetas nsfw, explicit, mature y erp.
- Ambientación de fantasía oscura (dark-fantasy) y universos asociados a la etiqueta hrimsline.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Roleplay conversacional para adultos: el adaptador se aplica sobre Qwen3.8-27B para mantener personajes coherentes en conversaciones largas, aprovechando el contexto del modelo base (longitud no documentada) y el estilo del finetune Heimdallr.
- Narrativa interactiva de fantasía oscura: útil para generar tramas, descripciones y diálogos en ambientaciones dark-fantasy, gracias a las etiquetas específicas del modelo.
- Prototipado de videojuegos narrativos: integración en motores de diálogo para NPC con personalidad persistente, aplicando el LoRA sobre el base en un servidor de inferencia.
- Investigación sobre desalineación y seguridad: el carácter unaligned y explícito lo convierte en un caso de estudio para evaluar filtros, clasificadores de contenido y estrategias de mitigación en pipelines de moderación.
- Evaluación de técnicas de extracción LoRA por SVD: permite comparar el comportamiento del adaptador a rango 128 frente al finetune completo, midiendo la pérdida de fidelidad en tareas de rol.
- Experimentación con PEFT en producción: al ocupar 1,3 GB, facilita el despliegue de variantes de estilo sobre un mismo base Qwen3.8-27B, cambiando adaptadores según la necesidad sin duplicar los pesos completos.
- Generación de contenido editorial para ficción adulta: asistencia en borradores de escenas y diálogos explícitos en entornos controlados, con revisión humana obligatoria por el riesgo de contenido inapropiado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Qwen3.8-27B y de la cuantización empleada, que no se documenta.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; un modelo base de 27B suele requerir cuantización agresiva para caber en GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: la librería indicada es peft, por lo que el adaptador se carga junto al base mediante transformers o frameworks compatibles con PEFT; no se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReadyArt_Heimdallr-27B-v0.35_LoRA (este) | Adaptador LoRA rango 128 sobre base 27B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| ReadyArt/Heimdallr-27B-v0.35 | 27B (finetune completo) | No disponible | Sin benchmarks publicados en esta ficha | No disponible | Hugging Face (referenciado en el README) |
| Qwen/Qwen3.8-27B | 27B | No disponible | No disponible | No disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Contenido explícito y para adultos: las etiquetas nsfw, adult-content, explicit y erp implican que el modelo no es apto para todas las audiencias ni para productos dirigidos a menores.
- Modelo marcado como unaligned: no ha pasado por el proceso de alineación convencional de los modelos instruct, por lo que puede producir respuestas inapropiadas, ofensivas o fuera de política sin las salvaguardas habituales.
- Riesgo de alucinación: no hay datos publicados sobre tasas de alucinación; al ser un finetune de rol, la fidelidad factual no es un objetivo declarado.
- Idiomas y contexto: no se documentan los idiomas soportados ni la longitud de contexto efectiva del adaptador, lo que impide garantizar un comportamiento multilingüe o conversaciones de longitud determinada.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero el contenido generado y su adecuación legal (por ejemplo, en materia de contenido adulto) son responsabilidad del desplegador; conviene revisar también la licencia del modelo base Qwen/Qwen3.8-27B.
- Dependencia del modelo base: el adaptador requiere cargar Qwen3.8-27B, con el coste de hardware asociado; el LoRA por sí solo no es autónomo.
- Trazabilidad limitada: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni datos de evaluación, lo que reduce la confianza para producción.
- Fecha de creación futura (2026-12-11) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/svdhub/ReadyArt_Heimdallr-27B-v0.35_LoRA
- Modelo del que se extrae el LoRA: https://hf.co/ReadyArt/Heimdallr-27B-v0.35
- Modelo base: https://hf.co/Qwen/Qwen3.8-27B
