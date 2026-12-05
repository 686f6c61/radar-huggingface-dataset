# pauliusrauba/Accidental-60M

## Resumen

Accidental-60M es un modelo de generación de texto desarrollado por pauliusrauba como destilación de Qwen3-0.6B. Su particularidad es que almacena solo 58.233.868 parámetros reales, pero ejecuta 28 bloques transformer con la forma de Qwen3-0.6B compartiendo pesos: guarda únicamente tres bloques y los reutiliza a lo largo de la red. Esto reduce el almacenamiento diez veces respecto a su profesor, aunque el coste computacional por token sigue siendo aproximadamente tres cuartas partes del de Qwen3-0.6B (451M multiplicaciones frente a 596M).

El modelo no pretende ser un modelo de lenguaje general. Está entrenado exclusivamente sobre texto con formato de chat y su objetivo es el uso de herramientas (tool calling) en un solo turno. En la evaluación del autor obtiene 67,8 en BFCL v3 (un turno) y 40,4 en la media de cinco tareas, frente a 77,2 y 60,1 de Qwen3-0.6B. Entre 13 modelos públicos de chat por debajo de 100M de parámetros, ocupa el primer puesto en tool calling y en la media de cinco tareas.

Es relevante por dos motivos: demuestra que el weight sharing permite empaquetar un modelo con la arquitectura de un 0.6B en menos de 60M de parámetros almacenados, y ofrece un punto de partida barato para pipelines de function calling en entornos con recursos muy limitados. La licencia Apache 2.0 y su reducido tamaño lo hacen fácilmente desplegable, aunque con limitaciones severas fuera del chat con herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con weight sharing (28 bloques de la forma de Qwen3-0.6B, 3 bloques almacenados) |
| Parámetros totales | 58.233.868 almacenados; 451M multiplicados por token en inferencia |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tokenizador con vocabulario de 32.000 tokens; sin cifra de contexto publicada) |
| Tipos de cuantización | no disponible (el autor solo menciona 16-bit en GPU y 32-bit en CPU) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con código custom (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es una destilación de Qwen3-0.6B con una innovación estructural: comparte pesos entre capas. Ejecuta 28 bloques transformer con la forma del profesor, pero solo almacena el equivalente a tres bloques más el embedding del vocabulario de 32.000 tokens. Por defecto expande las capas en memoria al ejecutar, ocupando aproximadamente 0,9 GB en 16 bits y 1,8 GB en 32 bits. El tokenizador es el estándar de Qwen con la plantilla de chat de Qwen3, y `generate` acepta y devuelve token ids estándar de Qwen.

El entrenamiento se realizó únicamente sobre texto con formato de chat, incluyendo datos públicos de tool calling que, según el autor, no se verificaron contra BFCL. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset. El modelo conserva el modo de pensamiento de Qwen3 mediante etiquetas think antes de responder. Los valores de muestreo por defecto son temperatura 0,6, top-p 0,95 y top-k 20, con un límite de 8.192 tokens nuevos. El autor reconoce que eligió el último cambio de datos tras observar totales por categoría del benchmark, y que seleccionó la plantilla de prompt final en función de las puntuaciones de benchmark.

## Capacidades

- Generación de texto conversacional en inglés, exclusivamente en formato de chat.
- Tool calling / function calling en un solo turno: escribe la llamada a la herramienta con los argumentos correctos.
- Modo de pensamiento (thinking mode) con etiquetas think antes de la respuesta final, heredado de Qwen3.
- Razonamiento matemático básico (28,4 en MATH-500), muy por debajo de su profesor.
- Comprensión de lenguaje limitada (35,4 en MMLU-Redux, cerca del azar del 32,8).
- No soporta uso del resultado de una herramienta en un turno posterior: en la demo del autor repitió la llamada en lugar de incorporar el resultado.
- No soporta visión, audio ni otras modalidades.
- Capacidades multilingües: solo inglés.
- No resuelve problemas de código (0,0 en LiveCodeBench).

## Casos de uso

- Function calling en dispositivos de borde: el modelo cabe en memoria con menos de 1 GB en 16 bits y puede generar llamadas a herramientas en asistentes locales sin conexión, aunque solo para un turno por consulta.
- Enrutamiento de intenciones en pipelines de agentes: dado un mensaje de usuario y un catálogo de funciones, el modelo selecciona la función y extrae los argumentos, lo que permite delegar la ejecución en un orquestador externo.
- Prototipado rápido de asistentes conversacionales: su tamaño reducido permite iterar en CPU con `transformers` 4.51 y 5.23, útil para validar plantillas de prompt y esquemas de herramientas antes de pasar a un modelo mayor.
- Extracción de parámetros estructurados: convertir lenguaje natural en JSON de argumentos para APIs internas, aprovechando su entrenamiento específico en esquemas de función.
- Filtrado y clasificación de consultas en sistemas de atención al cliente: el modelo puede decidir si una consulta requiere una herramienta concreta (por ejemplo, consulta meteorológica) y emitir la llamada correspondiente.
- Docencia e investigación sobre destilación y weight sharing: sirve como caso de estudio reproducible de cómo comprimir un 0.6B a 58M almacenados manteniendo parcialmente la capacidad de tool calling.
- Pruebas de regresión en CI/CD para pipelines de function calling: su bajo coste permite ejecutarlo en cada commit para detectar roturas en el formato de llamadas.

## Benchmarks y rendimiento

Resultados del autor, una muestra por caso, porcentaje de acierto. Los casos son subconjuntos reconstruidos y no deben compararse con puntuaciones publicadas.

| Modelo | Parámetros almacenados | MMLU-Redux | MATH-500 | LiveCodeBench | BFCL v3 (1 turno) | IFEval | Cinco tareas |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B (profesor) | 596M | 57,1 | 65,8 | 9,6 | 77,2 | 60,1 | 60,1 |
| Accidental-60M | 58,2M | 35,4 | 28,4 | 0,0 | 67,8 | 47,7 | 40,4 |
| Falcon-H1-Tiny-90M-Instruct | 91,1M | 28,5 | 12,6 | 0,0 | 17,2 | 61,7 | 28,4 |
| Falcon-H1-Tiny-Tool-Calling-90M | 91,1M | 25,1 | 6,2 | 0,0 | 41,6 | 25,1 | 23,1 |
| Falcon-H1-Tiny-R-90M | 91,1M | 17,3 | 34,0 | 0,0 | 19,8 | 3,9 | 17,1 |
| Flan-T5-Small | 77,0M | 29,6 | 0,8 | 0,0 | 20,0 | 10,9 | 17,0 |

En negrita, el mejor por debajo de 100M de parámetros almacenados. Un modelo que nunca llama a una herramienta obtiene 20,0 en BFCL porque 100 de los 500 casos no requieren llamada. En texto plano (sin plantilla de chat), el modelo obtiene 35,0 en elección múltiple por log-verosimilitud (azar 32,8), 54,6 en BLiMP (azar 50) y 1,6 en LAMBADA, frente a 47,9, 80,0 y 36,4 de modelos públicos de tamaño similar. Dos semillas del sampler difieren 1,8 puntos en la media de cinco tareas (40,4 y 38,6). La verificación del código del repositorio en CPU sobre 200 casos de BFCL simple y múltiple dio 152, frente a 149 y 148 de las ejecuciones originales en GPU.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,9 GB en 16 bits y 1,8 GB en 32 bits, ya que por defecto expande las capas en memoria al ejecutar.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 y H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU con `transformers`.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (probado en CPU con las versiones 4.51 y 5.23). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste por token equivale a 451M multiplicaciones, aproximadamente tres cuartas partes del de Qwen3-0.6B.

## Comparativa con modelos similares

| Modelo | Parámetros almacenados | Contexto | BFCL v3 (1 turno) | Cinco tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Accidental-60M | 58,2M | no disponible | 67,8 | 40,4 | Apache 2.0 | Hugging Face |
| Falcon-H1-Tiny-90M-Instruct | 91,1M | no disponible | 17,2 | 28,4 | no disponible | Hugging Face |
| Falcon-H1-Tiny-Tool-Calling-90M | 91,1M | no disponible | 41,6 | 23,1 | no disponible | Hugging Face |
| Flan-T5-Small | 77,0M | no disponible | 20,0 | 17,0 | Apache 2.0 | Hugging Face |

Accidental-60M lidera en tool calling y en la media de cinco tareas entre los modelos comparados, pero pierde en instrucciones frente a Falcon-H1-Tiny-90M-Instruct (47,7 frente a 61,7) y en matemáticas frente a Falcon-H1-Tiny-R-90M (28,4 frente a 34,0). El autor advierte que las filas de Falcon pueden ser demasiado bajas porque decodifican con greedy por defecto y su modelo de razonamiento alcanzó el límite de tokens en el 67% de los casos.

## Limitaciones y advertencias

- No es un modelo de lenguaje general: entrenado solo con texto en formato de chat, en texto plano rinde cerca del azar (LAMBADA 1,6).
- Tool calling limitado a un solo turno: no fue entrenado ni probado para usar el resultado de una herramienta en un turno posterior; en la demo repitió la llamada.
- No resuelve problemas de código (0,0 en LiveCodeBench) ni destaca en matemáticas o seguimiento de instrucciones.
- Pierde frente a su profesor en todas las tareas evaluadas.
- Riesgo de alucinación elevado en lenguaje general, dado su rendimiento cercano al azar fuera del formato de chat.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datos de chat y tool calling, puede heredar sesgos de esas fuentes.
- Limitación de idioma: solo inglés.
- El autor advierte de posible contaminación: eligió el último cambio de datos tras observar totales por categoría del benchmark y seleccionó la plantilla de prompt según las puntuaciones.
- La puntuación de tool calling del checkpoint anterior al último cambio de datos era 62,4, inferior a la actual (67,8), lo que sugiere sensibilidad al dataset final.
- Variabilidad entre semillas del sampler de 1,8 puntos en la media de cinco tareas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar el código antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-0.6B tiene su propia licencia que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pauliusrauba/Accidental-60M
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
