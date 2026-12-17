# rao-studios/generative-media-security-thread

## Resumen

Generative Media Security Thread es un modelo de especialización académica desarrollado por Rao Studios para el ecosistema Braid. No es un modelo autónomo: funciona como un "Thread" que se acopla al commons `rao-studios/braid-commons-mamba3-1.5b-bf16`, un modelo Mamba-3 de 1.5B parámetros. El Thread aporta los bloques 0 a 11 (entrenados sobre un corpus específico) y un índice de procedencia de 403.528 tokens, mientras que el commons conserva los bloques 12 a 23, el embedding y la normalización final.

El modelo está entrenado sobre 29 artículos de investigación de arXiv (2025-2026) centrados en seguridad de medios generativos: detección de deepfakes, robustez frente a ataques a detectores, marcas de agua y trazabilidad de contenido generado, y sistemas que combinan modelos de lenguaje y agentes para salvaguardar medios sintéticos. Su función principal es asistir en la redacción académica sobre este campo, generando texto en la terminología de los papers y citando la fuente exacta (artículo, sección y offset) de cada token que produce.

La relevancia actual radica en su enfoque de procedencia verificable: cada token generado por el Thread se rastrea hasta el pasaje del corpus del que proviene, lo que permite auditar las afirmaciones del modelo. Está diseñado para una sola pasada sobre un corpus pequeño (404.245 tokens), por lo que su utilidad se limita a la escritura y consulta dentro de este dominio académico concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mamba-3 (SSM, state-space model) con bloques 0-11 específicos del Thread y bloques 12-23 compartidos del commons |
| Parámetros totales | 1.5B (heredados del commons Mamba-3 1.5B; el Thread aporta 2,47 GB de bloques) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 y F32 (según el commons base); no se especifican otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, bin, json, jsonl (repositorio de 5,8 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mamba-3 (state-space model) dividida en dos partes: el commons base (1.5B parámetros, bloques 12-23, embedding y normalización final) y el Thread (bloques 0-11 entrenados sobre el corpus específico). Esta división permite que el Thread ocupe solo 2,47 GB en lugar de un modelo completo. El Thread incluye además un índice de 403.528 tokens claveados por el residual tras el bloque 12, que permite rastrear cada token generado hasta el pasaje del paper del que proviene (artículo, parte y offset).

El entrenamiento se realizó sobre 29 papers de arXiv (438 páginas, 98 fórmulas en LaTeX, texto de 42 figuras), con 239 documentos en total y 404.245 tokens (398.426 en la pérdida). Se añadieron dos tipos de datos: 110 preguntas (generadas por Inkling, con la respuesta siendo el pasaje literal del paper) y 100 pares pregunta-respuesta (donde la respuesta es texto de Inkling, filtrado para que al menos el 40% de las palabras provengan del pasaje). Se reservaron 14 preguntas para validación. El formato de entrenamiento es `Question:` seguido de `Answer:`, donde solo la respuesta se entrena. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto académico en el dominio de seguridad de medios generativos (detección de deepfakes, marcas de agua, robustez de detectores, sistemas de agentes).
- Citación con procedencia: cada token generado por el Thread se vincula a un pasaje específico del corpus (paper, parte, offset).
- Redacción en la terminología y estilo de los papers de entrenamiento.
- Responder preguntas sobre el contenido de los 29 papers (modo Q/A en Braid).
- No es un modelo de chat conversacional.
- No procesa imágenes ni vídeo (no es un detector de deepfakes).
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso ni modo thinking.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Redacción asistida de manuscritos académicos: en Braid (modo Write con Ghost activado), el modelo continúa el texto desde donde el investigador se detiene, utilizando la terminología de los papers y mostrando en la tarjeta de inspección la fuente de cada palabra generada.
- Revisión de literatura con trazabilidad: al preguntar en modo Q/A, el modelo responde con pasajes de los papers y cita la fuente exacta, lo que permite verificar cada afirmación contra el artículo original.
- Generación de borradores de secciones sobre detección de deepfakes: el modelo produce texto alineado con los 7 papers de detección de deepfakes y face forgery del corpus, útil para introducciones o estados del arte.
- Elaboración de resúmenes sobre marcas de agua y procedencia: aprovecha los 4 papers de watermarks y defensas proactivas para redactar secciones descriptivas con citas verificables.
- Apoyo a la escritura de propuestas o informes técnicos: el modelo puede generar texto en el vocabulario de seguridad de medios generativos, aunque las cifras deben verificarse contra la fuente citada.
- Consulta rápida sobre conceptos del corpus: el modo Q/A permite recuperar pasajes relevantes de los 29 papers sin necesidad de búsqueda manual en los PDF.
- Formación de investigadores: útil para explorar la terminología y estructura argumental de un campo concreto, con la ventaja de que cada token es rastreable a su origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el Thread ocupa 2,47 GB y el commons Mamba-3 1.5B en BF16 requiere aproximadamente 3 GB adicionales (estimación basada en el tamaño de parámetros, no confirmada en la documentación).
- GPU recomendadas: no especificadas. Por el tamaño del modelo (1.5B), es compatible con GPUs consumer de gama media-alta (por ejemplo, RTX 3090, RTX 4090) y GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 8 GB o más de VRAM en BF16 (no confirmado).
- Opciones de despliegue: Braid (aplicación de escritorio y CLI `braid import`), Braid.app; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- El Thread requiere verificación de hashes SHA-256 del pack, seam, vocabulario y tokenizer al cargar; solo funciona con el commons `rao-studios/braid-commons-mamba3-1.5b-bf16` en el cut 12.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Generative Media Security Thread | 1.5B (commons Mamba-3) + Thread 2,47 GB | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Emerson Thread 1.5B | 1.5B (mismo commons) | No disponible | Sin benchmarks publicados | No disponible en la información | Hugging Face (rao-studios/emerson-thread-1.5b) |
| Braid Commons Mamba-3 1.5B BF16 | 1.5B | No disponible | Sin benchmarks publicados | No disponible en la información | Hugging Face (rao-studios/braid-commons-mamba3-1.5b-bf16) |

No se dispone de información sobre modelos comparables de otras familias en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo no es un chat model; está diseñado para una sola pasada de escritura y consulta sobre el corpus.
- No es un detector de deepfakes: no procesa imágenes ni vídeo, solo texto sobre la investigación.
- Entrenado con una sola pasada sobre un corpus pequeño (404.245 tokens), por lo que retiene mejor la terminología y estructura que las cifras; cualquier dato numérico debe verificarse contra el paper citado.
- La citación indica la ubicación de la coincidencia de un token en el corpus, no es una verificación de cita textual.
- Solo soporta inglés.
- Dependencia estricta del commons `rao-studios/braid-commons-mamba3-1.5b-bf16` en el cut 12; no funciona de forma autónoma.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (Llama 3.1 tokenizer) tiene sus propias condiciones ("Built with Llama"), que deben revisarse.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: presente, especialmente en cifras y detalles no presentes en el corpus; la procedencia de tokens mitiga pero no elimina este riesgo.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere un modelo recién publicado sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/rao-studios/generative-media-security-thread
- Commons base: https://huggingface.co/rao-studios/braid-commons-mamba3-1.5b-bf16
- Emerson Thread (especialización literaria): https://huggingface.co/rao-studios/emerson-thread-1.5b
- Repositorio Braid: https://github.com/rao-studios/Braid
