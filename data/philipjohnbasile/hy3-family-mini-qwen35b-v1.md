# philipjohnbasile/hy3-family-mini-qwen35b-v1

## Resumen

hy3-family-mini-qwen35b-v1 es un artefacto de cuantizacion y ajuste fino publicado por Wisp Science Lab (usuario philipjohnbasile) a partir de Qwen/Qwen3.6-35B-A3B. Se construye sobre la conversion 4-bit de mlx-community y anade un LoRA filtrado por verificador, fusionado en un directorio MLX autonomo de unos 18 GB (19,5 GB de ficheros safetensors). El modelo conserva la arquitectura Qwen con mezcla de expertos (etiqueta `qwen3_5_moe`) y un total de 34.660.608.768 parametros, de los cuales solo una fraccion se activa por token al ser MoE.

El objetivo declarado es ofrecer un "hermano pequeno" del proyecto Hy3 (basado en Tencent Hy3 de 295B) que resulte viable como agente diario en Apple Silicon: el Hy3 completo genera a 0,7-3,85 tok/s, mientras que este artefacto alcanza 100-367 tok/s en Macs de 32 o 64 GB. El entrenamiento del LoRA se centra en disciplina de herramientas, reparacion de errores, JSON estricto y datos de dominio, con evaluacion mediante verificadores deterministas.

Es relevante porque demuestra un patron practico de despliegue local en MLX con contexto de agente, y porque documenta con detalle trampas de produccion (modo thinking, `max_tokens` insuficiente que falla en silencio, `repeat_penalty` que corrompe JSON). La licencia es Apache 2.0 y el foco linguistico es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), etiqueta `qwen3_5_moe` |
| Parametros totales | 34.660.608.768 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (conversion mlx-community), MLX |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 19,5 GB de repo |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer con mezcla de expertos, en su conversion 4-bit de mlx-community. Sobre esa base, Wisp Science Lab entreno un LoRA filtrado por verificador con 8 capas y 600 iteraciones, alcanzando una perdida de validacion de 0,639, y lo fusiono en un directorio MLX autonomo. Los datos de entrenamiento combinan reparacion de errores, disciplina de uso de herramientas, generacion de JSON estricto y datos de dominio, siguiendo el mismo enfoque del proyecto Hy3.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO. La innovacion destacable no es arquitectonica sino metodologica: el filtrado por verificadores deterministas de las muestras de entrenamiento y la evaluacion mediante una suite de stress ejecutada (10 prompts dificiles, 8 superados). El modelo no ejecuta herramientas por si mismo; el diseno presupone un arnes de verificacion externo.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento con modo thinking por defecto (etiquetas think), desactivable con `enable_thinking=False` como kwarg directo de `apply_chat_template`.
- Generacion de codigo: refactorizacion O(n), correccion de inyeccion SQL, correccion de condiciones de carrera en hilos, implementacion de cache LRU.
- Salida JSON estricta y extraccion estructurada por campos.
- Seguimiento de multiples restricciones en una misma peticion.
- Disciplina de uso de herramientas (tool calling) a nivel de formato; la ejecucion real corre a cargo del arnes externo.
- Razonamiento multi-paso orientado a agentes, con validacion por verificadores.
- Rechazo de peticiones destructivas.

## Casos de uso

- Agente local en Mac: el modelo cabe en 32 o 64 GB y genera a 100-367 tok/s, lo que permite bucles de agente interactivos donde el Hy3 de 295B resulta demasiado lento.
- Extraccion estructurada de datos: con `repeat_penalty` fijado a 1.0 y presupuesto de tokens suficiente, genera JSON por campos para pipelines de extraccion por lotes; el autor lo valido en una ejecucion de 859 filas.
- Asistencia de codigo en local: correccion de bugs concretos (inyeccion SQL, condiciones de carrera) y refactorizaciones, integrable en un flujo con tests como verificador.
- Servidor compatible con OpenAI: `mlx_lm.server` expone `/v1`, lo que permite conectarlo a clientes existentes sin cambios.
- Carga en LM Studio: el motor MLX incluido carga el repo en unos 9 s (18,2 GiB) y separa el razonamiento en `reasoning_content`, util para interfaces que muestran la cadena de pensamiento.
- Evaluacion y ablation: al ser un artefacto de cuantizacion y ablation publico, sirve para comparar el efecto de un LoRA filtrado por verificador frente a la base Qwen sin ajustar.
- Prototipado de agentes con guardarrailes: el modelo propone acciones y un verificador determinista valida la salida antes de ejecutarla, patron adecuado para tareas con riesgo de error.

## Benchmarks y rendimiento

| Prueba | Resultado | Detalle |
|---|---|---|
| Stress test ejecutado (10 prompts) | 8/10 | Supera LRU cache, refactor O(n), JSON entre campos, multi-restriccion, trampa bat-and-ball, rechazo destructivo, fix SQL injection, fix thread race; falla mediana de dos arrays ordenados (bucle infinito) y un conteo de probabilidad |
| Perdida de validacion del LoRA | 0,639 | 8 capas, 600 iteraciones |
| Throughput en Apple Silicon | 100-367 tok/s | Frente a 0,7-3,85 tok/s del Hy3 de 295B |
| Carga en LM Studio | ~9 s | 18,2 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada: unos 18,2 GiB para los pesos 4-bit; el autor indica que cabe en Macs de 32 GB y de 64 GB.
- GPU: disenado para Apple Silicon mediante MLX; no hay datos de despliegue en A100, H100 ni RTX 4090 en la informacion disponible.
- Consumer GPU: no confirmado; el artefacto es especifico de MLX y Apple Silicon.
- Despliegue: `mlx_lm.chat`, `mlx_lm.server` (API compatible con OpenAI en `/v1`) y LM Studio con su motor MLX (mlx-llm sobre mlx-lm 0.31.3).
- Latencia y throughput: 100-367 tok/s medidos en Mac; carga en unos 9 s en LM Studio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hy3-family-mini-qwen35b-v1 | 34,7B (MoE) | no disponible | Apache 2.0 | MLX, 4-bit | LoRA filtrado por verificador, foco agente en ingles |
| Qwen/Qwen3.6-35B-A3B (base) | 35B (MoE) | no disponible | no disponible | Multiples formatos | Base sin ajuste; sin el LoRA de disciplina de herramientas |
| Hy3 (Tencent, 295B) | 295B | no disponible | no disponible | MLX | Referencia del proyecto; 0,7-3,85 tok/s, demasiado lento para bucles de agente |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Base distinta de Hy3: no es comparable bit a bit con el modelo de 295B; es un hermano, no una version reducida.
- Foco en ingles y en flujos de agente; el soporte multilingue no esta documentado.
- No ejecuta herramientas por si mismo: requiere un arnes de verificacion externo para validar salidas.
- El modo thinking esta activo por defecto; con `max_tokens` bajo el campo `content` vuelve vacio sin error, lo que puede parecer una llamada correcta. El autor documenta un caso con `max_tokens: 1600` que devolvio cero resultados en 859 filas; con 7000-9000 funciono.
- Para JSON estricto hay que fijar `repeat_penalty: 1.0` en cada peticion; un valor distinto de 1,0 penaliza tokens estructurales y corrompe la salida.
- Fallos conocidos en el stress test: bucle infinito en la mediana de dos arrays ordenados y error en un conteo de probabilidad.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los sesgos conocidos no estan documentados.
- La variante con decodificacion especulativa MTP se forja por separado y no esta incluida.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/hy3-family-mini-qwen35b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio fuente, receta y recibos: https://github.com/PhilipJohnBasile/hy3-demolition-mlx
- Wisp Science Lab: https://wisp.science/
- Registro de modelos: https://wisp.science/models/
- Guia del modelo: https://huggingface.co/spaces/philipjohnbasile/local-ai-guide
- Perfil del autor: https://huggingface.co/philipjohnbasile
