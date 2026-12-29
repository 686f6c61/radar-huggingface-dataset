# shash42/decision-assistant-26b-bf16

## Resumen

Decision Assistant 26B es un checkpoint de ajuste fino de tipo LoRA (rango 64) fusionado sobre el modelo base Inkling 2 Mini de Thinking Machines. Lo publica el usuario shash42 en Hugging Face y esta orientado a tareas de prediccion de resultados y asistencia a la decision, con soporte multimodal imagen-texto a texto. El modelo se entrena con aprendizaje por refuerzo sobre conjuntos de datos de noticias, Reddit y ciencia, segun indica la model card.

El checkpoint pesa 26.388.641.280 parametros (26B) y se distribuye en BF16 en formato safetensors, con un tamano de repositorio de 52,8 GB. Se licencia bajo Apache 2.0, lo que facilita su uso comercial y su integracion en aplicaciones de analisis y forecasting.

Es relevante ahora porque combina capacidades multimodales con un pipeline especifico de forecasting y razonamiento para toma de decisiones, un nicho poco cubierto por los modelos generalistas. El modelo base pertenece a la familia Inkling 2 Mini y la model card remite al paper "Decision Assistants" (Goel et al., 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal imagen-texto a texto (Inkling 2 Mini, con expertos enrutados tipo MoE segun la model card) |
| Parametros totales | 26.388.641.280 (26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado en bfloat16); no se indican otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Inkling 2 Mini, un modelo multimodal de Thinking Machines con arquitectura de expertos enrutados (MoE) segun la referencia a "routed experts" de la model card. Sobre el se aplica un adaptador LoRA de rango 64, que se fusiona en los pesos base tras desquantizar los expertos enrutados. El pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada y genera texto.

El entrenamiento combina aprendizaje por refuerzo con datos de noticias, Reddit y ciencia, orientado a forecasting de resultados y asistencia a la decision, segun la model card y las etiquetas del repositorio. El checkpoint incluye el tokenizador y la plantilla de chat, pero omite la cabeza opcional de decodificacion especulativa del modelo base. El autor advierte ademas de que la inferencia en BF16 puede diferir numericamente del servicio de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento conversacional.
- Entrada multimodal imagen-texto para analisis de imagenes y documentos visuales.
- Forecasting de resultados y apoyo a la toma de decisiones.
- Capacidades reforzadas en dominios de noticias, Reddit y ciencia.
- Uso de plantilla de chat incluida en el checkpoint.
- Compatibilidad con endpoints (tag endpoints_compatible) y biblioteca transformers.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada (la model card no las menciona).

## Casos de uso

- Analisis de noticias para prediccion de eventos: el modelo evalua textos de noticias y estima posibles desenlaces, aprovechando su entrenamiento especifico en datasets de noticias.
- Asistente de decisiones empresariales: procesa informes y datos de entrada para sugerir cursos de accion en escenarios de planificacion.
- Analisis de imagenes para toma de decisiones: al aceptar imagen y texto, puede interpretar graficos, capturas o tablas visuales y recomendar acciones.
- Monitoreo de conversaciones en Reddit: extrae senales y patrones de discusiones publicas para forecasting de tendencias sociales.
- Apoyo a investigacion cientifica: analiza articulos o resultados experimentales y ayuda a predecir o interpretar hallazgos.
- Integracion conversacional en aplicaciones: la plantilla de chat incluida permite desplegarlo como asistente en flujos conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 52 GB solo para pesos, mas memoria para activaciones y contexto; se recomienda un minimo cercano a 60-80 GB en GPU.
- GPUs recomendadas: H100 de 80 GB o A100 de 80 GB para inferencia en BF16 sin cuantizar.
- Consumer GPU: no cabe en RTX 4090 (24 GB) en BF16; requeriria cuantizacion a 8 o 4 bits, no publicada en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Decision Assistant 26B | 26B | no disponible | Apache 2.0 | Si (imagen-texto) | Fine-tune de Inkling 2 Mini para forecasting |
| Inkling 2 Mini (base) | no disponible | no disponible | no disponible | Si | Modelo base de Thinking Machines; incluye cabeza opcional de decodificacion especulativa |
| Adaptador LoRA Decision Assistant 26B (rango 64) | adaptador | no disponible | Apache 2.0 | Si (heredada del base) | Version ligera del mismo ajuste, sin fusionar |

No se dispone de datos suficientes para comparar rendimiento numerico con modelos de la misma categoria.

## Limitaciones y advertencias

- La inferencia en BF16 puede diferir numericamente del servicio de entrenamiento, segun advierte el autor.
- Al omitirse la cabeza opcional de decodificacion especulativa, no se aprovecha esa aceleracion del modelo base.
- No se especifican idiomas soportados ni longitud de contexto, lo que limita la planificacion de produccion.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion disponible.
- El modelo esta orientado a forecasting y decision; su uso en otros dominios sin evaluar puede degradar la calidad.
- Licencia Apache 2.0: permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shash42/decision-assistant-26b-bf16
- Adaptador LoRA: https://huggingface.co/shash42/decision-assistant-26b
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset Decision Assistants: https://huggingface.co/datasets/shash42/decision-assistants
- Paper: https://arxiv.org/abs/2612.37771
