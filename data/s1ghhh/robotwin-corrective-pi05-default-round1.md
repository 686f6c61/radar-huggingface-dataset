# s1ghhh/robotwin-corrective-pi05-default-round1

## Resumen

`robotwin-corrective-pi05-default-round1` es un modelo de política visomotora (VLA, vision-language-action) publicado por el usuario s1ghhh en Hugging Face, derivado de π0.5 (pi05) y empaquetado en formato LeRobot. No es un modelo de lenguaje conversacional, sino un checkpoint de control robótico entrenado para ejecutar 10 tareas del benchmark RoboTwin 2.0 a partir de observaciones visuales e instrucciones. El repositorio contiene los pesos tal cual salieron del entrenamiento, sin modificaciones posteriores.

El modelo se enmarca en una cadena experimental de demostraciones "default": esta es la ronda 1, entrenada desde el modelo base sobre 500 demos nuevas de escenas limpias (50 por tarea) más 500 demos base, con 3000 pasos y batch global 32. La model card reporta una tasa de éxito del 78,4 % en escenas limpias, 16,2 % en escenas aleatorizadas y 47,3 % agregada sobre una lista fija de 1000 episodios de test.

Su relevancia es acotada pero clara para investigación en manipulación robótica: sirve como punto de comparación (control) frente a cadenas de demos correctivas y permite reproducir experimentos de fine-tuning de π0.5 sobre RoboTwin 2.0. El tamaño del repo es de 9,4 GB y el checkpoint declara 4.143.404.816 parámetros en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (pi05), empaquetada con LeRobot; detalles internos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 4.143.404.816 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no conversacional) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato LeRobot) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de π0.5 en formato LeRobot para control robótico visomotor. La model card indica que se parte del modelo base π0.5 y se entrena sobre 500 demos nuevas de escenas limpias (50 por tarea de las 10 tareas de RoboTwin 2.0) más las 500 demos limpias base, durante 3000 pasos con batch global 32. No se documentan en la información disponible el número total de tokens, la composición completa del dataset ni si hubo etapas de RLHF o DPO; tratándose de un modelo de política, el entrenamiento es de imitación supervisada sobre demostraciones.

Los pesos se publican sin cambios respecto al entrenamiento. En los ficheros JSON se sustituyeron las rutas locales de entrenamiento: `pretrained_path` en `config.json` queda a null y `tokenizer_name` en `policy_preprocessor.json` apunta al id de hub `google/paligemma-3b-pt-224`, lo que sugiere que el componente de visión-lenguaje se apoya en PaliGemma 3B. No se incluye `train_config.json` en el repositorio, lo que limita la reproducibilidad exacta del entrenamiento. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Control robótico visomotor: ejecuta 10 tareas de manipulación del benchmark RoboTwin 2.0 a partir de observaciones visuales.
- Ejecución condicionada por instrucción: el pipeline es `robotics` y el modelo se usa como política VLA (visión-lenguaje-acción).
- Generalización limitada a escenas: entrenado solo con escenas limpias, con caída acusada en escenas aleatorizadas (16,2 % de éxito).
- Integración con LeRobot: los pesos están en el formato y la librería de LeRobot, lo que facilita su carga en ese ecosistema.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje general).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): componente de visión integrado vía PaliGemma 3B según la configuración; no se documentan otras capacidades.

## Casos de uso

- Reproducción de experimentos en RoboTwin 2.0: cargar el checkpoint en LeRobot y evaluar sobre la lista fija de 1000 episodios (10 tareas × limpio/aleatorizado × 50 semillas) para replicar las cifras reportadas.
- Control experimental en estudios de generalización: usar el 78,4 % en limpio frente al 16,2 % en aleatorizado como línea base para medir el efecto de añadir datos con aleatorización o demos correctivas.
- Punto de partida para fine-tuning: al ser la ronda 1 de una cadena de demos "default", sirve como inicialización para rondas posteriores con nuevos datos de escenas limpias.
- Comparación de cadenas de datos: confrontar esta cadena "default" con la cadena "corrective" mencionada en la model card para aislar el impacto del tipo de demostración.
- Investigación en imitación supervisada para manipulación: analizar cómo 3000 pasos con batch 32 sobre 1000 demos afectan al rendimiento por tarea.
- Validación de pipelines de entrenamiento LeRobot: usar el repo como ejemplo de empaquetado de un VLA con configuración de tokenizer corregida para el hub.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre una lista fija de 1000 episodios (10 tareas × limpio/aleatorizado × 50 semillas fijas, una semilla de entrenamiento):

| Escenas | Tasa de éxito |
|---|---|
| Limpias (clean) | 78,4 % |
| Aleatorizadas (randomized) | 16,2 % |
| Todas (all) | 47,3 % |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) ni comparaciones numéricas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.143.404.816 parámetros, en precisión completa (fp32) el peso de los parámetros ronda los 16,6 GB, y en fp16/bf16 unos 8,3 GB, a lo que hay que sumar el componente de visión y los buffers de inferencia.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría esperar GPUs de datacenter (A100, H100) o consumer de gama alta, pero no se confirma.
- ¿Cabe en GPU consumer?: no confirmado; el tamaño del repo (9,4 GB) es compatible con GPUs de 16-24 GB en precisión reducida, pero no se documenta soporte de cuantización.
- Opciones de despliegue: LeRobot (librería declarada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-corrective-pi05-default-round1 | 4.143.404.816 | no disponible | 78,4 % limpio / 16,2 % aleatorizado / 47,3 % global (RoboTwin 2.0) | no disponible | Hugging Face (s1ghhh) |
| π0.5 base (pi05) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | referenciado como modelo base |
| Otras rondas de la cadena default-demo | no disponible | no disponible | no disponible | no disponible | mencionadas en la model card, sin enlaces |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (otros VLA como OpenVLA, RT-2 o π0) dentro de la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy sensible a la escena: 78,4 % en limpio frente a 16,2 % en aleatorizado; el modelo no está entrenado con escenas aleatorizadas.
- Entrenado solo para 10 tareas concretas de RoboTwin 2.0; no es un modelo generalista de robótica.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Reproducibilidad limitada: no se incluye `train_config.json` y se han alterado rutas en los JSON (`pretrained_path` a null, `tokenizer_name` al id de hub).
- Sin datos de sesgos, alucinación o limitaciones idiomáticas aplicables, al no ser un modelo de lenguaje conversacional.
- Resultados medidos con una única semilla de entrenamiento; la variabilidad entre semillas no se documenta.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/s1ghhh/robotwin-corrective-pi05-default-round1
