# Sepeix/DreamyAI-Open-3B

## Resumen

DreamyAI-Open-3B es un modelo de lenguaje de 3.212.749.824 parámetros (3,21B) desarrollado por Sepeix, presentado como el primer modelo de pesos abiertos de la serie DreamyAI Open. Está construido sobre la arquitectura Llama y está orientado a despliegue local rápido, con enfasis en programacion, ingenieria de sistemas, razonamiento controlable paso a paso y tool calling nativo. El modelo se entreno en una unica RTX 3090 Ti, lo que da una idea del caracter artesanal y experimental del proyecto: el propio autor advierte en la model card que no puede garantizar que el modelo sea bueno y anima a la comunidad a hacer fine-tuning.

La propuesta tecnica mas distintiva es el control del esfuerzo de razonamiento mediante la directiva `ACTIVE_REASONING_EFFORT: low | high | max` en el system prompt, que modula la profundidad del razonamiento que el modelo emite dentro de bloques con etiquetas think antes de responder. Ademas, emite bloques JSON estructurados para tool calling e integra respuestas de herramientas externas.

La longitud de contexto entrenada es de 4096 tokens, con la posibilidad (no garantizada) de soportar hasta 16k. La licencia es CC-BY-SA 4.0, los pesos se distribuyen en FP16 Safetensors (con conversion a GGUF para llama.cpp) y el modelo esta etiquetado unicamente para ingles, aunque la model card menciona cierto enfoque en flujos tecnicos en polaco (parcial) y aleman. Con 154 descargas y 0 likes en el momento de la consulta, se trata de un modelo de nicho, muy reciente y con validacion comunitaria practicamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 3.212.749.824 (3,21B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens entrenados; posible soporte hasta 16k segun el autor |
| Tipos de cuantizacion | FP16 Safetensors; GGUF (ejemplo Q4_K_M en la model card); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (oficial); polaco parcial y aleman mencionados para flujos tecnicos |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | Safetensors (FP16) y GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo Llama, con 3.212.749.824 parametros en FP16. No se trata de un modelo MoE: todos los parametros estan activos en cada pasada. La model card no detalla el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni el tipo de atencion (por ejemplo, GQA), por lo que esos datos deben considerarse no disponibles. Tampoco se especifica si se aplicaron tecnicas como RoPE escalado para extender el contexto mas alla de los 4096 tokens entrenados.

Respecto al entrenamiento, la informacion publicada es muy escasa: se indica que se entreno en una RTX 3090 Ti y que esta afinado para programacion (C++, Rust, C#, Python, SQL) y arquitectura de sistemas, pero no se documentan el volumen de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o SFT. La innovacion tecnica mas destacable es el mecanismo de razonamiento controlable por directiva en el system prompt, combinado con un formato estructurado de tool calling basado en bloques JSON y en la integracion de respuestas de herramientas. No se mencionan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno mediante chat template de transformers.
- Razonamiento controlable paso a paso: el modelo "piensa" dentro de bloques con etiquetas think antes de responder, con profundidad ajustable mediante `ACTIVE_REASONING_EFFORT: low | high | max`.
- Tool calling nativo: emite bloques `<tool_call>` con JSON estructurado e integra salidas `<tool_response>`.
- Programacion en C++, Rust, C#, Python y SQL, con enfasis en ingenieria de sistemas y arquitectura de software.
- Razonamiento multi-paso orientado a agentes, apoyado en el modo de razonamiento y en el tool calling.
- Capacidades multilingues limitadas: ingles como idioma principal, con polaco parcial y aleman en contextos tecnicos.
- Despliegue local eficiente gracias a su tamano de 3,21B, compatible con llama.cpp y GGUF.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y explicar codigo en C++, Rust, C#, Python y SQL, y su tamano de 3,21B permite ejecutarlo en una GPU de consumo con cuantizacion Q4_K_M, lo que lo hace util para entornos sin conexion o con requisitos de privacidad.
- Agente con tool calling en pipelines de automatizacion: al emitir bloques JSON estructurados de tool call e integrar respuestas de herramientas, puede encadenarse con funciones externas (consulta de APIs, ejecucion de comandos, acceso a bases de datos) en flujos de agentes.
- Razonamiento controlable para tareas de distinta complejidad: la directiva de esfuerzo permite usar el modo low para respuestas rapidas de bajo coste y el modo max para depuracion de logica o analisis de arquitectura, ajustando latencia y calidad segun la tarea.
- Asistencia en ingenieria de sistemas: puede ayudar a redactar scripts de automatizacion, revisar configuraciones y proponer estructuras de proyectos, aprovechando su enfoque en flujos tecnicos.
- Prototipado y experimentacion academica: al ser un modelo pequeno, abierto y con licencia CC-BY-SA 4.0, es adecuado para fine-tuning e investigacion sobre razonamiento controlable y formatos de tool calling.
- Chatbot tecnico embebido en herramientas de desarrollo: con 4096 tokens de contexto puede gestionar conversaciones de varias interacciones sobre un mismo fichero o modulo, integrandose en editores o CLIs mediante llama.cpp.
- Generacion de documentacion tecnica y explicaciones de codigo: su entrenamiento en lenguajes de sistemas permite producir comentarios, guias y descripciones de arquitectura a partir de fragmentos de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6,5 GB solo para pesos (3,21B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, en torno a 8-10 GB para contexto completo de 4096 tokens.
- VRAM estimada en cuantizacion Q4_K_M (GGUF): aproximadamente 2-2,5 GB para pesos, con margen para cache KV; cabe comodamente en GPUs de 6-8 GB.
- GPU recomendadas: RTX 3090 Ti (la usada para entrenar), RTX 4090, A100 o H100 para FP16 sin problemas; RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 para cuantizaciones GGUF.
- Cabe en GPU de consumo: si, tanto en FP16 en tarjetas de 12 GB o mas como en Q4_K_M en tarjetas de 6-8 GB.
- Opciones de despliegue: transformers (FP16), llama.cpp / llama-cli con GGUF, y por los tags del repositorio tambien text-generation-inference y endpoints compatibles; Ollama y vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DreamyAI-Open-3B | 3,21B | 4096 (hasta 16k segun autor) | CC-BY-SA 4.0 | Hugging Face, GGUF | Razonamiento controlable y tool calling; sin benchmarks |
| Llama 3.2 3B Instruct | 3,21B | 128k | Llama 3.2 Community License | Hugging Face, GGUF, amplio ecosistema | Arquitectura y tamano identicos; contexto muy superior y benchmarks publicos |
| Qwen2.5 3B Instruct | 3,09B | 32k | Apache 2.0 | Hugging Face, GGUF, vLLM, Ollama | Multilingue amplio y buen rendimiento en codigo; benchmarks publicos |
| Phi-3.5-mini Instruct | 3,8B | 128k | MIT | Hugging Face, GGUF, amplio ecosistema | Mayor tamano, contexto largo y validacion comunitaria extensa |

La comparativa se basa en caracteristicas publicas de modelos de la misma categoria; no se dispone de resultados de benchmarks de DreamyAI-Open-3B para comparar rendimiento real. Frente a sus competidores, la principal desventaja es la ausencia de validacion y de contexto largo, y la principal ventaja diferencial es el control explicito del esfuerzo de razonamiento y un formato de tool calling documentado.

## Limitaciones y advertencias

- El propio autor declara que no puede garantizar la calidad del modelo y anima a la comunidad a hacer fine-tuning; se trata de un modelo experimental con 0 likes y escasa validacion.
- No hay benchmarks publicados, por lo que no existe evidencia objetiva de su rendimiento en codigo, matematicas o razonamiento.
- Contexto entrenado de solo 4096 tokens; el posible soporte hasta 16k no esta garantizado y podria degradar la coherencia.
- Idioma principal unicamente ingles; el polaco es parcial y el aleman se menciona solo para flujos tecnicos, por lo que no es fiable para uso general multilingue.
- Riesgo de alucinacion inherente a un modelo de 3,21B sin fases de alineacion documentadas (no se confirma RLHF ni DPO).
- La licencia CC-BY-SA 4.0 permite uso comercial, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; se desconoce el filtrado del dataset de entrenamiento.
- El formato de razonamiento y tool calling depende de seguir exactamente las directivas del system prompt; prompts fuera de ese formato pueden degradar el comportamiento.
- Algunos tags del repositorio (text-generation-inference, endpoints compatibles) no estan confirmados con documentacion detallada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Sepeix/DreamyAI-Open-3B
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales sobre este modelo.
