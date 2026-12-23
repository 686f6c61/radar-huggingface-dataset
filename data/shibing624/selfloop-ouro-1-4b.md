# shibing624/SelfLoop-Ouro-1.4B

## Resumen

SelfLoop-Ouro-1.4B es un modelo de razonamiento de tipo "looped language model" con profundidad recurrente, desarrollado por shibing624 a partir de ByteDance/Ouro-1.4B-Thinking. Se ha post-entrenado mediante SelfLoop-RL (Short-GRPO combinado con Depth-Cross Self-Distillation) sobre problemas matematicos, con el objetivo de mejorar la precision y reducir la longitud de las cadenas de razonamiento sin aumentar el numero de parametros. La arquitectura mantiene 24 capas y 1.434 millones de parametros totales, con 4 pasos de recurrencia latente (`total_ut_steps = 4`).

Su relevancia actual reside en que demuestra que una estrategia de destilacion entre profundidades (profesor con 8 pasos, estudiante con 4) guiada por RL permite obtener mejoras medibles sobre el modelo base: +4,40 puntos porcentuales en MATH-500 con un 24,2 % menos de tokens generados, y mejoras en codigo fuera de dominio (HumanEval + MBPP+) pese a entrenarse solo con matematicas. El modelo se publica bajo licencia Apache-2.0, con pesos en safetensors y soporte en `transformers` mediante `trust_remote_code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped language model, `total_ut_steps = 4`, 24 capas) |
| Parametros totales | 1.434.652.673 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (la model card no especifica idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 2,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de ByteDance/Ouro-1.4B-Thinking, un transformer de 24 capas con recursividad latente por profundidad: el mismo bloque se aplica repetidamente hasta completar el numero de pasos (`total_ut_steps = 4`). Sobre esta base se aplica el algoritmo SelfLoop-RL en su variante "DCSD+RL v3" (paso 30), que combina dos componentes: un GRPO con modelado de longitud no saturado (incremento lineal de penalizacion con `target_think_tokens = 400`, `len_ramp_tokens = 2000`, `len_alpha = 0.25`, `len_beta = 0.45`) y normalizacion de ventajas con desviacion estandar de grupo; y una destilacion entre profundidades (Depth-Cross Self-Distillation) en la que un profesor con `T_teacher = 8` pasos supervisa al estudiante con `T_student = 4` mediante KL forward token a token acotada al rango `[0, 10.0]` y peso `distill_weight = 0.05`.

El entrenamiento emplea 6.000 problemas matematicos (4.200 de MATH train y 1.800 de DAPO-Math-17k, sin solapamiento de prefijos con el conjunto `eval_240`). Hiperparametros relevantes: `lr = 4e-6`, `beta_kl = 0.001`, `prompts_per_step = 16`, `group_size = 8` y `max_new_tokens = 3072`. La innovacion tecnica principal es precisamente esa combinacion de RL con destilacion entre profundidades, que permite reducir el coste de calculo inherente a los modelos recurrente sin degradar el rendimiento; el propio autor reporta que la precision depende causalmente de la profundidad entrenada (T=4), con picos de rendimiento que caen al usar T=1, 2 o 8.

## Capacidades

- Generacion de texto y razonamiento paso a paso (modo pensamiento, con etiquetas think en la salida).
- Resolucion de problemas matematicos de competicion y de aritmetica escolar (MATH-500, GSM8K, `eval_240`).
- Generacion de codigo generalizable fuera de dominio (HumanEval, MBPP+) sin entrenamiento especifico en codigo.
- Auto-reflexion y recurrencia latente controlable mediante el numero de pasos de profundidad (`T`).
- Chat conversacional: la model card incluye `apply_chat_template` y uso con el formato de mensajes de `transformers`.
- No se documenta soporte de tool calling, function calling, uso de agentes, vision, audio ni capacidades multilingues especificas.

## Casos de uso

- Evaluacion de modelos de razonamiento en entornos academicos: permite medir directamente el efecto de reducir pasos de recurrencia (T=2, 4, 8) sobre el mismo checkpoint, util para estudiar el trade-off entre profundidad y precision.
- Generacion de soluciones matematicas con cadenas cortas: el modelo esta optimizado para responder con un 24 % menos de tokens en MATH-500 y un 34 % menos en GSM8K, lo que reduce coste de inferencia en pipelines de tutoring o correccion automatica.
- Motores de razonamiento en entornos con presupuesto reducido: con 1,4B de parametros encaja en GPU de consumo, adecuado para inferencia on-device o en entornos con recursos limitados que aun necesitan resolver problemas matematicos complejos.
- Generacion de codigo como capacidad secundaria: los resultados zero-shot en HumanEval y MBPP+ permiten usarlo como asistente ligero de codigo en escenarios donde no hay modelos especificos disponibles.
- Linea base para investigacion en RL y destilacion entre profundidades: el codigo de `selfloop-rl` y el script `eval_math_vllm.py` permiten replicar el post-entrenamiento sobre otros modelos base (la familia incluye variantes sobre 2,6B y Qwen4-35B-A3B).
- Integracion en pipelines de evaluacion batch con vLLM: el autor proporciona un script especifico (`eval_math_vllm.py`) con parametros `--mode standard --ut_steps 4 --max_new_tokens 4096` para evaluacion masiva.
- Prototipado de asistentes conversacionales de matematicas en `transformers` mediante `apply_chat_template`, con `torch_dtype="bfloat16"` y `device_map="auto"`.

## Benchmarks y rendimiento

Resultados reportados por el autor con decodedo greedy (`temperature = 0.0`, `max_new_tokens = 4096`). La notacion `@ N` indica el numero medio de tokens generados.

| Modelo | MATH-500 (n=500) | GSM8K (n=1319) | eval_240 (n=240) | eval_240 avg@4 / pass@4 | Code OOD (n=542, HE / MBPP+) |
|---|---|---|---|---|---|
| Ouro-1.4B-Thinking (T=4 base) | 82,00 % @ 2.091 | 91,13 % @ 857 | 70,83 % @ 2.209 | 71,67 % / 78,75 % | 72,88 % @ 1.785 (82,3 % / 68,8 %) |
| Qwen3-1.7B (control RL v3 s30) | 81,20 % @ 2.502 | 88,70 % @ 1.366 | 69,58 % @ 2.517 | 68,75 % / 74,17 % | 67,34 % @ 1.744 (74,4 % / 64,3 %) |
| Qwen3-4B (Thinking base) | 79,60 % @ 3.106 | 92,49 % @ 1.950 | 69,17 % @ 2.946 | 68,96 % / 76,67 % | 70,48 % @ 2.165 (no disponible) |
| SelfLoop-Ouro-1.4B (DCSD+RL v3 s30) | 86,40 % @ 1.585 | 91,89 % @ 568 | 73,33 % @ 1.797 | 72,71 % / 81,25 % | 74,91 % @ 1.446 (82,9 % / 71,4 %) |

Dependencia causal de la profundidad en `eval_240` con T = 1/2/3/4/6/8: 30,42 % → 63,33 % → 70,42 % → 73,33 % → 72,92 % → 71,67 %, lo que confirma que el maximo de rendimiento se alcanza en T=4, la profundidad usada en entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en los pesos originales (1.434 millones de parametros, safetensors de 2,9 GB): aproximadamente 3 GB en bfloat16; alrededor de 1,5-2 GB con cuantizacion de 8 bits y menos de 1 GB en 4 bits (estimacion tipo, no verificada en la model card).
- Cabe en GPU de consumo como RTX 4090, RTX 3090, RTX 4080 o incluso tarjetas con 8 GB de VRAM en cuantizacion de 4 bits.
- Para GPU de datacenter no es necesario un A100 o H100; cualquier GPU con >= 4 GB de memoria es suficiente en bfloat16.
- Despliegue: la model card muestra uso con `transformers` (`trust_remote_code=True`, `torch_dtype="bfloat16"`, `device_map="auto"`) y evaluacion batch con vLLM a traves del script `scripts/eval_math_vllm.py` de `selfloop-rl`. No se documentan instrucciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SelfLoop-Ouro-1.4B | 1,43 B (recurrente, T=4) | no disponible | 86,40 % | 91,89 % | Apache-2.0 | Hugging Face, transformers + vLLM |
| ByteDance/Ouro-1.4B-Thinking | 1,43 B (recurrente, T=4) | no disponible | 82,00 % | 91,13 % | Apache-2.0 (segun artefacto derivado) | Hugging Face |
| Qwen3-1.7B | 1,7 B | no disponible | 81,20 % | 88,70 % | Apache-2.0 (no confirmado en esta ficha) | Hugging Face |
| Qwen3-4B | 4 B | no disponible | 79,60 % | 92,49 % | Apache-2.0 (no confirmado en esta ficha) | Hugging Face |

SelfLoop-Ouro-1.4B supera en MATH-500, `eval_240` y code OOD a los tres comparadores, mientras que Qwen3-4B mantiene la mejor precision en GSM8K (92,49 % frente a 91,89 %) aunque con una longitud media de salida casi cuatro veces mayor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; la model card no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no se aportan metricas de fidelidad; como modelo de razonamiento que genera cadenas largas, existe riesgo de razonamiento plausible pero incorrecto, especialmente fuera de los dominios de entrenamiento (matematicas).
- La mejora solo se mantiene en profundidad T=4: segun los datos del autor, al cambiar a T=8 el rendimiento en `eval_240` baja de 73,33 % a 71,67 %, y con T=1 cae al 30,42 %. Es imprescindible respetar`total_ut_steps = 4` en produccion.
- Contexto no especificado: la ficha no documenta la longitud maxima de contexto, lo que obliga a verificarla en la configuracion antes de desplegar.
- Idiomas no disponibles: la model card no declara idiomas soportados ni ha sido evaluada en castellano.
- Requiere `trust_remote_code=True`: la arquitectura es de codigo personalizado, lo que implica revisar el codigo remoto antes de ejecutarlo en entornos de produccion.
- Licencia Apache-2.0: permite uso comercial y modificaciones, pero se debe mantener el aviso de licencia y el reconocimiento de los autores; la model card no aclara si aplican restricciones adicionales procedentes del modelo base.
- Entrenado exclusivamente con problemas matematicos (6.000 ejemplos): su comportamiento en tareas generales de conversacion o razonamiento no matematico no ha sido evaluado.
- Repo con solo 200 descargas y 2 "likes" en el momento de la consulta: ecosistema pequeno, dependencia del mantenimiento de un unico autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shibing624/SelfLoop-Ouro-1.4B
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Paper (arXiv): https://arxiv.org/abs/2612.28220
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.28220
- Repositorio GitHub: https://github.com/shibing624/selfloop-rl
- Documentacion: https://shibing624.github.io/selfloop-rl
- Paper en PDF: https://github.com/shibing624/selfloop-rl/blob/main/docs/selfloop-rl.pdf
- Variante 2,6B: https://huggingface.co/shibing624/SelfLoop-Ouro-2.6B
- Variante Qwen4-35B-A3B: https://huggingface.co/shibing624/SelfLoop-Qwen4-35B-A3B
