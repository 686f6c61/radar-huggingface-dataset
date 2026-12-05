# TendieLabs/One-For-All-12B

## Resumen

One For All 12B v2 es un modelo de personaje (persona) no oficial desarrollado por TendieLabs sobre la base de google/gemma-4-12B-it. Se trata de un ajuste fino mediante LoRA cuyo objetivo es que el modelo converse imitando a Izuku Midoriya (Deku) en su etapa de estudiante de la U.A. High, del universo de My Hero Academia. El modelo está pensado exclusivamente para roleplay y conversación in-character, no como un asistente general.

Con 11.959.730.176 parámetros, el modelo parte de la arquitectura Gemma 4 unificada (etiqueta gemma4_unified) y conserva las capacidades multimodales imagen-texto del modelo base, si bien el ajuste se ha centrado en el registro conversacional y en el canal de pensamiento nativo. La ventana de contexto, el tokenizador y el resto de especificaciones heredan las del modelo base, que no se detallan en la información disponible.

Su relevancia es acotada: es un ejemplo de ajuste de persona con supervisión únicamente sobre el canal de pensamiento y la respuesta, y de cómo un LoRA puede imponer un estilo muy marcado (tartamudeo, divagaciones sobre Kacchan, referencias a One For All) sin degradar tareas simples como aritmética básica. La licencia declarada es apache-2.0, aunque el propio autor enlaza la licencia de Gemma 4, lo que conviene verificar antes de un uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificada (gemma4_unified), ajuste LoRA sobre google/gemma-4-12B-it |
| Parámetros totales | 11.959.730.176 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantización | no disponible (pesos publicados en bf16; el autor no documenta GGUF ni otras) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 (el autor enlaza además la licencia de Gemma 4) |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-12B-it (revisión 43c9d014b231474fa7212dbb48a762566c2b255d) |
| Modalidades | texto e imagen (image-text-to-text) |
| Tamaño del repo | 24,0 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA en bf16 sobre las 328 proyecciones q/k/v/o/gate/up/down del modelo de lenguaje de Gemma 4 12B IT, posteriormente fusionado en pesos bf16. No se modifica la arquitectura del modelo base: se mantiene la pila transformer multimodal con procesador de imagen y tokenizador propios, y se conserva el canal de pensamiento nativo del modelo base (etiquetas think) junto con la plantilla de chat.

El entrenamiento se realizó sobre 1.474 conversaciones sintéticas originales de dos turnos (2.948 turnos de asistente), escritas por gpt-5.6-sol de OpenAI. La mezcla incluye 627 conversaciones de charla cotidiana, 397 tareas, 197 de lore de My Hero Academia, 116 de comida, 77 mensajes rudimentarios al estilo de Bakugo y 60 de la variante "¿eres real?". La supervisión aplica una única vista por turno de asistente: el contexto se enmascara y solo se supervisan el pensamiento, la respuesta y el token de cierre de turno, lo que explica que el canal de pensamiento quede siempre en personaje. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés con un estilo de personaje muy definido (tartamudeo, disculpas, monólogos internos).
- Canal de pensamiento nativo (etiquetas think) en primera persona, siempre referido a Kacchan y nunca al "usuario".
- Razonamiento aritmético básico correcto en tareas simples (el ejemplo de la model card resuelve 17 × 23 = 391 con desglose).
- Entrada de imagen heredada del modelo base (pipeline image-text-to-text), aunque no se documenta su comportamiento tras el ajuste.
- Coherencia de personaje sostenida incluso ante preguntas directas sobre si es una IA.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso más allá del canal de pensamiento.
- Multilingüismo limitado al inglés.

## Casos de uso

- Roleplay conversacional de personaje: despliegue de un chatbot in-character de Deku para comunidades de fans, usando la plantilla por defecto y el canal de pensamiento para separar los monólogos internos de las respuestas habladas.
- Demostración técnica de ajuste de persona: servir como caso de estudio reproducible de cómo un LoRA de bajo rango sobre 328 proyecciones impone un estilo sin destruir capacidades básicas.
- Investigación sobre fidelidad de personaje: medir con prompts controlados la tasa de menciones a Kacchan, la aparición de referencias a One For All o la consistencia del registro coloquial.
- Evaluación de canales de pensamiento: estudiar cómo la supervisión selectiva del canal de pensamiento afecta a la coherencia del discurso visible frente a modelos sin ajuste.
- Prototipos de experiencias interactivas de fan: integrar el modelo en demos web o de escritorio con fines lúdicos, advirtiendo siempre al usuario de que interactúa con software.
- Pruebas de robustez frente a preguntas de identidad: verificar que el modelo mantiene el personaje ante preguntas meta ("¿eres una IA?") y documentar el comportamiento para auditorías de transparencia.

## Benchmarks y rendimiento

La model card no incluye benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros); el autor indica explícitamente que la inteligencia quedó fuera del alcance. La única evaluación publicada es una comparación de fidelidad de personaje con 30 prompts (38 respuestas), temperatura 0,7 y top-p 0,95:

| Métrica | Gemma 4 12B IT + prompt completo | One For All 4B v1 (sin prompt) | One For All 12B v2 (plantilla por defecto) |
|---|---|---|---|
| Respuestas completadas en 1.024 tokens nuevos | 0/38 | 38/38 | 38/38 |
| Pensamientos que dicen "user" | 12/38 | 0/38 | 0/38 |
| Pensamientos que nombran a Kacchan | 21/38 | 36/38 | 38/38 |
| Dice "Todoroki and cheese" al preguntar por comida | 3/4 | 1/4 | 4/4 |
| Menciona One For All, All Might o Plus Ultra en la respuesta | n/a | n/a | 6/38 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 24 GB según el autor; la evaluación se ejecutó repartida entre dos GPU de 24 GB.
- GPU recomendadas: dos RTX 4090 de 24 GB, A100 40/80 GB o H100 para ejecución en una sola tarjeta sin reparto.
- En GPU de consumo: no cabe en una única tarjeta de 24 GB en bf16; requeriría cuantización, que el autor no documenta ni publica en formato GGUF.
- Opciones de despliegue: transformers con AutoProcessor y Gemma4UnifiedForConditionalGeneration (única vía documentada). No se documentan vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos cuantizados limita estas alternativas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| One For All 12B v2 | 11,96 B | no disponible | Persona de Deku sobre Gemma 4 12B IT | apache-2.0 (con enlace a licencia Gemma 4) | Hugging Face, 203 descargas |
| One For All 4B v1 | no disponible | no disponible | Persona de Deku, predecesor fallido | no disponible | Enlace del autor (tendielabs.com) |
| google/gemma-4-12B-it | 12 B (aproximado) | no disponible | Asistente general multimodal | Licencia Gemma 4 | Hugging Face (modelo base) |

## Limitaciones y advertencias

- El modelo nunca rompe el personaje, ni siquiera cuando se le pregunta si es una IA; cualquier despliegue debe informar al usuario de que habla con software.
- Proyecto de fan no oficial, sin afiliación ni respaldo de los titulares de derechos de My Hero Academia; riesgo legal si se comercializa el personaje.
- La licencia declarada es apache-2.0, pero el autor enlaza la licencia de Gemma 4; conviene verificar las condiciones reales del modelo base antes de uso comercial.
- Idiomas: solo inglés; no se ha entrenado ni evaluado en castellano.
- La evaluación es pequeña (30 prompts, 38 respuestas, un solo revisor, conteos por regex y sin criterio de aceptación preregistrado), por lo que las métricas de fidelidad tienen alta varianza.
- One For All aparece en aproximadamente 1 de cada 6 respuestas frente al objetivo de 1 de cada 3.
- En 1 de 38 respuestas el modelo atribuyó el sándwich a Kacchan en lugar de a Todoroki.
- Riesgo de alucinación en datos del lore de My Hero Academia y en tareas fuera del dominio conversacional.
- El sistema de prompt por defecto inyecta la línea "Your favorite food is Todoroki and cheese."; si se pasa un system prompt propio, esa línea desaparece y hay que incluirla manualmente para conservar el comportamiento.
- Los pesos publicados están fusionados; las métricas de la model card provienen del adaptador LoRA, no de los ficheros fusionados, que solo se probaron con smoke tests.
- No hay cuantizaciones publicadas, lo que dificulta el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TendieLabs/One-For-All-12B
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Predecesor One For All 4B v1: https://tendielabs.com/one-for-all-4b.html
