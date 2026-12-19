# satu1234/KisanMitra

## Resumen

KisanMitra es un proyecto de modelo de asesoramiento agricola multilingue desarrollado por el usuario satu1234, orientado a proporcionar orientacion agraria accesible en ingles, hindi y kannada. Segun la model card, el modelo esta pensado para responder preguntas cotidianas de asesoramiento agricola en los idiomas que usan los agricultores.

El proyecto se encuentra en fase de desarrollo: la model card indica que se planea un fine-tune de Qwen2.5-1.5B y que los pesos se anadiran al repositorio a medida que avance el entrenamiento. En el momento de la consulta, el repositorio no contiene pesos descargables ni configuracion de pipeline, y no se declara licencia.

Su relevancia radica en el enfoque de dominio especifico (agricultura) y multilingue con enfasis en idiomas indios, desarrollado para el HackCulture Adaptive Intelligence Challenge. La informacion publicada es muy limitada, por lo que la mayoria de especificaciones tecnicas no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se planea fine-tune de Qwen2.5-1.5B) |
| Parametros totales | no disponible (modelo base planificado: 1.500 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), hindi (hi), kannada (kn) |
| Licencia | no disponible |
| Formato de pesos | no disponible (los pesos se anadiran al repositorio segun avance el entrenamiento) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo. Indica unicamente que se planea un fine-tune de Qwen2.5-1.5B, un modelo transformer de 1.500 millones de parametros, y que el entrenamiento esta en curso. No se especifica si se emplea alguna tecnica de adaptacion (LoRA, QLoRA, fine-tune completo) ni la longitud de contexto resultante.

Respecto a los datos, la model card menciona que el modelo se esta desarrollando con el dataset Adaption, sin detallar numero de tokens, composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto en ingles, hindi y kannada orientada a asesoramiento agricola.
- Respuesta a preguntas cotidianas de agricultores (el dominio declarado es farm-advisory).
- Soporte multilingue limitado a los tres idiomas indicados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo de razonamiento extendido: no disponible.

## Casos de uso

- Asesoramiento agricola en hindi y kannada: el modelo esta disenado para responder consultas de agricultores en sus idiomas locales, lo que reduce la barrera linguistica en zonas rurales de India donde el hindi y el kannada son predominantes.
- Consultas sobre practicas de cultivo: puede utilizarse como asistente conversacional para resolver dudas sobre siembra, riego o cosecha, siempre que el fine-tune se complete con datos de dominio.
- Atencion al cliente para cooperativas agricolas: integrado en un chatbot de una cooperativa, permitiria gestionar preguntas frecuentes en tres idiomas sin personal multilingue.
- Extension agraria digital: como componente de una aplicacion movil de extension agricola que ofrezca respuestas rapidas en texto a consultas de campo.
- Traduccion asistida de material tecnico agrario: al cubrir ingles, hindi y kannada, podria apoyar la adaptacion de guias tecnicas entre estos idiomas, aunque no se declara una capacidad de traduccion especifica.
- Prototipado de asistentes de dominio: por su tamano previsto (1.500 millones de parametros), seria desplegable en hardware modesto para experimentacion en entornos con recursos limitados, una vez publicados los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 1.500 millones de parametros, la inferencia en precision completa requeriria del orden de 3-4 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1-1,5 GB, pero estos valores son estimaciones genericas y no datos publicados del proyecto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (previsiblemente si, dado el tamano del modelo base planificado, pero sin confirmacion).
- Opciones de despliegue: no disponible (no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| KisanMitra | no disponible (base planificada Qwen2.5-1.5B) | no disponible | en, hi, kn | no disponible | no publicados |
| Qwen2.5-1.5B | 1.500 millones | no disponible en la informacion | multilingue | no disponible en la informacion | publicados |
| Modelos de asesoramiento agricola especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de dominio agricola no esta disponible en la informacion proporcionada. El unico punto de referencia claro es Qwen2.5-1.5B, del que KisanMitra seria un fine-tune segun la model card.

## Limitaciones y advertencias

- El proyecto esta en desarrollo: no hay pesos publicados, por lo que el modelo no es utilizable actualmente.
- No se declara licencia, lo que impide determinar las condiciones de uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de calidad.
- El soporte linguistico se limita a ingles, hindi y kannada; no se documenta cobertura de otros idiomas.
- Al tratarse de un fine-tune de un modelo de 1.500 millones de parametros, su capacidad de razonamiento complejo sera previsiblemente limitada en comparacion con modelos de mayor tamano, aunque no hay datos publicados que lo confirmen.
- No se especifica la longitud de contexto, lo que dificulta planificar su uso en conversaciones largas o documentos extensos.
- La informacion de la model card es escasa y no permite validar la calidad del asesoramiento agricola ofrecido.

## Enlaces

- Hugging Face: https://huggingface.co/satu1234/KisanMitra
- GitHub del proyecto: https://github.com/SatyamPote/KisanMitra
