# tak633b/qwen3.5-4b-memt

## Resumen

small-memt es una variante experimental de Qwen3.5-4B en formato MLX (cuantización de 4 bits) orientada a Apple Silicon, publicada por el usuario tak633b en Hugging Face. Sobre el modelo base se añade un sidecar de memoria reescribible denominado MemT, con 275 millones de parámetros conectados a las 8 capas de atención completa, junto con un mecanismo de "Dual-Channel Reflective Sleep" y un LoRA entrenado en las capas 12-31. El repositorio es un registro de experimento: incluye código, datos de entrenamiento y evaluación, todos los checkpoints y las salidas de evaluación.

El problema que aborda es la persistencia de memoria entre sesiones en modelos pequeños: el benchmark congelado de 350 preguntas (japonés e inglés, cinco subconjuntos, sesiones sintéticas) mide cuántas preguntas responde el modelo cuando la memoria se gestiona mediante el sidecar en lugar de inyectarse como "memory sheet" en el contexto. El modelo base sin memoria acierta 44-45 de 350; el modelo con la hoja de memoria como teacher alcanza 264-265; el sidecar solo llega a 245-246 y con el LoRA añadido entre 271 y 277.

Es relevante ahora por dos motivos: primero, porque implementa un mecanismo de memoria externo reescribible para un modelo de 4B ejecutable en portátiles Apple, con servidor HTTP compatible con OpenAI; segundo, porque documenta de forma transparente un resultado negativo: el bucle recurrente (recurrent-depth, T=2) no aporta una ganancia medible frente al LoRA en un solo paso, con números de benchmark, NLL y análisis de fallos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-4B (transformer de atención completa en 8 capas) + sidecar MemT de memoria reescribible + LoRA en capas 12-31; receta de bucle de capa intermedia (recurrent-depth) |
| Parametros totales | Modelo base 4B (cuantizado a 4 bits en MLX) + 275M en el sidecar MemT + LoRA entrenado en capas 12-31 (rango no disponible salvo en la variante loop8ctl, que usa rango 64) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX); el benchmark compara con PyTorch en H100 usando el mismo redondeo que la cuantización 4-bit de MLX |
| Idiomas soportados | japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (librería mlx); tamaño del repo 1,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y le añade un sidecar MemT de 275M parámetros acoplado a las 8 capas de atención completa del transformer. El sidecar ofrece una memoria reescribible que puede ser consultada y actualizada en lugar de inyectar la memoria completa como texto en el prompt. Además se aplica una receta de "Dual-Channel Reflective Sleep" (memoria autorreflexiva en dos canales) y un LoRA sobre las capas 12-31 entrenado con la receta de bucle de capa intermedia de jasontitus/dsv41-loop-eval. El conjunto es un port de tak633b/inkling2-mini-memt a Qwen3.5.

El entrenamiento del LoRA se realizó con un 25% de filas de retención que consisten en prompts de chat general y de llamada a herramientas, con un término KL hacia el modelo con T=1. Sin esas filas, el modo T=2 devolvía rechazos a preguntas generales y dejaba de invocar herramientas. Se evaluaron diez condiciones de LoRA: bucle T=2 con 100 y 300 pasos, T=3, controles T=1 con 300 y 600 pasos, reanudación con nueva planificación (loop6ctl), rango 64 (loop8ctl), LoRA sólo en 8 capas (loop9ctl) y tasa de aprendizaje 1e-4 (loop7ctl). El resultado principal es que el bucle no aporta ganancia medible: T=2 obtiene 276-277 y los controles a un solo paso 271-277, una diferencia de entre -1 y +5 preguntas sobre 350. En NLL, la ganancia de T=2 sobre el sidecar solo es de +0,160 nat (loop4b), frente a +0,140 a +0,155 nat de los controles; la ganancia propia del módulo de entrada, con sus puertas a cero, queda por debajo de 0,007 nat y nunca alcanzó la regla de parada pre-registrada de 0,01 nat en el paso 100.

## Capacidades

- Generación de texto y razonamiento en japonés e inglés, tanto en conversación como en tareas de memoria de sesión.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el repositorio etiqueta el modelo como multimodal y con visión.
- Gestión de memoria persistente y reescribible mediante el sidecar MemT, que sustituye a la inyección de la hoja de memoria en el contexto.
- Soporte de llamada a herramientas (tool calling): las filas de retención incluyen prompts de tool-call y el modo bucle T=2 mantiene esa capacidad cuando se entrenan esas filas.
- Respuesta a preguntas de tipo aproximado y de contenido (subconjuntos spot_20, dev_200, freeform_40, en_agg_50 y behavior_40 del benchmark).
- Abstención ante preguntas sin respuesta conocida: el benchmark contiene 32 preguntas de abstención y el análisis de fallos registra rechazos correctos e incorrectos por separado.
- Servidor HTTP compatible con la API de OpenAI para Apple Silicon, con ruta de servicio que incluye chunked prefill y caché KV.
- Capacidad de ejecución con bucle recurrente T=2 o T=3 a nivel de capa intermedia, aunque el experimento no demuestra ganancia frente a T=1 en el benchmark.
- Etiquetas think: la model card no las menciona en el texto proporcionado.

## Casos de uso

- Asistente personal con memoria entre sesiones en un Mac: el sidecar MemT mantiene y reescribe hechos del usuario entre conversaciones sin reinyectar la hoja de memoria en cada prompt; el servidor HTTP compatible con OpenAI permite conectar un cliente de chat estándar en local.
- Atención al cliente con contexto histórico: el modelo puede recuperar datos de interacciones pasadas almacenados en el sidecar y responder preguntas de seguimiento, con el límite de que solo cubre japonés e inglés y no hay longitud de contexto declarada.
- Análisis de imágenes con memoria de sesión: al ser un pipeline image-text-to-text, puede describir o etiquetar imágenes dentro de una conversación que conserva hechos previos en memoria, útil para triaje de capturas o documentos escaneados en local.
- Automatización de agentes con herramientas en local: las filas de retención con prompts de tool-call permiten mantener la capacidad de invocar funciones en modo T=2, de modo que un agente en Apple Silicon puede encadenar llamadas a herramientas sin depender de la nube.
- Evaluación de investigación sobre memoria en modelos pequeños: el repositorio incluye el benchmark de 350 preguntas, los datos de entrenamiento y los checkpoints de cada condición (loop2ctl a loop9ctl), lo que permite reproducir la comparación entre sidecar, LoRA y bucle recurrente.
- Experimentos de recurrencia de capa intermedia: con la receta dsv41-loop-eval y los pesos del LoRA, otro equipo puede reproducir las pruebas T=2 y T=3 con y sin término KL de retención y medir NLL por configuración.
- Despliegue local con privacidad estricta: al ejecutarse en MLX sobre Apple Silicon con un tamaño de repositorio de 1,5 GB, el modelo cabe en un portátil y no requiere enviar datos fuera del dispositivo, adecuado para prototipos con datos sensibles.

## Benchmarks y rendimiento

El benchmark congelado tiene 350 preguntas construidas con vocabulario y lecciones apartados, en japonés e inglés, con cinco subconjuntos y sesiones sintéticas. La decodificación es greedy con los mismos criterios de puntuación y límites de tokens en todas las condiciones. Los números de PyTorch provienen de un H100 en Modal con el mismo redondeo que la cuantización 4-bit de MLX; los de MLX, de un MacBook Pro M5 Max.

| Condición | PyTorch | MLX | spot_20 | dev_200 | freeform_40 | en_agg_50 | behavior_40 |
|---|---|---|---|---|---|---|---|
| Modelo base, sin memoria | 44 | 45 | 3 | 25 | 0 | 0 | 16 |
| Modelo base con la hoja de memoria en contexto (teacher) | 264 | 265 | 16 | 153 | 34 | 33 | 29 |
| Solo sidecar (v1b, T=1) | 245 | 246 | 13 | 147 | 28 | 38 | 20 |
| Bucle T=2, loop3 (100 pasos) | 259 | 260 | 14 | 164 | 29 | 34 | 19 |
| Bucle T=2, loop3b (300 pasos) | 272 | 271 | 14 | 169 | 31 | 37 | 20 |
| Bucle T=2, loop4 (v4, 100 pasos) | 269 | 270 | 14 | 165 | 30 | 37 | 24 |
| Bucle T=2, loop4b (v4, 300 pasos) | 277 | 276 | 15 | 169 | 30 | 41 | 21 |
| Bucle T=3, loop4b | no disponible | 274 | 15 | 168 | 29 | 42 | 20 |
| Control T=1, loop2ctl (300 pasos) | 274 | 271 | 13 | 170 | 29 | 34 | 25 |
| Control T=1, loop5ctl (600 pasos) | 272 | 273 | 14 | 166 | 30 | 40 | 23 |
| Control T=1, loop6ctl (loop2ctl + 300 pasos con nueva planificación) | 276 | 277 | 14 | 167 | 31 | 40 | 25 |
| Control T=1, loop8ctl (LoRA rango 64, 300 pasos) | 275 | 275 | 14 | 169 | 32 | 37 | 23 |
| Control T=1, loop9ctl (LoRA coda en 8 capas, 300 pasos) | 274 | 274 | 13 | 171 | 30 | 38 | 22 |
| Control T=1, loop7ctl (LoRA lr 1e-4, 300 pasos) | 254 | 256 | 12 | 155 | 29 | 37 | 23 |

Análisis de fallos en MLX, excluyendo las 32 preguntas de abstención:

| Condición | Detalles de valor corruptos | Elemento distinto | Rechazo pese a conocer el hecho | Otro | Fallos en behavior_40 |
|---|---|---|---|---|---|
| Solo sidecar (v1b) | 32 | 12 | 7 | 30 | 20 |
| Bucle T=2, loop3 (100 pasos) | 24 | 8 | 12 | 19 | 21 |
| Bucle T=2, loop3b (300 pasos) | 27 | 8 | 3 | 20 | 20 |
| Bucle T=2, loop4 (100 pasos) | 26 | 9 | 2 | 22 | 16 |
| Bucle T=2, loop4b (300 pasos) | 22 | 9 | 2 | 21 | 19 |
| Control T=1, loop2ctl (300 pasos) | 24 | 12 | 4 | 22 | 15 |
| Control T=1, loop5ctl (600 pasos) | 27 | 11 | 1 | 19 | 17 |
| Control T=1, loop6ctl | 30 | 9 | 1 | 15 | 15 |
| Control T=1, loop8ctl (rango 64) | 26 | 10 | 1 | 18 | 17 |
| Control T=1, loop9ctl (coda en 8 capas) | 24 | 13 | 3 | 16 | 18 |
| Control T=1, loop7ctl (lr 1e-4) | 34 | 15 | 0 | 22 | 17 |

La NLL del bucle T=2 frente al sidecar solo mejora en +0,160 nat (loop4b); los controles a T=1 mejoran entre +0,140 y +0,155 nat. Al ejecutar loop6ctl en T=2 o T=3 sin entrenamiento, la salida es idéntica a la de T=1 en las 350 preguntas, porque las puertas de entrada están a cero. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Modelo cuantizado a 4 bits en MLX con un tamaño de repositorio de 1,5 GB; la inferencia completa en memoria debería caber con holgura en portátiles Apple Silicon, aunque no se publica una cifra exacta de VRAM.
- Hardware de referencia en la model card: MacBook Pro M5 Max para todos los números MLX y MacBook Air para las mediciones iniciales del modelo base y el teacher (45 y 265 aciertos).
- Hardware de referencia en PyTorch: GPU H100 en Modal, con el mismo redondeo que la cuantización 4-bit de MLX para comparar cifras.
- No se publican requisitos para GPU de consumo NVIDIA (por ejemplo RTX 4090) ni estimaciones de VRAM por cuantización distinta de la 4-bit.
- Despliegue: librería mlx y servidor HTTP compatible con OpenAI incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card sí advierte de que el bucle T=2 o T=3 sobre los pesos de control multiplica el coste de tiempo sin cambiar la salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento en el benchmark de 350 preguntas | Disponibilidad |
|---|---|---|---|---|---|
| tak633b/qwen3.5-4b-memt (este modelo) | 4B base + 275M sidecar + LoRA | no disponible | Apache 2.0 | 246 solo con sidecar; 271-277 con LoRA; 276-277 con bucle T=2 | Hugging Face (MLX, Apple Silicon) |
| Qwen/Qwen3.5-4B (modelo base) | 4B | no disponible | no disponible | 44-45 sin memoria; 264-265 con la hoja de memoria en contexto | Hugging Face |
| tak633b/inkling2-mini-memt | no disponible | no disponible | no disponible | no disponible; es el modelo del que este port deriva | Hugging Face |

Las referencias a jasontitus/dsv41-loop-eval son una receta de evaluación de bucles sobre DSV4.1, no un modelo comparable en esta magnitud; no se dispone de sus cifras en el benchmark de 350 preguntas.

## Limitaciones y advertencias

- Es un registro de experimento y no un modelo listo para producción: el propio autor concluye que el bucle recurrente no aporta una ganancia medible frente al LoRA a un solo paso (diferencia de -1 a +5 preguntas sobre 350).
- Si los pesos de control se ejecutan con T=2 o T=3 sin reentrenar, las puertas de entrada a cero hacen que la pasada extra recalcule la primera, con idéntica salida y mayor coste.
- El término KL de retención es imprescindible: sin el 25% de filas de chat general y tool-call, el modo T=2 rechazaba preguntas generales y dejaba de llamar a herramientas.
- Una tasa de aprendizaje de LoRA de 1e-4 es inestable y baja el resultado a 254-256 aciertos.
- La abstención falla de forma apreciable: los rechazos aunque el hecho se conozca oscilan entre 0 y 12 casos según la condición, y la corrupción de detalles de valor es el fallo más frecuente (22-34 casos).
- Idiomas limitados a japonés e inglés; no hay datos de cobertura ni de rendimiento en otros idiomas, ni de longitud de contexto.
- Riesgo de alucinación en preguntas de memoria: el subconjunto freeform_40 se queda entre 28 y 34 aciertos de 40 incluso en las mejores condiciones, y behavior_40 entre 15 y 25 de 40.
- Licencia Apache 2.0 en el repositorio, pero no se detalla la licencia del modelo base Qwen/Qwen3.5-4B en la información disponible; conviene verificarla antes de uso comercial.
- Si se activa el bucle, este se ejecuta en cada token de una petición de memoria, incluidos system prompt, turnos previos y cuerpos de tool-call, lo que incrementa el coste computacional.
- Las cifras MLX provienen de un único equipo (M5 Max) y las de PyTorch de un H100 en Modal; no hay mediciones de latencia ni de throughput en producción.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta, sin evidencia de uso externo ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/tak633b/qwen3.5-4b-memt
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Port de referencia: https://huggingface.co/tak633b/inkling2-mini-memt
- Receta de bucle de capa intermedia: https://github.com/jasontitus/dsv41-loop-eval
- Artículos citados en las etiquetas: arxiv:2604.06169, arxiv:2605.26099, arxiv:2606.03979, arxiv:2606.24752, arxiv:2610.02185
