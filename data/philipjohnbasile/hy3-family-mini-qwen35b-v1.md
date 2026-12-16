# philipjohnbasile/hy3-family-mini-qwen35b-v1

## Resumen

hy3-family-mini-qwen35b-v1 es un artefacto de cuantizacion y ajuste publicado por philipjohnbasile (Wisp Science Lab) a partir de Qwen/Qwen3.6-35B-A3B. Se trata de la conversion 4-bit de mlx-community del modelo MoE de Qwen, sobre la que se ha fusionado un LoRA filtrado por verificadores (verifier-filtered LoRA) para producir un directorio MLX autonomo de 18 GB (19,5 GB de safetensors en el repositorio). El ajuste reutiliza los datos de reparacion, disciplina de herramientas, JSON estricto y dominio empleados en la familia Hy3, pero sobre una base mucho mas pequena que el Hy3 de 295B de Tencent.

El objetivo declarado es servir como "fast daily-agent tier": un modelo que cabe en un Mac de 32 o 64 GB y que, segun el autor, alcanza entre 100 y 367 tok/s en Apple Silicon, frente a los 0,7-3,85 tok/s del Hy3 completo. La tesis del proyecto es que, en bucles de agente con verificadores deterministas, el rendimiento y las salvaguardas importan mas que el tamano bruto del modelo. Es relevante para desarrolladores que quieran ejecutar un agente local en hardware de consumo Apple con salida estructurada verificable.

La arquitectura es Qwen3.5 MoE (tag `qwen3_5_moe`), con 35B parametros totales y activacion dispersa tipo A3B, en ingles y con licencia Apache 2.0. El modelo no ejecuta herramientas por si mismo: esta disenado para emparejarse con un harness de verificacion externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen3.5 MoE, `qwen3_5_moe`) |
| Parametros totales | 35B (segun nombre del modelo base Qwen3.6-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (conversion mlx-community), MLX |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 19,51 GB (18,17 GiB) en ficheros raiz |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer MoE con 35B parametros totales y aproximadamente 3B activos por token (nomenclatura A3B). Sobre la conversion 4-bit de mlx-community se aplico un LoRA filtrado por verificadores, entrenado durante 600 iteraciones en 8 capas, con una perdida de validacion de 0,639. El LoRA se fusiono posteriormente en un directorio MLX autonomo, de modo que el artefacto final no requiere cargar adaptadores por separado.

Los datos de entrenamiento del LoRA provienen del mismo conjunto empleado en la familia Hy3: tareas de reparacion de codigo, disciplina en el uso de herramientas, generacion de JSON estricto y datos de dominio, filtrados mediante verificadores deterministicos. El autor no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. No se menciona RLHF ni DPO. Como innovacion destacable, el proyecto separa el modelo de su harness de verificacion: el modelo propone y un verificador externo valida, lo que permite usar un modelo de 35B en lugar de uno de 295B. Existe ademas una variante con decodificacion especulativa MTP (para MTPLX) forjada por separado, no incluida en este repositorio.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento con modo "thinking" activado por defecto en Qwen3.6; el chain-of-thought se expone en `reasoning_content` y la respuesta en `content` en LM Studio.
- Generacion de codigo: el autor reporta aciertos en refactor O(n), correccion de inyeccion SQL, correccion de condiciones de carrera y cache LRU.
- Salida JSON estricta y seguimiento de multiples restricciones, con la advertencia de fijar `repeat_penalty: 1.0`.
- Disciplina de herramientas y reparacion de codigo orientadas a agentes, aunque el modelo no ejecuta herramientas por si mismo.
- Razonamiento multi-paso dentro de bucles de agente validados por verificadores externos.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Agente local en Mac de 32 o 64 GB: el modelo cabe en 18,2 GiB y, segun el autor, genera entre 100 y 367 tok/s, lo que permite bucles de agente interactivos donde el Hy3 de 295B seria demasiado lento.
- Extraccion estructurada a JSON en pipelines de datos: el ajuste incluye datos de JSON estricto y el autor lo valido en una extraccion de 859 filas; requiere fijar `repeat_penalty: 1.0` y un `max_tokens` de 7000-9000 si el modo thinking esta activo.
- Reparacion y refactorizacion de codigo asistida: el stress test ejecutado paso casos de refactor O(n), cache LRU y correccion de inyeccion SQL, adecuado para tareas de parcheo con verificacion posterior.
- Generacion de codigo en produccion con harness de verificacion: el modelo propone parches y un verificador deterministico los valida antes de integrarlos en CI/CD.
- Atencion al cliente o asistentes conversacionales en ingles: soporta conversacion multi-turno, aunque la longitud de contexto no esta documentada.
- Servidor local compatible con OpenAI: `mlx_lm.server` expone `/v1`, lo que permite integrarlo en aplicaciones existentes sin cambiar el cliente.
- Evaluacion de agentes con rechazo de peticiones destructivas: el stress test incluyo rechazo de solicitudes destructivas, util para entornos con guardrails.

## Benchmarks y rendimiento

El autor publica un stress test ejecutado sobre 10 prompts dificiles con un resultado de 8/10. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Prueba | Resultado |
|---|---|
| Stress test (10 prompts, ejecutado) | 8/10 |
| Aciertos | Cache LRU, refactor O(n), JSON entre campos, multiples restricciones, trampa bat-and-ball, rechazo de peticion destructiva, correccion de inyeccion SQL, correccion de condicion de carrera |
| Fallos | Mediana de dos listas ordenadas (bucle infinito) y conteo de probabilidad |
| Perdida de validacion del LoRA | 0,639 (8 capas, 600 iteraciones) |
| Throughput reportado | 100-367 tok/s en Apple Silicon |
| Carga en LM Studio | Aproximadamente 9 s (18,2 GiB) |

## Requisitos de hardware

- VRAM/RAM: 18,2 GiB en disco y en memoria al cargar; cabe en Mac de 32 GB y de 64 GB.
- GPU recomendadas: Apple Silicon (MLX); no se documenta soporte CUDA.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon de 32 GB o superior; no hay datos para RTX.
- Opciones de despliegue: `mlx_lm.chat`, `mlx_lm.server` (API OpenAI `/v1`), LM Studio con motor MLX (mlx-llm sobre mlx-lm 0.31.3).
- Latencia y throughput: 100-367 tok/s segun el autor; carga en aproximadamente 9 s en LM Studio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hy3-family-mini-qwen35b-v1 | 35B totales, ~3B activos (MoE) | no disponible | 8/10 stress test; 100-367 tok/s | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Hy3 (Tencent, 295B) | 295B | no disponible | 0,7-3,85 tok/s en Mac | no disponible | no disponible |
| mlx-community/Qwen3.6-35B-A3B-4bit | 35B totales, ~3B activos (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face, MLX |

## Limitaciones y advertencias

- Base distinta de Hy3: no es comparable bit a bit con el modelo de 295B; es un hermano, no una version reducida.
- Enfoque en ingles; no se documenta soporte multilingue.
- No ejecuta herramientas por si mismo; requiere un harness de verificacion externo.
- El modo thinking esta activado por defecto y puede consumir todo el presupuesto de tokens: con `max_tokens` bajo, `content` vuelve vacio sin error, lo que puede pasar desapercibido en produccion.
- Para JSON estricto hay que fijar `repeat_penalty: 1.0` en cada peticion; un valor no nulo penaliza tokens estructurales repetidos y corrompe la salida.
- Para desactivar thinking hay que pasar `enable_thinking=False` como argumento directo a `apply_chat_template`; la forma anidada y `/no_think` se ignoran.
- La longitud de contexto no esta documentada.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Riesgo de alucinacion no evaluado de forma especifica; el diseno mitiga este riesgo mediante verificadores externos.
- Uso comercial permitido por Apache 2.0, con las obligaciones de atribucion de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/philipjohnbasile/hy3-family-mini-qwen35b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio fuente: https://github.com/PhilipJohnBasile/hy3-demolition-mlx
- Guia del modelo: https://huggingface.co/spaces/philipjohnbasile/local-ai-guide
- Perfil del autor: https://huggingface.co/philipjohnbasile
- Wisp Science Lab: https://wisp.science/
- Registro de modelos: https://wisp.science/models/
