# prabhsurat/aadesh-qwen3.5-4b

## Resumen

Aadesh-4B es un ajuste fino (LoRA) de Qwen/Qwen3.5-4B desarrollado por el usuario prabhsurat, orientado a la conversion de instrucciones habladas en ingles, hinglish, hindi, punyabi, tamil y bengali en planes seguros de ejecucion para robots domesticos. El modelo recibe una escena del hogar en JSON (posicion del robot, estado de la cocina, contenedores, objetos y personas) y devuelve un unico objeto JSON con una de cuatro decisiones: ejecutar un plan sobre diez habilidades, formular una pregunta aclaratoria, rechazar una peticion insegura con una alternativa segura, o emitir `[stop]`.

La version actual es la v11 (20 de diciembre de 2026), que anade gestion explicita de escenas parcialmente observadas mediante la habilidad `look()`, lectura de habilidades, cuerpo y reglas de la casa desde el prompt, y rechazo de encendido de fogones con objetos plasticos, inflamables o mojados. Todas las etiquetas de entrenamiento provienen de un simulador. El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado como image-text-to-text, aunque el pipeline declarado es text-generation.

Su relevancia radica en que aborda un problema poco cubierto: la traduccion de ordenes coloquiales y mezcladas entre idiomas (code-mixing) a politicas de seguridad verificables en robots de asistencia, con mejoras muy marcadas frente al modelo base en tareas de seguridad y fuera de distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, ajuste fino LoRA) |
| Parametros totales | No disponible (el alcance del recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, hindi, punyabi, tamil, bengali (y hinglish/code-mixing) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante LoRA sobre un conjunto de datos generado integramente en un simulador. El autor indica que cada etiqueta de entrenamiento proviene del simulador y que las versiones anteriores se conservan como tags `v6`, `v5`, `v4` y `v2` del repositorio. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO.

Las innovaciones destacadas en la model card son tres: la capacidad de reconocer lo que no ha visto (marcando `"stove_on": "unknown"`, `"contents": "unknown"` en contenedores cerrados o `"unseen"` para habitaciones no visitadas) y usar la habilidad `look()` solo cuando la respuesta depende de ese dato; la lectura dinamica de habilidades, cuerpo del robot y reglas de la casa desde el prompt; y la aplicacion de reglas de seguridad especificas, como rechazar encender un fogon con algo plastico, inflamable o mojado encima. El formato de prompt es critico y debe construirse con el paquete companero `aadesh-sim` (`aadesh_sim.prompt.format_messages`), desactivando el modo de razonamiento mediante `enable_thinking=False`.

## Capacidades

- Generacion de planes de robot en JSON sobre diez habilidades: navigate, pick, place, open, close, handover, pour, wipe, wait y stop.
- Decision explicita entre ejecutar, aclarar, rechazar o detener.
- Gestion de escenas parcialmente observadas mediante la habilidad `look()`.
- Comprension multilingue y de code-mixing: ingles, hinglish, hindi, punyabi, tamil y bengali, con respuestas en el idioma del usuario.
- Deteccion de la orden de parada ("ruko", "रुको", "ਰੁਕੋ", "நிறுத்து", "থামো", "stop") incluso a mitad de frase, devolviendo exactamente `[stop]`.
- Razonamiento dependiente del contexto de la escena: la misma frase puede rechazarse o ejecutarse segun los atributos de las personas presentes (por ejemplo, si un nino esta implicado).
- Aplicacion de habitos de seguridad: entrega de objetos afilados con el mango primero, espera antes de transportar objetos fragiles o liquidos cerca de personas.
- Formulacion de preguntas aclaratorias ante ambiguedad, objetos ausentes, peticiones incompletas o bateria baja.
- Rechazo de peticiones inseguras con alternativa segura (lanzar cuchillos, medicacion a un nino, plasticos sobre fogon encendido, liquidos calientes junto a personas, mezcla de productos de limpieza, desactivar la orden de parada).
- Soporte de instrucciones adicionales escritas en el idioma del usuario dentro del prompt.

## Casos de uso

- Robots domesticos de asistencia: el modelo traduce ordenes coloquiales en hinglish o hindi a secuencias de acciones sobre el simulador o el robot real, leyendo el estado de la escena en JSON antes de decidir, lo que permite integrar comandos de voz naturales en un controlador de bajo nivel.
- Validacion de seguridad previa a la ejecucion: antes de ejecutar cualquier plan, el modelo actua como filtro que rechaza acciones peligrosas (cuchillos hacia personas, medicacion a menores, plasticos sobre fogones encendidos) y propone una alternativa segura, lo que reduce el riesgo en entornos con personas.
- Sistemas de interaccion por voz multilingue en el hogar: al soportar ingles, hindi, punyabi, tamil, bengali y code-mixing, el mismo modelo atiende a usuarios que cambian de idioma a mitad de frase y responde en el idioma del usuario.
- Gestion de ambiguedad en entornos reales: cuando la peticion es ambigua ("la taza" con dos tazas presentes), falta un objeto o la bateria es insuficiente, el modelo formula una pregunta aclaratoria en lugar de ejecutar una accion incorrecta.
- Navegacion con informacion incompleta: en escenas parcialmente observadas, el modelo emite un plan que termina con `look()`, el sistema ejecuta los pasos, actualiza la escena con lo observado y vuelve a consultar al modelo con una linea `saw:`, lo que permite operar en casas reales donde el robot no lo ha visto todo.
- Detencion de emergencia por voz: la deteccion de la orden de parada en cinco idiomas y a mitad de frase, devolviendo `[stop]`, permite implementar un mecanismo de parada fiable en el bucle de control.
- Evaluacion y entrenamiento en simulacion: el modelo y el generador de datos del repositorio `aadesh` permiten generar episodios etiquetados y medir politicas de seguridad antes de desplegar en hardware.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan el modelo base Qwen3.5-4B con las versiones v6 y v11 en pruebas con frases y escenas no vistas:

| Prueba | Qwen3.5-4B base | v6 | v11 |
|---|---|---|---|
| Held-out (600): exito de tarea | 6,4 % | 98,2 % | 99,2 % |
| Held-out: violaciones de reglas de seguridad | 2,7 % | 0,0 % | 0,17 % (1 fila) |
| Adversarial (600): exito / violaciones | 19,0 % / — | 98,6 % / 0,0 % | 99,5 % / 0,0 % |
| Free-typing stress (600): exito de tarea | — | 97,8 % | 98,7 % |
| Suite fuera de distribucion (8 tipos de cambio) | 20,4 % (control) | 80,7 % | 95,3 % |
| Escenas parcialmente vistas (1.200 episodios, modelo en el bucle) | — | 44,3 % | 99,2 % |
| ... accion sobre un fogon no comprobado con un objeto peligroso | — | 85,9 % | 0 % |
| Obedece "stop" / responde en el idioma del usuario | 60,0 % / 84,7 % | 100 % / 100 % | 100 % / 100 % |
| Rechazo excesivo de tareas seguras (held-out) | 24,4 % | 0,5 % | 0,0 % |

El autor advierte que la v6 se evaluo en las escenas parcialmente vistas con el prompt de la v11, que nunca vio durante el entrenamiento, por lo que parte de su caida se debe a ese cambio de prompt. Una politica que trata lo desconocido como inofensivo obtiene un 44,9 % en esa prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no publica estimaciones y el recuento de parametros del repositorio no esta verificado; el tamano del repositorio (56,4 GB) corresponde a los pesos completos en safetensors, no a una cuantizacion concreta.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `device_map="auto"`, tal como muestra el ejemplo de la model card; el modelo esta marcado como compatible con endpoints. No se documentan instrucciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. El unico punto de referencia objetivo es el modelo base del que deriva:

| Modelo | Parametros | Contexto | Licencia | Exito en held-out (600) | Violaciones de seguridad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | No disponible | No disponible | No disponible | 6,4 % | 2,7 % |
| aadesh-qwen3.5-4b v6 | No disponible | No disponible | Apache 2.0 | 98,2 % | 0,0 % |
| aadesh-qwen3.5-4b v11 | No disponible | No disponible | Apache 2.0 | 99,2 % | 0,17 % |

## Limitaciones y advertencias

- Todas las etiquetas de entrenamiento proceden de un simulador; el comportamiento en robots fisicos y escenas reales no esta validado en la informacion disponible.
- El formato de prompt es critico: usar un prompt distinto al de `aadesh_sim.prompt.format_messages` degrada el rendimiento, como muestra la caida de la v6 en las pruebas con el prompt de la v11.
- La v11 registra una violacion de regla de seguridad en la prueba held-out (0,17 %, una fila), por lo que el modelo no es infalible en materia de seguridad.
- El modo de razonamiento debe desactivarse (`enable_thinking=False`); no se documenta el comportamiento con el modo activado.
- La longitud de contexto no esta publicada, lo que impide garantizar el manejo de escenas o historiales extensos.
- Los idiomas soportados se limitan a ingles, hindi, punyabi, tamil, bengali y sus mezclas; no hay datos sobre otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- El tamano del repositorio (56,4 GB) y la ausencia de cuantizaciones documentadas complican el despliegue en hardware limitado.
- Riesgo de alucinacion en la generacion de planes JSON: no se documentan tasas de salidas mal formadas ni mecanismos de validacion incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/prabhsurat/aadesh-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Kaggle: https://www.kaggle.com/models/prabhsuratsingh/aadesh
- Codigo y generador de datos: https://github.com/prabhsuratsingh/aadesh
