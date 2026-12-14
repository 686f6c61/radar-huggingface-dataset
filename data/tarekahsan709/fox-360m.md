# tarekahsan709/fox-360m

## Resumen

Fox 360M es un modelo de lenguaje de 361,8 millones de parametros desarrollado por Lite Mind (publicado en el Hub por el usuario tarekahsan709) como componente auxiliar del juego movil offline Rock Paper Anything. No es un modelo conversacional generalista: es un clasificador generativo especializado que, dado el nombre de un objeto, devuelve en una sola linea tres campos separados por el delimitador ` | `: las acciones que ese objeto ejerce, las acciones que lo derrotan y su tamano (normal o huge). El vocabulario de acciones esta cerrado a diez verbos (water, fire, cold, smash, sharp, shock, wind, eat, wrap y light).

El modelo parte de SmolLM2-360M-Instruct de Hugging Face y se ha afinado con entrenamiento completo de todos los pesos, sin adaptadores, sobre un corpus muy reducido: 4.573 palabras del libro de reglas del juego y 2.210 frases construidas por regla a partir de prefijos como electric, giant o toy. El objetivo es resolver el caso de las palabras desconocidas que no estan en la baraja del juego, actuando como arbitro en el dispositivo mediante llama.cpp.

Su relevancia practica no esta en el rendimiento generalista, sino en el patron de diseno: un modelo diminuto, cuantizado a Q8_0 en 386 MB, que corre en un telefono Android sin red, con latencia despreciable y una tasa de acierto medida y honesta sobre un conjunto de test reservado. Es un ejemplo claro de especializacion estrecha frente a modelos grandes de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); safetensors en el repo |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-360M-Instruct, un transformer decoder-only con atencion causal estandar. Fox 360M no introduce modificaciones estructurales: se ha realizado un fine-tuning completo de todos los pesos (no un adapter tipo LoRA) durante 1.600 pasos, con batch de 32, learning rate 5e-5 y calculo de la perdida unicamente sobre la respuesta, no sobre el prompt. El entrenamiento se ejecuto en un MacBook Pro con chip M4 usando MLX y duro aproximadamente 45 minutos, lo que da una idea de la escala real del proyecto.

Los datos de entrenamiento son deliberadamente estrechos: 4.573 palabras extraidas del libro de reglas del juego, cada una anotada con una linea de respuesta, mas 2.210 frases generadas por regla a partir de esas palabras (electric anade shock, giant convierte el tamano en huge, toy elimina todas las acciones). Se reservaron 314 ejemplos adicionales para validacion y, de forma separada, 260 palabras y 177 frases nunca vistas para los tests publicados. No se menciona uso de RLHF ni DPO. La innovacion tecnica no esta en la arquitectura sino en la formulacion de la tarea: salida estructurada de longitud fija, temperatura 0, parada tras una linea y un maximo de 24 tokens nuevos, lo que permite un control de la generacion muy estricto.

## Capacidades

- Clasificacion semantica de objetos en un vocabulario cerrado de diez acciones (water, fire, cold, smash, sharp, shock, wind, eat, wrap, light).
- Prediccion de relaciones de contra: que acciones derrotan a un objeto dado.
- Estimacion de escala binaria: normal o huge.
- Interpretacion de nueve prefijos modificadores aprendidos: flaming, burning, electric, icy, spiky, glowing, giant, tiny y toy.
- Lectura de la primera palabra en frases compuestas (por ejemplo, electric fence se interpreta por electric, no por fence).
- Salida estructurada y determinista con temperatura 0, adecuada para parsing automatico.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles; no se ha entrenado en otros idiomas.
- No mantiene conversacion: solo emite la linea de respuesta solicitada.

## Casos de uso

- Arbitraje de palabras desconocidas en Rock Paper Anything: el modelo se ejecuta en el propio telefono con llama.cpp y resuelve, sin conexion, las palabras que el jugador introduce y que no estan en la baraja del juego. Su tamano de 386 MB en Q8_0 lo hace viable en dispositivos Android de gama media.
- Motor de reglas para otros juegos de cartas o party games: cualquier juego que necesite asignar propiedades a objetos arbitrarios puede reutilizar el esquema de salida (acciones, contras, tamano) y adaptar el vocabulario de acciones mediante un fine-tuning similar.
- Generacion de contenido procedural en juegos: dado un listado de objetos de un escenario, el modelo produce atributos jugables de forma masiva y consistente, con coste de computo despreciable frente a un modelo grande.
- Clasificacion ligera en el borde (edge computing): util como ejemplo de referencia para desplegar un clasificador generativo de menos de 400 MB en entornos sin GPU y sin conectividad.
- Filtrado y enriquecimiento de catalogos de objetos: anotacion automatica de listas de items con atributos semanticos normalizados, revisable manualmente alli donde el modelo devuelve el marcador de ninguna accion.
- Base para experimentos de destilacion o especializacion: por su licencia Apache 2.0 y su reducido coste de entrenamiento (45 minutos en un M4), sirve como banco de pruebas para estudiar el efecto de datasets pequenos y muy estructurados sobre modelos de 360M.
- Docencia y divulgacion: caso de estudio reproducible de fine-tuning completo con MLX y de evaluacion honesta sobre conjuntos de test reservados.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la model card, medidos sobre conjuntos reservados que el modelo no vio en entrenamiento. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | Version 2 | Version 1 |
|---|---|---|
| Primera accion correcta, 260 palabras no vistas | 209 de 260 (80%) | 202 de 260 (77%) |
| Primera accion correcta, 87 palabras con accion | 48 de 87 (55%) | 41 de 87 (47%) |
| Tamano correcto, 260 palabras | 254 de 260 (97%) | 252 de 260 (96%) |
| Primera palabra leida correctamente, 177 frases | 177 de 177 (100%) | 93 de 177 (52%) |
| Linea completa correcta, 177 frases | 96 de 177 (54%) | 30 de 177 (16%) |
| Victorias rechazadas correctamente frente a las cartas del juego | 254 de 260 | no disponible |
| Victorias permitidas correctamente frente a las cartas del juego | 50 de 87 | 42 de 87 |

El modelo muestra una asimetria clara: es conservador y prefiere declarar que un objeto no hace nada antes que inventar una accion, lo que explica la diferencia entre el 80% de acierto global en primera accion y el 55% cuando se restringe a palabras que si tienen accion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q8_0; el fichero GGUF ocupa 386 MB y los pesos en safetensors 724 MB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1050, RTX 3060 o superiores, aunque no es necesario.
- Cabe en GPU consumer: si, en todas las actuales, y tambien en telefonos Android mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (con Modelfile), Transformers, MLX y text-generation-inference segun los tags del repositorio.
- Latencia y throughput estimados: no disponibles de forma numerica en la informacion proporcionada; el autor indica que corre en el telefono con llama.cpp y que 24 tokens nuevos son suficientes por peticion, lo que situa cada inferencia en el orden de decimas de segundo en hardware movil moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Fox 360M | 361,8 M | no disponible | en | Apache 2.0 | Clasificador especializado de objetos para un juego |
| SmolLM2-360M-Instruct | 361,8 M | no disponible en la informacion proporcionada | multilingue (segun model card original) | Apache 2.0 | Modelo conversacional generalista, base de Fox |
| Qwen2.5-0.5B-Instruct | 0,5 B | no disponible en la informacion proporcionada | multilingue | Apache 2.0 | Asistente generalista de tamano similar |
| TinyLlama-1.1B-Chat | 1,1 B | no disponible en la informacion proporcionada | en | Apache 2.0 | Chat generalista de mayor tamano |

La comparacion directa con modelos generalistas no es del todo justa: Fox 360M renuncia explicitamente a la conversacion y al conocimiento general para maximizar el acierto en una tarea cerrada. Frente a su modelo base, la diferencia esta en el formato de salida estricto y en el sesgo conservador, no en capacidades adicionales.

## Limitaciones y advertencias

- Solo ingles: no se ha entrenado en castellano ni en otros idiomas, por lo que su uso fuera del ingles dara resultados poco fiables.
- Una cosa por peticion: no procesa listas ni conversaciones multi-turno.
- No conversa: si se le formula una pregunta abierta, no respondera con un dialogo, sino con la linea estructurada o con una salida degenerada.
- Vision del mundo sesgada por el libro de reglas del juego: por ejemplo, asume que un piano smashes o que la tinta wrap. Esas asociaciones son arbitrarias fuera del contexto del juego.
- Cobertura limitada de modificadores: solo nueve prefijos estan aprendidos de forma fiable; el resto es irregular (lightning cat zaps, pero fire sword se reduce a sword).
- Riesgo de alucinacion controlado pero presente: el modelo tiende a declarar que un objeto no hace nada cuando duda, lo que reduce los falsos positivos pero genera falsos negativos. El juego lo compensa preguntando al jugador.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, con obligacion de conservar el aviso de licencia y el texto de atribucion.
- Caveat para produccion: el autor advierte de que el repositorio contiene dos ficheros GGUF del mismo tamano (version 1 y version 2); es necesario cargar explicitamente fox-360m-v2-q8_0.gguf para evitar usar la version antigua.
- No hay datos publicados sobre longitud de contexto, por lo que no debe asumirse una ventana amplia mas alla de lo que requiere una peticion de un solo objeto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tarekahsan709/fox-360m
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Juego Rock Paper Anything (Lite Mind): https://litemind.app
- Fichero GGUF version 2: https://huggingface.co/tarekahsan709/fox-360m/resolve/main/fox-360m-v2-q8_0.gguf
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
