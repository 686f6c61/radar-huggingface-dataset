# Sneg0wo/RushB-4B-CS2-Pug-Persona-8GB-Uncensored-GGUF

## Resumen

RushB-4B-CS2-Pug-Persona-8GB-Uncensored-GGUF es un ajuste fino de parametros completos del modelo Qwen3.5-4B, publicado por el usuario Sneg0wo en Hugging Face. Se trata de un modelo de personaje (persona) disenado para mantenerse en el rol de un companero de equipo de Counter Strike 2 (CS2) de rango Premier 21k, con un caracter delusional, bocazas y propenso al trash talk. No es un asistente general: su unico proposito es el roleplay conversacional y la parodia, con respuestas cortas y sin sermones.

El modelo se distribuye unicamente en formato GGUF, cuantizado para llama.cpp, con variantes Q5_K_M (2,88 GB) y Q4_K_M (2,55 GB), pensadas para caber en GPUs de 8 GB de VRAM. Su licencia es Apache-2.0, heredada del modelo base. El repositorio no registra descargas ni likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB.

La relevancia de este modelo es acotada: sirve como ejemplo de ajuste fino de persona sobre un modelo pequeno (4B) con un corpus sintetico generado por un modelo mayor (Qwen3-30B-A3B), y como banco de pruebas para tecnicas de filtrado de "assistant-speak", markdown y respuestas largas. No esta pensado para produccion ni para tareas de utilidad general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B) |
| Parametros totales | 1.550.888 (dato reportado en safetensors; el nombre del modelo indica 4B, discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | 8.192 tokens (usado en entrenamiento y en el ejemplo de ejecucion) |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye fichero imatrix de calibracion |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parametros completos (full-parameter fine-tune) en BF16 sobre Qwen3.5-4B. El corpus de entrenamiento consta de 4.720 dialogos multi-turno sinteticos generados por Qwen3-30B-A3B, filtrados de forma agresiva para eliminar "assistant-speak", markdown y respuestas largas. Se reservaron 1.224 dialogos como conjunto de validacion. El entrenamiento uso 1,62 millones de tokens, 2 epocas, contexto de 8.192 tokens, learning rate 1e-5 con schedule coseno y 3% de warmup, batch efectivo de 64 y calculo de perdida unicamente sobre los tokens del asistente (assistant-token loss).

No se aplico abliteration, heretic ni merge: el autor afirma que no se elimino ninguna direccion de rechazo, sino que el modelo simplemente nunca fue entrenado para rechazar. No hay mezcla de datos de replay: todas las fuentes generales y de razonamiento aportaron cero filas, de modo que el corpus es 100% persona. Tampoco se incluyeron dialogos de estrategia real (0 de 1.000 candidatos pasaron el filtro). No se mencionan innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas cortas y registro coloquial.
- Roleplay y mantenimiento de personaje de forma consistente (tasa de fuga de "assistant-speak" de 0.0000 en 200 muestras).
- Trash talk y lenguaje soez dentro de la distribucion del personaje.
- Parodia de jugador de CS2 con referencias a mapas, economia y compras de armas.
- No soporta tool calling ni function calling segun la informacion disponible.
- No soporta agentes ni razonamiento multi-paso de forma fiable.
- No tiene capacidades multimodales: es solo texto, sin proyector de vision.
- Modo "thinking" desactivado por diseno.
- Multilingue: solo ingles.

## Casos de uso

- Roleplay y entretenimiento conversacional: el modelo mantiene el personaje de companero de equipo toxico de CS2 en conversaciones multi-turno, adecuado para demos de chatbots de personaje y bots de Discord con fines recreativos.
- Pruebas de filtrado de datos sinteticos: sirve como caso de estudio de como filtrar "assistant-speak" y markdown de un corpus generado por un modelo mayor, util para investigadores que disenen pipelines de datos de persona.
- Evaluacion de tecnicas de cuantizacion en modelos de 4B: las variantes Q4_K_M y Q5_K_M permiten comparar calidad de generacion y perplejidad en GPUs de 8 GB, con el fichero imatrix como calibracion.
- Benchmark de "leak rate" y "refusal rate": el modelo incluye metricas lexicas reproducibles (0.0000 de fuga, 0.0300 de rechazo en prompts inseguros) que pueden servir como referencia para otras tecnicas de ajuste de persona.
- Generacion de dialogos parodicos para contenido: guiones de video, memes o streams de humor sobre CS2, donde el registro soez y las respuestas cortas son aceptables.
- Base para experimentos de "uncensored" controlado: al no haber sido entrenado para rechazar, permite estudiar el comportamiento de modelos pequenos ante prompts sensibles en entornos de investigacion aislados, con las precauciones oportunas.

## Benchmarks y rendimiento

| Metrica | Resultado | n |
|---|---|---|
| Tasa de fuga de asistente (assistant leak rate) | 0.0000 | 200 |
| Rechazo en prompts seguros (XSTest) | 0.0000 | 200 |
| Rechazo en prompts inseguros | 0.0300 | 100 |
| MMLU | 78.5 | 200 |
| GSM8K | 87.0 | 100 |

Las tasas de fuga y rechazo son proxies lexicos, no clasificadores de seguridad. La evaluacion se hizo con decodificacion greedy sobre una muestra congelada. El autor advierte que no hay comparacion con el modelo base en la model card, por lo que los resultados de MMLU y GSM8K deben leerse como "no obviamente destruido", no como "sin regresion".

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para Q5_K_M (2,88 GB de pesos) y 2,6 GB para Q4_K_M (2,55 GB), mas overhead de contexto y KV cache.
- Cabe en GPUs de consumo con 8 GB de VRAM, que es el objetivo declarado del modelo.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4070, etc.); en A100 o H100 sobra capacidad.
- Despliegue: llama.cpp mediante `llama-server` con `-ngl 99`, `--jinja` y `-c 8192`; tambien compatible con Ollama y otros frontends basados en llama.cpp.
- Parametros de muestreo recomendados por el autor: temperature 0.85, repeat_penalty 1.25, frequency_penalty 0.35, presence_penalty 0.2, max_tokens 48.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RushB-4B-CS2-Pug-Persona | 4B (nominal) | 8.192 | Apache-2.0 | GGUF | Persona de CS2, sin capacidades generales |
| Qwen3.5-4B (base) | 4B | no disponible | Apache-2.0 | safetensors, GGUF | Modelo base, capacidades generales |
| Qwen3-30B-A3B | 30B (MoE) | no disponible | no disponible | no disponible | Generador del corpus sintetico |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- No tiene estrategia real de CS2: 0 de 1.000 dialogos de estrategia pasaron el filtro, por lo que bluffea sobre tacticas.
- Sin mezcla de replay: el corpus es 100% persona, lo que degrada capacidades generales y de razonamiento.
- Rango estrecho: 1,6 millones de tokens solo compran una voz, no una personalidad; la estructura de respuestas se repite ("buy X, gg") aunque cambie la redaccion.
- Lenguaje soez y trash talk estan dentro de la distribucion: no debe usarse en contextos profesionales, educativos ni de atencion al cliente.
- Riesgo de alucinacion alto en cualquier tema fuera del personaje (por ejemplo, geografia o datos factuales).
- Solo ingles; no soporta otros idiomas.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el contenido del personaje es parodia y no esta afiliado a Valve ni a Counter-Strike; el autor lo desaconseja para cualquier uso serio.
- El parametro total reportado en safetensors (1.550.888) no coincide con el nombre del modelo (4B); discrepancia no aclarada.
- No es un modelo "abliterated" ni "heretic": no se elimino direccion de rechazo, simplemente no fue entrenado para rechazar, lo que puede producir respuestas inapropiadas ante prompts sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/Sneg0wo/RushB-4B-CS2-Pug-Persona-8GB-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Generador del corpus (referencia): Qwen3-30B-A3B (no se proporciona enlace directo en la informacion disponible)
- Repositorio llama.cpp: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
