# Tansuna/ThyMind-4B

## Resumen

ThyMind-4B es una version especializada en tiroides de EchoVLM, un modelo vision-lenguaje (VLM) orientado a la comprension de imagenes de ecografia tiroidea y tareas de vision-lenguaje especificas de la glandula tiroides. Lo publica el usuario Tansuna en Hugging Face, con el dataset `chaoyinshe/EchoVLM-Thyroid` como fuente de entrenamiento, y hereda la arquitectura de Qwen3.5-4B.

El modelo esta pensado para asistir en tareas clinicas de imagen tiroidea: descripcion de hallazgos en ecografias, generacion de informes estructurados y respuesta a preguntas clinicas sobre imagenes. Su relevancia actual radica en que el campo de los VLM medicos especializados en organos concretos todavia tiene pocos modelos publicados con licencia permisiva (Apache 2.0).

El dataset de entrenamiento es privado en el momento de publicar la ficha y se liberara tras la aceptacion del paper asociado. La documentacion tecnica completa y los informes de resultados estan anunciados pero no disponibles. El peso total en el repositorio es de 9,1 GB y el conteo de parametros del Hub es de 4.539.265.536.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 (~4,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B mediante fine-tuning supervisado con el dataset `chaoyinshe/EchoVLM-Thyroid`. Al tratarse de una variante especializada de EchoVLM, la componente de vision-procesador y el proyector multimodal provienen del framework Qwen, mientras que el ajuste se orienta a imagenes de ecografia tiroidea.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas de esta variante. El paper de EchoVLM (arXiv:2509.14977) describe un modelo dinamico de mezcla de expertos (MoE) para inteligencia ultrasónica universal, pero no esta confirmado que ThyMind-4B herede esa arquitectura MoE; los parametros reportados (4,5 B denso segun el conteo del Hub) apuntan a una adaptacion sobre Qwen3.5-4B.

## Capacidades

- Comprension de imagenes de ecografia tiroidea (vision-lenguaje).
- Generacion de texto y respuestas a preguntas clinicas sobre imagenes.
- Tareas de vision-lenguaje especificas de tiroides.
- Soporte multilingue en chino e ingles.
- No se documenta soporte de tool calling, agentes, modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Asistencia en la descripcion de nódulos tiroideos: el modelo recibe una ecografia y genera una descripcion textual de hallazgos, util como borrador para el informe radiologico.
- Generacion de informes estructurados: a partir de la imagen y de metadatos clinicos, produce un informe en formato de texto para revision por el especialista.
- Preguntas y respuestas clinicas: un profesional plantea preguntas sobre una imagen concreta y el modelo responde en chino o ingles.
- Triage y priorizacion: en un pipeline de revision de estudios, el modelo puede clasificar preliminarmente imagenes con hallazgos relevantes para que el radiologo las revise antes.
- Educacion y formacion: sirve como herramienta de apoyo para residentes que quieren contrastar descripciones de casos de ecografia tiroidea.
- Investigacion en VLM medicos: el modelo y su licencia Apache 2.0 facilitan experimentos de reproduccion y comparacion en el ambito de la ecografia tiroidea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia general para un modelo de ~4,5 B en fp16, serian necesarios aproximadamente 9-10 GB de VRAM; en cuantizaciones de 8 bits o 4 bits se reduciria a unos 5-6 GB y 3-4 GB respectivamente, aunque estos valores no los confirma el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado por el autor; por tamano, una GPU con 10-12 GB o mas deberia poder cargar los pesos en fp16.
- Opciones de despliegue: la model card remite a la documentacion de Qwen3.5-4B para el uso; no se citan herramientas concretas (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| ThyMind-4B (este) | ~4,5 B | no disponible | Apache 2.0 | Ecografia tiroidea |
| Qwen3.5-4B (base) | ~4 B | no disponible | no disponible | VLM generalista |
| EchoVLM | no disponible | no disponible | no disponible | Ecografia universal (MoE) |

No se dispone de datos de rendimiento comparativo para establecer una comparativa cuantitativa con otros VLM medicos.

## Limitaciones y advertencias

- El dataset de entrenamiento es privado; no es posible auditar la composicion ni los sesgos de los datos.
- La documentacion tecnica y los benchmarks estan pendientes de publicacion.
- El modelo es una especializacion clinica: no debe usarse como sustituto del diagnostico profesional.
- Riesgo de alucinacion en la descripcion de hallazgos no presentes en la imagen.
- Cobertura idiomatica limitada a chino e ingles.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de datos sobre el dataset y la falta de validacion publicada suponen un riesgo para uso en produccion sanitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tansuna/ThyMind-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset (privado): chaoyinshe/EchoVLM-Thyroid
- Paper EchoVLM: https://arxiv.org/abs/2509.14977
- Herramienta de desensibilizacion: https://huggingface.co/chaoyinshe/Ultrasonic_image_desensitization
