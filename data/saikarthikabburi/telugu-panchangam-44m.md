# saikarthikabburi/telugu-panchangam-44m

## Resumen

Telugu Panchangam 44M es un modelo de lenguaje de 43,8 millones de parametros desarrollado por saikarthikabburi, entrenado desde cero en una GPU de portatil (RTX 4050 de 6 GB). Resuelve un problema muy concreto: responder preguntas sobre el Panchangam telugu (calendario astronomico-litaurgico hindu) en telugu, ingles y telugu romanizado. Su rasgo diferencial es que no memoriza las efemerides: genera una llamada a herramienta (tool call) que un motor de calculo externo ejecuta para obtener las horas, y luego convierte el resultado en una respuesta natural.

Es un fine-tune de `telugu-44m-base`, el mismo modelo tras el preentrenamiento. La arquitectura es un transformer tipo Llama con 12 capas, anchura 512, atencion con grouped-query attention, RMSNorm, RoPE, SwiGLU y embeddings atados, con una ventana de contexto de solo 1.024 tokens. Es relevante como ejemplo practico de como un modelo diminuto entrenado en hardware domestico puede ser util si se le da una herramienta externa en lugar de intentar que memorice conocimiento factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): RMSNorm, RoPE, SwiGLU, grouped-query attention, embeddings atados |
| Parametros totales | 43.790.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible de forma oficial; los pesos se distribuyen en float16 (safetensors) y cargan como float32 |
| Idiomas soportados | Telugu (te), ingles (en) y telugu romanizado |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (float16) |

Detalles adicionales de arquitectura: 12 capas, anchura 512, 8 cabezas de consulta y 4 de clave/valor, dimension feed-forward de 1.408. Tokenizador BPE a nivel de byte con 16.384 tokens, entrenado especificamente para el proyecto.

## Arquitectura y entrenamiento

El modelo se escribio y entreno en PyTorch puro y despues se convirtio al formato de Llama; segun el autor, el modelo convertido elige el mismo siguiente token que el original en cada paso de las 145 respuestas de prueba. El preentrenamiento consumio 876 millones de tokens en 9 horas y 45 minutos sobre una unica RTX 4050 de portatil con 6 GB de VRAM. El fine-tuning posterior se hizo con unas 45.000 conversaciones generadas de pregunta, llamada a herramienta y respuesta, durante 15 minutos, mezclando texto de preentrenamiento para conservar el telugu.

Los datos provienen de AI4Bharat Sangraha (texto web telugu y telugu romanizado, CC-BY-4.0), Wikipedia en telugu e ingles simple (CC-BY-SA-3.0), AI4Bharat Aksharantar (pares de palabras para ortografia romanizada, CC-BY) y texto y conversaciones de Panchangam generados con el motor del propio proyecto. El texto se limpio, filtro y romanizo parcialmente antes del entrenamiento. No se menciona RLHF ni DPO.

La innovacion tecnica central es el esquema de tool calling: el modelo emite un token especial `<|tool_call|>` seguido de un JSON con fecha, ciudad y campos solicitados; un motor externo calcula los tiempos y el modelo redacta la respuesta final. El mensaje de sistema debe tener exactamente el formato `today: 2026-12-20 (Sunday). default city: hyderabad`; el modelo solo fue entrenado con esa forma.

## Capacidades

- Generacion de texto en telugu, ingles y telugu romanizado.
- Tool calling / function calling para consultar el motor de Panchangam (fechas, ciudades, campos como `rahu_kalam`).
- Respuesta a preguntas factuales sobre el Panchangam una vez recibido el resultado de la herramienta.
- Gestion de small talk sin invocar la herramienta cuando no procede (100% en las pruebas del autor).
- Capacidad de declinar cuando la pregunta no esta soportada (69% en las pruebas del autor).
- Una pregunta por turno; no soporta conversaciones largas ni multi-turno complejas.
- No dispone de modo thinking, vision, audio ni capacidades de agente multi-paso.

## Casos de uso

- Consulta de horas de Rahu Kalam y otros intervalos del Panchangam: el usuario pregunta en telugu romanizado ("repu rahukalam eppudu?") y el modelo genera la llamada al motor, que devuelve la hora exacta para la fecha y ciudad indicadas.
- Asistente de calendario liturgico en aplicaciones moviles: integrado con el motor de calculo, sirve para mostrar horas auspiciosas de 15 ciudades (13 de Andhra Pradesh y Telangana, mas Chennai y Bengaluru) sin necesidad de GPU.
- Bot de atencion en telugu para comunidades religiosas: responde en telugu, ingles o transliteracion segun el idioma del usuario, con latencia de unos 0,8 s en CPU de portatil.
- Demostracion educativa de tool calling en modelos pequenos: sirve como referencia para ensenar como delegar conocimiento factual a una herramienta en lugar de memorizarlo.
- Integracion en pipelines de bajo coste: al pesar 0,2 GB el repositorio y caber en CPU, se puede desplegar en entornos sin GPU para consultas puntuales.
- Prototipado de asistentes regionales: base para fine-tunes sobre otros calendarios o tradiciones usando el mismo esquema de llamada a herramienta, aunque requeriria reentrenamiento.

## Benchmarks y rendimiento

Evaluacion sobre 145 preguntas escritas a mano por el autor, ninguna usada en entrenamiento:

| Metrica | Este modelo | Mismo modelo base fine-tuneado sin herramienta |
|---|---:|---:|
| Respuesta correcta (119 preguntas con respuesta) | 82% | 17% |
| Declina cuando debe (16 preguntas) | 69% | 31% |
| Small talk sin llamar a la herramienta (10 preguntas) | 100% | 70% |
| Total de 145 preguntas gestionadas correctamente | 118 (81%) | no disponible |

"Correcto" significa que todas las horas y nombres de la respuesta son correctos y no se inventa ninguna hora. Las categorias pequenas varian varios puntos por pregunta. En CPU de portatil (Intel i7-13620H) una respuesta tarda aproximadamente 0,8 s. No hay resultados publicados de MMLU, HumanEval, GSM8K ni benchmarks estandar.

## Requisitos de hardware

- Pesos en float16: aproximadamente 88 MB; el repositorio completo ocupa 0,2 GB.
- Cabe holgadamente en cualquier GPU consumer, incluso en CPU sin GPU: se entreno en una RTX 4050 de 6 GB y la inferencia corre en un Intel i7-13620H.
- GPU recomendadas: cualquiera con al menos 1 GB de VRAM; no requiere A100 ni H100.
- Opciones de despliegue: transformers (libreria oficial), text-generation-inference segun los tags del Hub, y compatibilidad con endpoints. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia estimada: unos 0,8 s por respuesta en CPU de portatil. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Telugu Panchangam 44M | 43,8M | 1.024 | 82% correctas en 119 preguntas (prueba propia) | CC-BY-SA-4.0 | Hugging Face |
| telugu-44m-base | 43,8M | no disponible | no disponible (solo preentrenado) | no disponible | Hugging Face |
| Mismo base fine-tuneado sin herramienta | 43,8M | no disponible | 17% correctas en la misma prueba | no disponible | interno del autor |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no conoce el Panchangam por si mismo: sin el motor externo no deben fiarse ninguna hora ni fecha que escriba.
- Puede malinterpretar la pregunta y responder con seguridad: puede pedir a la herramienta el elemento, fecha o ciudad equivocados. Se recomienda mostrar la llamada a herramienta junto a la respuesta.
- Falla al declinar en aproximadamente un tercio de los casos no soportados; el punto debil son ciudades desconocidas, que puede sustituir por otras conocidas (Ongole se convirtio en Hyderabad en una prueba). Conviene revisar la ciudad en la llamada.
- La herramienta cubre solo 15 ciudades: 13 de Andhra Pradesh y Telangana, mas Chennai y Bengaluru.
- Los Panchangams varian entre tradiciones y editores; antes de fiarse de una hora para una ceremonia hay que contrastar con un sacerdote o un Panchangam impreso.
- No es un modelo de chat general: se preentreno con texto web y no recibio entrenamiento de seguridad, por lo que la salida libre puede ser incorrecta u ofensiva.
- El contexto de 1.024 tokens limita a preguntas cortas y un solo turno; no soporta conversaciones largas.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribuir y a compartir obras derivadas bajo la misma licencia; conviene revisar las implicaciones de share-alike en productos propietarios.
- El mensaje de sistema debe seguir exactamente el formato entrenado (`today: YYYY-MM-DD (Dia). default city: ciudad`); cualquier otra forma degrada el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saikarthikabburi/telugu-panchangam-44m
- Modelo base: https://huggingface.co/saikarthikabburi/telugu-44m-base
- Proyecto GitHub (motor de calculo): https://github.com/abburisaikarthik/telugu-panchangam-llm
- Dataset AI4Bharat Sangraha: https://huggingface.co/datasets/ai4bharat/sangraha
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset AI4Bharat Aksharantar: https://huggingface.co/datasets/ai4bharat/Aksharantar
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
