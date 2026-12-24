# rusting-studio/KazeT-10m-A7.6M

## Resumen

SparkV1:10M-A7M (también etiquetado como KazeT-10m-A7.6M en el Hub) es un modelo de lenguaje conversacional en inglés de tamaño muy reducido, desarrollado por RustingStudio (rusting-studio). Su objetivo es explorar cuánto rendimiento se puede alcanzar entrenando desde cero en una única GPU de consumo (una RTX 3060 de 12 GB) y cómo de cerca puede situarse un modelo de ~10M parámetros transformadores de un GPT-2 124M.

El modelo responde a una mezcla de recursión adaptativa (Mixture of Recursions), expertos por token (Mixture of Experts) y memoria por tablas de n-gramas aprendidas, con un tokenizador de 8.192 entradas y una ventana de contexto muy amplia (32.768 posiciones según los metadatos). Su relevancia ahora reside en ser una prueba técnica reproducible y de bajo coste (código de entrenamiento en Rust disponible) sobre arquitecturas híbridas eficientes para modelos conversacionales diminutos.

En una evaluación de 3.000 preguntas de opción múltiple, SparkV1 Chat respondió correctamente 1.209 (40,3%) frente a 1.269 (42,3%) de GPT-2 124M y 40,57% de LFM2-350M. La model card advierte que esta comparación refleja selección de respuesta ante muestras conocidas del mismo tipo de benchmarks y no mide chat abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Mixture of Recursions, Mixture of Experts (8 expertos enrutados + 1 compartido), atención local, atención latente global, estado recurrente y memoria de n-gramas |
| Parametros totales | 25.991.608 según metadatos del Hub (≈9,21M parámetros del transformer + 16,79M valores aprendidos de n-gramas) |
| Parametros activos | ≈6,84M por token (contando cada bloque compartido una vez; etiqueta A7M) |
| Longitud de contexto | 32.768 posiciones (metadatos `max_seq_len`) |
| Tipos de cuantizacion | F32, F8 (valores E4M3FN escalados en tensores I8), Q6_K, Q4_K (Q6_K y Q4_K con precisión mixta) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cada archivo incluye pesos, tokenizador, umbrales de enrutado, tablas de n-gramas y plantilla de conversación) |

## Arquitectura y entrenamiento

El modelo se compone de seis bloques, de los cuales dos pueden ejecutarse hasta tres veces mediante puertas aprendidas que deciden qué tokens continúan (Mixture of Recursions). Cada bloque de bucle emplea un experto compartido y selecciona dos de ocho expertos enrutados por token (Mixture of Experts). El procesamiento de la conversación combina atención local, atención latente global y estado recurrente, apoyado en ocho tablas de n-gramas con hash que suministran patrones aprendidos de pares y ternas de tokens; cada token consulta 128 de ellos. El tokenizador tiene 8.192 entradas.

El entrenamiento se realizó desde cero en una única RTX 3060 de 12 GB de VRAM, cubriendo 2.280 millones de posiciones de token en 556.201 actualizaciones con ventanas de 512 tokens. Las primeras 500M posiciones se repartieron al 50% entre código Rust y texto en inglés de FineWeb-Edu; después se mezclaron FineWeb-Edu, Cosmopedia v2 y más código Rust. Para el ajuste conversacional se eliminó la cabeza auxiliar de predicción y se congelaron las tablas de n-gramas, entrenando con respuestas del asistente, ordenación de respuestas plausibles a preguntas de ciencia y práctica de aritmética y correcciones. El código de entrenamiento está en el repositorio KazeTraining (Rust); los datasets originales no se incluyen.

## Capacidades

- Generación de texto conversacional en inglés orientada a conversaciones cortas.
- Razonamiento básico de selección de respuesta mediante puntuación de probabilidad sobre opciones.
- Aritmética elemental y práctica de correcciones según el ajuste conversacional descrito en la model card.
- Capacidad de «pensamiento» recurrente: los bloques de bucle deciden por token cuánta computación adicional aplicar (hasta tres pasadas).
- Memoria de patrones locales mediante n-gramas aprendidos (pares y ternas de tokens).
- Ejecución en CPU con el runtime RustingStrata junto con los archivos GGUF.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Prototipado de asistentes conversacionales diminutos en inglés: adecuado para validar interfaces de chat y plantillas de turnos con una huella de disco de 17-105 MB y ejecución en CPU.
- Investigación de arquitecturas eficientes: reproduce y compara variantes de recursión adaptativa, MoE y memoria de n-gramas con un coste de entrenamiento de una sola GPU de consumo.
- Evaluación educativa de opción múltiple: sirve de modelo base de bajo coste para medir selección de respuesta con puntuación log-probabilística sobre tareas de ciencia, lógica y comprensión lectora.
- Demostraciones de inferencia local sin GPU: los GGUF Q4_K (16,9 MB) y Q6_K (23,3 MB) permiten llevar el modelo a dispositivos embebidos o entornos sin acelerador.
- Generación de fragmentos de código Rust de forma auxiliar: el corpus de preentrenamiento dedicó 250M posiciones a código Rust, útil para experimentos de autocompletado a muy baja escala.
- Banco de pruebas de cuantización: la disponibilidad de F32, F8, Q6_K y Q4_K permite estudiar la degradación de precisión entre formatos (los cuantizados aún tienen precisión de benchmark no verificada).
- Experimentos de memoria n-gramática: útil para investigar cómo las tablas de n-gramas complementan al transformer en tareas de memoria local.

## Benchmarks y rendimiento

Evaluación propia sobre 3.000 preguntas de opción múltiple (500 por tarea), prompts zero-shot idénticos, selección por suma de log-probabilidades. La adivinación aleatoria uniforme promedia 37,5%.

| Modelo | Parámetros (transformer) | Precisión media | Compute estimado de preentrenamiento (PFLOP) |
|---|---|---|---|
| SparkV1 Chat | 9,21M | 40,3% | 104,5 |
| FineWeb 10M Base | 10,10M | 35,5% | 12,1 |
| Pythia 14M | 14,07M | 36,4% | 13.700 |
| Pythia 31M | 30,49M | 38,1% | 31.700 |
| Pythia 70M | 70,43M | 40,1% | 80.400 |
| GPT-2 | 124,44M | 42,3% | no disponible |
| SmolLM2 135M | 134,52M | 49,3% | 1.610.000 |
| SmolLM2 135M Instruct | 134,52M | 44,0% | 1.610.000 |
| LFM2-350M | 354,48M | 40,6% | 21.300.000 |
| Qwen2.5 0.5B Instruct | 494,03M | 52,4% | no disponible |

Desglose por tarea de SparkV1 Chat:

| Tarea | Precisión |
|---|---|
| ARC-Easy | 34,2% |
| OpenBookQA | 18,4% |
| PIQA | 55,2% |
| HellaSwag | 24,8% |
| WinoGrande | 50,8% |
| BoolQ | 58,4% |

SparkV1 respondió correctamente 144 preguntas más que FineWeb 10M Base (94 de ellas en BoolQ) y quedó a 8 respuestas de LFM2-350M (40,57%). En las 870 preguntas donde solo uno de los dos acertaba, Spark obtuvo 431 y LFM2 439. El eje de tamaño del gráfico excluye los 16,79M de n-gramas y la métrica refleja el checkpoint final de cada modelo.

## Requisitos de hardware

- Inferencia en CPU: soportada mediante RustingStrata; pesos de 104,5 MB (F32), 26,6 MB (F8), 23,3 MB (Q6_K) y 16,9 MB (Q4_K).
- VRAM estimada para inferencia: inferior a 1 GB en cualquiera de las cuantizaciones (no se han publicado cifras exactas de consumo en VRAM).
- Cabe en cualquier GPU de consumo, incluida la propia RTX 3060 de 12 GB usada para el entrenamiento; incluso tarjetas con menos de 2 GB son suficientes.
- Despliegue: RustingStrata (comando `rustingstrata chat --model <archivo.gguf> --temp 0`). Es necesario un build que acepte el campo `max_seq_len` de 32.768; los builds que esperan 2.048 posiciones fallan con `unsupported KazeT config field max_seq_len`.
- Se probaron los cuatro archivos GGUF con un parche de cargador local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media (benchmark SparkV1) | Licencia | Formato/disponibilidad |
|---|---|---|---|---|---|
| SparkV1 Chat | 9,21M transformer + 16,79M n-gramas | 32.768 | 40,3% | Apache 2.0 | GGUF en Hugging Face |
| FineWeb 10M Base | 10,10M | no disponible | 35,5% | no disponible | no disponible |
| Pythia 14M / 31M / 70M | 14,07M / 30,49M / 70,43M | 2.048 (estándar Pythia) | 36,4% / 38,1% / 40,1% | Apache 2.0 | pesos en safetensors |
| GPT-2 124M | 124,44M | 1.024 | 42,3% | MIT (según distribución original) | pesos ampliamente disponibles |
| LFM2-350M | 354,48M | no disponible | 40,6% | no disponible | no disponible |
| SmolLM2 135M Instruct | 134,52M | 8.192 (según model card estándar) | 44,0% | Apache 2.0 | safetensors y GGUF |

## Limitaciones y advertencias

- Solo soporta inglés, y su ajuste conversacional está pensado para conversaciones cortas; el rendimiento en chat abierto no ha sido medido.
- Riesgo alto de alucinación y respuestas incoherentes por el tamaño extremo: en OpenBookQA obtiene 18,4%, por debajo del azar uniforme (25% con 4 opciones).
- La evaluación se realizó con muestras conocidas de las mismas familias de benchmarks que vieron durante el entrenamiento; aunque se filtró el solapamiento, la exposición previa es posible y las puntuaciones no generalizan a tareas nuevas.
- Los cuantizados F8, Q6_K y Q4_K pasaron comprobaciones de conversión y generación, pero su precisión en benchmark no está verificada; solo F32 conserva los pesos evaluados.
- La model card advierte de que los pesos retienen el entrenamiento original y el modelo puede presentarse como «Kaze».
- El campo de configuración `max_seq_len` de 32.768 exige un cargador compatible; builds estándar fallan al cargar.
- Los datasets de entrenamiento originales no se publican, lo que limita la reproducción exacta.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción.
- Las tablas de n-gramas (16,79M valores) no aparecen en el eje de tamaño de la comparativa; comparaciones directas por «parámetros» pueden inducir a error.

## Enlaces

- Hugging Face: https://huggingface.co/rusting-studio/KazeT-10m-A7.6M
- Pesos F32: https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-F32.gguf
- Pesos F8: https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-F8.gguf
- Pesos Q6_K: https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-Q6_K.gguf
- Pesos Q4_K: https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-Q4_K.gguf
- Repositorio de entrenamiento: https://github.com/RustingStudio/KazeTraining
- Guía de entrenamiento 10M: https://github.com/RustingStudio/KazeTraining/tree/main/models/kaze-t1-10m
- Artículo referenciado en etiquetas: arXiv:2001.08361 (Scaling Laws for Neural Language Models)
