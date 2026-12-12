# sandeep123/grpo-qwen3-4b-nonthinking-likelihood-2048-20260918

## Resumen

El modelo `sandeep123/grpo-qwen3-4b-nonthinking-likelihood-2048-20260918` es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Lo desarrolla el usuario sandeep123 y forma parte de una línea de experimentos centrados en el ajuste por refuerzo para tareas de matematicas, con una variante concreta de la funcion de recompensa que incorpora una penalizacion por verosimilitud de la respuesta correcta (coeficiente 0,25). El adaptador esta disenado explicitamente para operar en modo no thinking, es decir, con `enable_thinking=False` en la plantilla de chat.

El interes del modelo es metodologico: no se presenta como un modelo de produccion, sino como un artefacto de investigacion que documenta con gran detalle la receta de entrenamiento (objetivo, normalizacion, schedule de learning rate, coeficiente KL, tamanos de grupo de rollouts y procedencia del codigo). Se publican todos los checkpoints intermedios, incluido el adaptador inicial sin entrenar (update cero), lo que permite reproducir y auditar la evolucion del entrenamiento.

El modelo base Qwen3-4B-Instruct-2507 aporta la arquitectura y el conocimiento general; el adaptador anade un ajuste especifico para resolver problemas matematicos con respuestas directas, sin cadenas de razonamiento extendidas. El repositorio ocupa 22 GB e incluye multiples carpetas `checkpoint-NNNNNN` con pesos PEFT en safetensors, configuracion, tokenizer, metadatos y manifiestos SHA256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parametros totales | 4B en el modelo base; el adaptador LoRA anade un numero reducido de parametros (no disponible el conteo exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (limite de prompt + respuesta durante el entrenamiento); el contexto nativo del base no se especifica en la informacion disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del base y del runtime) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA), mas tokenizer y chat template por checkpoint |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. La LoRA usa rango 16, alpha 32, dropout 0, sin bias, y se aplica a los modulos de proyeccion q/k/v/o y gate/up/down. El entrenamiento parte de un adaptador nuevo inicializado desde cero, no de una continuacion de ejecuciones anteriores. Se planificaron 4 epocas sobre un split de 2.048 preguntas matematicas, con batch global de 64 prompts y 8 rollouts por prompt (512 respuestas por update), lo que da 32 updates por epoca y 128 updates planificados. La semilla es 42 y el contexto prompt+respuesta se limita a 8.192 tokens.

La receta GRPO incorpora una recompensa binaria por respuesta correcta modulada por el rango de verosimilitud: `r'_i = r_correct_i * (1 - coefficient * rank_i / G)`, con coeficiente 0,25 y verosimilitud calculada como media detachada del log-prob de comportamiento sobre los tokens realmente generados. El rango se obtiene con `argsort` ascendente sobre las G respuestas del mismo prompt. La estandarizacion de grupo usa desviacion tipica muestral mas 1e-6, y la normalizacion PPO y KL se hace sobre el total global de tokens generados. El learning rate pico es 2e-5 con 10 updates de warmup lineal (de 2e-6 a 2e-5) seguido de tasa constante. Se aplica un coeficiente KL de 0,01 con el estimador k3 original de GRPO, sin correccion de importance ratio, penalizando la deriva respecto a la politica base congelada. La credito de diversidad STRIDE esta inactivo y no se usa recompensa de formato. El codigo de referencia procede del repositorio `AndreHe02/rewarding-unlikely-release` en el commit `ca1cff05ebdf2cfe9737fd416897da838a93e11a`.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos con respuesta directa, sin cadena de razonamiento extendida (modo no thinking forzado).
- Razonamiento de un solo paso orientado a resultados finales correctos; el autor advierte que una respuesta final correcta no verifica cada paso intermedio.
- Soporte de chat multi-turno mediante la plantilla de chat del base Qwen3, invocada con `enable_thinking=False`.
- Capacidades generales heredadas del base Qwen3-4B-Instruct-2507 (no documentadas de forma especifica en esta ficha).
- No se documenta soporte de tool calling, function calling ni comportamiento agentico especifico en la informacion disponible.
- No se documentan capacidades de vision ni audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en RL para matematicas: el adaptador sirve como punto de comparacion reproducible frente a otras variantes de recompensa (por ejemplo, ejecuciones STRIDE) sobre el mismo split de 2.048 preguntas y la misma receta base.
- Auditoria de recetas de entrenamiento: la publicacion de todos los checkpoints, incluido el update cero, permite estudiar la evolucion del adaptador paso a paso y verificar la implementacion del objetivo GRPO con penalizacion por verosimilitud.
- Evaluacion de estabilidad del entrenamiento: los metadatos por checkpoint (learning rate, KL, tamano de grupo, epoca, semilla y hash del dataset) facilitan analisis de sensibilidad y reproducibilidad.
- Generacion de respuestas matematicas directas: en escenarios donde se prefiere una respuesta final sin trazas de razonamiento largas, el modo no thinking reduce tokens de salida y latencia.
- Fine-tuning posterior: al ser un adaptador PEFT portable, puede reinicializarse un optimizador y continuar el entrenamiento sobre nuevos datos con `is_trainable=True`.
- Despliegue experimental en pipelines de evaluacion: combinado con el base Qwen3-4B, permite comparar el efecto del ajuste GRPO frente al modelo sin adaptar en tareas de matemeticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se realiza ninguna afirmacion de evaluacion ni de superioridad.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en bfloat16 requiere aproximadamente 8-9 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 4 bits puede situarse en torno a 3-4 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: A100, H100 o L40S para bfloat16 sin cuantizar; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para el base en bfloat16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 12-24 GB segun cuantizacion y longitud de contexto.
- Opciones de despliegue: transformers + peft (carga del adaptador sobre el base), vLLM y TGI para servir el base fusionado con el adaptador, llama.cpp/Ollama si se convierte a GGUF (no se proporcionan artefactos GGUF en el repositorio).
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 22 GB por incluir todos los checkpoints; para inferencia basta con descargar una carpeta `checkpoint-NNNNNN` concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grpo-qwen3-4b-nonthinking-likelihood-2048 (este) | 4B + LoRA | 8.192 tokens (entrenamiento) | Adaptador PEFT/GRPO | no disponible | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en esta ficha | Modelo completo | no disponible en esta ficha | Hugging Face |
| Otras variantes STRIDE del mismo autor | 4B + LoRA | 8.192 tokens (entrenamiento) | Adaptador PEFT/GRPO | no disponible | Hugging Face (mencionadas en la model card) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el autor no reclama evaluacion ni superioridad; su eficacia no esta establecida por la existencia del repositorio.
- Verificacion parcial: una respuesta final correcta no garantiza que los pasos intermedios del razonamiento sean correctos.
- Modo no thinking obligatorio: el entrenamiento se realizo con `enable_thinking=False`; usarlo con la plantilla por defecto (que activa thinking en algunos modelos Qwen3) puede degradar el comportamiento esperado.
- KL sin correccion: el estimador k3 empleado no corrige el importance ratio y no garantiza un gradiente exacto de la KL inversa.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base Qwen3-4B-Instruct-2507 y la del adaptador antes de produccion.
- Idiomas no especificados: no hay garantias documentadas sobre calidad en castellano u otros idiomas distintos del usado en el entrenamiento.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos: no documentados en la informacion disponible.
- Contexto limitado a 8.192 tokens durante el entrenamiento; no se especifica el contexto nativo del base ni el comportamiento mas alla de ese limite.
- Tamano del repositorio (22 GB) por la retencion de todos los checkpoints; conviene fijar el commit SHA de la carpeta concreta para descargas reproducibles.

## Enlaces

- Hugging Face: https://huggingface.co/sandeep123/grpo-qwen3-4b-nonthinking-likelihood-2048-20260918
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507 (revision `cdbee75f17c01a7cc42f958dc650907174af0554`)
- Repositorio de codigo del autor de la receta: https://github.com/AndreHe02/rewarding-unlikely-release (commit `ca1cff05ebdf2cfe9737fd416897da838a93e11a`)
