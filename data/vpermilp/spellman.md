# vpermilp/spellman

## Resumen

spellman es un modelo de detección de idioma optimizado para texto cirílico, desarrollado por vpermilp. No es un transformer generativo, sino un clasificador de texto basado en fastText con una innovación notable: la red entrenada se pliega algebraicamente en una única tabla de búsqueda int8 de 7,9 MB, de modo que la inferencia consiste en búsquedas de hash sin multiplicaciones de matrices. Cubre 30 idiomas: 21 de escritura cirílica (incluyendo lenguas minoritarias como yakuto, tuvano, udmurto, komi, mari, osetio o checheno), 5 latinos (inglés, español, francés, portugués, alemán) y 4 enrutados por script sin columnas propias (mandarín, japonés, hindi, árabe).

El problema que resuelve es concreto: los detectores de idioma convencionales fallan en textos cortos, tuits, comentarios y pares cercanos como ruso/ucraniano. spellman reporta un 98,74% de precisión en un mix retenido de 718.647 filas, un 95,06% en textos de 20 caracteres o menos y un 72,04% en palabras sueltas, con un rendimiento de aproximadamente 3,3 µs por documento en un núcleo de CPU (unos 0,5 µs en 14 núcleos sobre Apple M4 Max).

Es relevante ahora por su eficiencia extrema y su cobertura de lenguas cirílicas de bajos recursos, un nicho desatendido por los detectores dominantes. El modelo se consume a través del runtime Rust del proyecto (crate o CLI), no como checkpoint autónomo, porque el featurizador vive en el runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fastText plegado en tabla de búsqueda int8 (clasificador lineal sobre n-gramas con hash) |
| Parametros totales | 7.864.410 (tabla P de 262145×30 más escalas y sesgo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificación por documento, sin ventana definida) |
| Tipos de cuantizacion | int8 con escalas f32 por columna de idioma (formato único de distribución) |
| Idiomas soportados | 30: 21 cirílicos, 5 latinos y 4 enrutados por script |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) más model.json como contrato del runtime |

## Arquitectura y entrenamiento

El modelo es un clasificador de idioma tipo fastText: características consistentes en n-gramas de caracteres de orden 1 a 5, claves de palabra completa y de bigrama de palabras, con canonicalización previa, proyectadas mediante hash con signo (fmix32) en 2^18 cubos. La red entrenada se pliega algebraicamente en una sola tabla de pesos P de dimensión 262145×30, almacenada como int8 con una escala f32 por columna de idioma y un sesgo de clase. La inferencia es pura búsqueda en tabla, sin matmul, lo que explica la latencia de microsegundos. El archivo model.json define el orden de idiomas, la semilla e identificador de hash, la configuración de n-gramas, los indicadores de canonicalización y léxicos, y el umbral de confianza θ = 0,67 por debajo del cual la detección se marca como incierta.

El entrenamiento se realizó sobre un mix de 4,2 millones de filas y 26 idiomas publicado junto con su receta byte-exacta y una tabla de licencias por fuente. Las fuentes incluyen ventanas de línea de FineWeb-2, Tatoeba, corpus comunitarios y paralelos por idioma, un carril de redes sociales, un carril verificado de enunciados cortos y seis datasets de crawl abiertos (vpermilp/lid-*) construidos para el proyecto con sitios de noticias y bibliotecas más Telegram y VK para yakuto, tuvano, komi, mari, osetio y udmurto. Cada fuente pasa un filtro de higiene de detección de idioma y los idiomas gemelos se arbitran por ortografía y vocabulario, descartando filas cuyas letras o palabras pertenecen al gemelo de la etiqueta. La versión v16 (4 de octubre de 2026) introdujo compuertas ortográficas y léxicas de gemelos, retiró un carril de 41.000 tuits etiquetados como ruso que era mayoritariamente ucraniano, sustituyó el ruso corto por fuentes de chat y foro, y garantiza por construcción que los ficheros de referencia queden fuera del entrenamiento.

## Capacidades

- Detección de idioma sobre texto libre con 30 etiquetas, incluyendo 21 lenguas de escritura cirílica.
- Clasificación robusta en textos muy cortos: tuits, comentarios, palabras sueltas y pares de palabras.
- Distinción fina entre pares cercanos como ruso/ucraniano/bielorruso y entre lenguas túrquicas cirílicas (kazajo, kirguís, tártaro, bashkir, chuvasio, yakuto, tuvano).
- Enrutado por script para mandarín, japonés, hindi y árabe sin columnas de modelo dedicadas.
- Salida con umbral de confianza calibrado (θ = 0,67) que marca detecciones inciertas y predice errores.
- Procesamiento por líneas en lote mediante la CLI (`--lines`).
- Integración como crate Rust (`SingleDetector::from_hub`) y carga de pesos desde el Hub.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Moderación y enrutado de contenido multilingüe: clasificar comentarios y publicaciones en tiempo real para dirigirlos al equipo o al modelo lingüístico adecuado, aprovechando la latencia de 3,3 µs por documento en un solo núcleo.
- Filtrado de corpus para entrenamiento: etiquetar y limpiar grandes volúmenes de texto raspado antes de incluirlos en datasets, con la ventaja de que el modelo cubre lenguas cirílicas de bajos recursos que otros detectores confunden con ruso.
- Análisis de redes sociales en ruso y ucraniano: distinguir ambas lenguas en tuits y comentarios cortos, escenario donde el modelo reporta un 96,55% en tuits rusos silvestres frente al 82,73% de GlotLID v3.
- Enrutado lingüístico en pipelines de atención al cliente: detectar el idioma de mensajes breves de usuario para seleccionar plantillas, respuestas o modelos downstream, con un 95,82% en enunciados reales de 19 caracteres o menos.
- Investigación en lenguas minoritarias: identificar yakuto, tuvano, udmurto, komi, mari, osetio o checheno en corpus comunitarios y de Telegram/VK, tarea para la que existen pocas alternativas.
- Preprocesamiento en buscadores y sistemas de recuperación: etiquetar documentos por idioma antes de indexar, con throughput de aproximadamente 0,5 µs por documento en 14 núcleos.
- Control de calidad de datasets paralelos: verificar que cada segmento de un corpus alineado está realmente en el idioma declarado y descartar pares mal etiquetados.

## Benchmarks y rendimiento

| Evaluación | spellman (v16) | fastText lid.176 | GlotLID v3 |
|---|---|---|---|
| Mix retenido (718.647 filas) | 98,74% | 81,97% | 92,92% |
| Textos de ≤20 caracteres (59.932) | 95,06% | no disponible | no disponible |
| Tatoeba fuera de dominio (37.051) | 99,08% | no disponible | 99,25% |
| Palabras sueltas (escalera Tatoeba) | 72,04% | no disponible | 43,9% |
| Pares de palabras | 89,78% | no disponible | no disponible |
| Tríos de palabras | 95,37% | no disponible | no disponible |
| Tuits rusos silvestres (2.606) | 96,55% | no disponible | 82,73% |
| COSMUS ruso etiquetado (2.713) | 99,15% | 99,37% | 98,82% |
| Enunciados cortos reales (574, ≤19 caracteres) | 95,82% | no disponible | 71,25% |
| Ruso literario (2.000 frases) | 98,40% | no disponible | no disponible |

Rendimiento: aproximadamente 3,3 µs por documento en lote y 6,7 µs en modo individual sobre un núcleo; unos 0,5 µs por documento en 14 núcleos (Apple M4 Max). El modelo afirma ser unas 100 veces más rápido que los detectores comparados. En la comparación contra la versión v14 sobre las mismas filas, el ucraniano sube de 96,1% a 98,6% y los textos de 20 caracteres o menos de 92,4% a 97,6%; el ruso silvestre baja ligeramente de 96,78% a 96,55% y el literario de 98,95% a 98,40%.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo es de 7,9 MB en int8 y opera íntegramente en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo, incluidos sistemas embebidos y contenedores de recursos mínimos.
- Despliegue mediante el crate Rust `spellman` o la CLI `spellman detect`, cargando pesos desde el Hub (`hf:vpermilp/spellman`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia: aproximadamente 3,3 µs por documento en un núcleo y 0,5 µs en 14 núcleos; 6,7 µs en modo individual.
- Memoria: el repositorio ocupa 0,2 GB, pero el artefacto de inferencia es de 7,9 MB.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Precisión mix retenido | Precisión palabras sueltas | Velocidad relativa |
|---|---|---|---|---|---|---|
| spellman v16 | fastText plegado int8 | 30 (21 cirílicos) | MIT | 98,74% | 72,04% | ~100× |
| fastText lid.176 | fastText | 176 | MIT | 81,97% | no disponible | referencia |
| GlotLID v3 | fastText/red neuronal | más de 1.600 | no disponible en la información | 92,92% | 43,9% | más lento |

spellman gana en el mix retenido, tuits rusos silvestres, enunciados cortos y palabras sueltas, mientras GlotLID mantiene una ligera ventaja en frases limpias fuera de dominio (99,25% frente a 99,08%). En el conjunto COSMUS ruso limpio los tres quedan dentro de 0,6 puntos porcentuales. La cobertura de spellman es mucho menor que la de lid.176 o GlotLID, pero está especializada en el espacio cirílico.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Cobertura limitada a 30 idiomas; fuera de ese conjunto no hay detección fiable.
- Rendimiento bajo en palabras sueltas (72,04%), aunque superior al de GlotLID v3 (43,9%).
- El umbral de confianza θ = 0,67 marca incertidumbre, pero no elimina los errores; las detecciones por debajo deben tratarse con cautela.
- Requiere el runtime Rust del proyecto: no es un checkpoint autónomo utilizable con librerías genéricas de transformers.
- Los idiomas enrutados por script (mandarín, japonés, hindi, árabe) se identifican por escritura, no por modelo, por lo que no distingue variedades dentro de cada script.
- Riesgo de confusión entre lenguas gemelas en textos muy cortos pese a las compuertas ortográficas y léxicas de la v16.
- Licencia MIT, que permite uso comercial sin restricciones documentadas; las fuentes de entrenamiento no incluyen licencias NC según la auditoría de agosto de 2026, aunque algunas fuentes usan la etiqueta de licencia del propio uploader.
- El modelo se publicó en agosto de 2026 y no registra descargas ni valoraciones en el Hub, por lo que la validación externa es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vpermilp/spellman
- Repositorio del proyecto: https://github.com/vpermilp/spellman
- Benchmarks y metodología: https://github.com/vpermilp/spellman/blob/main/docs/benchmarks.md
- Dataset de entrenamiento: https://huggingface.co/datasets/vpermilp/spellman
