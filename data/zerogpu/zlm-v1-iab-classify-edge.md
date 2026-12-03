# ZeroGPU/zlm-v1-iab-classify-edge

## Resumen

zlm-v1-iab-classify-edge es un modelo de clasificación de texto multietiqueta desarrollado por ZeroGPU (autor de la organización HeroGPU), orientado a etiquetar contenido y audiencias publicitarias según las taxonomías del IAB Tech Lab. Se construye sobre el backbone `sentence-transformers/all-MiniLM-L6-v2` (6 capas, dimensión oculta 384) y añade dos cabezas MLP que predicen 704 etiquetas de contenido (IAB Content Taxonomy 3.0) y 1.567 etiquetas de audiencia (IAB Audience Taxonomy 1.1), con 2.271 logits de salida en total.

El modelo resuelve un problema concreto de ad-tech: la clasificación contextual de páginas web para targeting publicitario sin depender de una llamada a un LLM por página. Con 24,1 millones de parámetros y un fichero ONNX int8 de 24,8 MB, clasifica textos de 128 tokens en 4–10 ms sobre CPU de portátil, lo que permite despliegue en navegador, Node.js, Docker o Android mediante transformers.js u onnxruntime.

Su relevancia actual radica en la combinación de tamaño reducido, licencia Apache 2.0 y un espacio de etiquetas cerrado (nunca devuelve categorías fuera de la taxonomía). El autor declara que, en una comparación ciega de 10.000 textos evaluada por GPT-5.5, sus etiquetas fueron preferidas a las de GPT-5.4-nano en el 66% de los casos decididos, y que obtiene 0,406 de F1 frente a 0,375 en etiquetas humanas independientes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MiniLM, 6 capas, hidden 384) con dos cabezas MLP multietiqueta |
| Parámetros totales | 24,1 M (encoder 22,6 M, cabezas 1,6 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de entrada de 128 tokens (entrenado a 512, servido a 128) |
| Tipos de cuantización | int8 dinámica (QUInt8, per-channel) sobre fp32; se distribuye solo el grafo ONNX cuantizado |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 24,8 MB); no incluye pesos PyTorch |

## Arquitectura y entrenamiento

El modelo parte de `all-MiniLM-L6-v2`, un encoder BERT de 6 capas y dimensión oculta 384, afinado de extremo a extremo. Sobre la salida del encoder se aplica mean pooling y normalización L2, y el vector resultante alimenta dos cabezas independientes con estructura `Linear(384→512) → GELU → Linear(512→N)`: una para contenido (N=704) y otra para audiencia (N=1.567). La salida es un único tensor `logits` de forma `[batch, 2271]`, con los 704 logits de contenido seguidos de los 1.567 de audiencia.

La decodificación es multietiqueta: sigmoide independiente por etiqueta (no softmax), umbral de 0,5, máximo de 6 etiquetas por cabeza y presentación del último segmento separado por `|` de cada etiqueta. La cuantización int8 dinámica mantiene la precisión del fp32 en el benchmark independiente (F1 0,4062 frente a 0,4060) y coincide en la etiqueta de contenido principal en el 95,3% de las 2.784 páginas evaluadas. El tokenizador WordPiece (uncased, 30.522 tokens) incluye truncamiento y padding fijo a 128 tokens, aunque en producción se recomienda desactivar el padding al clasificar un texto cada vez, ya que con cuantización dinámica las posiciones rellenadas desplazan los rangos de activación y alteran ligeramente las puntuaciones. No se detalla en la información disponible el volumen de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Clasificación multietiqueta de contenido según IAB Content Taxonomy 3.0: 704 etiquetas que cubren las 36 categorías de nivel 1 y sus descendientes de niveles 2 a 4.
- Clasificación de audiencia según IAB Audience Taxonomy 1.1: 1.567 etiquetas con ramas de interés, intención de compra y demografía.
- Salida de puntuaciones por etiqueta con decodificación configurable (umbral 0,5, máximo 6 etiquetas por cabeza).
- Espacio de etiquetas cerrado: el modelo no puede devolver categorías fuera de la taxonomía.
- Inferencia en dispositivo (navegador, Node.js, Docker, Android) mediante transformers.js u onnxruntime.
- Procesamiento de textos cortos en inglés (artículos, resúmenes de página o fragmentos de hasta 128 tokens).
- No dispone de generación de texto, razonamiento libre, código, matemáticas, visión, tool calling ni modo de razonamiento extendido; es exclusivamente un clasificador.

## Casos de uso

- Targeting contextual en publicidad display: clasificar el texto visible de una página en categorías IAB de contenido y audiencia para seleccionar creatividades sin cookies ni identificadores persistentes, con latencia de 4–10 ms por texto en CPU.
- Etiquetado masivo de inventario editorial: procesar catálogos de artículos o resúmenes de página en pipelines batch para construir índices de contenido por categoría IAB, aprovechando que el modelo cabe en 25 MB y no requiere GPU.
- Enriquecimiento de audiencias en el edge: ejecutar la clasificación en el propio navegador o en workers de Node.js para derivar segmentos de interés a partir del contenido leído, reduciendo el envío de texto a servidores.
- Moderación y organización de contenido en CMS: asignar automáticamente categorías temáticas a publicaciones nuevas para facilitar búsqueda, recomendación y navegación taxonómica.
- Filtrado previo antes de un LLM: usar el clasificador como primera etapa barata que descarta o etiqueta páginas evidentes, reservando llamadas a modelos generativos solo para casos ambiguos.
- Segmentación de campañas por intención de compra: emplear la rama de Purchase Intent de la taxonomía de audiencia para priorizar inventario con señales contextuales de intención comercial.
- Clasificación en aplicaciones móviles offline: integrar el grafo ONNX en apps Android para categorizar texto localmente sin conectividad, dado el reducido consumo de memoria.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Clasificación de contenido IAB (multietiqueta) | Figure Eight contextual dataset, 2.784 páginas web con etiquetas IAB humanas | F1 Tier-2 (modelo int8 en dispositivo) | 0,4062 |
| Clasificación de contenido IAB (multietiqueta) | Figure Eight contextual dataset | Precisión Tier-2 | 0,2951 |
| Clasificación de contenido IAB (multietiqueta) | Figure Eight contextual dataset | Recall Tier-2 | 0,6515 |

El autor indica además que el F1 del modelo int8 (0,4062) es prácticamente idéntico al del fp32 (0,4060) y que supera el 0,375 declarado para GPT-5.4-nano en el mismo benchmark humano. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales, que no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el grafo int8 ocupa 24,8 MB y la inferencia está pensada para CPU.
- GPU recomendadas: no aplica; cualquier GPU serviría para lotes grandes, pero el diseño objetivo es CPU y dispositivos de borde.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (navegador, móvil, contenedores pequeños); el autor no fija un mínimo de memoria de dispositivo.
- Opciones de despliegue: onnxruntime (Python, C++, Node.js), transformers.js en navegador, Docker workers, Android; compatible con text-embeddings-inference y endpoints según los tags del repositorio.
- Latencia declarada: 4–10 ms por texto de 128 tokens en CPU de portátil. No se especifica throughput para lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zlm-v1-iab-classify-edge | 24,1 M | 128 tokens | Clasificación multietiqueta IAB (contenido y audiencia) | Apache 2.0 | Hugging Face, ONNX int8 |
| sentence-transformers/all-MiniLM-L6-v2 | 22,6 M | 256 tokens (típico) | Embeddings de frases; requiere cabezas o comparación vectorial para clasificar | Apache 2.0 | Hugging Face, safetensors/ONNX |
| GPT-5.4-nano (referencia del autor) | No disponible | No disponible | LLM generativo de propósito general usado como clasificador zero-shot | Propietaria | API |
| Clasificadores BERT multietiqueta genéricos | 100 M+ típicamente | 512 tokens | Clasificación con espacio de etiquetas propio | Variable | Hugging Face |

La comparación con GPT-5.4-nano procede únicamente de las afirmaciones del autor (66% de preferencia en 10.000 textos juzgados por GPT-5.5 y F1 0,406 frente a 0,375); no se dispone de una evaluación independiente que la confirme.

## Limitaciones y advertencias

- Solo admite inglés; textos en otros idiomas producirán etiquetas poco fiables.
- Ventana efectiva de 128 tokens: los textos largos se clasifican únicamente por sus primeros 128 word-pieces, lo que puede perder el tema principal si aparece más adelante.
- Precisión Tier-2 moderada (0,2951) con recall alto (0,6515): el modelo tiende a emitir etiquetas adicionales, por lo que conviene ajustar el umbral o limitar el número de resultados según el caso.
- Los resultados de benchmarks son declarados por el autor y marcados como no verificados (`verified: false`); deben tratarse con cautela.
- Riesgo de alucinación de etiquetas limitado por el espacio cerrado, pero puede asignar categorías plausibles incorrectas en textos ambiguos o muy cortos.
- El padding fijo del tokenizador altera las puntuaciones con cuantización dinámica; en producción debe desactivarse al clasificar un texto cada vez.
- No se distribuyen pesos PyTorch, solo el grafo ONNX cuantizado, lo que limita el reentrenamiento directo o el ajuste fino a partir del artefacto publicado.
- La licencia Apache 2.0 permite uso comercial, pero la adecuación a las taxonomías IAB y el cumplimiento de las políticas publicitarias aplicables son responsabilidad del integrador.
- Solo 1 like y un repo de 0,0 GB en el momento de la consulta: ecosistema de comunidad muy reducido, con soporte dependiente del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZeroGPU/zlm-v1-iab-classify-edge
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- IAB Tech Lab Content Taxonomy: https://iabtechlab.com/standards/content-taxonomy/
- Referencia del autor al repositorio de producción: `zgpu-ai/zlm-v1-iab-classify-edge` (identificador citado en el código de ejemplo de la model card)
