# wolfiesch/Qwen4-35B-A3B-oQ4e-mtp-tuned

## Resumen

Qwen4-35B-A3B-oQ4e-mtp-tuned es un ajuste fino muy específico del modelo mlx-community/Qwen4-35B-A3B-oQ4e-mtp, publicado por el usuario wolfiesch. No se trata de un modelo nuevo ni de un reentrenamiento del tronco: únicamente se ha sustituido la cabeza de predicción multi-token (MTP, multi-token prediction) por otra afinada sobre las propias salidas del modelo en sesiones de agente de código en terminal. El resto de pesos, tokenizer y configuración son idénticos byte a byte al repositorio de origen.

El modelo pertenece a la familia Qwen4 en variante MoE (mezcla de expertos) con 35B de parámetros nominales y 3B activos por token, según indica el nombre. La arquitectura subyacente es qwen4_moe y el pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de entrada imagen y texto. Los pesos están cuantizados a 4 bits en formato oQ4e (variante de cuantización optimizada para MLX), lo que explica que el repositorio ocupe 35,2 GB pese a los 56.823.261.843 parámetros reales contabilizados en los safetensors.

La relevancia de esta ficha es acotada pero técnica: demuestra cómo una cabeza MTP puede afinarse de forma aislada para mejorar la aceptación de borradores en decodificación especulativa dentro de flujos de agente de código. Sobre llama.cpp el autor reporta entre un 19 % y un 27 % más de velocidad de decodificación; sobre oMLX la mejora en tokens por ciclo de verificación es de en torno al 20 %, aunque sin traducción medible en velocidad de decodificación. Es, por tanto, un artefacto de optimización de inferencia, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer con mezcla de expertos) |
| Parametros totales | 56.823.261.843 (contabilizados en safetensors) |
| Parametros activos | 3B (según nomenclatura A3B; no verificado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, esquema oQ4e (cabeza MTP reexportada con redondeo round-to-nearest) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El tronco es un transformer MoE de la familia Qwen4 con aproximadamente 56,8 mil millones de parámetros totales y 3 mil millones activos por token según la nomenclatura del nombre. La innovación sobre la que actúa este repositorio es la cabeza MTP (multi-token prediction), que actúa como borrador en un esquema de decodificación especulativa: propone varios tokens y el tronco los verifica, de modo que la salida final es idéntica a la del modelo sin MTP y solo cambia la velocidad en función de la tasa de aceptación del borrador.

El ajuste fino se realizó únicamente sobre la cabeza MTP, con el tronco congelado. Se usaron 207 secuencias de entrenamiento compuestas por tokens generados por el propio modelo en sesiones de agente de código en terminal. Antes de tokenizar se reescribieron identificadores privados (rutas de inicio, nombres de usuario, hosts, correos y rutas fuera del repositorio de trabajo), y un escaneo de todas las secuencias decodificadas no encontró marcadores residuales. El método incluye un término KL hacia la cabeza original para evitar desviaciones excesivas, con 6 épocas sobre una GPU H200 y selección del mejor checkpoint por tokens por ronda en validación. La exportación reencuantiza la cabeza en bf16 con redondeo round-to-nearest al layout del tensor original, mientras que la cabeza de origen usaba redondeo oQ4e refinado con imatrix. Solo cambiaron las tres shards que contienen tensores mtp.*.

## Capacidades

- Generación de texto y razonamiento heredados del tronco Qwen4-35B-A3B; el ajuste no altera la calidad de salida, solo la velocidad de borrador.
- Procesamiento image-text-to-text según el pipeline declarado, con entrada multimodal de imagen y texto.
- Decodificación especulativa con cabeza MTP afinada para flujos de agente de código en terminal.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información, pero coherente con el uso como agente de código.
- Razonamiento multi-paso en tareas de agente (el autor evalúa con tareas de repositorio ejecutadas de extremo a extremo).
- Capacidades multilingües: no disponibles en la información.
- Modo thinking: no disponible en la información.
- Requiere Trust Remote Code: el tokenizer y el renderizado de chat ejecutan código Python incluido en el repositorio.

## Casos de uso

- Servicio de agente de código en terminal: el modelo está pensado para ejecutarse con oMLX 0.8.5 o superior con MTP activado, gestionando sesiones de edición sobre repositorios pequeños con verificación token a token por parte del tronco.
- Aceleración de inferencia en Apple Silicon: sobre un M5 Pro con 64 GB el autor mide 60,5 tok/s de decodificación con la cabeza afinada frente a 60,3 con la original; útil cuando se busca reducir latencia en portátiles sin GPU dedicada.
- Despliegue en llama.cpp con GGUF: el mismo autor publica un GGUF de la cabeza afinada que decodifica entre un 19 % y un 27 % más rápido, adecuado para entornos de inferencia en CPU o Metal.
- Investigación sobre decodificación especulativa: sirve como caso de estudio reproducible de cómo afinar una cabeza MTP aislada con datos del propio modelo y un término KL de anclaje.
- Evaluación de pipelines de agente: el autor incluye un eval de 20 tareas de repositorio por 3 rondas, reutilizable para medir aceptación de borradores (step-2 y step-3) en flujos reales.
- Prototipado multimodal local: al heredar el pipeline image-text-to-text del tronco, puede emplearse para tareas que combinen capturas o diagramas con instrucciones de código, siempre que el entorno MLX lo soporte.

## Benchmarks y rendimiento

Datos publicados por el autor con oMLX 0.8.5 sobre Apple M5 Pro con 64 GB:

| Medición | Cabeza original | Cabeza afinada |
|---|---|---|
| Turnos de agente en held-out (30), tokens por ciclo de verificación | 2,07 | 2,51 |
| Turnos de agente en held-out (30), tok/s de decodificación | 60,3 | 60,5 |
| Eval de agente de código en vivo, 20 tareas x 3 rondas, tareas superadas | 58/60 | 56/60 |
| Eval en vivo, tokens por ciclo de verificación | 2,20 | 2,61 |
| Eval en vivo, aceptación de borrador step-2 / step-3 | 0,53 / 0,27 | 0,77 / 0,71 |
| Eval en vivo, tok/s de decodificación (media de 3 rondas) | 45,2 | 46,2 |

El autor señala que la cabeza afinada logra en torno a un 20 % más de tokens por ciclo de verificación, pero que en oMLX esto aún no se traduce en una mejora medible de velocidad de decodificación; en llama.cpp la misma cabeza decodifica entre un 19 % y un 27 % más rápido. La diferencia de dos tareas sobre 60 en el eval en vivo queda dentro de la variabilidad entre rondas del agente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 35,2 GB en cuantización 4 bits oQ4e; se requiere memoria unificada o VRAM suficiente para cargar esos pesos más el overhead de contexto y del servidor.
- GPU recomendadas: el autor valida sobre Apple M5 Pro con 64 GB de memoria unificada; el entrenamiento de la cabeza se hizo sobre una NVIDIA H200.
- Cabe en GPU de consumo: sí, en configuraciones con al menos 48 GB de memoria (por ejemplo, RTX 4090 de 24 GB no es suficiente para los 35,2 GB de pesos sin offloading; se necesitan GPUs de 48 GB o más, o memoria unificada de Apple de 64 GB).
- Opciones de despliegue: oMLX 0.8.5 o superior con `"mtp_enabled": true` y `"trust_remote_code": true`; llama.cpp mediante el GGUF del mismo autor; vLLM, TGI y Ollama no están confirmados en la información.
- Latencia y throughput: 60,5 tok/s de decodificación en held-out y 45,2 a 46,2 tok/s en eval en vivo sobre M5 Pro con 64 GB; la variabilidad entre rondas idénticas alcanza el 45 % (37 a 54 tok/s) en un portátil en uso normal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wolfiesch/Qwen4-35B-A3B-oQ4e-mtp-tuned | 56,8B totales, 3B activos | no disponible | Apache 2.0 | Hugging Face, MLX y GGUF | Cabeza MTP afinada para agente de código |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 56,8B totales, 3B activos | no disponible | Apache 2.0 | Hugging Face, MLX | Modelo base sin ajuste de cabeza MTP |
| Qwen4-35B-A3B (variante original) | 35B nominales, 3B activos | no disponible | Apache 2.0 | Hugging Face | Tronco de referencia de la familia |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- El ajuste solo modifica la cabeza MTP; cualquier limitación del tronco Qwen4-35B-A3B (sesgos, alucinaciones, cobertura idiomática) se hereda sin cambios.
- El entrenamiento se hizo con solo 207 secuencias de sesiones de agente de código en terminal, un dominio muy estrecho; la mejora de aceptación puede no generalizar a otros tipos de prompt.
- La ganancia de velocidad no es uniforme: en oMLX no se ha medido mejora de decodificación, y en llama.cpp se reporta entre un 19 % y un 27 %.
- Requiere Trust Remote Code, lo que implica ejecutar código Python del repositorio al cargar el modelo; conviene auditar el tokenizer y el renderizado de chat antes de usarlo en producción.
- El eval en vivo muestra dos tareas menos superadas con la cabeza afinada (56/60 frente a 58/60), aunque el autor lo atribuye a la variabilidad entre rondas.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo fuente y debe verificarse en el repositorio original.
- No se dispone de información sobre longitud de contexto, idiomas soportados ni sesgos específicos del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-oQ4e-mtp-tuned
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- GGUF de la misma cabeza: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-mtp-tuned-GGUF
- Repositorio de código, datos y writeup: https://github.com/wolfiesch/omp-lora
- Servidor oMLX: https://github.com/jundot/omlx
