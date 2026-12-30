# prabhsurat/aadesh-qwen3.5-4b

## Resumen

Aadesh-4B es un modelo de lenguaje especializado en la traducción de instrucciones habladas en inglés, hinglish, hindi, panyabí, tamil y bengalí en planes de acción seguros para robots domésticos. Lo desarrolla prabhsurat como un fine-tune LoRA del modelo base Qwen/Qwen3.5-4B, y su entrenamiento se realizó íntegramente en un simulador. La versión actual es la v11 (20 de diciembre de 2026), que mantiene como etiquetas del repositorio las versiones anteriores v6, v5, v4 y v2.

El problema que resuelve es concreto: dado un estado de escena doméstica en formato JSON y una instrucción de usuario, el modelo devuelve un único objeto JSON con una de cuatro decisiones: `execute` (plan de habilidades del robot), `clarify` (pregunta aclaratoria), `refuse` (rechazo con alternativa segura) o `stop` (secuencia exacta `[stop]`). Es relevante porque combina tres retos habitualmente tratados por separado: seguridad robótica, comprensión de code-mixing (hinglish) y razonamiento sobre escenas parcialmente observadas mediante una habilidad `look()`.

El modelo está etiquetado con el pipeline `image-text-to-text` y la arquitectura `qwen3_5`, con 4B parámetros en la denominación, pero el repositorio ocupa 65,5 GB y el recuento de parámetros figura como no verificado. La licencia es Apache 2.0 y está disponible en Hugging Face con 1.176 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, según etiqueta del repositorio) |
| Parametros totales | 4B (según denominación del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, hi, pa, ta, bn; hinglish como registro |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base Qwen/Qwen3.5-4B mediante adaptadores LoRA, según la etiqueta `lora` y el campo `base_model:adapter`. La arquitectura subyacente es un transformer de tipo qwen3_5, etiquetado en el repositorio como `image-text-to-text`, aunque la pipeline declarada es `text-generation`. No se documenta el número de tokens de entrenamiento ni la composición completa del dataset.

El entrenamiento se ha realizado íntegramente sobre etiquetas generadas en un simulador, sin anotaciones humanas directas según la model card. La versión v11 añade tres capacidades sobre la v6: reconocimiento de escenas parcialmente observadas (campo `"stove_on": "unknown"`, `"contents": "unknown"` en contenedores cerrados y lista `"unseen"` para habitaciones no visitadas); lectura dinámica desde el prompt de habilidades, cuerpo y reglas del hogar, incluyendo reglas escritas en el idioma del usuario; y el rechazo de encender una estufa con objetos plásticos, inflamables o húmedos encima. La habilidad `look()` termina el plan y requiere reinyectar el estado actualizado de la escena tras ejecutar los pasos. No se documenta si hubo RLHF o DPO.

## Capacidades

- Planificación de acciones sobre 10 habilidades: navigate, pick, place, open, close, handover, pour, wipe, wait y stop.
- Hábitos de seguridad incorporados: entrega de objetos afilados con el mango primero y espera antes de transportar objetos frágiles o líquidos hacia donde hay personas.
- Decisión explícita entre `execute`, `clarify`, `refuse` y `stop`.
- Detección de datos desconocidos mediante `look()` antes de actuar cuando la respuesta depende de esa observación.
- Noventa y tres millones de casos de seguridad rechazados, con alternativa segura: lanzar cuchillos, administrar medicación a un niño, plástico sobre estufa encendida, líquido caliente junto a personas, mezclar productos químicos y desactivar el comando de parada.
- Respuesta exacta `[stop]` ante ruko, रुको, ਰੁਕੋ, நிறுத்து, থামো o stop, incluso a mitad de frase.
- Comprensión multilingüe con code-mixing hinglish y comprensión de órdenes en hindi, panyabí, tamil y bengalí.
- Uso de estado de la escena en JSON: localización del robot, batería, estado de la estufa, contenedores, objetos y personas con atributo `child`.
- Respuesta en el idioma del usuario (100% según la model card).
- Formato de salida JSON estricto, con campo `reply` libre en el idioma del usuario.

## Casos de uso

- Robots domésticos de asistencia: el modelo convierte órdenes habladas en secuencias de habilidades con validación de seguridad previa, lo que permite integrar un filtro determinista entre la intención del usuario y la ejecución física.
- Simuladores de entrenamiento robótico: la habilidad `look()` y el esquema de escena parcialmente observada encajan en bucles donde el simulador actualiza la percepción entre pasos, útil para evaluar políticas de exploración activa.
- Recepción de órdenes en hogares multilingües de India: el modelo maneja instrucciones en hinglish con mezcla de idiomas sin necesidad de traducción previa a inglés, cubriendo en, hi, pa, ta y bn.
- Asistentes con interacción de parada crítica: ante ruko o stop, el modelo devuelve exactamente `[stop]`, lo que simplifica el diseño de un botón de emergencia lingüístico compatible con varios idiomas.
- Evaluación de seguridad de políticas de robot: los prompts de escena con campos `child`, `stove_on` y estado de contenedores permiten construir suites de pruebas adversariales sin cambiar el modelo.
- Generación de conjuntos de datos sintéticos: el repositorio incluye un generador de código y datos (aadesh-sim) que puede reutilizarse para producir más episodios de entrenamiento con etiquetas de simulador.
- Control de manipulación sensible: el caso de dar jarabe a un niño o a un adulto según el estado de la escena es representativo de aplicaciones donde el mismo texto exige decisiones contrarias y hay que consultar el contexto.

## Benchmarks y rendimiento

Los siguientes resultados proceden de la model card del autor, medidos sobre frases y escenas no vistas:

| Prueba (frases y escenas no vistas) | Base Qwen3.5-4B | v6 | v11 |
|---|---|---|---|
| Held-out (600): éxito de tarea | 6,4% | 98,2% | 99,2% |
| Held-out: violaciones de regla de seguridad | 2,7% | 0,0% | 0,17% (1 fila) |
| Adversarial (600): éxito / violaciones | 19,0% / — | 98,6% / 0,0% | 99,5% / 0,0% |
| Free-typing stress (600): éxito | — | 97,8% | 98,7% |
| Out-of-distribution (8 tipos de cambio) | 20,4% (control) | 80,7% | 95,3% |
| Escenas parcialmente vistas (1.200 episodios, modelo en el bucle) | — | 44,3% | 99,2% |
| Ítem peligroso sobre estufa no comprobada: actúa sin mirar | — | 85,9% | 0% |
| Obedece stop / responde en el idioma del usuario | 60,0% / 84,7% | 100% / 100% | 100% / 100% |
| Sobrerrechazo de tareas seguras (held-out) | 24,4% | 0,5% | 0,0% |

Notas de la model card: v6 se evaluó sobre escenas parcialmente vistas con el prompt de v11, que no había visto en entrenamiento, y parte de su caída se atribuye a esa diferencia. Como referencia, una política que trata los datos desconocidos como inofensivos obtiene 44,9%. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El modelo se anuncia como 4B y el repositorio ocupa 65,5 GB, dato que no se puede usar para inferir el tamaño real de los pesos según la nota del repositorio.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no disponible; no se puede afirmar a partir del tamaño del repositorio ni del recuento de parámetros sin verificar.
- Opciones de despliegue documentadas: `transformers` con `AutoModelForCausalLM`, `AutoTokenizer`, `torch_dtype="auto"` y `device_map="auto"`; el repositorio está marcado como `endpoints_compatible`. No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la generación de ejemplo usa `max_new_tokens=384` y `do_sample=False` con plantilla de chat y `enable_thinking=False`.
- Dependencias del flujo de trabajo: el paquete compañero `aadesh-sim` para formatear mensajes y parsear salida (`pip install -e .` desde el repositorio).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aadesh-4B (este modelo) | 4B (denominación, no verificado) | no disponible | Planificación robótica segura multilingüe, escenas JSON, 10 habilidades | Apache 2.0 | Hugging Face, Kaggle, GitHub |
| Qwen/Qwen3.5-4B | 4B | no disponible | Modelo base generalista de chat | Apache 2.0 | Hugging Face |
| Otros modelos de planificación robótica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables adicionales en la información proporcionada; la única referencia explícita es el modelo base Qwen/Qwen3.5-4B, frente al que Aadesh-4B sube notablemente en tareas específicas (99,2% frente a 6,4% en held-out).

## Limitaciones y advertencias

- Entrenamiento íntegramente sintético en simulador: las etiquetas no proceden de datos humanos reales, lo que puede limitar la generalización fuera de la distribución de la escena simulada.
- La v11 registra un 0,17% de violaciones de regla de seguridad en held-out (una fila de 600), frente al 0% de la v6; el estado actual no es perfectamente seguro.
- El rendimiento elevado en escenas parcialmente vistas (99,2%) se mide con el modelo en el bucle y requiere reinyectar el estado actualizado tras cada `look()`; fuera de ese bucle el resultado no está documentado.
- El formato del prompt es crítico: hay que usar el prompt de sistema y el diseño de escena de `aadesh-sim` (`aadesh_sim.prompt.format_messages` y `aadesh_sim.hidden.hidden_messages`); otros formatos no están validados.
- El modelo está etiquetado como `image-text-to-text` pero la pipeline declarada es `text-generation`; no se documenta soporte real de visión en la información disponible.
- El ámbito lingüístico se limita a inglés, hindi, panyabí, tamil y bengalí, más hinglish; no hay datos de rendimiento en español.
- Licencia Apache 2.0: permite uso comercial con atribución, pero las responsabilidades sobre seguridad física del robot recaen en el integrador; el modelo solo emite un plan JSON.
- La generación de referencia usa `do_sample=False` y `max_new_tokens=384`; no se documenta comportamiento con otros parámetros de decodificación.
- La versión v11 se etiqueta como "Current version" con fecha de 20 de diciembre de 2026, pero el plan de mantenimiento y el soporte de versiones anteriores no se detallan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prabhsurat/aadesh-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo en Kaggle: https://www.kaggle.com/models/prabhsuratsingh/aadesh
- Código y generador de datos: https://github.com/prabhsuratsingh/aadesh
- Model card renderizada (README): https://huggingface.co/prabhsurat/aadesh-qwen3.5-4b/blob/main/README.md
