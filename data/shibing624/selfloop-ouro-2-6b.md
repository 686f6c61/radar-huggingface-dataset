# shibing624/SelfLoop-Ouro-2.6B

## Resumen

SelfLoop-Ouro-2.6B es un modelo de lenguaje de 2.670 millones de parámetros desarrollado por shibing624 mediante post-entrenamiento con refuerzo (RL) sobre el modelo base ByteDance/Ouro-2.6B-Thinking. Se trata de un modelo de arquitectura "looped" o de profundidad recurrente, en el que el mismo bloque de capas se ejecuta varias veces (en concreto, `total_ut_steps = 4` sobre 48 capas), lo que permite aumentar la capacidad de razonamiento sin incrementar el número de parámetros.

El modelo resuelve el problema del razonamiento matemático y de código con cadenas de pensamiento excesivamente largas: mediante un esquema de dos etapas de Short-GRPO v3 con modelado de longitud (length shaping) y normalización de ventajas por grupo, consigue mejorar la precisión mientras reduce el número de tokens generados entre un 27 % y un 31 %. Es relevante ahora porque demuestra que un modelo pequeño (2.6B) con profundidad recurrente y RL bien diseñado puede superar a modelos densos más grandes como Qwen3-4B en tareas de matemáticas y código, con un coste de inferencia menor.

La ficha se basa en la información publicada en la model card del autor; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped language model, recurrent-depth); 48 capas, `total_ut_steps = 4` |
| Parametros totales | 2.667.974.657 (2.67B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de ByteDance/Ouro-2.6B-Thinking, un transformer de 48 capas con mecanismo de profundidad recurrente: las capas se reutilizan en varios pasos de cómputo (`ut_steps`), de modo que el modelo puede "pensar más" aumentando el número de pasos de recurrencia en lugar de aumentar el número de parámetros. El modelo base fue entrenado con modo de razonamiento (Thinking) y el post-entrenamiento se realiza sobre esa base.

El post-entrenamiento emplea SelfLoop-RL, una receta de dos etapas de Short-GRPO v3 con modelado de longitud no saturado (rampa lineal) y normalización de ventajas por grupo mediante `std`. El dataset de entrenamiento consta de 6.000 problemas matemáticos (4.200 de MATH train y 1.800 de DAPO-Math-17k), sin solapamiento de prefijos con el conjunto de evaluación `eval_240`. La etapa 1 (30 pasos) usa `ut_steps = 4`, `target_think_tokens = 400`, `len_ramp_tokens = 2000`, `lr = 4e-6` y `max_new_tokens = 2560`. La etapa 2 (30 pasos desde el checkpoint s30 de la etapa 1) reduce `target_think_tokens` a 300, `len_ramp_tokens` a 1300, con `len_alpha = 0.30`, `len_beta = 0.55`, `beta_kl = 0.0005` y `max_new_tokens = 2048`. El objetivo del diseño es acortar las cadenas de razonamiento sin perder precisión.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos (problemas de competición, álgebra, aritmética).
- Generación de código en modo zero-shot (evaluado en HumanEval y MBPP+).
- Modo de razonamiento con cadenas de pensamiento acortadas por el RL (etiquetas think gestionadas por la plantilla de chat).
- Profundidad de cómputo configurable en inferencia (`ut_steps` de 1 a 8), lo que permite ajustar el equilibrio entre precisión y coste.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Evaluación por lotes con vLLM a través del repositorio `selfloop-rl`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Capacidades multilingües: no disponibles (idiomas no especificados).

## Casos de uso

- Resolución de problemas matemáticos en producción educativa: el modelo alcanza un 89,20 % en MATH-500 con una media de 1.484 tokens por respuesta, por lo que puede servir como tutor automático que explica soluciones paso a paso con un coste de tokens contenido.
- Generación de código en pipelines de CI/CD: con un 90,85 % en HumanEval zero-shot, puede integrarse como generador de parches o tests unitarios en flujos automatizados donde se prioriza la velocidad y el bajo coste.
- Evaluación y benchmarking de técnicas de RL: el modelo y su receta (Short-GRPO v3) sirven como referencia reproducible para investigar el equilibrio entre longitud de cadena de pensamiento y precisión.
- Despliegue en entornos con recursos limitados: con 2.67B parámetros y pesos en bfloat16 (repo de 5,3 GB), cabe en una única GPU consumer de gama alta, lo que lo hace apto para prototipos locales de razonamiento.
- Chatbot de soporte técnico con razonamiento: la plantilla de chat y el modo thinking permiten construir asistentes que razonan antes de responder en consultas técnicas de matemáticas o programación.
- Ajuste del coste de inferencia por profundidad: al poder variar `ut_steps` entre 1 y 8, el operador puede degradar la profundidad de cómputo en picos de carga (por ejemplo, `ut_steps = 2` para consultas simples) manteniendo la calidad en las críticas.
- Investigación sobre modelos recurrentes: sirve como caso de estudio de cómo el RL con modelado de longitud interactúa con la profundidad recurrente (la dependencia causal de `T=1/2/3/4/6/8` muestra un pico en `T=4`).

## Benchmarks y rendimiento

Resultados publicados en la model card (greedy, `temperature = 0.0`, `max_new_tokens = 4096`; entre paréntesis, media de tokens generados):

| Modelo | MATH-500 (n=500) | GSM8K (n=1319) | eval_240 (n=240) | eval_240 avg@4 / pass@4 | Code OOD (n=542, HE / MBPP+) |
|---|---|---|---|---|---|
| Ouro-2.6B-Thinking (T=4 base) | 85,20 % @ 2.042 | 92,95 % @ 825 | 74,58 % @ 2.126 | 73,02 % / 79,17 % | 77,86 % @ 1.857 (85,4 % / 74,6 %) |
| Qwen3-4B (Thinking base) | 79,60 % @ 3.106 | 92,49 % @ 1.950 | 69,17 % @ 2.946 | 68,96 % / 76,67 % | 70,48 % @ 2.165 (no disponible) |
| SelfLoop-Ouro-2.6B (Stage-2 s30) | 89,20 % @ 1.484 | 93,33 % @ 499 | 79,58 % @ 1.641 | 77,08 % / 83,75 % | 80,26 % @ 1.281 (90,9 % / 75,7 %) |

Aspectos destacados reportados:

- MATH-500: 89,20 %, con +4,00 pp sobre el base y +9,60 pp sobre Qwen3-4B, y un 27,3 % menos de tokens (2.042 → 1.484).
- eval_240: 79,58 % (+5,00 pp sobre el base), con AIME24/25 al 38,33 % y MATH-500 Hard al 82,50 %; `pass@4` de 83,75 %.
- Código zero-shot: 80,26 % global y 90,85 % en HumanEval, con un 31,0 % menos de tokens (1.857 → 1.281).
- Dependencia causal de la profundidad (`T=1/2/3/4/6/8` sobre eval_240): 42,92 % → 73,75 % → 76,67 % → 79,58 % → 76,67 % → 73,33 %.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 5,3 GB de pesos más overhead de activaciones y caché KV; el tamaño del repositorio es de 5,3 GB.
- GPU recomendadas: una GPU con al menos 8-10 GB de VRAM para bfloat16; A100, H100 o L40S para despliegues de producción con vLLM.
- GPU consumer: cabe en RTX 4090 (24 GB) con holgura y en GPUs de 12-16 GB; en GPUs de 8 GB sería necesario cuantizar (no se publican cuantizaciones oficiales).
- Opciones de despliegue: transformers con `trust_remote_code=True` (código personalizado obligatorio) y vLLM a través de los scripts de `selfloop-rl`. No se mencionan soportes de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste relativo se puede inferir de los tokens generados por respuesta (1.484 en MATH-500), pero no se publican medidas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | eval_240 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SelfLoop-Ouro-2.6B | 2,67B (recurrente, T=4) | No disponible | 89,20 % | 79,58 % | Apache-2.0 | Hugging Face (33 descargas, 1 like) |
| Ouro-2.6B-Thinking | 2,67B (recurrente, T=4) | No disponible | 85,20 % | 74,58 % | Apache-2.0 (según el modelo base) | Hugging Face (ByteDance) |
| Qwen3-4B (Thinking base) | 4B (denso) | No disponible | 79,60 % | 69,17 % | No disponible en esta ficha | Hugging Face (Qwen) |

La comparativa muestra que el modelo supera a su base en todas las métricas publicadas y a Qwen3-4B pese a tener menos parámetros, con menor consumo de tokens por respuesta. No se dispone de comparación con otros modelos de la familia SelfLoop (1.4B y Qwen4-35B-A3B) más allá de su existencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; el entrenamiento se limita a problemas matemáticos, por lo que el comportamiento fuera de dominio no está caracterizado.
- Riesgo de alucinación: no se publican tasas de alucinación; el modelo está optimizado para matemáticas y código, y su fiabilidad en otros dominios es desconocida.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles; la evaluación es exclusivamente en inglés.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, pero el modelo requiere `trust_remote_code=True` (ejecución de código personalizado del autor), lo que implica revisar el código antes de desplegarlo en producción.
- Dependencia de la profundidad: el rendimiento depende de `total_ut_steps`; el pico se da en T=4 y decae en T=6 y T=8, por lo que configuraciones distintas de la esperada pueden degradar la calidad.
- Volumen de entrenamiento reducido: solo 6.000 problemas matemáticos y 60 pasos de RL, lo que limita la generalización fuera del dominio matemático.
- Adopción muy baja: 33 descargas y 1 like en el momento de la consulta; el modelo es reciente y no tiene un historial de uso en producción.
- Cuantizaciones: no se ofrecen versiones GGUF ni cuantizadas oficiales, lo que complica el despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shibing624/SelfLoop-Ouro-2.6B
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B-Thinking
- Repositorio GitHub: https://github.com/shibing624/selfloop-rl
- Documentación: https://shibing624.github.io/selfloop-rl
- Paper (PDF): https://github.com/shibing624/selfloop-rl/blob/main/docs/selfloop-rl.pdf
- Modelo hermano 1.4B: https://huggingface.co/shibing624/SelfLoop-Ouro-1.4B
- Modelo hermano Qwen4-35B-A3B: https://huggingface.co/shibing624/SelfLoop-Qwen4-35B-A3B
