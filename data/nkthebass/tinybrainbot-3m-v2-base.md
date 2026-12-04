# nkthebass/tinybrainbot-3m-v2-base

## Resumen

TinyBrainBot-3M-v2-Base es un modelo de lenguaje base de 2.942.928 parámetros (2,94 millones) entrenado desde cero por el autor independiente nkthebass, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un `LlamaForCausalLM` estándar, sin código personalizado, lo que garantiza compatibilidad directa con el ecosistema transformers y con implementaciones de inferencia como llama.cpp o TGI. Es la segunda versión del TinyBrainBot-3M original, reconstruida con un enfoque explícito en el equilibrio: prioriza conocimiento general, sentido común y preguntas y respuestas, manteniendo a la vez un rendimiento aritmético razonable ante formulaciones no vistas durante el entrenamiento.

El modelo se entrenó sobre 6.050 millones de tokens en tres fases: 4.720 millones heredados del pretraining del modelo original, 810 millones de nuevo pretraining y 510 millones de decaimiento final. La arquitectura es un transformer decoder-only con hidden size de 144, 10 capas, 3 cabezas de consulta de 48 dimensiones con una única cabeza KV (GQA), SwiGLU de 416, RMSNorm y RoPE. El vocabulario es un BPE a nivel de byte de 4.096 tokens entrenado específicamente para este modelo, con dígitos separados uno por token y espacios preservados exactamente. La longitud de contexto es de 1.024 tokens.

Su relevancia es fundamentalmente experimental y educativa: demuestra qué rendimiento se puede alcanzar en tareas de razonamiento básico, sentido común y aritmética con menos de 3 millones de parámetros, compitiendo en la Open SLM Leaderboard con otros modelos de tamaño similar. No es un modelo apto para producción conversacional ni para tareas complejas, pero sí un banco de pruebas útil para estudiar escalado, mezclas de datos y evaluación de modelos extremadamente pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LlamaForCausalLM), 10 capas, hidden 144, GQA (3 cabezas Q de 48, 1 cabeza KV), SwiGLU 416, RMSNorm, RoPE |
| Parámetros totales | 2.942.928 (2,35M no-embedding + 0,59M embedding atado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | F16 (GGUF); Q8_0 no es posible porque el hidden size (144) no es múltiplo de 32 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (F16, ~6 MB) |
| Vocabulario | BPE a nivel de byte, 4.096 tokens, dígitos uno por token, espacios preservados |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only convencional con la configuración estándar de Llama, sin modificaciones arquitectónicas. Usa 10 capas con hidden size de 144, group query attention con 3 cabezas de consulta de 48 dimensiones y una sola cabeza KV, FFN SwiGLU de dimensión 416, normalización RMSNorm y embeddings rotatorios (RoPE). El vocabulario de 4.096 tokens fue entrenado específicamente para este modelo con BPE a nivel de byte, con la particularidad de que cada dígito ocupa un token propio y los espacios se preservan de forma exacta, una decisión orientada a facilitar el razonamiento aritmético y la reproducción fiel de formatos numéricos. El embedding está atado al peso de salida (tied embedding) y aporta 0,59M de los parámetros totales.

El entrenamiento totalizó 6.050 millones de tokens en tres tramos. Los primeros 4.720 millones corresponden al pretraining del TinyBrainBot-3M-Base original (hasta su paso 36.000). A continuación se añadieron 810 millones de tokens de nuevo pretraining con una mezcla que incluía un 25% de preguntas y respuestas y hechos (conjuntos destilados de texto plano), un 20% de aritmética en múltiples formatos, un 15% de texto cotidiano, procedimientos y sentido común (Cosmopedia WikiHow más destilados), un 13% de Cosmopedia Stanford y OpenStax, un 12% de TinyStories, un 10% de FineWeb-Edu y un 5% de introducciones de Wikipedia. La fase final de decaimiento de 510 millones de tokens reforzó preguntas y respuestas y hechos (31,3%, incluyendo GooAQ), texto cotidiano (22%) y texto de libros de texto escolares. Los pesos se reemplazaron el 28 de noviembre de 2026: se mantuvieron los mismos primeros 5.530 millones de tokens y solo se rehízo el decaimiento final de 510 millones, añadiendo preguntas y respuestas de ciencia escolar y texto de libros de texto, lo que elevó ARC-Easy de 33,38 a 37,21 y ARC-Challenge de 22,53 a 25,00.

## Capacidades

- Generación de texto en inglés: continuación de texto corto y simple, propio de un modelo base sin ajuste conversacional.
- Razonamiento de sentido común básico: responde a preguntas de conocimiento general y situaciones cotidianas (HellaSwag, PIQA).
- Preguntas y respuestas factuales: conocimiento extraído de Wikipedia, FineWeb-Edu y conjuntos destilados de preguntas y respuestas.
- Aritmética de nivel escolar: resuelve problemas de suma, resta y operaciones básicas en múltiples formatos, incluyendo historias aritméticas, tablas, distractores y formatos numéricos con comas o dinero.
- Comprensión de texto instructivo y procedimental: texto de tipo how-to y recetas (Cosmopedia WikiHow).
- Narración simple: capacidad de generar historias cortas y coherentes, heredada del corpus TinyStories.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking, visión ni audio.
- Multilingüe: únicamente inglés.

## Casos de uso

- Investigación sobre escalado de modelos: sirve como punto de referencia reproducible para estudiar qué capacidades emergen con menos de 3 millones de parámetros y cómo afecta la mezcla de datos al rendimiento en tareas específicas. Es adecuado porque su arquitectura estándar y su licencia permisiva permiten reentrenarlo y modificarlo sin restricciones.
- Evaluación de mezclas de datos: el autor documenta con detalle la composición del corpus y los resultados por fase, lo que convierte al modelo en un caso de estudio para experimentar con proporciones de datos de aritmética, sentido común y conocimiento factual.
- Enseñanza de fundamentos de LLM: por su tamaño mínimo (menos de 3M de parámetros y pesos de pocos megabytes), se puede cargar, inspeccionar y ejecutar en cualquier portátil, lo que lo hace idóneo para demostraciones didácticas sobre tokenización, atención o generación autoregresiva.
- Pruebas de infraestructura de inferencia: al ser un Llama estándar con GGUF F16 de 6 MB, permite validar pipelines de despliegue (llama.cpp, LM Studio, Jan, TGI) sin coste de hardware y comprobar la integración con transformers antes de escalar a modelos mayores.
- Generación de texto de relleno controlado: puede producir continuaciones cortas y simples en inglés para pruebas de interfaz, datos sintéticos de baja fidelidad o validación de formateadores, siempre que no se requiera coherencia prolongada.
- Benchmarking de aritmética elemental: con sus resultados documentados en ArithMark-3 y en conjuntos retenidos (historias de Gemma y Llama, formatos numéricos alternativos), sirve para comparar metodologías de evaluación aritmética en modelos pequeños.
- Prototipado de evaluación de sesgos y alucinación: su naturaleza de modelo base y su vocabulario controlado permiten estudiar cómo se manifiestan las alucinaciones y los sesgos en modelos de muy baja capacidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (zero-shot, conjuntos de test completos, acc_norm, no verificados):

| Modelo | Parámetros | Int Index | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-3 |
|---|--:|--:|--:|--:|--:|--:|--:|
| TinyBrainBot-3M-v2-Base | 2,94M | 11,36 | 27,38 | 37,21 | 25,00 | 56,58 | 44,60 |
| GPT-S3-3M | 2,97M | 9,61 | 27,68 | 34,76 | 23,12 | 57,02 | 39,10 |
| Tokle-3M | 2,91M | 8,91 | 27,20 | 34,85 | 23,98 | 55,01 | 40,80 |
| pulvis-v2 | 2,96M | 8,62 | 27,93 | 31,86 | 22,78 | 56,86 | 37,40 |
| Purrence-3M | 2,99M | 8,49 | 27,81 | 34,55 | 23,63 | 56,64 | 34,80 |

Precisión bruta (raw acc) del modelo: Int Index 11,22; HellaSwag 26,87; ARC-E 39,56; ARC-C 19,62; PIQA 57,67; ArithMark-3 44,60.

Resultados en conjuntos aritméticos retenidos (no usados en entrenamiento, acc_norm):

| Conjunto retenido | Puntuación |
|---|--:|
| ArithMark-3 (público, referencia) | 44,6 |
| Historias aritméticas escritas por Gemma (544) | 34,2 |
| Historias aritméticas escritas por Llama (1.093) | 38,3 |
| 23 temas aritméticos ausentes en ArithMark-3, nuevas formulaciones (1.380) | 40,7 |
| Posiciones desconocidas, distractores, tablas, diseños (480) | 36,0 |
| Formatos numéricos retenidos: números grandes / comas / dinero | 40,1 / 46,9 / 44,5 |
| Ecuaciones desnudas de ArithMark-3 ("43 + 19 =") | 31,1 |
| ArithMark-2 | 28,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable. En F16 ocupa unos 6 MB de pesos; en la práctica cabe en cualquier GPU con más de 100 MB libres, incluida una iGPU.
- GPU recomendadas: cualquier GPU moderna, incluidas GTX 1050, RTX 3050, RTX 4090, A100 o H100; no requiere aceleración dedicada.
- Cabe en cualquier GPU de consumo e incluso en CPU sin problema; también puede ejecutarse en Raspberry Pi o dispositivos embebidos.
- Opciones de despliegue: transformers (AutoModelForCausalLM), llama.cpp, LM Studio, Jan, text-generation-inference (TGI). El archivo GGUF F16 (`tinybrainbot-3m-v2-base-F16.gguf`, 6 MB) está pensado para llama.cpp, LM Studio y Jan.
- Latencia y throughput: no se han publicado mediciones. Por el tamaño del modelo, la latencia será de milisegundos en cualquier hardware moderno, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Int Index | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-3 | Licencia |
|---|--:|--:|--:|--:|--:|--:|--:|--:|---|
| TinyBrainBot-3M-v2-Base | 2,94M | 1.024 | 11,36 | 27,38 | 37,21 | 25,00 | 56,58 | 44,60 | Apache 2.0 |
| GPT-S3-3M | 2,97M | no disponible | 9,61 | 27,68 | 34,76 | 23,12 | 57,02 | 39,10 | no disponible |
| Tokle-3M | 2,91M | no disponible | 8,91 | 27,20 | 34,85 | 23,98 | 55,01 | 40,80 | no disponible |
| pulvis-v2 | 2,96M | no disponible | 8,62 | 27,93 | 31,86 | 22,78 | 56,86 | 37,40 | no disponible |
| Purrence-3M | 2,99M | no disponible | 8,49 | 27,81 | 34,55 | 23,63 | 56,64 | 34,80 | no disponible |

Los datos de los modelos comparables proceden de la Open SLM Leaderboard según la model card. TinyBrainBot-3M-v2-Base lidera la comparativa en el índice de inteligencia, ARC-Easy, ARC-Challenge y ArithMark-3, mientras que GPT-S3-3M le supera ligeramente en HellaSwag y PIQA.

## Limitaciones y advertencias

- Es un modelo base: continúa texto y no mantiene conversaciones. No debe usarse como chatbot sin ajuste adicional.
- Con 2,94M de parámetros, la coherencia del texto generado es muy limitada; se esperan continuaciones cortas y simples, con frecuentes incoherencias en pasajes largos.
- Riesgo elevado de alucinación: el conocimiento factual es escaso y poco fiable, derivado de un corpus de entrenamiento pequeño y de conjuntos destilados.
- Solo soporta inglés; no hay capacidades multilingües.
- Ventana de contexto de 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- La cuantización Q8_0 no es posible por la dimensión del hidden size (144 no es múltiplo de 32); solo se ofrece F16 en GGUF.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; deben tomarse con cautela.
- Los pesos se reemplazaron el 28 de noviembre de 2026 respecto a la primera subida, por lo que resultados y comportamientos citados en terceros pueden referirse a la versión anterior.
- Licencia Apache 2.0: permite uso comercial, pero la baja calidad del modelo lo hace inadecuado para producción real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-3m-v2-base
- Modelo predecesor: https://huggingface.co/nkthebass/tinybrainbot-3m-base
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset Orca Math Word Problems: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset SmolLM Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset GooAQ: https://huggingface.co/datasets/sentence-transformers/gooaq
