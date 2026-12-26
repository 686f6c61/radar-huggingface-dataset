# rusting-studio/SparkV1-10M-A7M

## Resumen
SparkV1-10M-A7M es un modelo de lenguaje conversacional en inglés desarrollado por Rusting Studio, entrenado desde cero en una única GPU RTX 3060 de 12 GB. Es un experimento de arquitectura híbrida que combina atención local, atención latente global, estado recurrente, Mixture of Recursions (bloques compartidos que se ejecutan hasta tres veces) y Mixture of Experts, junto con tablas de memoria n-gram aprendidas. Con tan solo 9,21M de parámetros de transformer (25,99M de valores almacenados incluyendo las tablas n-gram), busca acercarse al rendimiento de GPT-2 124M en tareas de opción múltiple (40,3% frente a 42,3% en una evaluación de 3.000 preguntas).

El modelo es relevante por su propuesta de eficiencia extrema: demuestra que una arquitectura recurrente con enrutamiento selectivo y memoria n-gram puede acercarse a modelos 10 veces más grandes usando presupuesto de cómputo muy reducido (104,5 PFLOP estimados frente a 12,1 PFLOP de FineWeb 10M Base o los 80.400 PFLOP de Pythia 70M). Se distribuye en GGUF para ejecución en CPU mediante el runtime propio RustingStrata, con soporte de contexto de 32.768 posiciones y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Mixture of Recursions (bloques recurrentes compartidos), Mixture of Experts y memoria n-gram; atención local + atención latente global + estado recurrente |
| Parámetros totales | 25.991.608 valores almacenados (9,21M parámetros de transformer + 16,79M valores n-gram) |
| Parámetros activos | 6,84M de pesos de transformer activos por token (más las lecturas n-gram: 128 por token) |
| Longitud de contexto | 32.768 posiciones |
| Tipos de cuantización | F32, F8 (E4M3FN en tensores I8 con escalado), Q6_K, Q4_K (k-quants de precisión mixta) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contiene pesos, tokenizador, umbrales de enrutamiento, tablas n-gram y plantilla de conversación) |

## Arquitectura y entrenamiento
El modelo tiene seis bloques transformer, de los cuales dos pueden ejecutarse hasta tres veces mediante un mecanismo de Mixture of Recursions controlado por compuertas aprendidas que deciden qué tokens continúan el bucle. Cada bloque de bucle emplea Mixture of Experts con un experto compartido y dos expertos enrutados de un total de ocho por token. La conversación se procesa combinando atención local, atención latente global y estado recurrente; además, ocho tablas con hash aportan patrones aprendidos de pares y triples de tokens. El tokenizador tiene 8.192 entradas.

El entrenamiento se realizó desde cero en una RTX 3060 con 12 GB de VRAM, cubriendo 2.280 millones de posiciones de token en 556.201 actualizaciones con ventanas de 512 tokens. Los primeros 500M de posiciones se dividieron a partes iguales entre código Rust e inglés de FineWeb-Edu; después se mezcló FineWeb-Edu, Cosmopedia v2 y más código Rust. Para el ajuste conversacional se eliminó la cabeza de predicción auxiliar y se congelaron las tablas n-gram, entrenando sobre respuestas del asistente, ranking de respuestas plausibles a preguntas de ciencia y práctica de aritmética y correcciones.

## Capacidades
- Generación de texto y conversación corta en inglés.
- Enrutamiento selectivo adaptativo por token (Mixture of Recursions y MoE) para asignar más cómputo a ciertos tokens.
- Memoria de patrones n-gram mediante tablas con hash de pares y triples de tokens.
- Selección de respuestas en tareas de opción múltiple y resolución de preguntas de sentido común y ciencia.
- Práctica de aritmética básica y correcciones durante la fase de ajuste conversacional.
- No soporta vision, audio, tool calling ni razonamiento en varios pasos (no disponible).
- Capacidad multilingüe limitada al inglés.

## Casos de uso
- Experimentación educativa en arquitecturas híbridas: el modelo sirve para estudiar cómo interactúan Mixture of Recursions, MoE y memoria n-gram en un modelo entrenable en una única GPU de consumo.
- Evaluación de nuevas técnicas de tokenización o de tablas n-gram: el modelo usa un tokenizador de 8.192 entradas y permite comparar el impacto de la memoria aprendida frente al cómputo puro.
- Chat conversacional ligero en CPU: mediante RustingStrata se pueden ejecutar conversaciones cortas en inglés en hardware sin GPU, útil en entornos embebidos o como demos interactivas.
- Investigación sobre eficiencia energética y de cómputo: permite validar técnicas de reducción de parámetros activos (6,84M por token) frente a modelos densos equivalentes.
- Base para prototipos de modelos pequeños en dominios cerrados (preguntas de ciencia, sentido común): con sus puntuaciones en BoolQ (58,4%) puede servir como punto de partida para ajustes específicos.
- Pruebas de evaluación de benchmarks en modelos de menos de 10M de parámetros activos: el modelo aporta cifras concretas (40,3% global en 3.000 preguntas) para calibrar estudios de escala.
- Integración como componente de texto en demos que requieran un runtime GGUF en CPU con bajo uso de memoria (16,9 MB en Q4_K).

## Benchmarks y rendimiento

Evaluación de 3.000 preguntas de opción múltiple (500 por tarea), con prompts zero-shot idénticos y selección del log-probabilidad sumado:

| Modelo | Parámetros de transformer | Acierto global |
|---|---|---|
| SparkV1 Chat | 9,21M | 40,3% |
| FineWeb 10M Base | 10,10M | 35,5% |
| Pythia 14M | 14,07M | 36,4% |
| Pythia 31M | 30,49M | 38,1% |
| Pythia 70M | 70,43M | 40,1% |
| GPT-2 124M | 124,44M | 42,3% |
| SmolLM2 135M | 134,52M | 49,3% |
| SmolLM2 135M Instruct | 134,52M | 44,0% |
| LFM2-350M | 354,48M | 40,6% |
| Qwen2.5 0.5B Instruct | 494,03M | 52,4% |

Desglose de SparkV1 por tarea:

| Tarea | Acierto |
|---|---|
| ARC-Easy | 34,2% |
| OpenBookQA | 18,4% |
| PIQA | 55,2% |
| HellaSwag | 24,8% |
| WinoGrande | 50,8% |
| BoolQ | 58,4% |

La adivinación aleatoria uniforme promedia 37,5%. La comparativa incluye modelos preentrenados y ajustados con instrucciones, y el propio autor advierte de que Spark vio ejemplos de entrenamiento de las mismas familias de benchmarks; los resultados miden selección de respuestas sobre una muestra familiar y dicen poco sobre chat abierto.

## Requisitos de hardware
- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU mediante RustingStrata, sin necesidad de GPU.
- VRAM/espacio según cuantización (tamaños reales de archivo GGUF): F32 104,5 MB, F8 26,6 MB, Q6_K 23,3 MB, Q4_K 16,9 MB.
- GPU: el entrenamiento se hizo en una RTX 3060 de 12 GB; para inferencia cabe sobradamente en cualquier GPU de consumo, incluso las más básicas, y también en RAM de sistema.
- Despliegue: runtime RustingStrata (`rustingstrata chat --model <archivo.gguf> --temp 0`), con soporte de los formatos GGUF publicados. El repositorio ocupa 1,5 GB.
- Requisito de compatibilidad: usar una build que acepte la longitud de contexto de 32.768 posiciones; compilar RustingStrata desde la rama main si una versión antigua rechaza el contexto.
- Latencia y throughput: no disponible.
- Precisión verificada: los archivos más pequeños (F8, Q6_K, Q4_K) pasan pruebas de conversión y generación, pero su precisión en benchmarks no está verificada; solo F32 conserva los pesos evaluados.

## Comparativa con modelos similares

| Modelo | Parámetros (transformer) | Acierto global | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| SparkV1 Chat | 9,21M | 40,3% | Apache 2.0 | GGUF, runtime RustingStrata |
| FineWeb 10M Base | 10,10M | 35,5% | no disponible | no disponible |
| Pythia 14M | 14,07M | 36,4% | no disponible | no disponible |
| GPT-2 124M | 124,44M | 42,3% | no disponible | no disponible |
| LFM2-350M | 354,48M | 40,6% | no disponible | no disponible |
| SmolLM2 135M Instruct | 134,52M | 44,0% | no disponible | no disponible |

SparkV1 aventaja a FineWeb 10M Base en 144 respuestas correctas (94 de ellas en BoolQ), aunque el autor atribuye la diferencia a más datos de entrenamiento y ajuste conversacional. Frente a LFM2-350M la diferencia es de ocho respuestas a favor de LFM2, dentro de un margen que el autor considera no concluyente. No se dispone de datos comparativos de contexto, cuantizaciones ni latencia para los modelos alternativos.

## Limitaciones y advertencias
- Sesgos y calidad: al ser un modelo entrenado en una única GPU con 2.280M posiciones de token, la cobertura lingüística y de conocimiento es muy reducida; solo soporta inglés.
- Riesgo de alucinación: alto para un modelo de este tamaño, especialmente en conversación abierta; las evaluaciones se limitan a selección de respuestas sobre opción múltiple.
- Contaminación de benchmarks: el modelo vio ejemplos de entrenamiento de las mismas familias de benchmarks; aunque se filtró el solapamiento, persiste exposición previa. Los resultados no deben interpretarse como rendimiento general.
- Contexto: aunque el metadato declara 32.768 posiciones, la calidad en contextos largos no está verificada y el ajuste conversacional se realizó con ventanas de 512 tokens.
- Cuantizaciones: F8, Q6_K y Q4_K pasaron pruebas de conversión y generación, pero su precisión en benchmarks no está verificada; solo F32 representa los pesos evaluados.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantía alguna sobre el rendimiento en producción.
- Denominación: los pesos son anteriores al cambio de nombre del proyecto, por lo que el modelo puede presentarse como "Kaze".
- Datasets de entrenamiento originales no incluidos en el repositorio de entrenamiento.
- No hay evidencia de soporte de tool calling, agentes ni capacidades multimodales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rusting-studio/SparkV1-10M-A7M
- Peso F32: https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-F32.gguf?download=true
- Peso F8: https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-F8.gguf?download=true
- Peso Q6_K: https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-Q6_K.gguf?download=true
- Peso Q4_K: https://huggingface.co/rusting-studio/SparkV1-10M-A7M/resolve/main/SparkV1-10M-A7M-chat-Q4_K.gguf?download=true
- Runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Repositorio de entrenamiento SparkTraining: https://github.com/RustingStudio/SparkTraining
- Guía de entrenamiento 10M: https://github.com/RustingStudio/SparkTraining/tree/main/models/spark-v1-10m
- Referencia arXiv (etiqueta del modelo): arxiv:2001.08361
- Imagen de benchmarks: accuracy-size.png (en la model card)
- Imagen de arquitectura: architecture.png (en la model card)
