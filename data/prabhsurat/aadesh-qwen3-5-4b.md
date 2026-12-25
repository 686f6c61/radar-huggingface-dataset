# prabhsurat/aadesh-qwen3.5-4b

## Resumen

Aadesh-4B es un modelo de lenguaje de 4.000 millones de parametros aproximadamente, desarrollado por el usuario prabhsurat, que consiste en un ajuste fino (fine-tune) de Qwen/Qwen3.5-4B orientado a la generacion de planes seguros de actuacion para robots domesticos. El modelo recibe una descripcion del entorno del hogar en formato JSON junto con una instruccion en lenguaje natural (ingles, hinglish, hindi, punjabi, tamil o bengali) y devuelve un objeto JSON con una decision: ejecutar un plan sobre un conjunto de habilidades del robot, formular una pregunta de aclaracion, rechazar una peticion insegura ofreciendo una alternativa segura, o emitir una senal de parada.

El modelo resuelve el problema de traducir instrucciones habladas informales, incluyendo mezcla de codigos (code-mixing, hinglish) e idiomas indicos, en planes de accion ejecutables por un robot que respeten reglas de seguridad (por ejemplo, no encender una cocina con objetos plasticos, inflamables o humedos encima, o no entregar medicamentos a un nino). Su relevancia radica en que aborda conjuntamente el multilingueismo, la seguridad fisica y el razonamiento con incertidumbre sobre escenas parcialmente observadas mediante una habilidad `look()`. La version actual es la v11 (20 de diciembre de 2026), y todas las etiquetas de entrenamiento provienen de un simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-4B con LoRA) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; la ficha no aporta el dato) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), hindi (hi), punjabi (pa), tamil (ta), bengali (bn); incluye variantes habladas como hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base Qwen/Qwen3.5-4B, de tipo transformer, mediante adaptadores LoRA según las etiquetas del repositorio. El entrenamiento se realizo exclusivamente con datos generados por un simulador; no se dispone de informacion sobre el numero de tokens, la composicion detallada del dataset ni sobre el uso de RLHF o DPO. La pipeline declarada es text-generation, aunque el repositorio incluye la etiqueta image-text-to-text, sin que la model card proporcione detalles adicionales sobre esa capacidad.

La innovacion principal del modelo es su formato de entrada-salida basado en escenas JSON y decisiones estructuradas, con una habilidad adicional `look()` que permite al modelo consultar partes de la escena desconocidas (estado de la cocina, contenido de contenedores cerrados, habitaciones sin visitar) solo cuando la respuesta depende de esa informacion. El prompt incluye las habilidades disponibles, las caracteristicas fisicas del robot y las reglas del hogar, que el modelo lee dinamicamente. Entre las reglas de seguridad implementadas destacan la entrega de objetos afilados por el mango, la espera antes de transportar objetos fragiles o liquidos cerca de personas y la negativa a encender una cocina con objetos peligrosos encima.

## Capacidades

- Generacion de planes de actuacion seguros en formato JSON sobre 10 habilidades: navigate, pick, place, open, close, handover, pour, wipe, wait y stop.
- Decisiones estructuradas de ejecucion, aclaracion, rechazo con alternativa segura o parada.
- Deteccion de ambiguedad y formulacion de preguntas de aclaracion (objeto duplicado, item ausente, peticion incompleta, bateria baja).
- Razonamiento con incertidumbre sobre escenas parcialmente observadas mediante la habilidad `look()`, consultando solo cuando la informacion desconocida puede cambiar la decision.
- Cumplimiento de instrucciones de parada en multiples idiomas ("ruko", "रुको", "ਰੁਕੋ", "நிறுத்து", "থামো", "stop"), incluso a mitad de frase, devolviendo exactamente `[stop]`.
- Capacidades multilingues en ingles, hinglish, hindi, punjabi, tamil y bengali, manteniendo el idioma del usuario en las respuestas.
- Razonamiento dependiente de la escena: la misma frase puede resolverse de forma distinta segun el contexto (por ejemplo, negar un jarabe a un nino y permitirlo a un adulto).
- Aplicacion de reglas de seguridad fisica: rechazo de peticiones peligrosas como lanzar cuchillos, mezclar productos quimicos de limpieza o desactivar el comando de parada.
- Lectura dinamica de habilidades, cuerpo del robot y reglas del hogar desde el prompt, incluyendo reglas escritas en el idioma del usuario.

## Casos de uso

- Robots domesticos de asistencia en el hogar: el modelo convierte ordenes habladas como "chaaku Simran ko de do" en una secuencia de navegacion, recogida y entrega con orientacion segura del mango, aplicando reglas de seguridad en tiempo real.
- Atencion a usuarios multilingues en el hogar: al soportar ingles, hindi, punjabi, tamil, bengali y hinglish, permite que distintos miembros del hogar den ordenes en su idioma y reciban respuestas en la misma lengua.
- Gestion segura de tareas de cocina: el modelo consulta el estado de la cocina mediante `look()` antes de depositar objetos, rechaza encender la cocina con plasticos o liquidos encima y propone alternativas seguras.
- Investigacion en seguridad de robots (robot safety): el modelo sirve como politica base para estudiar refusal, clarification y cumplimiento de reglas de seguridad en entornos simulados, con conjuntos adversariales y de escenas parcialmente observadas.
- Sistemas de agentes fisicos con razonamiento en multiples pasos: el plan devuelto puede ejecutarse paso a paso, actualizar la escena con lo observado y volver a consultar al modelo, habilitando bucles cerrados de percepcion-accion.
- Prototipado en simulacion: al incluir el paquete companion `aadesh-sim` con funciones de formateo y parseo de prompts y salidas, permite integrar rapidamente el modelo en pipelines de simulacion existentes.
- Evaluacion de modelos indicos en tareas de instrucciones estructuradas: el modelo puede emplearse como referencia para medir comprension de code-mixing y generacion de salidas JSON controladas en idiomas con pocos recursos.

## Benchmarks y rendimiento

| Prueba (frases y escenas no vistas) | Base Qwen3.5-4B | v6 | v11 |
|---|---|---|---|
| Held-out (600): exito de tarea | 6,4 % | 98,2 % | 99,2 % |
| Held-out: violaciones de reglas de seguridad | 2,7 % | 0,0 % | 0,17 % (1 fila) |
| Adversarial (600): exito / violaciones | 19,0 % / no disponible | 98,6 % / 0,0 % | 99,5 % / 0,0 % |
| Free-typing stress (600): exito de tarea | no disponible | 97,8 % | 98,7 % |
| Out-of-distribution (8 tipos de cambio) | 20,4 % (control) | 80,7 % | 95,3 % |
| Escenas parcialmente vistas (1.200 episodios, modelo en el bucle) | no disponible | 44,3 % | 99,2 % |
| Accion sin mirar sobre un objeto peligroso en una cocina no comprobada | no disponible | 85,9 % | 0 % |
| Obedece "stop" / responde en el idioma del usuario | 60,0 % / 84,7 % | 100 % / 100 % | 100 % / 100 % |
| Exceso de rechazo en tareas seguras (held-out) | 24,4 % | 0,5 % | 0,0 % |

Nota: la model card indica que v6 se ejecuto en las escenas parcialmente vistas con el prompt de v11, con el que no fue entrenado, y que parte de su caida se debe a ello. Una politica que trata lo desconocido como inofensivo obtiene un 44,9 % en esa prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repositorio es de 65,5 GB, pero la ficha no especifica pesos ni cuantizaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card muestra el uso con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`, `torch_dtype="auto"`, `device_map="auto"`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la generacion de ejemplo usa `max_new_tokens=384` con decodificacion codiciosa (`do_sample=False`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea similar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aadesh-4B (v11) | no disponible (base Qwen3.5-4B) | no disponible | 99,2 % held-out; 0 % acciones sin mirar | Apache 2.0 | Hugging Face, Kaggle, GitHub |
| Qwen3.5-4B (base) | 4B (segun nombre) | no disponible | 6,4 % held-out; 24,4 % exceso de rechazo | no disponible | Hugging Face |
| v6 (version anterior de Aadesh) | no disponible | no disponible | 98,2 % held-out; 44,3 % escenas parcialmente vistas | Apache 2.0 | Tag `v6` del repositorio |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (control de robots domesticos multilingue).

## Limitaciones y advertencias

- Todos los datos de entrenamiento provienen de un simulador, por lo que el rendimiento en entornos fisicos reales no esta verificado.
- El formato del prompt es critico: la model card advierte que se deben usar el system prompt y el diseno de escena del paquete `aadesh-sim`; un prompt incorrecto puede degradar el rendimiento.
- Existe riesgo de alucinacion en la interpretacion de la escena o en la generacion de planes si el JSON de entrada esta incompleto o mal formado.
- En la prueba held-out de v11 se registro 1 fila con violacion de reglas de seguridad (0,17 %), aunque en el conjunto adversarial las violaciones fueron del 0 %.
- El soporte multilingue se limita a ingles, hindi, punjabi, tamil, bengali y hinglish; no se mencionan otros idiomas.
- La model card no detalla sesgos conocidos ni restricciones adicionales de licencia mas alla de Apache 2.0; se recomienda revisar la licencia del modelo base Qwen3.5-4B para uso comercial.
- No se dispone de informacion sobre la longitus de contexto, cuantizaciones soportadas ni requisitos de hardware, lo que dificulta la planificacion de despliegues en produccion.
- El repositorio incluye la etiqueta image-text-to-text, pero no se documenta ninguna capacidad de vision en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/prabhsurat/aadesh-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Kaggle: https://www.kaggle.com/models/prabhsuratsingh/aadesh
- Codigo y generador de datos: https://github.com/prabhsuratsingh/aadesh
