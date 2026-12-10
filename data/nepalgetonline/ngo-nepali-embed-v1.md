# nepalgetonline/ngo-nepali-embed-v1

## Resumen

ngo-nepali-embed-v1 es un modelo de embeddings de texto especializado en recuperación cross-script para nepalí, desarrollado por Nepal Get Online. Se trata de un fine-tune contrastivo con soporte Matryoshka del modelo base google/embeddinggemma-2 (Apache-2.0), entrenado para recuperar documentos en escritura devanagari a partir de consultas en nepalí romanizado, devanagari e inglés. Resuelve un problema concreto y poco cubierto: en escenarios reales de búsqueda y RAG en Nepal, muchas consultas llegan en nepalí romanizado (por ejemplo, "kathmandu dekhi pokhara bus") contra bases de conocimiento en devanagari, y los embeddings multilingües genéricos rinden mal en esa conversión de escritura.

El modelo tiene 744,4 millones de parámetros y entrena únicamente el codificador de texto, manteniendo congeladas las ramas de visión y audio del modelo base. Ofrece dimensiones nativas de 768 y truncamiento Matryoshka a 512 y 256 dimensiones, lo que permite reducir el coste de almacenamiento y búsqueda vectorial manteniendo buena parte del rendimiento. Su ventana de contexto y su licencia permisiva (Apache-2.0) lo hacen apto para despliegue comercial.

Es relevante ahora porque cubre un hueco que los grandes modelos de embeddings multilingües no atienden bien: la normalización implícita entre escrituras para una lengua de bajos recursos como el nepalí, con mejoras medidas y publicadas frente a alternativas populares en la tarea específica de recuperación romanizado a devanagari.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tune de google/embeddinggemma-2, solo codificador de texto) |
| Parametros totales | 744.371.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | nepalí (devanagari y romanizado), inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 1,39 GiB) |
| Dimensiones de embedding | 768 nativas, Matryoshka 512 y 256 |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-2 y aplica un fine-tune contrastivo con aprendizaje Matryoshka sobre el codificador de texto; las ramas de visión y audio del modelo base permanecen congeladas. El entrenamiento utilizó 45.244 pares de recuperación, con 1.000 pares reservados para validación interna. La composición del dataset combina cuatro fuentes: Aksharantar (11.647 frases sintéticas y 7.985 palabras, CC-BY-4.0/CC0), Aya en nepalí (3.627 en devanagari, 3.628 romanizado, 2.885 romanizado informal y 3.640 cross-script, Apache-2.0), FineWeb-2 (7.759 pares romanizado y 3.873 devanagari a devanagari, ODC-By 1.0, usado solo en entrenamiento y validación interna) y 200 pares bilingües propios de la organización (devanagari, romanizado e inglés, CC-BY-4.0).

La innovación principal es el entrenamiento cross-script explícito: el modelo aprende a alinear consultas en nepalí romanizado con pasajes en devanagari, algo que los embeddings multilingües estándar no capturan bien. El soporte Matryoshka permite truncar el vector de 768 a 512 o 256 dimensiones con pérdidas de rendimiento medidas y publicadas. El autor declara una verificación de licencias upstream, sin fuentes Non-Commercial, ShareAlike ni Samanantar, y confirma que no se usó texto de FineWeb-2 en los benchmarks públicos ni en la model card.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación (pipeline sentence-similarity).
- Recuperación cross-script: consultas en nepalí romanizado contra documentos en devanagari.
- Recuperación en devanagari a devanagari y en inglés.
- Vectores Matryoshka truncables a 512 y 256 dimensiones para reducir coste de almacenamiento e inferencia.
- Soporte de búsqueda semántica densa para pipelines RAG.
- Capacidades multilingües limitadas a nepalí e inglés.
- No dispone de tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- No incluye visión ni audio funcionales (ramas congeladas del modelo base).

## Casos de uso

- Búsqueda en bases de conocimiento nepalíes desde consultas romanizadas: un usuario escribe "vat kati percent lagxa" en WhatsApp y el sistema recupera el documento en devanagari correspondiente, gracias al entrenamiento cross-script del modelo.
- RAG sobre atención al cliente por WhatsApp o SMS: el modelo convierte mensajes informales en nepalí romanizado en vectores que recuperan fragmentos de FAQ y documentación en devanagari, con un rendimiento medido de 0,9946 nDCG@10 en consultas de estilo WhatsApp.
- Deduplicación y agrupación de documentos bilingües: al alinear representaciones de devanagari, romanizado e inglés, permite agrupar registros equivalentes entre sistemas que usan escrituras distintas.
- Búsqueda híbrida en portales de gobierno o turismo: consultas en inglés o nepalí romanizado contra catálogos en devanagari, con truncamiento a 256 dimensiones para reducir el coste del índice vectorial.
- Sistemas de recomendación de contenido local: similitud entre artículos, noticias o productos escritos en devanagari y consultas de usuario en romanizado.
- Moderación y clasificación semántica de mensajes multiescritura: el modelo genera representaciones comparables entre mensajes romanizados y devanagari para tareas de clustering y filtrado.
- Evaluación de calidad de traducción o transliteración: la similitud coseno entre el original y la versión transliterada sirve como señal auxiliar de calidad.

## Benchmarks y rendimiento

Resultados publicados por el autor (nDCG@10 salvo indicación):

| Benchmark | ngo-nepali-embed-v1 | google/embeddinggemma-2 (base) | Qwen3-Embedding-0.6B | BGE-M3 | E5-large | Arctic-l-v2 |
|---|---|---|---|---|---|---|
| Aksharantar nep_test (500 consultas palabra, romanizado a devanagari) | 0,9416 | 0,7899 | 0,7241 | 0,5929 | 0,5168 | 0,5968 |
| Aksharantar, Recall@1 | 0,9060 | 0,7140 | no disponible | no disponible | no disponible | no disponible |
| nishpish English-Hindi-Nepali (macro) | 0,9097 | 0,9238 | no disponible | 0,9163 | 0,9233 | no disponible |
| nishpish agricultura | 0,9227 | 0,9596 | no disponible | no disponible | no disponible | no disponible |
| nishpish derecho | 0,9375 | 0,9438 | no disponible | no disponible | no disponible | no disponible |
| nishpish cross | 0,8688 | 0,8681 | no disponible | no disponible | no disponible | no disponible |
| 68 consultas WhatsApp romanizadas (NGO) | 0,9946 | 0,9891 | 0,9302 | 0,9774 | 1,0000 | 0,9699 |
| WhatsApp, Recall@1 | 0,9853 | no disponible | no disponible | no disponible | 1,0000 | no disponible |
| BM25 (referencia) | 0,1698 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Aksharantar con 256d (truncado) | 0,9305 | no disponible | no disponible | no disponible | no disponible | no disponible |
| WhatsApp con 256d (truncado) | 0,9837 | no disponible | no disponible | no disponible | no disponible | no disponible |
| nishpish con 256d (truncado) | 0,8886 | no disponible | no disponible | no disponible | no disponible | no disponible |

La mejora en Aksharantar sobre el base es de +0,1518 con intervalo de confianza bootstrap del 95% de [+0,1249, +0,1799]. En nishpish la caída frente al base es de −0,0142 (IC 95% [−0,0227, −0,0061]). En las 68 consultas WhatsApp la diferencia con E5-large es de una sola consulta sobre 68.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 1,5-2 GB para los pesos, más overhead de activaciones y tokenizador; cómodo en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas. El entrenamiento se realizó según el autor en un Apple M5 Max.
- Cabe holgadamente en GPU consumer, incluidas portátiles de gama media.
- Opciones de despliegue: sentence-transformers (nativo), integración vía endpoints compatibles, y exportación a otros runtimes de embeddings; no se documentan pesos GGUF ni cuantizaciones alternativas.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El tamaño reducido del modelo y el truncamiento a 256 dimensiones reducen el coste de indexación y búsqueda vectorial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aksharantar nDCG@10 | nishpish macro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ngo-nepali-embed-v1 | 744 M | no disponible | 0,9416 | 0,9097 | Apache-2.0 | Hugging Face |
| google/embeddinggemma-2 | no disponible | no disponible | 0,7899 | 0,9238 | Apache-2.0 | Hugging Face |
| Qwen3-Embedding-0.6B | 0,6 B | no disponible | 0,7241 | no disponible | no disponible | Hugging Face |
| BGE-M3 | no disponible | no disponible | 0,5929 | 0,9163 | no disponible | Hugging Face |
| E5-large (multilingual-e5-large-instruct) | no disponible | no disponible | 0,5168 | 0,9233 | no disponible | Hugging Face |
| Snowflake Arctic-l-v2 | no disponible | no disponible | 0,5968 | no disponible | no disponible | Hugging Face |

El modelo destaca en la tarea cross-script romanizado a devanagari, pero queda por detrás del base y de E5-large en recuperación EN/HI/NE sin romanizado (nishpish). La elección depende del caso: para consultas romanizadas es la mejor opción de la comparativa; para recuperación multilingüe estándar, el base embeddinggemma-2 es preferible.

## Limitaciones y advertencias

- Trade-off documentado: en recuperación EN/HI/NE sin nepalí romanizado (nishpish) rinde por debajo del base embeddinggemma-2 y de E5-large en estimaciones puntuales.
- Sesgos conocidos: no se documentan análisis de sesgo en la información disponible; al entrenarse sobre Aksharantar, Aya y FineWeb-2, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: al ser un modelo de embeddings no genera texto, pero una recuperación incorrecta puede propagar errores en pipelines RAG.
- Cobertura lingüística limitada a nepalí e inglés; no se garantiza rendimiento en otras lenguas o escrituras.
- Longitud de contexto no documentada: conviene validar el truncamiento de entradas largas antes de producción.
- El truncamiento Matryoshka a 256 dimensiones introduce pérdidas medibles (hasta −0,0210 en nishpish), a evaluar según la tarea.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor recomienda revisar las licencias de los datasets upstream si se redistribuyen derivados.
- Modelo con cero descargas y cero likes en el momento de la consulta: ecosistema y validación comunitaria aún inexistentes.
- Fechas de creación y actualización en el repositorio (diciembre de 2026) posteriores a la fecha de esta ficha; verificar la vigencia de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nepalgetonline/ngo-nepali-embed-v1
- Perfil del autor en Hugging Face: https://huggingface.co/nepalgetonline
- Benchmark y leaderboard en vivo: https://nepalgetonline.com/nepali-ai/
- Sitio de Nepal Get Online: https://nepalgetonline.com
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Dataset Aksharantar: https://huggingface.co/datasets/ai4bharat/Aksharantar
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Benchmark nishpish English-Hindi-Nepali Retrieval: https://huggingface.co/datasets/nishpish/English-Hindi-Nepali-Retrieval
