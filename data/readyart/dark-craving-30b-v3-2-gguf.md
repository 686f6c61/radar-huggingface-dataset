# ReadyArt/Dark-Craving-30B-v3.2-GGUF

## Resumen

Dark-Craving-30B-v3.2-GGUF es una cuantizacion en formato GGUF del modelo base ReadyArt/Dark-Craving-30B-v3.2, publicado por el usuario ReadyArt en Hugging Face. Se trata de un modelo de generacion de texto de aproximadamente 30.000 millones de parametros, orientado a conversacion instructiva y roleplay de contenido para adultos, con etiquetas que declaran explicitamente NSFW, ERP, contenido explicito y "unaligned".

El modelo esta disenado para escenarios de chat multi-turno con personajes y narrativa interactiva, en lugar de tareas de razonamiento general o codigo. Su relevancia es limitada fuera de ese nicho: la model card disponible no documenta datos de entrenamiento, longitud de contexto ni resultados de benchmarks, y el repositorio registra cero descargas y cero "likes" en el momento de la consulta. La publicacion se realizo el 2 de enero de 2027 y se distribuye bajo licencia Apache 2.0.

Al tratarse de una version cuantizada del modelo base, el peso principal de la ficha recae en la compatibilidad con motores de inferencia locales (llama.cpp, Ollama, etc.) y en las advertencias sobre contenido y uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguajebasado en transformer, segun la practica habitual en este tipo de publicaciones; no confirmado en la documentacion) |
| Parametros totales | ~30.000 millones (inferido del nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (no se detallan los niveles concretos, como Q4_K_M o Q8_0, en la informacion disponible) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (derivado de ReadyArt/Dark-Craving-30B-v3.2) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo. Por el nombre y la tipologia de la publicacion (un modelo de 30B con version GGUF para inferencia local), cabe esperar un transformer denso o MoE, pero no hay confirmacion en la model card ni en los metadatos. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineamiento como RLHF, DPO o fine-tuning supervisado.

La unica innovacion observable es la propia cuantizacion en GGUF, que permite ejecutar el modelo en hardware de consumo y en entornos sin GPU dedicada mediante llama.cpp u Ollama. El modelo base se publico bajo el mismo autor (ReadyArt) y la relacion declarada es "quantized", es decir, esta ficha describe exclusivamente la version comprimida de los pesos.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay e interacciones instructivas.
- Contenido explicito y para adultos (etiquetas nsfw, explicit, ERP, adult-content, mature).
- Estilo "unaligned": el autor declara ausencia de filtros de seguridad en el comportamiento del modelo.
- Conversacion multi-turno con personajes y narrativa (conversational, roleplay).
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni uso de agentes.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Plataformas de roleplay conversacional para adultos: el modelo esta afinado para mantener personajes y narrativa en ingles, y su tamano de ~30B permite respuestas coherentes en sesiones largas, siempre que la infraestructura soporte la carga.
- Chatbots de entretenimiento en entornos controlados y con verificacion de edad: la licencia Apache 2.0 permite integrarlo en servicios propios, pero el producto debe filtrar y moderar segun la normativa aplicable.
- Generacion de ficcion interactiva y narrativa ramificada: el estilo conversational e instructivo encaja con juegos de texto y aventuras por turnos.
- Fine-tuning posterior sobre corpus propios: al publicarse en GGUF y con el modelo base disponible en safetensors, se puede adaptar con LoRA sobre la version base y luego cuantizar de nuevo.
- Evaluacion de seguridad y red-teaming de sistemas de moderacion: un modelo declarado "unaligned" sirve como generador adversarial para probar filtros de contenido.
- Investigacion sobre sesgos y comportamiento de modelos conversacionales especializados: util para estudiar como se comportan los modelos afinados en dominios sensibles sin documentacion de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~30B en GGUF requiere aproximadamente entre 16 y 20 GB en cuantizacion de 4 bits (Q4), entre 24 y 32 GB en 6-8 bits y mas de 60 GB en FP16. Las cifras son estimaciones basadas en el tamano nominal, no datos del autor.
- GPU recomendadas: NVIDIA RTX 3090/4090 (24 GB) para cuantizaciones Q4 o Q5; A6000, A100 40/80 GB o H100 para cuantizaciones mayores o FP16.
- Compatibilidad con GPU de consumo: si cabe en RTX 3090, RTX 4090 y, con cuantizaciones agresivas y offload parcial a CPU, en tarjetas de 16 GB como RTX 4080 o 4060 Ti.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros motores compatibles con GGUF; vLLM y TGI no son compatibles de forma nativa con GGUF sin conversiones adicionales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReadyArt/Dark-Craving-30B-v3.2-GGUF | ~30B (inferido) | no disponible | GGUF | Apache 2.0 | Hugging Face, 0 descargas |
| ReadyArt/Dark-Craving-30B-v3.2 (base) | ~30B (inferido) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables de roleplay 30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa tecnica con modelos equivalentes de la misma categoria.

## Limitaciones y advertencias

- Contenido explicito y para adultos: el repositorio esta marcado como "not-for-all-audiences" y no es adecuado para menores ni para entornos laborales sin controles.
- Modelo "unaligned": no incorpora filtros de seguridad, por lo que puede generar contenido ofensivo o inapropiado; requiere moderacion propia en productos.
- Riesgo de alucinacion: no se documenta evaluacion de fidelidad factual; en usos fuera del roleplay puede producir afirmaciones incorrectas.
- Solo ingles: no hay soporte declarado para castellano ni otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad del contenido generado y del cumplimiento normativo (por ejemplo, normativa de proteccion de menores y de contenidos).
- Documentacion muy escasa: sin contexto, sin benchmarks y sin datos de entrenamiento, la evaluacion tecnica es limitada.
- Repositorio sin traccion aparente: 0 descargas y 0 "likes" en el momento de la consulta, lo que reduce la confianza sobre su calidad.
- La model card incluye HTML/CSS y emojis, pero no informacion tecnica verificable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ReadyArt/Dark-Craving-30B-v3.2-GGUF
- Modelo base: https://huggingface.co/ReadyArt/Dark-Craving-30B-v3.2
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
