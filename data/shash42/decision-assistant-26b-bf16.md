# shash42/decision-assistant-26b-bf16

## Resumen

Decision Assistant 26B es un ajuste fino (finetune) de Inkling 2 Mini, un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Thinking Machines. El autor, shash42, ha fusionado un adaptador LoRA de rango 64 sobre el modelo base para especializarlo en tareas de forecasting (prediccion de resultados) entrenadas con datos de News, Reddit y Science. El checkpoint resultante tiene 26.388.641.280 parametros (aproximadamente 26,4 mil millones) y se distribuye en formato BF16 con pesos en safetensors.

La relevancia de este modelo radica en su especializacion: no es un modelo de proposito general, sino un asistente de decision orientado a predecir desenlaces a partir de informacion textual y visual. El entrenamiento incluyo tecnicas de aprendizaje por refuerzo (reinforcement-learning) segun las etiquetas declaradas, y el modelo conserva las capacidades conversacionales del base. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas.

El modelo se publica bajo la etiqueta de pipeline image-text-to-text, lo que indica soporte para entradas multimodales, aunque la model card no detalla las capacidades de vision mas alla de esa clasificacion. El repositorio ocupa 52,8 GB, coherente con el almacenamiento de pesos en BF16 de un modelo de 26,4B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun referencia a "routed experts" en la model card |
| Parametros totales | 26.388.641.280 (aproximadamente 26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo se basa en Inkling 2 Mini de Thinking Machines, una arquitectura de transformer con mezcla de expertos (MoE), como indica la mencion a "routed experts" que fueron desquantizados antes de la fusion del adaptador. El checkpoint publicado es el resultado de fusionar un adaptador LoRA de rango 64 en el modelo base, lo que anade aproximadamente 26,4B parametros totales tras la fusion. No se dispone de informacion detallada sobre el numero de parametros activos por token ni sobre la longitud de contexto nativa del modelo base.

El entrenamiento del adaptador se realizo sobre el dataset "decision-assistants" del autor, compuesto por datos de News, Reddit y Science, con el objetivo de predecir resultados (forecasting). Las etiquetas del repositorio indican el uso de reinforcement-learning durante el ajuste. El modelo incluye el tokenizador y la plantilla de chat, pero omite la cabeza opcional de decodificacion especulativa. La model card advierte que la inferencia en BF16 puede diferir numericamente del servicio de entrenamiento, lo que sugiere que el entrenamiento se realizo en un entorno con precision o configuracion distinta.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Inkling 2 Mini.
- Capacidades multimodales de imagen-texto-a-texto (pipeline tag image-text-to-text), aunque la model card no detalla tareas especificas de vision.
- Forecasting o prediccion de resultados: el modelo fue entrenado especificamente para predecir desenlaces a partir de datos de News, Reddit y Science.
- Razonamiento orientado a la toma de decisiones, segun la denominacion "Decision Assistant".
- Aprendizaje por refuerzo aplicado durante el ajuste, segun las etiquetas del repositorio.
- Soporte de plantilla de chat y tokenizador incluidos en el checkpoint.
- No se declara soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Prediccion de resultados en dominios de noticias: el modelo puede analizar articulos y titulares para estimar desenlaces futuros (por ejemplo, evolucion de eventos de actualidad), aprovechando su entrenamiento especifico en datos de News.
- Analisis de sentimiento y tendencias en redes sociales: entrenado con datos de Reddit, puede evaluar discusiones y predecir su evolucion o impacto, util para monitorizacion de comunidades.
- Apoyo a la toma de decisiones en investigacion cientifica: con datos de Science en el entrenamiento, puede asistir en la evaluacion de hipotesis o resultados experimentales a partir de texto y figuras.
- Asistente conversacional especializado en escenarios de decision: integrable en interfaces de chat multi-turno donde el usuario plantea escenarios y solicita pronosticos razonados.
- Analisis multimodal de documentos: al soportar entradas de imagen y texto, puede procesar graficos, tablas o figuras junto con texto para emitir juicios o predicciones.
- Evaluacion de riesgo y escenarios contrafactuales: el modelo puede generar pronosticos condicionales ("que pasaria si...") en contextos de planificacion, aunque con las cautelas de alucinacion propias de un modelo de 26B.
- Prototipado de sistemas de forecasting automatizado: su licencia Apache 2.0 y formato safetensors facilitan su despliegue en pipelines de investigacion y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52,8 GB solo para pesos (26,4B parametros x 2 bytes), mas overhead de activaciones y cache KV; se recomienda al menos 64-80 GB de VRAM para inferencia comoda.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para BF16 sin cuantizar.
- En GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; requeriria cuantizacion a 4 bits (aproximadamente 13-15 GB) para caber en una 4090 o 3090, aunque no se publican versiones cuantizadas oficiales.
- Opciones de despliegue: transformers (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Nota: la model card indica que se omite la cabeza opcional de decodificacion especulativa, por lo que no se dispone de aceleracion por decodificacion especulativa en este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Decision Assistant 26B (este) | 26,4B | no disponible | Apache 2.0 | Hugging Face (shash42) |
| Inkling 2 Mini (base) | no disponible | no disponible | no disponible | Hugging Face (thinkingmachines) |
| Alternativas de 26B en forecasting | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (asistentes de decision o forecasting multimodal de tamano similar) en la informacion proporcionada. El unico comparable directo identificable es el modelo base Inkling 2 Mini, del que no se detallan parametros ni contexto en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento con datos de News, Reddit y Science puede heredar sesgos de esas fuentes (sesgo editorial, de comunidad o de publicacion cientifica).
- Riesgo de alucinacion: como modelo de 26B orientado a prediccion, puede generar pronosticos plausibles pero incorrectos; la naturaleza de forecasting implica incertidumbre inherente que el modelo puede no comunicar adecuadamente.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; no se garantiza un rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y distribucion con atribucion; no obstante, el modelo base Inkling 2 Mini podria tener condiciones adicionales no reflejadas en esta ficha.
- Caveat de produccion: la model card advierte que la inferencia en BF16 puede diferir numericamente del servicio de entrenamiento, lo que puede afectar la reproducibilidad de resultados.
- El checkpoint omite la cabeza de decodificacion especulativa, limitando optimizaciones de latencia.
- El numero de descargas (18) y likes (0) es muy bajo, lo que sugiere poca validacion comunitaria del checkpoint.
- No se han publicado benchmarks que permitan evaluar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face (checkpoint BF16): https://huggingface.co/shash42/decision-assistant-26b-bf16
- Adaptador LoRA de rango 64: https://huggingface.co/shash42/decision-assistant-26b
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/shash42/decision-assistants
