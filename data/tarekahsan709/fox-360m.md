# tarekahsan709/fox-360m

## Resumen

Fox 360M es un modelo de lenguaje de 361.821.120 parámetros, afinado a partir de SmolLM2-360M-Instruct, desarrollado por tarekahsan709 (Lite Mind) para resolver una tarea muy concreta: actuar como árbitro semántico en el juego de palabras «Rock, Paper, Anything». Dada una palabra que designa un objeto, el modelo devuelve una única línea con tres campos separados por ` | `: qué acciones ejecuta el objeto, qué acciones lo vencen y su tamaño (`normal` o `huge`). No es un modelo conversacional general, sino un clasificador generativo de dominio cerrado.

El modelo resulta relevante por su enfoque de especialización extrema sobre una base pequeña: en lugar de competir en capacidades generales, se entrena el 100 % de los pesos sobre un corpus de 4.573 palabras del reglamento del juego, con el objetivo de ejecutarse en dispositivos móviles mediante llama.cpp o Ollama. Su formato de pesos incluye tanto safetensors (724 MB) para Transformers y MLX como una cuantización GGUF Q8_0 (386 MB) pensada para su despliegue en teléfonos Android.

La arquitectura subyacente es la de SmolLM2-360M-Instruct, un transformer decoder-only, y la licencia Apache 2.0 permite reutilizarlo en proyectos propios. El modelo está pensado para integración en el juego «Rock, Paper, Anything» como fallback cuando el jugador introduce una palabra que no está en el mazo predefinido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de SmolLM2-360M-Instruct) |
| Tipos de cuantizacion | GGUF Q8_0 (386 MB); safetensors en precision original (724 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M-Instruct, un transformer decoder-only de 360M parámetros, y se somete a un ajuste completo de todos los pesos (no se emplean adaptadores tipo LoRA). El entrenamiento se realizó sobre 4.573 palabras del reglamento del juego, cada una con su línea de respuesta correspondiente, más 233 ejemplos de validación y 260 palabras reservadas para test. Se ejecutaron 1.300 pasos con batch de 32, learning rate de 5e-5 y pérdida calculada únicamente sobre la respuesta (no sobre el prompt). El entrenamiento se llevó a cabo en un MacBook Pro con chip M4 usando MLX, con un tiempo aproximado de 35 minutos.

La innovación técnica no reside en la arquitectura, sino en la formulación del problema: el modelo aprende un formato de salida rígido de tres campos con un vocabulario cerrado de diez acciones (`water`, `fire`, `cold`, `smash`, `sharp`, `shock`, `wind`, `eat`, `wrap`, `light`) y dos tamaños (`normal`, `huge`). El entrenamiento está diseñado para que el modelo sea conservador: cuando no está seguro, tiende a declarar que el objeto no ejecuta ninguna acción (`-`) en lugar de inventar una.

## Capacidades

- Generación de una línea con formato fijo `acciones | debilidades | tamaño` a partir de una única palabra de entrada.
- Clasificación semántica de objetos según un vocabulario cerrado de diez acciones.
- Determinación de tamaño del objeto (`normal` o `huge`).
- Capacidad de declarar ausencia de acciones o debilidades mediante el token `-`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta conversación multi-turno: solo responde a una palabra por petición.
- Sin capacidades de visión, audio ni thinking mode.
- Multilingüe: no, únicamente inglés.

## Casos de uso

- Arbitraje de palabras desconocidas en «Rock, Paper, Anything»: cuando el jugador introduce una palabra que no está en el mazo del juego, el modelo genera la línea de acciones, debilidades y tamaño para resolver la partida. Es el caso de uso principal y para el que fue entrenado.
- Integración en juegos móviles offline: el GGUF Q8_0 de 386 MB se ejecuta con llama.cpp en Android, permitiendo inferencia local sin conexión ni coste de API.
- Prototipado rápido de mecánicas de juego basadas en semántica de objetos: desarrolladores que quieran experimentar con reglas de «piedra, papel o tijera» extendidas pueden usar el modelo como oráculo de reglas.
- Generación de tablas de referencia para game design: dado un listado de objetos, se puede poblar automáticamente una tabla de interacciones para validar el diseño de un sistema de combate.
- Filtrado y enriquecimiento de datasets de palabras para juegos: clasificar listas de sustantivos según acción y tamaño de forma automática.
- Evaluación de modelos pequeños especializados: sirve como caso de estudio de fine-tuning completo sobre una base de 360M para una tarea de dominio cerrado, útil en investigación sobre especialización versus capacidades generales.
- Fallback en asistentes de voz o chatbots de juegos de mesa: cuando el usuario describe un objeto no catalogado, el modelo aporta una respuesta estructurada que el sistema puede parsear.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 260 palabras no vistas en entrenamiento:

| Metrica | Resultado |
|---|---|
| Primera accion correcta (todas las palabras) | 202 de 260 (77 %) |
| Primera accion correcta (solo las 87 palabras que ejecutan accion) | 41 de 87 (47 %) |
| Tamano correcto | 252 de 260 (96 %) |
| Rechazo correcto de victorias que debia rechazar | 254 de 260 |
| Permiso correcto de victorias que debia permitir | 42 de 87 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB con GGUF Q8_0; aproximadamente 0,8 GB con safetensors en fp16.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en iGPU.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 1 GB de VRAM, y también en CPU y dispositivos móviles.
- Opciones de despliegue: llama.cpp, Ollama (`ollama pull hf.co/tarekahsan709/fox-360m`), Transformers, MLX, text-generation-inference (etiqueta endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor indica que se ejecuta en un teléfono Android con llama.cpp, lo que sugiere latencias de decenas de milisegundos por petición dado el tamaño reducido y los 24 tokens máximos de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Fox 360M | 361.821.120 | no disponible | en | Apache 2.0 | Clasificacion de objetos para juego |
| SmolLM2-360M-Instruct | 360M aprox. | no disponible | en (multilingue parcial) | Apache 2.0 | Instrucciones generales |
| Qwen2.5-0.5B-Instruct | 500M aprox. | no disponible | multilingue | Apache 2.0 | Instrucciones generales |
| TinyLlama-1.1B-Chat | 1.100M aprox. | no disponible | en | Apache 2.0 | Chat general |

Fox 360M se diferencia de sus alternativas en que no compite en capacidades generales: su rendimiento en tareas abiertas sería muy inferior al de SmolLM2-360M-Instruct o Qwen2.5-0.5B-Instruct, pero en su tarea específica ofrece una precisión del 96 % en tamaño y del 77 % en primera acción, con un formato de salida garantizado por entrenamiento. Su ventaja principal es el tamaño reducido del GGUF (386 MB) y la posibilidad de ejecución en móvil.

## Limitaciones y advertencias

- Solo inglés: no procesa ni responde en otros idiomas.
- Una palabra por petición: no admite conversación multi-turno ni entradas compuestas.
- No es un chatbot: solo emite la línea de formato fijo; cualquier otro tipo de petición producirá salidas no útiles.
- Precisión limitada en acción principal: solo el 47 % de acierto en palabras que sí ejecutan acción, lo que obliga a diseñar el sistema para manejar el caso de que el modelo declare «ninguna acción» (el juego pregunta al jugador).
- Sesgos heredados del reglamento del juego: el modelo reproduce las opiniones del rulebook (por ejemplo, que un piano aplasta o que la tinta atrapa), que pueden no coincidir con la intuición del usuario.
- Riesgo de alucinación controlado pero presente: el modelo tiende a ser conservador y a declarar ausencia de acción, pero puede generar acciones incorrectas en palabras ambiguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda mantener la atribución y conservar el aviso de licencia.
- Para producción: conviene fijar temperatura 0, limitar a 24 tokens nuevos y usar exactamente el system message de entrenamiento; desviarse de ese prompt degrada la calidad de forma notable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tarekahsan709/fox-360m
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Juego «Rock, Paper, Anything» (Lite Mind): https://litemind.app
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
