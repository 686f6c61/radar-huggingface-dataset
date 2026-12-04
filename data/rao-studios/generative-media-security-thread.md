# rao-studios/generative-media-security-thread

## Resumen

Generative Media Security Thread es un modelo de especialización académica desarrollado por rao-studios para su ecosistema Braid. No es un modelo autónomo, sino un "Thread" que se ejecuta detrás de un modelo base denominado commons (rao-studios/braid-commons-mamba3-1.5b-bf16), un Mamba-3 de 1.500 millones de parámetros. El Thread aporta los bloques 0 a 11, entrenados sobre un corpus de 29 artículos de investigación de arXiv (2025-2026) sobre seguridad de medios generativos: detección de deepfakes, robustez de detectores, marcas de agua y procedencia, y sistemas de agentes para seguridad de contenido generado.

La relevancia del modelo reside en su mecanismo de procedencia: cada token generado se atribuye al pasaje exacto del paper del que proviene, mediante un índice de 403.528 tokens indexados por la representación residual tras el bloque 12. Esto lo diferencia de un modelo de lenguaje convencional, ya que permite citar la fuente de cada fragmento generado. El modelo está orientado a la escritura académica y a la consulta sobre literatura científica, no a la conversación general ni a la detección directa de contenido falsificado.

El modelo se distribuye bajo licencia Apache 2.0, solo soporta inglés y requiere el commons base para funcionar. Su tamaño de repositorio es de 5,8 GB, aunque el Thread en sí ocupa 2,47 GB al compartir la cola del commons (bloques 12 a 23, embedding y normalización final).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-3 (SSM, state-space model) con bloques 0-11 propios y bloques 12-23 compartidos del commons |
| Parametros totales | 1.5B (commons base); el Thread aporta bloques 0-11, tamano 2.47 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors/bin; el commons base en BF16 y F32) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, bin, json, jsonl |
| Modelo base | rao-studios/braid-commons-mamba3-1.5b-bf16 |
| Libreria | braid |
| Pipeline | text-generation |
| Tokenizer | Llama 3.1 (no incluido en el repo; se distribuye con el commons) |
| Corpus de entrenamiento | 29 papers, 438 paginas, 98 formulas LaTeX, texto de 42 figuras |
| Tokens de entrenamiento | 404.245 (398.426 en la loss) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Mamba-3 (SSM) de 1.500 millones de parámetros. El Thread no es un modelo completo: aporta los bloques 0 a 11, entrenados sobre el corpus, mientras que los bloques 12 a 23, el embedding y la normalización final pertenecen al commons y se comparten sin copiarse. Esta división explica que el Thread ocupe 2,47 GB en lugar de un modelo completo. Además, el Thread incluye un índice de los 403.528 tokens del corpus, indexados por la representación residual tras el bloque 12, lo que permite atribuir cada token generado a un pasaje concreto (paper, parte y offset).

El entrenamiento se realizó sobre 29 papers de arXiv (2025 y 2026) sobre seguridad de medios generativos. El texto se extrajo de los PDF en un Mac: capa de texto, fórmulas de visualización como LaTeX (leídas por Inkling 2 Mini en dispositivo) y texto dentro de figuras (etiquetas de diagramas, leyendas de gráficos, leídas por Apple Vision) escrito como una línea antes del pie de figura. Se excluyeron las listas de referencias. Se añadieron dos tipos de preguntas a partir de pasajes: 110 preguntas (la respuesta es el pasaje textual) y 100 pares pregunta-respuesta (Inkling seleccionó un concepto, preguntó y respondió solo desde el pasaje; se descartaron respuestas con menos del 40% de palabras del pasaje). El formato es `Question:` seguido de `Answer:`, donde la pregunta es contexto y solo se entrena la respuesta. En total, 239 documentos y 404.245 tokens (398.426 en la loss). Se reservaron 14 preguntas para evaluación, de las cuales 12 se formularon tras el entrenamiento.

## Capacidades

- Generación de texto académico sobre seguridad de medios generativos: detección de deepfakes, imágenes y vídeo generados por IA, ataques a detectores y robustez, marcas de agua y procedencia, sistemas de agentes y explicaciones.
- Citación de procedencia: cada token generado se atribuye al pasaje del paper del que proviene, con paper, parte y offset.
- Consulta sobre literatura científica: responde preguntas en formato `Question:` / `Answer:` sobre el corpus entrenado.
- Escritura en modo Ghost en la aplicación Craft: continúa texto en un manuscrito abierto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo no es un chat model ni un agente).
- Capacidades multilingües: solo inglés.
- Capacidades especiales: no es un detector de deepfakes; no procesa imágenes ni vídeo. Solo lee y escribe texto sobre la investigación.

## Casos de uso

- Redacción de secciones de revisión bibliográfica sobre detección de deepfakes: el modelo puede continuar un manuscrito en modo Ghost dentro de Craft, citando el paper y el pasaje exacto del que proviene cada fragmento, lo que facilita la verificación de fuentes.
- Consulta de conceptos concretos en papers de seguridad de medios generativos: un investigador escribe `Question: How do frequency-domain features help a detector generalise to unseen generators?` y el modelo responde con el pasaje textual del corpus, citando el paper de origen.
- Generación de borradores de introducción o estado del arte: el modelo escribe en los términos de los papers entrenados y atribuye cada token a su fuente, lo que ayuda a mantener la trazabilidad en textos académicos.
- Apoyo a la revisión sistemática: dado que el corpus cubre 29 papers con topics etiquetados (detección de deepfakes 7, imágenes IA 5, vídeo IA 3, audio-visual 2, ataques y robustez 3, marcas de agua y procedencia 4, sistemas de agentes 3, benchmarks y surveys 2), el modelo puede ayudar a localizar pasajes relevantes por tema.
- Formación de investigadores noveles: el modelo permite formular preguntas sobre conceptos del campo y obtener respuestas ancladas a pasajes concretos, lo que sirve como herramienta de estudio con referencias verificables.
- Verificación de afirmaciones en un manuscrito: al citar cada token a un pasaje del corpus, el modelo permite comprobar si una frase generada corresponde a una fuente real y localizarla en el paper original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación de cierre sobre el corpus tras una pasada, medida en un Apple M4 Max con 128 GB el 2026-12-03, pero no se proporcionan cifras numéricas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El Thread ocupa 2,47 GB y requiere el commons base (1.5B en BF16 o F32); el repositorio completo es de 5,8 GB.
- GPU recomendadas: no disponible. La model card reporta mediciones en un Apple M4 Max con 128 GB, pero no especifica GPU.
- Cabe en consumer GPU: no disponible; el tamaño del commons (1.5B) sugiere que podría caber en GPUs de consumo, pero no se confirma en la información proporcionada.
- Opciones de despliegue: Braid (librería `braid`), Braid.app (Inference › Q/A), Craft (modo Ghost). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se proporcionan modelos comparables en la información. El modelo es un Thread de especialización dentro del ecosistema Braid y no tiene equivalentes directos identificados en la información disponible.

## Limitaciones y advertencias

- No es un modelo de chat: está diseñado para lectura y escritura de texto sobre investigación, no para conversación general.
- No es un detector de deepfakes: no procesa imágenes ni vídeo; solo lee y escribe texto sobre la investigación.
- Entrenado con una sola pasada sobre un corpus pequeño: retiene mejor los términos y la forma de los papers que sus cifras; cualquier dato numérico debe verificarse contra el paper citado.
- La citación indica dónde está la coincidencia de un token en el corpus; no es una comprobación de cita textual.
- Los papers son de 2025 y 2026 y no dicen nada de lo que vino después.
- Solo soporta inglés.
- Requiere el commons base y verifica hashes SHA-256 al cargar (pack, seam en cut 12, vocabulario, tokenizer); no funciona de forma autónoma.
- Riesgo de alucinación: no se menciona explícitamente, pero al ser un modelo de lenguaje generativo, existe riesgo inherente; la model card advierte sobre verificar cifras.
- Sesgos conocidos: no disponible.
- Restricciones de licencia para uso comercial: licencia Apache 2.0, que permite uso comercial; sin embargo, el modelo base commons también es Apache 2.0 según los tags.
- El tokenizer es de Llama 3.1 y no está en el repositorio; se distribuye con el commons.

## Enlaces

- Hugging Face: https://huggingface.co/rao-studios/generative-media-security-thread
- Modelo base (commons): https://huggingface.co/rao-studios/braid-commons-mamba3-1.5b-bf16
- Repositorio Braid: https://github.com/rao-studios/Braid
- Emerson Thread (ejemplo de otra especialización): https://huggingface.co/rao-studios/emerson-thread
