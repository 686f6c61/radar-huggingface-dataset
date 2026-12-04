# orseliyas/qpick-best-qwen3-4b-mlx-8bit

## Resumen

qpick-best es un modelo derivado de Qwen/Qwen3-4B-Instruct-2507, ajustado mediante LoRA y publicado por el usuario orseliyas en Hugging Face. Su propósito no es la generación de texto libre, sino la selección de una única opción correcta dentro de una lista de entre 2 y 26 candidatas, dada una pregunta y un contexto opcional. El modelo devuelve la etiqueta de la opción elegida en un solo paso hacia delante (forward pass) y expone una probabilidad por cada etiqueta, lo que lo hace adecuado para tareas de clasificación de opciones múltiples con requisitos de latencia baja.

Arquitectura transformer densa heredada de Qwen3-4B-Instruct-2507, con 4.022.468.096 parámetros totales (aproximadamente 4,02 mil millones). Sobre esa base se aplicó un LoRA de rango 16 que se fusionó con los pesos originales y después se cuantizó a 8 bits en formato MLX, orientado a ejecución en Apple Silicon. El repositorio ocupa 4,3 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia actual reside en el nicho: frente a modelos generalistas que razonan paso a paso antes de responder, qpick-best está optimizado para decidir en un único token de salida, con latencias declaradas de 82 a 205 ms en un Apple M4 Max. Es una pieza útil para sistemas de enrutamiento, selección de acciones en agentes web o clasificación cerrada donde la velocidad y la calibración de probabilidades importan más que el razonamiento multi-paso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) con LoRA fusionado |
| Parámetros totales | 4.022.468.096 (~4,02 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | 8 bits (MLX); el modelo base admite otras cuantizaciones no incluidas en este repo |
| Idiomas soportados | Inglés (declarado: `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4 mil millones de parámetros. Sobre él se entrenó un adaptador LoRA de rango 16 con tasa de aprendizaje 1e-4 durante una época, sobre unas 12.000 filas. El adaptador se fusionó con los pesos base y el conjunto resultante se cuantizó a 8 bits para el runtime MLX de Apple.

Los datos de entrenamiento combinan ejemplos de ARC (conjunto de train), OpenBookQA, CommonsenseQA (train) y pasos de entrenamiento de Mind2Web. Las opciones se rebarajan en cada pasada para evitar que el modelo memorice posiciones. El autor declara explícitamente que no se incluyeron ítems de test ni salidas generadas por otros modelos en el dataset de entrenamiento. La innovación técnica principal es el formato de decisión en un solo forward pass: en lugar de generar una cadena de razonamiento, el modelo lee directamente los logits de los tokens de etiqueta en la posición siguiente, y para obtener probabilidades calibradas indica dividir esos logits por una temperatura T = 0,888.

## Capacidades

- Selección de la mejor opción entre 2 y 26 candidatas, devolviendo una única etiqueta.
- Asignación de una probabilidad a cada opción mediante los logits de los tokens de etiqueta (dígitos para 1-9 opciones, letras para 10-26).
- Procesamiento de contexto opcional junto a la pregunta, útil para selección de acciones en entornos web.
- Decisión en un solo paso hacia delante, sin modo de razonamiento (se aplica la plantilla de chat con `enable_thinking=False`).
- Clasificación de opciones múltiples en dominios de sentido común y conocimiento general (ARC, OpenBookQA, CommonsenseQA).
- Selección de pasos de acción en tareas de navegación web (Mind2Web).
- No soporta tool calling, agentes multi-paso ni generación de texto libre como capacidades objetivo.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Enrutamiento de consultas en un pipeline de atención al cliente: dada una pregunta del usuario y una lista de intenciones predefinidas, el modelo devuelve la etiqueta de la intención con una probabilidad asociada, lo que permite umbralizar y derivar a un humano cuando la confianza es baja. La latencia de 82-130 ms en M4 Max lo hace viable en línea.
- Selección de acciones en agentes web: con el contexto de la página y las acciones disponibles (clic, escribir, navegar), el modelo elige el siguiente paso, un escenario validado con Mind2Web (86,7% de acierto top-1 en los conjuntos indicados).
- Clasificación de preguntas de opción múltiple en herramientas educativas: dado un enunciado y sus alternativas, devuelve la respuesta y la distribución de probabilidad, útil para generar feedback o detectar preguntas ambiguas.
- Filtrado y desambiguación en sistemas de búsqueda: elegir entre varias interpretaciones de una consulta o entre varios resultados candidatos antes de invocar un recuperador más costoso.
- Moderación o triaje de contenido: seleccionar una categoría de política entre un conjunto cerrado de etiquetas, aprovechando la probabilidad por opción para calibrar decisiones automáticas.
- Selección de herramientas en un orquestador ligero: cuando el conjunto de herramientas es pequeño y cerrado, el modelo puede elegir cuál invocar en un solo paso, sin el coste de un modelo generativo mayor.
- Evaluación de modelos y datasets: usar las probabilidades calibradas (con T = 0,888) para medir la confianza del modelo en ítems de benchmark y detectar ejemplos problemáticos.

## Benchmarks y rendimiento

Resultados declarados por el autor, con precisión top-1 y latencia mediana en un Apple M4 Max con el modelo cargado. Cada conjunto se evaluó una sola vez tras congelar el modelo.

| Test | Precisión top-1 | Latencia p50 |
|---|---|---|
| ARC-Challenge (600 ítems) | 89,3% | 82 ms |
| Mind2Web web steps, test_website + test_domain (600 ítems) | 86,7% | 205 ms |
| Fresh everyday decisions (400 ítems) | 70,5% | 130 ms |

El autor indica además un rendimiento débil en sumas multi-paso y búsqueda de datos (en torno al 30-40%), atribuido a la ausencia de razonamiento previo a la respuesta. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 4,3 GB en 8 bits, por lo que se necesita en torno a 5-6 GB de memoria unificada para cargar el modelo y el runtime.
- Hardware objetivo: Apple Silicon con MLX; el autor reporta mediciones en un Apple M4 Max. No se documentan pruebas en GPU NVIDIA.
- Cabe en equipos de consumo con memoria unificada de 16 GB o superior en Apple Silicon; no hay datos para GPUs de consumo tipo RTX 4090 en este formato.
- Despliegue: librería `mlx_lm` (carga con `from mlx_lm import load`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en el repositorio.
- Latencia: 82 ms (ARC-Challenge), 205 ms (Mind2Web) y 130 ms (decisiones cotidianas) como mediana en M4 Max. No se publica throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. A continuación se comparan características estructurales con el modelo base y con la familia inmediata.

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| qpick-best (este modelo) | ~4,02 B | No disponible | MLX 8 bits | Apache 2.0 | Selección de opción única, un forward pass |
| Qwen/Qwen3-4B-Instruct-2507 | ~4 B | No disponible | safetensors | Apache 2.0 | Generación de texto e instrucciones general |
| Qwen3-4B (variantes cuantizadas MLX) | ~4 B | No disponible | MLX (4/6/8 bits) | Apache 2.0 | Generación general en Apple Silicon |

La comparación de rendimiento frente a alternativas no está disponible porque el autor no publica resultados de modelos de referencia en los mismos conjuntos.

## Limitaciones y advertencias

- Débil en razonamiento multi-paso: el autor reporta un 30-40% en sumas encadenadas y búsqueda de datos, por debajo de lo esperable en un modelo que razona antes de responder.
- No genera texto libre ni cadenas de razonamiento; está diseñado exclusivamente para devolver una etiqueta.
- Dependencia estricta del formato de prompt: sin mensaje de sistema, con la estructura exacta de contexto, pregunta y opciones, y con `enable_thinking=False` en la plantilla de chat. Desviarse del formato degrada la salida.
- Solo inglés declarado; no hay evidencia de comportamiento en castellano u otros idiomas.
- Riesgo de alucinación en la elección: al no razonar, puede seleccionar una opción incorrecta con alta confianza en dominios fuera de su distribución de entrenamiento.
- Sesgos heredados del modelo base Qwen3-4B-Instruct-2507 y de los datasets de entrenamiento (ARC, OpenBookQA, CommonsenseQA, Mind2Web), que están centrados en inglés y en dominios concretos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no ha pasado por una validación comunitaria amplia.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el modelo en el dominio propio antes de producción.
- Las latencias reportadas corresponden a un Apple M4 Max concreto y no son extrapolables a otro hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orseliyas/qpick-best-qwen3-4b-mlx-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
