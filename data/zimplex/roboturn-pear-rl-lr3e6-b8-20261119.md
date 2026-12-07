# zimplex/roboturn-pear-rl-lr3e6-b8-20261119

## Resumen

Roboturn PEAR-RL lr3e6-b8 es un checkpoint intermedio de un proceso de ajuste fino con aprendizaje por refuerzo (RL) sobre el modelo Qwen3.8-27B, publicado por el usuario zimplex en Hugging Face. El modelo conserva la arquitectura multimodal del modelo base (Qwen3_5ForConditionalGeneration) con pesos en bfloat16 y entrada de vision, lo que lo habilita para tareas de image-text-to-text. El export corresponde al paso de optimizador 75 de una ejecucion de 100 pasos, detenida a peticion del usuario, por lo que se trata de un artefacto de investigacion, no de un modelo final pulido.

La relevancia de esta publicacion es acotada: se trata de un experimento de receta RL (denominada PEAR-RL dentro del proyecto Roboturn) con un conjunto de 124 tareas de entrenamiento y 30 turnos, learning rate 3e-06 y batch 8. El autor documenta checksums SHA256 de todos los ficheros, lo que facilita la verificacion de integridad, pero no aporta informacion sobre composicion del dataset, idiomas soportados ni resultados de evaluacion mas alla de una validacion interna de 223 casos.

Al ser un checkpoint intermedio de un run detenido, no debe considerarse un modelo listo para produccion. Su interes es fundamentalmente reproducibilidad de experimentos de RL y estudio de dinamicas de entrenamiento sobre un modelo base multimodal de ~27B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision + texto) |
| Parametros totales | 27.356.728.560 (~27,36B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards, ~55,6 GB en total) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint Qwen3.8-27B, declarada en configuracion como Qwen3_5ForConditionalGeneration, con pesos en bfloat16 y soporte de entradas de vision junto con texto. El pipeline declarado es image-text-to-text, e incluye preprocessor_config.json y video_preprocessor_config.json, lo que sugiere capacidad de procesar imagenes y potencialmente video ademas de texto. No se detalla en la informacion disponible el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

El entrenamiento consiste en un ajuste con RL (PEAR-RL) sobre el modelo base, con learning rate 3e-06, batch 8, N=8, 124 tareas y 30 turnos, ejecutado durante 75 de 100 pasos y detenido a peticion del usuario. La validacion se realizo sobre un conjunto comun de 223 casos con temperatura 0,2 y N=1. El autor conserva los logs numericos y curvas de entrenamiento en GitHub y publica checksums SHA256 de todos los ficheros, verificados contra el repositorio publico. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Procesamiento conjunto de imagen y texto (image-text-to-text), con preprocesadores de imagen y video incluidos.
- Razonamiento y respuesta a partir de entradas multimodales, heredado del modelo base Qwen3.8-27B.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue mediante APIs compatibles.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Reproduccion de experimentos de RL: el checkpoint permite reanudar o comparar el estado del modelo en el paso 75 frente a otros checkpoints del mismo run, util para estudiar la dinamica de PEAR-RL sobre un modelo base de ~27B.
- Investigacion sobre ajuste con RL multimodal: dado que el modelo base acepta imagen y texto, sirve para analizar como el RL afecta a tareas de descripcion de imagenes o VQA en un entorno controlado.
- Evaluacion de estabilidad de entrenamiento: al conservarse logs y curvas en GitHub, el checkpoint es util para auditar el comportamiento del modelo en pasos intermedios frente a la validacion de 223 casos.
- Generacion de descripciones de imagenes en prototipos: el pipeline image-text-to-text permite experimentar con captioning o respuesta a preguntas visuales en entornos de laboratorio, sin garantias de calidad de produccion.
- Base para fine-tuning posterior: al estar en safetensors y licencia Apache 2.0, puede servir como punto de partida para ajustes especificos, aunque se recomienda partir del modelo base original por ser un checkpoint intermedio.
- Verificacion de integridad y cadena de custodia: los checksums SHA256 publicados permiten validar la reproducibilidad de pipelines de investigacion que dependan de artefactos verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia es una validacion interna sobre 223 casos a temperatura 0,2 y N=1, cuyos resultados numericos no se detallan en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 70-80 GB.
- Cuantizacion a 8 bits: ~28 GB de pesos, viable en una A100 40 GB o H100 80 GB con margen.
- Cuantizacion a 4 bits: ~14-16 GB de pesos, potencialmente viable en GPUs consumer de 24 GB (RTX 4090, RTX 3090) con contexto reducido.
- GPUs recomendadas: A100 80 GB, H100 80 GB o multi-GPU para bfloat16; RTX 4090/3090 solo con cuantizacion agresiva.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI o llama.cpp/Ollama si se generan conversiones GGUF (no publicadas en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Roboturn PEAR-RL lr3e6-b8 | ~27,36B | no disponible | Apache 2.0 | Checkpoint intermedio de RL, multimodal |
| Qwen3.8-27B (modelo base) | ~27B | no disponible | segun modelo base | Modelo original sin ajuste RL |
| Alternativas de ~27B multimodales | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 75 de 100) de un run detenido a peticion del usuario; no es un modelo final ni esta validado para produccion.
- No se documentan sesgos conocidos, pero al derivar de un modelo base sin informacion sobre su dataset, no puede descartarse la presencia de sesgos heredados.
- Riesgo de alucinacion no evaluado; la validacion interna de 223 casos no se publica con resultados numericos.
- Idiomas soportados no declarados; no se garantiza cobertura multilingue.
- Longitud de contexto no especificada, lo que impide planificar casos de uso con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigacion se recomienda prudencia y validacion propia antes de cualquier despliegue.
- El repo ocupa 111,3 GB, lo que implica costes de almacenamiento y descarga considerables.
- No se publican conversiones GGUF ni cuantizaciones, por lo que el uso en hardware consumer requiere trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/zimplex/roboturn-pear-rl-lr3e6-b8-20261119
- Repositorio GitHub con logs y curvas de entrenamiento: https://github.com/zhouqqhh/roboturn/tree/codex/pear-rl-training-artifacts-20261126
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.8-27B
