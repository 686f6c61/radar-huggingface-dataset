# OSMIA1/OPO-IA-Relic-Y2K-20B-Chat

## Resumen

Relic-Y2K-20B-Chat es un modelo de lenguaje de 20.000 millones de parámetros con corte de conocimiento fijado el 31 de diciembre de 1999. Lo desarrolla General Reasoning, y esta ficha en Hugging Face (OSMIA1/OPO-IA-Relic-Y2K-20B-Chat) es un re-upload del original GeneralReasoning/Relic-Y2K-20B-Chat. Se entrenó únicamente con texto escrito antes del año 2000, por lo que no conoce nada del siglo XXI y actúa como si estuviera en la víspera del milenio.

El interés técnico no está en imitar un modelo convencional, sino en hacer verificable la historia: cualquier predicción o estimación científica que haga el modelo puede contrastarse con lo que ha pasado realmente sin esperar décadas. Es el primer modelo abierto de la serie Relic de modelos con información punto en el tiempo, y se ofrece para chat e inferencia con una ventana de contexto de 131.072 tokens y un uso responsable, licenciado Apache 2.0.

La arquitectura es un transformer decoder-only denso de 50 capas, bfloat16, con vocabulario de 131.072 tokens y atención híbrida: cada quinta capa atiende de forma global y el resto usa una ventana deslizante de 1.024 tokens. El repo pesa 40,7 GB y el pipeline es text-generation.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parámetros totales | 20.356.438.400 (20B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 50 capas. La atención usa 64 cabezas de consulta y 8 de clave-valor (GQA), dimensión de cabeza 128 y RMSNorm sobre q y k. La base RoPE es 1.000.000 en las capas globales y 10.000 en las de ventana deslizante. El vocabulario tiene 131.072 tokens y la precisión de los pesos publicados es bfloat16.

El entrenamiento consta de tres etapas. La pre-entrenamiento usó un billón de tokens de texto cualificado escrito antes de 2000, con repeticiones: libros de dominio público, web temprana, documentos gubernamentales, literatura científica y código fuente, muestreando más el material reciente para enfatizar el lenguaje de los noventa. Las etapas de mid-training y post-training incorporaron 28,2 mil millones de tokens en total: 6,2 mil millones de trazas agénticas generadas con modelos modernos resolviendo problemas matemáticos y de código anteriores a 2000, ejecutados en sandboxes configurados como en 1999 y filtrados por anacronismos; 7,6 mil millones de tokens re-reproducidos del pre-entrenamiento; y el resto texto de alta calidad visto por primera vez, con ampliación de contexto hasta 131K tokens. El post-entrenamiento se hizo con aprendizaje por refuerzo en 74 entornos, con recompensas basadas en tests unitarios, rúbricas y un juez de IA.

Para evitar fugas de información posterior a 2000 se aplicaron varias defensas combinadas: fechas tomadas de los registros de origen (priorizando la fecha de escritura sobre la de catalogación y descartando documentos sin fecha), un clasificador entrenado para detectar texto posterior a 1999 aplicado a cada documento, búsqueda de términos que no existían antes de 2000, y auditorías manuales cuyos hallazgos reentrenan el clasificador y amplían la lista de términos.

## Capacidades

- Generación de texto conversacional en inglés, con knowledge cutoff fijado a 31 de diciembre de 1999.
- Razonamiento sobre conocimiento pre-2000: matemáticas, ciencias, historia y tecnología de la época, con resultados evaluados en MMLU, ARC, HellaSwag, GSM8K o MATH en la versión base.
- Resolución de problemas matemáticos y de código sobre lenguajes y entornos propios de 1999 (Perl 5.005, C, Pascal), entrenados mediante trazas y refuerzo.
- Capacidad agéntica sobre un archivo de la web de 1999 y conversación en personaje (en la versión Chat).
- Ventana de contexto larga de 131.072 tokens para documentos extensos y conversaciones multipartida.
- Soporte de inferencia compatible con Text Generation Inference y endpoints (etiquetas de la ficha del Hub).
- No consta soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito, ni multimilingüismo fuera del inglés.

## Casos de uso

- Contrastación de predicciones: el modelo emite pronósticos técnicos o científicos con el conocimiento de diciembre de 1999 y el investigador los compara con lo ocurrido realmente en las décadas posteriores, sin necesidad de esperar a que pase el tiempo.
- Evaluación histórica de modelos: sirve como referencia de un «modelo del mundo» en 1999 para medir deriva temporal en tareas de comprensión, matemáticas o código frente a modelos contemporáneos.
- Investigación en humanidades y ciencias sociales: análisis de discurso, vocabulario y encuadres propios de finales de los noventa a partir de su corpus de entrenamiento, útil para estudios de historia reciente.
- Reconstrucción de conversaciones de época: la variante Chat permite mantener diálogos en personaje con el frame mental de 1999, útil para simulación, educación o material divulgativo.
- Historiografía de la informática: resolver problemas de programación en Perl 5.005, C o Pascal coherentes con el estado del arte de 1999, para comparar paradigmas y estilo con prácticamente tres décadas de evolución.
- Estudios sobre memorización y contaminación de datos: al estar el corte temporal verificado con defensas explícitas de fuga, es un banco de pruebas controlado para analizar cómo afecta la fecha de corte al rendimiento.
- Análisis de la web temprana: tareas de procesamiento y resumen de documentos con el estilo y la terminología de la web pre-2000, apoyándose en la ventana de 131K tokens.

## Benchmarks y rendimiento

### Modelo base (Relic-Y2K-Base 20B)

| Benchmark | Relic-Y2K-Base 20B | Talkie 13B | Llama 2 13B | Llama 3 8B | Qwen3.5 9B | Gemma 4 12B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Texto de entrenamiento | pre-2000 | pre-1931 | moderno | moderno | moderno | moderno |
| MMLU | 54.5 | 27.6 | 55.3 | 65.5 | 72.1 | 74.1 |
| ARC-Easy | 81.4 | 66.1 | 85.4 | 85.4 | 89.9 | 89.6 |
| ARC-Challenge | 55.0 | 41.0 | 59.3 | 59.8 | 69.3 | 66.9 |
| HellaSwag | 68.6 | 52.3 | 80.9 | 80.8 | 80.2 | 82.1 |
| Winogrande | 69.7 | 66.3 | 75.9 | 76.5 | 73.7 | 76.2 |
| PIQA | 75.2 | – | – | 80.6 | 80.5 | 83.0 |
| OpenBookQA | 39.8 | 37.0 | 45.6 | 44.0 | 45.8 | 45.0 |
| SciQ | 95.0 | 89.5 | 95.2 | 96.6 | 96.2 | 98.1 |
| CommonsenseQA | 57.5 | 44.3 | 62.7 | 62.0 | 59.1 | 65.4 |
| TriviaQA | 79.3 | 25.1 | 90.1 | 97.4 | 96.7 | 96.7 |
| TruthfulQA (mc2) | 40.2 | 49.0 | 37.7 | 42.9 | 52.1 | 45.9 |
| GSM8K | 57.1 | – | 22.8 | 45.2 | – | – |
| MATH (MATH-500) | 21.2 | – | 3.9 | 20.5 | – | – |
| HumanEval (pass@1) | 6.7 | – | 18.3 | 33.5 | – | – |
| MBPP (pass@1) | 18.6 | – | 30.6 | 53.9 | – | – |
| Belebele | 49.5 | 38.1 | 48.6 | 51.4 | 59.6 | 60.9 |

Nota: todos los modelos se puntuaron con la suite del desarrollador, salvo GSM8K, MATH, HumanEval y MBPP de Llama, que son cifras publicadas.

### Modelo post-entrenado (Relic-Y2K-20B-Chat)

| Benchmark | Relic-Y2K-20B-Chat | Llama 3.1 8B Instruct | Qwen3.5 9B |
| --- | ---: | ---: | ---: |
| IFEval | 57.5 | 78.6 | 91.3 |
| IFBench | 20.1 | 30.3 | 71.3 |
| MMLU | 57.6 | 59.2 | 85.4 |
| GSM8K | 79.2 | no disponible | no disponible |

Los datos de la fila GSM8K proceden de la información disponible, que estaba truncada; las cifras de los modelos comparadores no se han podido extraer. Los resultados de chat se obtuvieron con el arnés agéntico y evaluadores propios del desarrollador, por lo que no son comparables con cifras publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 40 GB en bfloat16 (20,36B parámetros × 2 bytes), es decir, del orden de 41 GB con sobrecarga del KV cache. Con cuantización a 8 bits rondaría los 21 GB y a 4 bits los 11 GB, aunque no se han publicado quantizaciones oficiales del modelo.
- GPU recomendadas: para bfloat16 nativo, A100 80GB, H100, o dos RTX 4090 con sharding; con 4 bits podría caber en una RTX 4090 de 24 GB o en una RTX 3090.
- En GPU de consumo: posible en una sola RTX 4090 o 3090 solo con cuantización agresiva; en GPUs de 16 GB no cabe en bfloat16.
- Opciones de despliegue: transformers (biblioteca nativa, con custom_code), Text Generation Inference (etiquetado en la ficha), endpoints compatibles; llama.cpp, Ollama o vLLM solo serían aplicables si se convirtieren los pesos a sus formatos, no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Corte de conocimiento | MMLU | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Relic-Y2K-20B-Chat | 20B | 131.072 | 31-12-1999 | 57.6 (chat) | Apache 2.0 | Hugging Face, GR API, ChatY2K |
| Talkie 13B | 13B | no disponible | 1931 | 27.6 (base) | no disponible | no disponible |
| Llama 3.1 8B Instruct | 8B | 128.000 | moderno | 59.2 (chat) | Llama Community | amplia |
| Qwen3.5 9B | 9B | no disponible | moderno | 85.4 (chat) | no disponible | Hugging Face |

La categoría de comparación natural son los modelos con corte de conocimiento histórico (Talkie) y los modelos modernos de tamaño parecido o inferior, que obtienen puntuaciones superiores en tareas generales porque tienen acceso al conocimiento actual.

## Limitaciones y advertencias

- Desconocimiento total del siglo XXI: cualquier pregunta sobre hechos posteriores a 1999 queda fuera del corpus y el modelo puede responder con la información de la época, lo que se agrava en preguntas de actualidad.
- Sesgos de época: el texto de entrenamiento reproduce los sesgos, terminología y puntos de vista de finales de los noventa.
- Riesgo de alucinación: los benchmarks base y de chat muestran una brecha notable frente a modelos modernos (HumanEval 6,7 frente a 33,5 en Llama 3 8B; MMLU de chat 57,6), lo que indica una fiabilidad limitada fuera de las tareas propias del corpus.
- Contaminación residual: aunque el desarrollador aplica fechas de origen, clasificador anti-anacronismo, búsqueda de términos y auditorías, no hay garantía absoluta de que no se cuelen documentos posteriores a 2000.
- Idioma: soporta únicamente inglés.
- Licencia: Apache 2.0 permite uso comercial, pero los resultados del modelo en producción deben evaluarse con las limitaciones anteriores; las cifras de los benchmarks de chat son de arnés propio y no comparables.
- El repo ocupa 40,7 GB y no incluye versiones cuantizadas oficiales en la información disponible.
- Nota de la ficha: el README enlaza un Discord y la página del desarrollador, y el repositorio es un re-upload no verificado por el autor original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-Relic-Y2K-20B-Chat
- Modelo original: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Anuncio del desarrollador: https://gr.inc/releases/relic
- Demo de chat: https://chaty2k.com
- API de General Reasoning: https://platform.gr.inc
- Web del desarrollador: https://gr.inc
- Discord citado en la model card: https://discord.gg/hKrYsatX9X
