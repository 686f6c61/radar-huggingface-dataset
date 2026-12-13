# ostamand/RollMind-v1-gemma3-12b

## Resumen

RollMind-v1 es un ajuste fino del modelo Gemma 3 de 12.000 millones de parametros, desarrollado por el usuario ostamand y publicado bajo licencia Apache 2.0. Su objetivo es actuar como motor de reglas especializado en el Manual del Jugador de Dungeons & Dragons de 2024, evitando los dos problemas clasicos de los modelos genericos en este dominio: la alucinacion de reglas y la mezcla de ediciones (2014 frente a 2024). El modelo parte de una arquitectura transformer multimodal de Google (Gemma 3), aunque el ajuste se orienta exclusivamente a generacion de texto conversacional en ingles.

La propuesta tecnica se apoya en dos fases: una adaptacion de dominio mediante preentrenamiento continuado sobre el texto completo del PHB 2024, y una alineacion por instrucciones con miles de escenarios sinteticos generados via Vertex AI. Destaca un mecanismo de etiquetas `[ROLL]XdY[/ROLL]` que delega la tirada real de dados a la aplicacion anfitriona, y un modo de razonamiento consciente del personaje que inyecta el perfil (clase, nivel, caracteristicas) en el prompt para calcular CD de conjuros y bonificadores de ataque.

Con 12.187.325.040 parametros y un repositorio de 24,4 GB, es un modelo de tamano medio que puede ejecutarse en una sola GPU de gama alta o cuantizado en hardware de consumo. Es relevante ahora porque demuestra un patron replicable: especializacion vertical de un modelo abierto mediante preentrenamiento continuado mas SFT sintetico, con guardrails de rechazo integrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 3), ajustado para text-generation |
| Parametros totales | 12.187.325.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Gemma 3) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (formato base bfloat16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3, un transformer multimodal (image-text-to-text) de Google, y se distribuye mediante la libreria transformers con pesos en safetensors. El ajuste fino se realizo en dos etapas. La primera, adaptacion de dominio, consistio en preentrenamiento continuado sobre el 100 % del texto del Manual del Jugador 2024, procesado en fragmentos semanticos de aproximadamente 3000 caracteres con jerarquia de encabezados preservada para mantener el contexto normativo. La segunda, alineacion por instrucciones (SFT), empleo un dataset sintetico generado con Vertex AI (Gemini 3 Flash Preview) que incluye pares de pregunta-respuesta contextuales (5-7 por fragmento, con perfiles de personaje aleatorizados), ejemplos de sintesis de tiradas con etiquetas `[ROLL]`, escenarios de mesa (subida de nivel, multiclase, condiciones de combate) y un conjunto de rechazo para preguntas de conocimiento general y acciones imposibles segun las reglas. El dataset final se agrego mediante muestreo estratificado para equilibrar reglas basicas, combate tactico y comportamiento de tirada funcional.

La innovacion mas destacable es el sistema de tiradas funcionales: en lugar de que el modelo invente resultados de dados, emite etiquetas `[ROLL]8d6[/ROLL]` que la aplicacion intercepta para ejecutar una tirada criptografica real. Tambien es reseñable el calculo dinamico de dificultades a partir del perfil de personaje inyectado en el prompt (por ejemplo, CD 15 para un mago de nivel 5 con INT 18). No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional especializada en reglas de D&D 2024 (RAW).
- Razonamiento consciente del personaje: calcula CD de conjuros, bonificadores de ataque y otros valores derivados a partir del perfil inyectado.
- Sistema de tiradas funcionales mediante etiquetas `[ROLL]XdY[/ROLL]` para delegar la aleatoriedad a la aplicacion.
- Logica de upcasting (lanzamiento a niveles superiores) y escalado de trucos (cantrips) por nivel de personaje.
- Cobertura de mecanicas nuevas de 2024: Weapon Masteries, Heroic Inspiration, Crafting y reglas revisadas de Exhaustion.
- Soporte de escenarios de mesa: subida de nivel, multiclase, condiciones de combate (grappled, prone, incapacitated).
- Guardrails de rechazo: declina preguntas de conocimiento general y acciones imposibles segun las reglas.
- Capacidad multimodal latente heredada de Gemma 3 (image-text-to-text), aunque el ajuste se centra en texto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Asistente de mesa en tiempo real: el modelo responde consultas de reglas durante una partida inyectando el perfil del personaje en el prompt, de modo que devuelve CDs y bonificadores correctos sin que el master tenga que consultar el manual.
- Motor de combate en aplicaciones VTT (virtual tabletop): la aplicacion intercepta las etiquetas `[ROLL]` y ejecuta tiradas reales, garantizando imparcialidad mecanica en el calculo de daño y salvaciones.
- Generacion de encuentros equilibrados: dado el nivel y composicion del grupo, el modelo puede razonar sobre umbrales de dificultad y sugerir criaturas coherentes con las reglas de 2024.
- Soporte a la creacion de personajes: guia paso a paso en eleccion de clase, subclase, dotes y equipo, aplicando las reglas revisadas de Crafting y Weapon Masteries.
- Resolucion de disputas de reglas: al estar alineado con el PHB 2024 y entrenado para rechazar acciones imposibles, sirve como arbitro de referencia en mesas donde conviven jugadores de distintas ediciones.
- Herramienta educativa para nuevos jugadores: explica mecanicas (Heroic Inspiration, Exhaustion) con ejemplos contextualizados al perfil del personaje, reduciendo la curva de aprendizaje.
- Integracion en chatbots de comunidades de rol: al tener guardrails de rechazo, evita respuestas fuera de dominio y mantiene la conversacion centrada en el juego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente declara la metrica `perplexity` en los tags, sin aportar valores numericos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24-25 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 32 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 12-13 GB; en 4 bits: aproximadamente 7-8 GB (estimaciones segun el numero de parametros, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bfloat16 sin cuantizar.
- GPU de consumo: cabe en RTX 4090 (24 GB) solo con cuantizacion de 8 bits o inferior; en RTX 3090/4080 (16 GB) requiere cuantizacion de 4 bits.
- Opciones de despliegue: transformers (referencia oficial en la model card), text-generation-inference (declarado en los tags), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no confirmado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RollMind-v1-gemma3-12b | 12,19 B | no disponible | Reglas D&D 2024 | apache-2.0 | Hugging Face |
| Gemma 3 12B (base) | ~12 B | no disponible | Proposito general multimodal | Gemma license | Hugging Face, Google |
| Modelos genericos tipo Llama 3.1 8B | ~8 B | 128 K | Proposito general | Llama license | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible: el autor no publica benchmarks frente a la base Gemma 3 ni frente a otros ajustes de dominio. La ventaja diferencial de RollMind es la especializacion vertical y el sistema de tiradas funcionales; su desventaja es el alcance limitado al ingles y al dominio D&D.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Dominio muy restringido: el modelo esta disenado para rechazar preguntas de conocimiento general, por lo que no debe usarse como asistente generalista.
- Riesgo de alucinacion persistente en reglas poco cubiertas por el PHB 2024 o en interacciones entre mecanicas no representadas en el dataset sintetico.
- El dataset de instrucciones es sintetico (generado por Gemini 3 Flash Preview), lo que puede introducir sesgos o errores sistematicos heredados del modelo generador.
- El sistema de tiradas depende de que la aplicacion anfitriona intercepte correctamente las etiquetas `[ROLL]`; sin esa capa, el modelo puede producir resultados de dados inconsistentes.
- No se documentan sesgos demograficos ni de otro tipo, pero al derivar de Gemma 3 hereda los sesgos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 3 esta sujeto a los terminos de Google; conviene verificar la compatibilidad de licencias antes de desplegar en produccion.
- No hay informacion publica sobre el contexto maximo efectivo tras el ajuste ni sobre el rendimiento en conversaciones multi-turno largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ostamand/RollMind-v1-gemma3-12b
- Modelo base Gemma 3 (Google): no disponible enlace directo en la informacion proporcionada
- Paper o blog del autor: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
