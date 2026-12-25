# rusting-studio/Kaze-T1-10M-A7M

## Resumen

Kaze-T1-10M-A7M (también denominado SparkV1-10M-A7M en la model card, ya que los pesos son anteriores al cambio de nombre) es un modelo de lenguaje de muy pequeño tamaño desarrollado por rusting-studio, orientado a conversaciones cortas en inglés y ejecutable en CPU. Combina una arquitectura transformer de 9,21M de parámetros con 16,79M de valores aprendidos en tablas n-gram, lo que da un total de unos 26M de valores almacenados y un repositorio de 1,5 GB con múltiples cuantizaciones GGUF.

El modelo destaca por su eficiencia: fue entrenado desde cero en una única RTX 3060 de 12 GB y, según el autor, alcanza un 40,3% de acierto en un conjunto de 3.000 preguntas de opción múltiple, frente al 42,3% de GPT-2 124M, con una fracción del coste computacional. Su relevancia radica en explorar arquitecturas híbridas (Mixture of Recursions, Mixture of Experts y memoria n-gram) para modelos de escala extrema y despliegue en entornos sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Recursions (2 de 6 bloques reutilizables hasta 3 veces), Mixture of Experts (1 experto compartido + 2 de 8 enrutados por token), atención local, atención latente global y estado recurrente |
| Parámetros totales | 25.991.608 valores aprendidos (9,21M parámetros transformer + 16,79M valores n-gram) |
| Parámetros activos | ~6,84M pesos transformer activos por token (contando cada bloque compartido una vez); etiqueta A7M |
| Longitud de contexto | 32.768 posiciones (según metadatos del GGUF) |
| Tipos de cuantización | F32 (104,5 MB), F8 (26,6 MB, E4M3FN escalado en tensores I8), Q6_K (23,3 MB), Q4_K (16,9 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye pesos, tokenizador, umbrales de enrutamiento, tablas n-gram y plantilla de conversación) |

## Arquitectura y entrenamiento

El modelo emplea un transformer de 6 bloques donde dos de ellos pueden ejecutarse hasta tres veces mediante compuertas aprendidas que deciden qué tokens continúan (Mixture of Recursions). Cada bloque de bucle usa un experto compartido y selecciona dos de ocho expertos enrutados por token (Mixture of Experts). El procesamiento de contexto combina atención local, atención latente global y estado recurrente; además, ocho tablas hash proporcionan patrones aprendidos de pares y triples de tokens, con 128 valores leídos por token. El tokenizador tiene 8.192 entradas.

El entrenamiento se realizó desde cero en una RTX 3060 de 12 GB, cubriendo 2.280 millones de posiciones de token en 556.201 actualizaciones con ventanas de 512 tokens. Los primeros 500M de posiciones se repartieron a partes iguales entre código Rust y texto en inglés de FineWeb-Edu; después se mezcló FineWeb-Edu, Cosmopedia v2 y más código Rust. Para el ajuste conversacional se eliminó la cabeza auxiliar de predicción y se congelaron las tablas n-gram, entrenando sobre respuestas del asistente, ranking de respuestas plausibles a preguntas de ciencia y práctica de aritmética y correcciones. El código de entrenamiento está disponible en el repositorio SparkTraining.

## Capacidades

- Generación de texto en inglés orientada a conversaciones cortas.
- Razonamiento básico y selección de respuestas en preguntas de opción múltiple (ciencia, sentido común).
- Aritmética elemental y corrección de respuestas (según las tareas de ajuste conversacional).
- Memoria n-gram aprendida para capturar patrones de pares y triples de tokens.
- Ejecución en CPU mediante RustingStrata, sin necesidad de GPU.
- Plantilla de conversación incluida en el propio archivo GGUF.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Chat conversacional ligero en CPU: el modelo puede gestionar intercambios cortos en inglés ejecutándose con RustingStrata en hardware sin GPU, gracias a sus archivos GGUF de entre 16,9 MB y 104,5 MB.
- Evaluación de arquitecturas eficientes en investigación: sirve como banco de pruebas reproducible para estudiar Mixture of Recursions, Mixture of Experts y memoria n-gram a escala de 10M de parámetros, con código de entrenamiento público.
- Educación y demostraciones de IA: su tamaño permite ejecutarlo en portátiles y entornos docentes para ilustrar conceptos de tokenización, cuantización y enrutamiento de expertos.
- Preguntas de opción múltiple y trivia en inglés: el modelo responde seleccionando la opción con mayor probabilidad logarítmica acumulada, con un 40,3% de acierto en el conjunto de evaluación del autor.
- Prototipado de asistentes de dominio acotado: al incluir plantilla de conversación y ajuste en respuestas del asistente, puede adaptarse a diálogos breves de temática concreta (ciencia, aritmética básica).
- Pruebas de despliegue embebido: los archivos Q4_K (16,9 MB) y F8 (26,6 MB) permiten integrar el modelo en aplicaciones con restricciones severas de memoria y almacenamiento.
- Comparación de cuantizaciones: el repositorio ofrece F32, F8, Q6_K y Q4_K para medir el impacto de la precisión en la calidad de generación en un modelo pequeño.

## Benchmarks y rendimiento

Evaluación del autor sobre 3.000 preguntas de opción múltiple (500 por tarea, prompts zero-shot, selección por suma de log-probabilidades; el azar uniforme promedia 37,5%):

| Modelo | Parámetros transformer | Precisión media | Cómputo de preentrenamiento estimado |
|---|---|---|---|
| SparkV1 Chat | 9,21M | 40,3% | 104,5 PFLOP |
| FineWeb 10M Base | 10,10M | 35,5% | 12,1 PFLOP |
| Pythia 14M | 14,07M | 36,4% | 13.700 PFLOP |
| Pythia 31M | 30,49M | 38,1% | 31.700 PFLOP |
| Pythia 70M | 70,43M | 40,1% | 80.400 PFLOP |
| GPT-2 | 124,44M | 42,3% | no disponible |
| SmolLM2 135M | 134,52M | 49,3% | 1.610.000 PFLOP |
| SmolLM2 135M Instruct | 134,52M | 44,0% | 1.610.000 PFLOP |
| LFM2-350M | 354,48M | 40,6% | 21.300.000 PFLOP |
| Qwen2.5 0.5B Instruct | 494,03M | 52,4% | no disponible |

Desglose de SparkV1 Chat por tarea:

| Tarea | Precisión |
|---|---|
| ARC-Easy | 34,2% |
| OpenBookQA | 18,4% |
| PIQA | 55,2% |
| HellaSwag | 24,8% |
| WinoGrande | 50,8% |
| BoolQ | 58,4% |

Advertencias del propio autor: el modelo vio ejemplos de entrenamiento de las mismas familias de benchmarks (se filtró solapamiento, pero pudo haber exposición previa), y los resultados miden selección de respuestas en una muestra conocida, no conversación abierta. La precisión de las cuantizaciones F8, Q6_K y Q4_K no está verificada.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; ejecuta en CPU con RustingStrata. En GPU, el archivo F32 (104,5 MB) cabe en cualquier tarjeta con más de ~200 MB libres.
- GPU recomendadas: ninguna imprescindible; el entrenamiento se realizó en una RTX 3060 de 12 GB, pero la inferencia es viable en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en dispositivos embebidos con los archivos Q4_K (16,9 MB) o F8 (26,6 MB).
- Opciones de despliegue: RustingStrata (runtime oficial en Rust, comando `rustingstrata chat --model <archivo>.gguf --temp 0`); el formato GGUF es compatible con herramientas del ecosistema llama.cpp, aunque el autor advierte que se necesita una build que acepte los metadatos de 32.768 posiciones de contexto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media (eval. del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kaze-T1-10M-A7M / SparkV1 | 9,21M transformer + 16,79M n-gram | 32.768 | 40,3% | Apache 2.0 | GGUF en Hugging Face |
| FineWeb 10M Base | 10,10M | no disponible | 35,5% | no disponible | no disponible |
| Pythia 14M | 14,07M | no disponible | 36,4% | no disponible | no disponible |
| GPT-2 | 124,44M | 1.024 | 42,3% | no disponible | no disponible |
| LFM2-350M | 354,48M | no disponible | 40,6% | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Riesgo de alucinación alto por su escala (9,21M de parámetros transformer) y por estar orientado a conversaciones cortas.
- Los benchmarks pueden estar contaminados: el autor reconoce exposición previa a las familias de tareas evaluadas y haber inspeccionado las muestras públicas durante el desarrollo.
- Las cuantizaciones F8, Q6_K y Q4_K no tienen precisión verificada; solo F32 conserva los pesos evaluados.
- El modelo puede presentarse como "Kaze" en lugar de "SparkV1" porque los pesos son anteriores al cambio de nombre.
- Requiere una build de RustingStrata (o compatible con GGUF) que acepte metadatos de 32.768 posiciones; builds antiguas pueden rechazar la longitud de contexto.
- Los datasets originales de entrenamiento no están incluidos en el repositorio SparkTraining.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios, sin restricciones adicionales conocidas.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento, lo que limita su uso en pipelines complejos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/rusting-studio/Kaze-T1-10M-A7M
- Pesos GGUF (F32): https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-F32.gguf?download=true
- Pesos GGUF (F8): https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-F8.gguf?download=true
- Pesos GGUF (Q6_K): https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-Q6_K.gguf?download=true
- Pesos GGUF (Q4_K): https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-Q4_K.gguf?download=true
- Runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Código de entrenamiento SparkTraining: https://github.com/RustingStudio/SparkTraining
- Guía de entrenamiento 10M: https://github.com/RustingStudio/SparkTraining/tree/main/models/spark-v1-10m
- Paper de referencia citado en tags: https://arxiv.org/abs/2001.08361
