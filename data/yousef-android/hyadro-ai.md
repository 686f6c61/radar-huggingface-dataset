# yousef-android/Hyadro-AI

## Resumen

Hyadro-AI (هيادرو) es un ajuste fino mediante LoRA del modelo Qwen2.5-1.5B-Instruct, desarrollado por Yousef El-Sayed (@yousef-android), orientado a conversacion en dialecto arabe egipcio coloquial. El modelo parte de una base de 1.500 millones de parametros con arquitectura transformer decoder-only y hereda la ventana de contexto de su modelo base, aunque el autor no la explicita en la model card. Su proposito no es el conocimiento general ni la generacion de codigo, sino el small talk en egipcio, la explicacion de jerga y memes locales, y la conversion de peticiones de imagen en arabe a prompts en ingles listos para un modelo de difusion.

El modelo se entreno sobre aproximadamente 2.900 ejemplos que combinan conversaciones de OASST2 traducidas al dialecto egipcio con datos escritos a mano para la personalidad, el humor, la explicacion de expresiones egipcias y la descripcion de imagenes. La capa que transporta la personalidad se repitio tres veces durante el entrenamiento para que no se diluyera entre los datos generales. Es un proyecto pequeno, con cero descargas y cero likes en el momento de la consulta, lo que lo situa como un experimento personal mas que como un modelo listo para produccion.

Su relevancia es acotada pero concreta: cubre un nicho linguistico poco atendido (arabe egipcio coloquial) con un modelo de 1.5B parametros que cabe en hardware de consumo y se distribuye con licencia Apache-2.0. Resulta util como banco de pruebas para fine-tuning de dialectos y para aplicaciones de entretenimiento o asistentes conversacionales informales en egipcio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA anade un numero no disponible de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en el repositorio Hyadro-AI-GGUF; otros tipos no disponibles |
| Idiomas soportados | Arabe (con enfasis en dialecto egipcio); arabe estandar mas debil segun el autor |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Libreria | transformers, PEFT (LoRA) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct y aplica un ajuste fino con LoRA de rango r=16 y alpha=32 sobre todas las capas lineales, en precision fp16, con un tamano de lote efectivo de 16 (2 x 8 pasos de acumulacion), longitud maxima de secuencia de 1.024 tokens y dos epocas de entrenamiento sobre una unica GPU de consumo. El autor indica que tanto el script de entrenamiento como el de construccion del GGUF y el del servidor estan publicados y que el entrenamiento es reproducible desde cero.

El dataset combina aproximadamente 2.900 ejemplos: conversaciones de OASST2 traducidas al dialecto egipcio y datos redactados manualmente para la personalidad, el humor, los memes, la explicacion de expresiones egipcias y la descripcion de imagenes. La capa de datos de personalidad se repitio tres veces para evitar que se diluyera. No se menciona el uso de RLHF ni DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el valor diferencial esta en el corpus dialectal y en el formateo de prompts de imagen, no en la arquitectura.

## Capacidades

- Generacion de texto conversacional en dialecto arabe egipcio coloquial.
- Humor y memes egipcios: el modelo esta entrenado para reconocer y producir chistes locales, sin insultos ni contenido hiriente segun el autor.
- Explicacion de jerga y expresiones egipcias.
- Conversion de una peticion de imagen en arabe a un prompt descriptivo en ingles para modelos de difusion.
- Respuestas practicas y breves; el modelo tiende a frases cortas y hay que pedirle explicitamente que se extienda.
- Formato de chat mediante plantilla de chat de transformers (apply_chat_template).
- Compatibilidad con API estilo OpenAI a traves de un Space de Hugging Face (endpoint /v1/chat/completions).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito segun la informacion disponible.

## Casos de uso

- Asistente conversacional informal en egipcio: el modelo mantiene conversaciones multi-turno en dialecto egipcio para aplicaciones de entretenimiento, chatbots de marca con tono local o comunidades de habla egipcia, aprovechando su entrenamiento especifico en coloquialismos.
- Generacion de prompts de imagen: un usuario escribe en arabe lo que quiere ver y el modelo devuelve un prompt en ingles listo para un modelo de difusion, lo que simplifica el flujo para creadores que no dominan el ingles.
- Explicacion de jerga y memes: util en herramientas educativas o de traduccion cultural que expliquen expresiones egipcias a hablantes de otros dialectos o a estudiantes de arabe.
- Prototipado de fine-tuning dialectal: sirve como referencia reproducible (scripts publicados, LoRA r=16) para equipos que quieran adaptar modelos pequenos a otras variedades del arabe.
- Demo ligera en hardware de consumo: al ser un modelo de 1.5B con version GGUF Q4_K_M, puede desplegarse en un portatil con Ollama o LM Studio para demos locales sin GPU dedicada.
- Filtro de tono y localizacion: puede emplearse para reescribir respuestas genericas en un registro egipcio cercano antes de mostrarlas al usuario final en productos de mensajeria.
- Generacion de contenido humoristico para redes: produccion de chistes y respuestas ingeniosas en egipcio para cuentas o bots de comunidad, con supervision humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 3 GB solo para los pesos de un modelo de 1.5B, mas overhead de activaciones y cache KV; el autor no publica cifras concretas.
- Version GGUF Q4_K_M: reduce el peso a aproximadamente 1 GB, apta para CPU y GPUs de gama baja.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4090) para fp16; el autor menciona haber entrenado en una GPU de consumo no especificada.
- Cabe en GPU consumer: si, incluso en equipos sin GPU dedicada usando la version GGUF cuantizada.
- Opciones de despliegue: transformers con PEFT, llama.cpp, Ollama (ollama run hf.co/yousef-android/Hyadro-AI-GGUF:Q4_K_M), LM Studio y un servidor compatible con la API de OpenAI desplegado en un Space de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hyadro-AI | 1.5B (base) + LoRA | No disponible | Chat en dialecto egipcio y prompts de imagen | Apache-2.0 | Hugging Face (repo propio y GGUF) |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens (segun el modelo base) | Asistente general multilingue | Apache-2.0 | Hugging Face |
| Modelos dialectales arabes de mayor tamano | Variable | Variable | Arabe general o dialectal | Variable | Hugging Face |

La comparacion directa con alternativas especializadas en dialecto egipcio no esta disponible en la informacion proporcionada. Frente a su modelo base, Hyadro-AI gana en registro coloquial egipcio y en la tarea de conversion a prompts de imagen, pero pierde conocimiento general y capacidad multilingue al haber sido ajustado sobre un corpus muy pequeno y especifico.

## Limitaciones y advertencias

- Riesgo de alucinacion elevado: el autor advierte explicitamente de que puede equivocarse en datos facticos y que no debe usarse para informacion medica, legal o financiera.
- Sesgo dialectal: el modelo esta fuertemente orientado al egipcio coloquial; el arabe estandar funciona peor, lo que limita su uso con audiencias de otros paises.
- Tamano reducido: con 1.5B parametros, pierde frente a modelos grandes en preguntas complejas, razonamiento y conocimiento enciclopedico.
- Sin capacidades de codigo, tool calling ni agentes: no es adecuado para automatizacion tecnica ni pipelines que requieran function calling.
- Corpus de entrenamiento muy pequeno (unos 2.900 ejemplos), lo que aumenta el riesgo de sobreajuste a la personalidad y de respuestas repetitivas.
- Tendencia a respuestas cortas: hay que pedir explicitamente detalle si se necesita una explicacion extensa.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; el autor pide mencionar la fuente. Conviene verificar las condiciones del modelo base Qwen2.5-1.5B-Instruct, tambien Apache-2.0.
- Madurez del proyecto: cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados; tratarlo como experimental y validar su comportamiento antes de cualquier despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yousef-android/Hyadro-AI
- Repositorio GGUF: https://huggingface.co/yousef-android/Hyadro-AI-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Perfil del autor: https://huggingface.co/yousef-android
- Dataset de referencia citado: OASST2 (OpenAssistant Conversations Dataset)
