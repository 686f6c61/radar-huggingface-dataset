# tak633b/qwen3.5-4b-memt

## Resumen

`tak633b/qwen3.5-4b-memt` es un adaptador LoRA y un sidecar de memoria sobre el modelo base Qwen/Qwen3.5-4B, portado a Apple Silicon mediante MLX en cuantizacion de 4 bits. El autor, tak633b, lo describe como un experimento reproducible que añade un modulo de memoria reescribible llamado MemT (275 millones de parametros conectados a las 8 capas de atencion completa del modelo base) junto con un mecanismo de "Reflective Sleep" de doble canal y un servidor HTTP compatible con la API de OpenAI.

El objetivo del proyecto es evaluar si un sidecar de memoria persistente y un bucle de profundidad recurrente (mid-layer loop) mejoran la capacidad del modelo de recordar y aplicar informacion de sesiones previas sin necesidad de incluirla en el contexto. El resultado principal es que el sidecar por si solo eleva la puntuacion de 45 a 246 sobre 350 preguntas en un benchmark de memoria congelado, y que el LoRA añadido sube hasta 271-277; sin embargo, el autor concluye que la ganancia proviene del LoRA y no del bucle, que no aporta mejora medible.

El repositorio es un registro de experimento con codigo, datos de entrenamiento y evaluacion, checkpoints y salidas, con un tamano total de 1,5 GB y licencia Apache 2.0. No esta pensado como un modelo listo para produccion, sino como material de investigacion sobre memoria externa y profundidad recurrente en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con sidecar MemT de 275M parametros en 8 capas de atencion completa, mas adaptador LoRA en capas 12-31 |
| Parametros totales | 4B en el modelo base; 275M adicionales en el sidecar MemT; LoRA de rango variable (hasta 64 en una de las variantes) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (repositorio de 1,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B en cuantizacion 4-bit para MLX y le añade un sidecar de memoria denominado MemT, con 275 millones de parametros conectados a las 8 capas de atencion completa del transformer. Sobre esa base se entrena un LoRA en las capas 12-31 siguiendo la receta de mid-layer loop de `jasontitus/dsv41-loop-eval`, que permite ejecutar el modelo con T=2 o T=3 pasadas en lugar de una sola. El sistema se completa con un mecanismo de "Reflective Sleep" de doble canal y un servidor HTTP compatible con OpenAI para Apple Silicon.

El entrenamiento incluye filas de retencion: un 25% de las filas son prompts de chat general y de tool calling entrenados con un termino KL hacia el modelo con T=1. Sin esas filas, el modelo con T=2 devolvia rechazos a preguntas generales y dejaba de invocar herramientas, segun el autor. El bucle se ejecuta en cada token de una peticion de memoria, incluidos el system prompt, los turnos previos y los cuerpos de las llamadas a herramientas. Los resultados de PyTorch (Modal H100) y MLX (MacBook Pro M5 Max) coinciden en 326-333 de las 350 cadenas de prediccion sobre el mismo checkpoint.

## Capacidades

- Generacion de texto y respuesta a preguntas en japones e ingles.
- Memoria externa reescribible mediante el sidecar MemT, pensada para recordar informacion de sesiones previas sin incluirla en el contexto.
- Tool calling y function calling, siempre que se incluyan las filas de retencion durante el entrenamiento.
- Razonamiento multi-paso mediante el bucle de profundidad recurrente (T=2, T=3), aunque el autor no confirma ganancia medible frente a una sola pasada.
- Modo de memoria con "Reflective Sleep" de doble canal.
- Servidor HTTP compatible con la API de OpenAI para despliegue local en Apple Silicon.
- Capacidad multilingue limitada a japones e ingles.

## Casos de uso

- Investigacion sobre memoria externa en LLMs: el repositorio incluye codigo, datos y checkpoints para reproducir el benchmark de 350 preguntas y comparar sidecar, LoRA y bucle en condiciones controladas.
- Evaluacion de profundidad recurrente: permite medir si T=2 o T=3 aportan mejora sobre T=1 con el mismo LoRA, util para validar recetas de mid-layer loop en modelos de 4B.
- Asistentes personales con memoria de sesion en Mac: el servidor compatible con OpenAI y la cuantizacion 4-bit MLX permiten ejecutar el modelo en local en Apple Silicon con un sidecar que persiste informacion entre conversaciones.
- Prototipos de agentes con tool calling: el modelo conserva la capacidad de invocar herramientas cuando se entrena con filas de retencion, lo que permite probar flujos de agente multi-paso en un entorno local.
- Analisis de fallos de memoria: las tablas de tipos de fallo (corrupcion de detalles de valor, item equivocado, rechazo pese a conocer el hecho) sirven para estudiar modos de error en sistemas de memoria externa.
- Docencia y experimentacion con LoRA y MLX: el repositorio documenta variantes de rango, pasos y tasas de aprendizaje, lo que lo convierte en material practico para entender el efecto de cada hiperparametro.
- Despliegue de bajo coste en portatiles Apple: al ser un adaptador sobre un modelo de 4B en 4-bit, cabe en equipos con memoria unificada moderada y no requiere GPU dedicada.

## Benchmarks y rendimiento

El autor publica un benchmark congelado de 350 preguntas construido con vocabulario y lecciones reservados (japones e ingles, cinco bancos, sesiones sinteticas), con decodificacion greedy y los mismos limites de scoring y tokens en todas las condiciones. Los totales son sobre 350 preguntas; las columnas por banco corresponden a las ejecuciones en M5.

| Condicion | PyTorch | MLX | spot_20 | dev_200 | freeform_40 | en_agg_50 | behavior_40 |
|---|---|---|---|---|---|---|---|
| Modelo base, sin memoria | 44 | 45 | 3 | 25 | 0 | 0 | 16 |
| Modelo base con la hoja de memoria en contexto (teacher) | 264 | 265 | 16 | 153 | 34 | 33 | 29 |
| Solo sidecar (v1b, T=1) | 245 | 246 | 13 | 147 | 28 | 38 | 20 |
| Loop T=2, loop3 (100 pasos) | 259 | 260 | 14 | 164 | 29 | 34 | 19 |
| Loop T=2, loop3b (300 pasos) | 272 | 271 | 14 | 169 | 31 | 37 | 20 |
| Loop T=2, loop4 (opciones v4, 100 pasos) | 269 | 270 | 14 | 165 | 30 | 37 | 24 |
| Loop T=2, loop4b (opciones v4, 300 pasos) | 277 | 276 | 15 | 169 | 30 | 41 | 21 |
| Loop T=3, loop4b | no disponible | 274 | 15 | 168 | 29 | 42 | 20 |
| Control T=1, loop2ctl (300 pasos) | 274 | 271 | 13 | 170 | 29 | 34 | 25 |
| Control T=1, loop5ctl (600 pasos) | 272 | 273 | 14 | 166 | 30 | 40 | 23 |
| Control T=1, loop6ctl (pesos de loop2ctl, 300 pasos mas con nuevo schedule) | 276 | 277 | 14 | 167 | 31 | 40 | 25 |
| Control T=1, loop8ctl (LoRA rango 64, 300 pasos) | 275 | 275 | 14 | 169 | 32 | 37 | 23 |
| Control T=1, loop9ctl (coda LoRA en 8 capas, 300 pasos) | 274 | 274 | 13 | 171 | 30 | 38 | 22 |
| Control T=1, loop7ctl (tasa de aprendizaje LoRA 1e-4, 300 pasos) | 254 | 256 | 12 | 155 | 29 | 37 | 23 |

Tipos de fallo en MLX, excluyendo las 32 preguntas de abstencion:

| Condicion | Detalles de valor corruptos | Item distinto | Rechazo pese a conocer el hecho | Otros | Fallos en behavior_40 |
|---|---|---|---|---|---|
| Solo sidecar (v1b) | 32 | 12 | 7 | 30 | 20 |
| Loop T=2, loop3 (100 pasos) | 24 | 8 | 12 | 19 | 21 |
| Loop T=2, loop3b (300 pasos) | 27 | 8 | 3 | 20 | 20 |
| Loop T=2, loop4 (100 pasos) | 26 | 9 | 2 | 22 | 16 |
| Loop T=2, loop4b (300 pasos) | 22 | 9 | 2 | 21 | 19 |
| Control T=1, loop2ctl (300 pasos) | 24 | 12 | 4 | 22 | 15 |
| Control T=1, loop5ctl (600 pasos) | 27 | 11 | 1 | 19 | 17 |
| Control T=1, loop6ctl | 30 | 9 | 1 | 15 | 15 |
| Control T=1, loop8ctl (rango 64) | 26 | 10 | 1 | 18 | 17 |
| Control T=1, loop9ctl (coda LoRA en 8 capas) | 24 | 13 | 3 | 16 | 18 |
| Control T=1, loop7ctl (tasa 1e-4) | 34 | 15 | 0 | 22 | 17 |

Conclusiones del autor: el bucle no añade ganancia medible sobre el LoRA (T=2 llega a 276-277 y los controles T=1 a 271-277, diferencia de entre -1 y +5 preguntas sobre 350); la NLL concuerda (+0.160 nat con loop4b frente a +0.140 a +0.155 nat en los controles); el modulo de entrada no supera 0.007 nat, por lo que no se cumplio la regla de parada pre-registrada de 0.01 nat en 100 pasos; ejecutar los pesos de control con T=2 o T=3 sin entrenar produce la misma cadena de salida que T=1 en las 350 preguntas; T=3 queda 2 preguntas por debajo de T=2; y una tasa de aprendizaje de 1e-4 es inestable (254-256).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 4B en cuantizacion 4-bit MLX y el repositorio ocupa 1,5 GB.
- GPU recomendadas: Apple Silicon con memoria unificada; las mediciones se hicieron en MacBook Pro M5 Max y MacBook Air, y en PyTorch sobre Modal H100.
- Cabe en GPU consumer: si, en equipos Apple Silicon; no se indican requisitos para GPU NVIDIA consumer.
- Opciones de despliegue: MLX y servidor HTTP compatible con OpenAI incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el benchmark de memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tak633b/qwen3.5-4b-memt | 4B + 275M sidecar + LoRA | no disponible | 246 (solo sidecar) a 276-277 (con LoRA) sobre 350 | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 44-45 sobre 350 sin memoria; 264-265 con la hoja en contexto | no disponible | Hugging Face |
| tak633b/inkling2-mini-memt | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo base y al proyecto original del que este es un port, ya que no se han proporcionado datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- El propio autor lo declara un registro de experimento, no un modelo listo para produccion.
- El bucle de profundidad recurrente no demostro ganancia medible sobre el LoRA; ejecutarlo sin entrenamiento solo añade coste de tiempo.
- Sin filas de retencion (25% de chat general y tool calling con termino KL), el modelo con T=2 devuelve rechazos a preguntas generales y deja de invocar herramientas.
- El modulo de entrada del bucle no alcanzo la regla de parada pre-registrada (0.01 nat en 100 pasos), lo que sugiere que el mecanismo no esta aprendiendo a aprovechar la pasada adicional.
- Una tasa de aprendizaje de 1e-4 para el LoRA resulto inestable y degrada la puntuacion a 254-256.
- Idiomas limitados a japones e ingles.
- El benchmark es sintetico y de dominio cerrado (vocabulario y lecciones reservados), por lo que la generalizacion a otros dominios no esta establecida.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B y el proyecto original inkling2-mini-memt pueden tener condiciones propias no detalladas aqui.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tak633b/qwen3.5-4b-memt
- Proyecto original portado: https://huggingface.co/tak633b/inkling2-mini-memt
- Receta de mid-layer loop: https://github.com/jasontitus/dsv41-loop-eval
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Referencias arXiv citadas en los tags: arxiv:2604.06169, arxiv:2605.26099, arxiv:2606.03979, arxiv:2606.24752, arxiv:2610.02185
