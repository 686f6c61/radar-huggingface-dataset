# simonvanlierde/credit-statement-reader

## Resumen

CRediT statement reader es un modelo de clasificación de texto multietiqueta desarrollado por simonvanlierde que lee una declaración de contribución de autoría (author contribution statement) y determina qué roles CRediT ostenta cada autor. CRediT es el estándar de 14 roles taxonómicos de NISO para publicaciones académicas; el modelo es capaz de leer tanto declaraciones que usan literalmente los nombres de los roles como declaraciones redactadas en palabras propias de los autores ("A.B. designed the study").

Técnicamente se trata de un fine-tuning de Ettin-68M (revisión `ac19ae4bc51093b31c475665ac872a936d056cc2`), un encoder ModernBERT de 68 millones de parámetros, ajustado sobre 166.567 declaraciones. La innovación principal es que procesa a todos los autores de una declaración en una sola pasada: la entrada intercala tokens marcadores `[unused0]` seguidos del texto de cada autor y, a partir del estado oculto en cada marcador, aplica una cabeza de 14 salidas con sigmoide que emite un sí/no por rol.

Es relevante porque automatiza una tarea de extracción de metadatos científicos que hasta ahora requería lectura manual o heurísticas frágiles, y lo hace con un modelo de 68 M de parámetros desplegable en navegador vía ONNX (la versión de pesos de 8 bits ocupa 75 MB). Forma parte del proyecto CRediT Matrix y se distribuye con licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (Ettin-68M), con cabeza de clasificación multietiqueta de 14 salidas y sigmoide |
| Parámetros totales | 68.414.478 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (`run.json`, max_length) |
| Tipos de cuantización | fp32 (`onnx/model.onnx`) y pesos de 8 bits (`onnx/model_w8.onnx`, 75 MB); pesos PyTorch en safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (fp32 y w8), tokenizer.json |
| Pipeline | text-classification (multi-label) |
| Modelo base | jhu-clsp/ettin-encoder-68m |
| Datos de entrenamiento | 166.567 declaraciones CRediT |
| Umbral de decisión | 0,4 (probabilidad mínima por rol, en `best.json`) |
| Entradas ONNX | `input_ids` [batch, length], `attention_mask` [batch, length], `marker_positions` [batch, authors] (int64) |
| Salida ONNX | `logits` [batch, authors, 14] |
| Ejecución | `ettin-68m-onepass-b8-s2` |
| Tamaño del repo | 1,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Ettin-68M, un encoder ModernBERT de 68 millones de parámetros. Sobre él se añade una cabeza de clasificación que proyecta el estado oculto en cada posición marcadora a 14 logits, uno por rol CRediT, con activación sigmoide independiente por rol (clasificación multietiqueta, no softmax). La entrada se construye con un formato específico: `[CLS]` seguido de, para cada autor, un token marcador `[unused0]` y el texto del autor (nombre, variantes de iniciales y posición en la firma, p. ej. "author 1 of 3"), y después `[SEP]` + declaración + `[SEP]`. El modelo lee el estado oculto en cada marcador, de modo que una sola llamada devuelve los roles de todos los autores.

El fine-tuning se realizó sobre 166.567 declaraciones de contribución. No se detalla en la información disponible la composición exacta del dataset, el número de tokens de entrenamiento, ni si hubo RLHF/DPO (poco probable en un encoder de clasificación). El umbral de 0,4 por rol se seleccionó por mejor rendimiento en el conjunto de desarrollo (`best.json`). Para declaraciones o firmas que exceden los 1.024 tokens, el pipeline trocea la firma en bloques de autores que repiten la declaración, y recorta la declaración dejando un cuarto de la ventana para los autores (`onepass.chunks` y `onepass.statement_room`). El repositorio incluye hashes SHA-256 de todos los artefactos y un test que falla si la model card y `census/model.json` discrepan.

## Capacidades

- Clasificación multietiqueta de roles CRediT (14 roles) por autor a partir de una declaración de contribución.
- Lectura de declaraciones con los nombres canónicos de los roles y también en lenguaje libre de los autores.
- Procesamiento de todos los autores de una declaración en una sola pasada mediante tokens marcadores y `marker_positions`.
- Manejo de firmas largas mediante troceado en chunks con repetición de la declaración.
- Normalización de variantes de iniciales de autor (nombre completo, iniciales con puntos, compactas, apellido primero).
- Inferencia en navegador vía ONNX Runtime (modelo de 8 bits de 75 MB).
- No soporta tool calling, agentes, visión, audio ni modo thinking: es un encoder de clasificación, no un modelo generativo.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Enriquecimiento de metadatos en repositorios institucionales: dado un PDF o un registro con declaración de autoría, extraer automáticamente qué roles CRediT tiene cada autor y poblar los campos estructurados del repositorio sin intervención manual.
- Auditoría de declaraciones en revistas y editoriales: comprobar de forma masiva si las declaraciones de contribución de un lote de manuscritos cubren todos los roles esperados y detectar autores sin rol asignado.
- Análisis bibliométrico a escala: procesar corpus de miles de artículos para estudiar la distribución de roles por disciplina, género o país, aprovechando el throughput de un encoder de 68 M y el troceado automático de firmas largas.
- Herramienta de navegador para autores: integración en un formulario web que, mientras el autor redacta su declaración en lenguaje libre, sugiere qué roles CRediT se deducen de su texto, usando la versión ONNX w8 (75 MB) sin backend.
- Validación en pipelines de publicación: paso de control de calidad en el flujo editorial que marca declaraciones ambiguas o inconsistentes con la firma antes de la revisión humana.
- Investigación sobre el estándar CRediT: el modelo permite medir cuánto se desvía el lenguaje real de los autores respecto a la taxonomía oficial, al clasificar tanto declaraciones canónicas como libres con el mismo umbral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el umbral de 0,4 fue el que mejor puntuó en el conjunto de desarrollo, sin cifras concretas de precisión, recall o F1.

## Requisitos de hardware

- VRAM estimada: el modelo fp32 (68 M de parámetros) ocupa en torno a 270 MB de pesos; la versión ONNX w8 ocupa 75 MB. La inferencia en CPU es viable para lotes pequeños.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (RTX 3060 en adelante) es sobrada, y la ejecución en CPU con ONNX Runtime es el caso de uso previsto (navegador).
- Cabe en cualquier GPU consumer y en CPU; la versión w8 está pensada para ejecución en navegador.
- Opciones de despliegue: ONNX Runtime (Python o WASM/navegador), y es compatible con Text Embeddings Inference (`text-embeddings-inference`) y endpoints compatibles según los tags del repo. No se menciona soporte de vLLM ni llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| credit-statement-reader (este) | 68 M | 1.024 tokens | Roles CRediT multietiqueta por autor | MIT | Hugging Face, ONNX |
| Ettin-68M (base) | 68 M | no disponible | Encoder general (MLM) | no disponible en la información | Hugging Face |
| Modelos NER/genéricos para extracción de contribuciones | no disponible | no disponible | Extracción de entidades | no disponible | no disponible |

No se dispone de información sobre alternativas específicas para clasificación de roles CRediT con las que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo inglés: las declaraciones en otros idiomas no están soportadas y producirán clasificaciones poco fiables.
- Ventana de 1.024 tokens: declaraciones y firmas muy largas se recortan o se trocean, lo que puede perder información de la parte truncada de la declaración.
- Umbral fijo de 0,4 por rol: puede no ser óptimo para dominios o estilos de declaración distintos del conjunto de desarrollo.
- Riesgo de falsos positivos y negativos en declaraciones ambiguas o muy escuetas; se recomienda revisión humana en flujos editoriales.
- Sesgos: no se documentan en la información disponible; al entrenarse sobre declaraciones académicas reales puede heredar sesgos de estilo, disciplina o idioma de ese corpus.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar la licencia del modelo base Ettin-68M, no indicada en la información proporcionada.
- No es un modelo generativo: no produce texto, solo etiquetas; no debe usarse para redactar declaraciones.
- La integración requiere replicar el formato exacto de entrada (marcadores, texto de autor, `marker_positions`); un formato incorrecto degrada silenciosamente la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simonvanlierde/credit-statement-reader
- Modelo base Ettin-68M: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Repositorio CRediT Matrix: https://github.com/simonvanlierde/credit-matrix
- Código del census: https://github.com/simonvanlierde/credit-matrix/tree/main/census
- Taxonomía CRediT (NISO): https://credit.niso.org/
