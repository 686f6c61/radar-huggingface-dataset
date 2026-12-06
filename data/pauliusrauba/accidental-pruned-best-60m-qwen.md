# pauliusrauba/accidental-pruned-best-60m-qwen

## Resumen

Accidental-60M es un modelo de lenguaje de tipo transformer derivado de Qwen3-0.6B mediante un proceso de destilación y poda accidental. Lo desarrolla el investigador independiente pauliusrauba y se publica bajo licencia Apache 2.0. El objetivo original era reducir diez veces el tamaño de Qwen3-0.6B sin perder precisión; el resultado no alcanzó ese objetivo (40,4 % frente al 60,1 % del profesor en cinco tareas), pero el modelo resultante lidera la categoría de modelos de chat por debajo de 100M de parámetros en tool calling y en la puntuación agregada de esas cinco tareas.

El modelo almacena 58.233.868 parámetros reales en safetensors, aunque ejecuta 28 bloques transformer con la forma de Qwen3-0.6B. La reducción de almacenamiento se consigue mediante weight sharing: solo guarda el equivalente a tres bloques de pesos y un vocabulario de 32.000 tokens. En inferencia, por defecto expande las capas en memoria, de modo que el coste computacional por token es de aproximadamente 451M de multiplicaciones (el profesor realiza 596M).

Es relevante porque demuestra que técnicas de compartición de pesos y destilación permiten obtener un modelo conversacional funcional con capacidad de function calling en un espacio de almacenamiento de 0,1 GB, apto para entornos con restricciones severas de memoria. No es un modelo de propósito general: solo fue entrenado con texto en formato de chat y rinde cerca del azar en texto plano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con weight sharing entre bloques (28 bloques de la forma de Qwen3-0.6B, pesos almacenados equivalentes a 3 bloques) |
| Parametros totales | 58.233.868 almacenados; ~451M multiplicaciones por token en inferencia |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el autor indica ejecucion en 16 bits en GPU y 32 bits en CPU) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only que reutiliza la forma de los 28 bloques de Qwen3-0.6B, pero solo almacena los pesos de tres bloques y los comparte entre el resto. El vocabulario es de 32.000 tokens y utiliza el tokenizer estándar de Qwen con la plantilla de chat de Qwen3. El código personalizado del repositorio soporta `generate` con `max_new_tokens` (por defecto 2.048), `max_length`, `do_sample`, `temperature`, `top_p`, `top_k`, `eos_token_id`, `pad_token_id`, `seed`, `streamer` y lotes con padding.

El entrenamiento se basa en destilación desde Qwen3-0.6B y se realizó exclusivamente sobre texto con formato de chat. El autor reconoce que eligió el último conjunto de datos tras inspeccionar totales por categoría de los benchmarks y que seleccionó la plantilla final comparando puntuaciones de benchmark, lo que introduce un sesgo de selección. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset. El modelo conserva el modo de razonamiento de Qwen3: genera un bloque con etiquetas think antes de responder, con temperatura 0,6, top-p 0,95, top-k 20 y límite de 8.192 tokens nuevos como valores por defecto en `generation_config.json`.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat de Qwen3.
- Modo de razonamiento con etiquetas think antes de la respuesta.
- Function calling y tool calling en un solo turno: escribe la llamada a la herramienta con el esquema JSON proporcionado.
- Razonamiento matemático limitado (28,4 % en MATH-500).
- Comprensión lingüística básica en inglés (35,4 % en MMLU-Redux).
- No soporta visión, audio ni otras modalidades.
- No soporta uso multi-turno de resultados de herramientas: el autor indica que en su demo el modelo repitió la llamada en lugar de usar el resultado.
- No es adecuado para generación de código (0,0 % en LiveCodeBench).

## Casos de uso

- Demostración educativa de weight sharing y destilación: el modelo sirve para ilustrar cómo comprimir un transformer de 596M a 58M parámetros almacenados manteniendo capacidad de chat, con un repositorio de 0,1 GB que cabe en cualquier entorno.
- Prototipado de function calling en dispositivos con memoria limitada: permite validar esquemas de herramientas y plantillas de chat en CPU o GPU de gama baja antes de migrar a un modelo mayor, gracias a su 67,8 % en BFCL v3 de un solo turno.
- Pruebas de integración de pipelines de agentes: útil para verificar el formateo de llamadas a herramientas y el parseo de respuestas JSON en un sistema de orquestación, sin coste de infraestructura.
- Investigación sobre sesgos de selección de datos: el propio autor documenta que eligió datos y plantilla mirando benchmarks, lo que lo convierte en un caso de estudio sobre contaminación y sobreajuste a formatos de evaluación.
- Evaluación comparativa de modelos pequeños: sirve como referencia en la franja sub-100M para tareas de tool calling, con la advertencia de que solo cubre inglés y formato chat.
- Despliegue en entornos de demostración o sandbox con restricciones de almacenamiento: el repositorio de 0,1 GB y la ejecución en CPU con transformers 4.51 y 5.23 permiten montar demos sin GPU.
- No se recomienda para atención al cliente, generación de código en producción, matemáticas o tareas multilingües, dado su rendimiento en esos ámbitos.

## Benchmarks y rendimiento

Datos publicados por el autor, un ejemplo por caso, porcentaje de acierto. Los casos son subconjuntos reconstruidos y no deben compararse con puntuaciones publicadas.

| Modelo | Parametros almacenados | MMLU-Redux | MATH-500 | LiveCodeBench | BFCL v3 (1 turno) | IFEval | Cinco tareas |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B (profesor) | 596M | 57,1 | 65,8 | 9,6 | 77,2 | 60,1 | 60,1 |
| Accidental-60M | 58,2M | 35,4 | 28,4 | 0,0 | 67,8 | 47,7 | 40,4 |
| Falcon-H1-Tiny-90M-Instruct | 91,1M | 28,5 | 12,6 | 0,0 | 17,2 | 61,7 | 28,4 |
| Falcon-H1-Tiny-Tool-Calling-90M | 91,1M | 25,1 | 6,2 | 0,0 | 41,6 | 25,1 | 23,1 |
| Falcon-H1-Tiny-R-90M | 91,1M | 17,3 | 34,0 | 0,0 | 19,8 | 3,9 | 17,1 |
| Flan-T5-Small | 77,0M | 29,6 | 0,8 | 0,0 | 20,0 | 10,9 | 17,0 |

Advertencias del autor sobre estas cifras: el modelo se entrenó con los formatos de prompt de estos benchmarks; los modelos públicos se ejecutaron con sus propias plantillas y decodificación por defecto; los Falcon decodifican con greedy y su modelo de razonamiento alcanzó el límite de tokens en el 67 % de los casos, por lo que sus filas pueden ser demasiado bajas. El checkpoint anterior al último cambio de datos obtenía 62,4 en herramientas. Dos semillas del sampler difieren en 1,8 puntos en la puntuación de cinco tareas (40,4 y 38,6). En texto plano (sin plantilla de chat): opción múltiple por log-verosimilitud 35,0 (azar 32,8), BLiMP 54,6 (azar 50), LAMBADA 1,6, frente a 47,9, 80,0 y 36,4 de modelos públicos de este tamaño.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,9 GB en 16 bits y 1,8 GB en 32 bits, según el autor, al expandir las capas en memoria.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM en 16 bits; el autor probó en CPU con transformers 4.51 y 5.23.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el uso de código personalizado puede limitar su compatibilidad con esos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor reporta 152 aciertos sobre 200 casos de herramientas en CPU con el grader del benchmark, frente a 149 y 148 en dos ejecuciones en GPU del código original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cinco tareas | Herramientas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Accidental-60M | 58,2M almacenados | no disponible | 40,4 | 67,8 | Apache 2.0 | Hugging Face |
| Falcon-H1-Tiny-90M-Instruct | 91,1M | no disponible | 28,4 | 17,2 | no disponible en la informacion | Hugging Face |
| Falcon-H1-Tiny-Tool-Calling-90M | 91,1M | no disponible | 23,1 | 41,6 | no disponible en la informacion | Hugging Face |
| Flan-T5-Small | 77,0M | no disponible | 17,0 | 20,0 | no disponible en la informacion | Hugging Face |

Accidental-60M supera a las alternativas sub-100M en la puntuación agregada de cinco tareas y en tool calling de un solo turno, pero pierde frente a Falcon-H1-Tiny-R-90M en matemáticas (28,4 frente a 34,0) y frente a Falcon-H1-Tiny-90M-Instruct en instrucciones (47,7 frente a 61,7). El autor indica que otros nueve modelos públicos de chat por debajo de 100M puntuaron por debajo de 15 en las cinco tareas.

## Limitaciones y advertencias

- No es un modelo de propósito general: solo fue entrenado con texto en formato de chat y en texto plano rinde cerca del azar (LAMBADA 1,6).
- Tool calling únicamente de un solo turno: no fue entrenado ni probado para usar el resultado de una herramienta en un turno posterior; en la demo repitió la llamada.
- No resuelve problemas de código (0,0 % en LiveCodeBench) y es flojo en matemáticas e instrucciones frente a alternativas.
- Pierde frente a su profesor en todas las tareas.
- Sesgo de selección documentado: el autor eligió el último conjunto de datos tras inspeccionar totales por categoría de benchmark y la plantilla final comparando puntuaciones, lo que puede inflar los resultados.
- No se verificó que los datos públicos de tool calling estuvieran libres de elementos de BFCL, aunque el autor afirma no haber entrenado con ningún elemento del benchmark.
- Variabilidad entre semillas de 1,8 puntos en la puntuación de cinco tareas.
- Solo inglés; sin soporte multilingüe.
- Requiere `trust_remote_code=True` por el código personalizado, lo que implica revisar el código antes de ejecutarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento limitado y las advertencias del autor desaconsejan su uso en producción más allá de demos o investigación.
- Riesgo de alucinación no cuantificado en la información disponible; el modo de razonamiento con etiquetas think puede aumentar la latencia y el consumo de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pauliusrauba/accidental-pruned-best-60m-qwen
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
