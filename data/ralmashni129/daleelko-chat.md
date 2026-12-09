# Ralmashni129/daleelko-chat

## Resumen

Daleelko-chat (دليلكو) es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, desarrollado por Ralmashni129 (Rana Al-Mashni) en el marco de un curso de posgrado. Su proposito es actuar como asistente conversacional turistico especializado en la ciudad de Belen (Palestina), respondiendo en arabe e ingles a preguntas sobre lugares de interes, restaurantes, hoteles, artesania y transporte local.

El modelo parte de una base compacta de 0,5 mil millones de parametros (494.032.768 exactos segun los pesos en safetensors) y se ha entrenado sobre un conjunto de datos propio de 157 pares pregunta-respuesta distribuidos en 37 temas, todos ellos relacionados con Belen. No se trata de un modelo de proposito general, sino de un asistente de dominio cerrado que declina responder cuando la consulta queda fuera de su ambito de conocimiento.

Su relevancia es principalmente academica y demostrativa: ilustra como un modelo pequeno puede especializarse en un dominio vertical con recursos minimos (entrenamiento en Google Colab, 6 epocas, tasa de aprendizaje 0,0002). No obstante, su tamano reducido y la escasez de datos de entrenamiento limitan seriamente su robustez en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con LoRA |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens, aunque no se confirma para este adaptador) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantizaciones GGUF/AWQ, pero no se documentan para este adaptador) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA sobre Qwen2.5-0.5B-Instruct) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2 con atencion causal estandar y mecanismos de RoPE para codificacion posicional. El ajuste fino se realizo en Google Colab con 6 epocas y una tasa de aprendizaje de 0,0002, sobre un conjunto de datos propio denominado daleelko-data compuesto por 37 temas y 157 ejemplos de pares pregunta-respuesta en arabe e ingles, centrados exclusivamente en informacion turistica de Belen.

No se documentan detalles sobre la composicion exacta del dataset, el numero de tokens de entrenamiento, el rango de LoRA utilizado, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica si el entrenamiento incluyo etapas de alineacion adicionales. La innovacion tecnica es minima: se trata de un caso de especializacion de dominio mediante fine-tuning supervisado de bajo rango sobre un modelo base ya instruido.

## Capacidades

- Generacion de texto conversacional en arabe e ingles sobre temas turisticos de Belen.
- Respuesta a preguntas sobre lugares de interes, restaurantes, hoteles, artesania y transporte local.
- Declinacion explicita de consultas fuera de su dominio de conocimiento (el modelo "se disculpa" cuando no sabe).
- Capacidad multilingue limitada a arabe e ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Asistente turistico de mostrador en oficinas de informacion de Belen: el modelo puede responder en arabe e ingles a preguntas frecuentes de visitantes sobre itinerarios, horarios de lugares emblematicos y opciones de restauracion, gracias a su especializacion en el dominio.
- Chatbot embebido en una web municipal o de turismo: al ser un modelo de 0,5B, puede desplegarse en infraestructura modesta y servir respuestas predefinidas sobre la ciudad sin coste elevado de inferencia.
- Guia interactiva para visitantes internacionales: la combinacion de arabe e ingles permite atender tanto a turistas locales como extranjeros en una unica interfaz.
- Demostracion academica de fine-tuning con LoRA: sirve como ejemplo reproducible de como especializar un modelo pequeno con un dataset minimo en un entorno de recursos limitados (Colab).
- Prototipo de asistente para comercios locales: una tienda de artesania o un hotel podria adaptar el enfoque para responder preguntas sobre sus servicios, reutilizando la base Qwen2.5-0.5B.
- Filtro de consultas fuera de dominio: su comportamiento de declinacion ante preguntas ajenas a Belen lo hace util como capa de triaje en un sistema mayor de atencion al visitante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en precision fp16 ocupa aproximadamente 1 GB de pesos; en cuantizacion de 4 bits puede reducirse a unos 300-400 MB. El adaptador LoRA anade una sobrecarga minima.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o incluso una GTX 1650 pueden ejecutar el modelo en fp16 o cuantizado.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM; tambien puede ejecutarse en CPU con llama.cpp u Ollama con latencia aceptable.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y transformers con PEFT para cargar el adaptador LoRA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia baja en GPU consumer, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Daleelko-chat | 0,5B | no disponible | ar, en | Apache 2.0 | Especializado en turismo de Belen mediante LoRA |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens | multilingue | Apache 2.0 | Modelo base de proposito general, sin especializacion |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | multilingue | Apache 2.0 | Alternativa de mayor capacidad para tareas generales |
| SmolLM2-360M-Instruct | 0,36B | 8.192 tokens | en (principalmente) | Apache 2.0 | Modelo pequeno comparable en tamano, sin especializacion turistica |

## Limitaciones y advertencias

- Entrenado exclusivamente con 157 ejemplos sobre 37 temas, lo que limita gravemente su cobertura y robustez; es probable que falle ante variaciones de formulacion no vistas en entrenamiento.
- Riesgo alto de alucinacion: al ser un modelo de 0,5B con datos escasos, puede generar informacion incorrecta sobre lugares, horarios o servicios de Belen.
- Dominio cerrado: declina responder fuera de su ambito, lo que puede resultar frustrante si el usuario espera un asistente general.
- Cobertura limitada a arabe e ingles; no soporta castellano ni otros idiomas.
- No se documentan sesgos especificos, pero al derivar de Qwen2.5 puede heredar sesgos del modelo base y de los datos de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo no esta validada para produccion; se recomienda evaluacion exhaustiva antes de desplegarlo.
- No se documentan limitaciones de contexto especificas para el adaptador; se desconoce si el fine-tuning altero la ventana efectiva del modelo base.
- El modelo fue creado en el marco de un curso academico y no cuenta con validacion externa ni mantenimiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ralmashni129/daleelko-chat
- Dataset de entrenamiento: https://huggingface.co/datasets/Ralmashni129/daleelko-data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
