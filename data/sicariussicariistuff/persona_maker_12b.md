# SicariusSicariiStuff/Persona_Maker_12B

## Resumen

Persona_Maker_12B es un ajuste fino (fine-tune) del modelo Mistral-Nemo-Instruct-2407 de Mistral AI, desarrollado por el usuario SicariusSicariiStuff. Está especializado en la generación automática de fichas de personaje en formato SICAtxt, un esquema estructurado propio del autor pensado para roleplay y creación de personajes. El modelo toma como entrada una descripción breve o un concepto y produce una ficha completa con campos como rasgos, gustos, disgustos, manías, objetivos, escenario, ambientación y saludo inicial.

Con 12.247.802.880 parámetros (aproximadamente 12B), el modelo hereda la arquitectura transformer densa de Mistral Nemo y su ventana de contexto nativa, aunque el autor indica un límite práctico de 16k tokens para esta variante. Es relevante para la comunidad de roleplay y generación de personajes porque automatiza una tarea que normalmente requiere escritura manual extensa, y porque funciona sin system prompt y con valores por defecto de min_P, lo que simplifica su integración en interfaces de chat.

La licencia Apache 2.0 y su compatibilidad con text-generation-inference y endpoints lo hacen desplegable en infraestructura estándar. El autor ofrece también una variante de 24B basada en Mistral-Small-3.1 orientada a contextos largos, mientras que esta versión de 12B se presenta como más creativa y adecuada para lore de fandoms como Morrowind.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Mistral-Nemo-Instruct-2407) |
| Parámetros totales | 12.247.802.880 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 16k tokens (límite práctico indicado por el autor); contexto nativo del base no disponible en la información |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Nemo-Instruct-2407, un transformer denso de Mistral AI con aproximadamente 12B parámetros. Sobre esa base, el autor ha realizado un fine-tune orientado a la generación de fichas SICAtxt, un formato estructurado con secciones fijas (Persona, Traits, Likes, Dislikes, Quirks, Goals, Scenario, World_Setting, Greeting). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal no reside en la arquitectura, sino en la especialización funcional: el modelo siempre rellena todos los campos del esquema SICAtxt, lo que garantiza salidas con sustancia y facilita su edición posterior. El autor menciona que el modelo está entrenado con lore de Morrowind y fandoms, lo que explica su comportamiento más creativo y menos contenido que la variante de 24B. También se indica que funciona correctamente sin system prompt y con min_P por defecto. No se dispone de información sobre decodificación especulativa, atención lineal ni otras optimizaciones técnicas.

## Capacidades

- Generación de fichas de personaje completas en formato SICAtxt, con todos los campos poblados de forma automática.
- Generación de texto creativo y narrativo orientado a roleplay, con tono adaptable y capacidad de improvisación.
- Creación de escenarios y ambientaciones (Scenario, World_Setting) a partir de conceptos breves.
- Generación de saludos iniciales (Greeting) para iniciar conversaciones de roleplay.
- Funcionamiento sin system prompt, lo que simplifica su uso en interfaces de chat convencionales.
- Compatibilidad con parámetros de muestreo por defecto, incluido min_P.
- Capacidad de extracción y adaptación de información desde entradas de lore de fandoms (Morrowind y similares).
- Soporte de conversación multi-turno en formato ChatML.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación rápida de fichas de personaje para plataformas de roleplay: el modelo produce una ficha SICAtxt completa a partir de una idea breve, lo que reduce el tiempo de preparación de una sesión de rol de horas a segundos.
- Creación de personajes para novelas o guiones: el escritor introduce un concepto y obtiene rasgos, objetivos y manías que sirven como punto de partida editable para desarrollar personajes con profundidad.
- Poblar mundos de ficción con elencos de personajes: dado que el modelo siempre rellena todos los campos, se pueden generar decenas de fichas coherentes para un mismo escenario y mantener consistencia en la ambientación.
- Adaptación de lore existente a fichas estructuradas: el modelo puede tomar entradas de wikis de fandoms (como Morrowind) y convertirlas en fichas SICAtxt listas para usar en roleplay, gracias a su entrenamiento específico en ese tipo de contenido.
- Generación de contenido para comunidades de rol en línea: administradores de servidores pueden usar el modelo para crear personajes no jugadores (NPC) con trasfondo completo y saludos iniciales coherentes con la ambientación del servidor.
- Prototipado de asistentes conversacionales con personalidad: el modelo permite generar y probar rápidamente personalidades estructuradas para chatbots, con campos de rasgos y objetivos que definen el comportamiento del asistente.
- Educación y talleres de escritura creativa: el modelo sirve como herramienta de apoyo para que estudiantes generen borradores de personajes y luego los refinen, trabajando con una estructura clara y editable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo denso de 12B en fp16 se requieren aproximadamente 24-25 GB, y en cuantización de 4 bits alrededor de 7-8 GB, aunque estas cifras son estimaciones generales no confirmadas por el autor.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs profesionales como A100 o H100 y en consumer de gama alta con suficiente VRAM.
- Compatibilidad con GPU de consumo: no confirmada oficialmente; con cuantización agresiva podría caber en GPUs de 8-12 GB, pero no hay datos del autor.
- Opciones de despliegue: text-generation-inference (TGI) y transformers según los tags del repositorio; no se documentan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Persona_Maker_12B | 12,25B | 16k (práctico) | Fichas SICAtxt, roleplay, lore de fandoms | Apache 2.0 | Hugging Face |
| Persona_Maker_24B | no disponible | largo (según autor) | Fichas SICAtxt, contextos largos, más contenido | no disponible en la información | Hugging Face |
| Mistral-Nemo-Instruct-2407 | ~12B | no disponible en la información | Instrucción general | Apache 2.0 | Hugging Face |

La comparación principal que ofrece el propio autor es con su variante de 24B: el 12B es más creativo y adecuado para lore de Morrowind, mientras que el 24B maneja mejor contextos largos y es más contenido. Frente al modelo base Mistral-Nemo-Instruct, el 12B sacrifica generalidad a cambio de especialización en fichas SICAtxt.

## Limitaciones y advertencias

- Ventana de contexto práctica limitada a 16k tokens, lo que impide procesar registros de chat o entradas de wiki extensas; el autor recomienda la variante de 24B para esos casos.
- Entrenado principalmente en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación en la generación de lore y detalles de personajes, especialmente en fandoms poco documentados.
- El modelo está orientado a un formato muy específico (SICAtxt); fuera de ese esquema su comportamiento puede degradarse.
- El autor lo describe como "más salvaje" y con "certificado de degeneración", lo que sugiere salidas potencialmente incoherentes o excesivas en algunos contextos.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan evaluaciones de seguridad ni filtros de contenido.
- No se dispone de información sobre sesgos específicos, datos de entrenamiento ni evaluaciones de robustez.
- La fecha de creación del repositorio (2026) y la referencia del autor a "finales de 2026" deben tomarse como datos de la model card, no verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicariusSicariiStuff/Persona_Maker_12B
- Variante de 24B: https://huggingface.co/SicariusSicariiStuff/Persona_Maker_24B
- Repositorio de fichas SICAtxt: https://huggingface.co/SicariusSicariiStuff/Roleplay_Cards
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
