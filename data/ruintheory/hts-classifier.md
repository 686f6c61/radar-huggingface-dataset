# ruintheory/hts-classifier

## Resumen

HTS classifier es un sistema de recuperación y reranking, empaquetado para servir en CPU con onnxruntime, que traduce una fotografía de producto y/o un título de producto a un código arancelario estadounidense de 10 dígitos del Harmonized Tariff Schedule (HTS), junto con una descripción aduanera de 30 caracteres o menos, alternativas, una puntuación de confianza, una marca de abstención y las resoluciones aduaneras previas más cercanas como justificación. Lo desarrolla el usuario ruintheory y se publica bajo licencia Apache 2.0.

No se trata de un clasificador softmax clásico: combina una torre de texto de jina-clip-v1 afinada por completo con InfoNCE, una torre de visión congelada de jina-clip-v1 más un adaptador lineal de 768×768, un índice de 20.418 descripciones hoja del HTS y 203.714 fragmentos de resoluciones, y un reranker LightGBM con 250 árboles que reordena los 30 candidatos mejores con 24 características. El bundle ocupa 0,5 GB y está pensado para demostración y evaluación rápida, no como asesoramiento legal.

Su relevancia práctica está en la eficiencia: en 4 hilos de CPU consume menos de 1 GB de RSS, tarda unos 30-45 ms por consulta de texto (incluido el reranking) y unos 250 ms con fotografía, sin dependencia de PyTorch. La revisión del HTS incluida se descargó el 12 de noviembre de 2026 y el bundle corresponde a la versión r4 más reranker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recuperación densa (dos torres CLIP) + índice exacto int8 + reranker LightGBM lambdarank; no es un transformer generativo |
| Parametros totales | no disponible (el paquete pesa 0,5 GB; las torres derivan de jina-clip-v1, cuyos parámetros no se detallan en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens de consulta en la torre de texto; imágenes de 224×224 píxeles de entrada |
| Tipos de cuantizacion | Peso-only 8 bits en ONNX (`MatMulNBits`, bloque 128) para texto y visión; índice con PCA 768→256 y int8 por dimensión; reranker en JSON evaluado en numpy |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`text.onnx`, `vision.onnx`, `score_leaf.onnx`, `score_pool.onnx`), NPZ (`image_adapter.npz`, `index.npz`), Parquet (`leaves.parquet`, `pool.parquet`), JSON (`rerank.json`, `rr_aliases.json`, `meta.json`) |

## Arquitectura y entrenamiento

El sistema sigue un pipeline de cinco etapas. La torre de texto parte del codificador de jina-clip-v1, se afina por completo (768 dimensiones, mean pooling, consultas de hasta 256 tokens) con pérdida InfoNCE y temperatura aprendida, atrayendo cada consulta hacia la descripción hoja del HTS y hacia resoluciones previas con el mismo código; los códigos relacionados con prefijo compartido se enmascaran como falsos negativos y se añade un término de nivel de partida y un anclaje al modelo original. El entrenamiento se hizo en dos fases sobre 566.982 pares consulta→código con batch 256: 1.500 pasos con códigos hermanos del árbol arancelario como negativos duros y 2.500 pasos con negativos minados por el modelo de la fase 1. Se exporta a ONNX con cuantización de peso de 8 bits.

La torre de visión es el codificador visual congelado de jina-clip-v1 (ONNX de 8 bits) más un adaptador lineal de 768×768 con un desplazamiento fijo de brecha de modalidad, entrenado para proyectar fotos al espacio de texto afinado; las consultas con foto y título usan `norm(0.2·image + 0.8·text)`. El índice contiene 20.418 descripciones hoja más 203.714 fragmentos de resoluciones, reducidos con PCA de 768 a 256 y cuantizados a int8 por dimensión, con puntuación exacta por fuerza bruta mediante un GEMM int8 dentro de onnxruntime. La fusión mezcla al 50/50 la similitud de hoja y los votos de las 100 resoluciones más cercanas (sumados sobre prefijos de 4, 6, 8 y 10 dígitos). El reranker LightGBM (`lambdarank`, 250 árboles de 7 hojas, restricciones monótonas) reordena los 30 candidatos con 24 características: rango y puntuación fusionados, brecha de hoja, votos por nivel, coincidencia BM25 contra el texto de la hoja y alias en lenguaje llano, recuentos de cubos "Other" y hermanos, y comprobaciones de hechos declarados (género, fibra, punto/tejido, cantidades). Se entrenó solo con resoluciones de validación de 2023 y la mitad de un conjunto extra de CBP, con validación cruzada de 5 pliegues agrupada por código oro. La confianza es la masa de probabilidad softmax del reranker sobre el código de 6 dígitos superior, y el sistema desciende por el árbol mientras una rama retiene al menos 0,6 de la masa; por debajo de esa profundidad formula una pregunta aclaratoria.

## Capacidades

- Clasificación de productos en códigos HTS de 10 dígitos a partir de texto, imagen o ambos.
- Generación de una descripción aduanera de 30 caracteres o menos para el código predicho.
- Recuperación de alternativas y de las resoluciones aduaneras previas más cercanas como justificación.
- Puntuación de confianza calibrada y abstención explícita cuando la masa sobre el código de 6 dígitos cae por debajo del umbral.
- Formulación de preguntas aclaratorias cuando la confianza no alcanza la profundidad suficiente.
- Clasificación zero-shot de imágenes de producto (pipeline declarado `zero-shot-image-classification`).
- Búsqueda por similitud sobre un índice de 20.418 hojas y 203.714 fragmentos de resoluciones.
- Ejecución en CPU sin PyTorch, solo con onnxruntime, `tokenizers` y numpy.
- No soporta tool calling, agentes, razonamiento multi-paso general ni otras lenguas distintas del inglés.

## Casos de uso

- Clasificación arancelaria en comercio electrónico: dado el título y la foto de un listado, el sistema devuelve un código HTS de 10 dígitos con confianza y alternativas, lo que permite preclasificar catálogos antes de la revisión de un agente aduanal.
- Asistencia a brokers y despachantes: el reranker y las resoluciones previas recuperadas sirven como justificación documentada que el profesional puede verificar contra el HTS y las resoluciones citadas.
- Enriquecimiento de catálogos de marketplace: con 30-45 ms por consulta de texto en 4 hilos de CPU, se pueden procesar lotes grandes de fichas de producto sin GPU.
- Verificación multimodal de listados: cuando el título es ambiguo, la combinación foto más título eleva el top-1 a nivel de partida del 0,67 al 0,89 en las fotos de producto de ABO, lo que ayuda a detectar fichas mal clasificadas.
- Triaje con abstención en producción: el umbral de abstención y las preguntas aclaratorias reducen las respuestas erróneas silenciosas; en 500 listados reales las preguntas por respuesta bajaron de 1,04 a 0,73 con el reranker.
- Despliegue en entornos con recursos limitados: al ocupar menos de 1 GB de RSS y no requerir torch, encaja en contenedores pequeños o en el propio portátil del analista.
- Auditoría y control de calidad: la recuperación de resoluciones pasadas con el mismo código permite muestrear clasificaciones y comparar con precedentes de CBP.

## Benchmarks y rendimiento

Evaluación sobre la ruta servida (shortlist fusionada más reranker, regla estricta de acierto; cada consulta cuenta en el denominador, de modo que un código oro más corto de 10 dígitos cuenta como fallo a 10 dígitos). Entrenamiento con resoluciones estadounidenses de 2022 o anteriores, validación con 2023 y test con 2024 o posterior; intervalos de Wilson al 95 %.

| Conjunto | n | R@10 | top-1 HS6 | top-1 10 dígitos |
|---|---|---|---|---|
| Resoluciones CBP 2024+, descripción completa | 2.855 | 0,890 | 0,658 | 0,415 |
| Resoluciones CBP 2024+, descripción corta | 2.480 | 0,787 | 0,533 | 0,304 |
| HSCodeComp (títulos de producto, solo texto) | 632 | 0,752 | 0,503 [0,464; 0,542] | 0,342 [0,306; 0,380] |
| ATLAS test (títulos de producto) | 200 | 0,710 | 0,540 [0,471; 0,608] | 0,335 [0,273; 0,403] |

Aportación del reranker sobre la shortlist fusionada en el mismo bundle: de +0,6 a +2,5 puntos de top-1 a 10 dígitos en los conjuntos de test (−0,3 en validación out-of-fold), de +2 a +5 puntos de R@10 y menos preguntas aclaratorias. En 500 listados reales de marketplace (oro definido por acuerdo de dos etiquetadores LLM independientes, normalmente a 4-6 dígitos; conjunto también usado para selección de modelo) el top-1 es 0,784. En fotos: en ABO (725 ítems, 29 tipos de producto, nivel de partida) solo imagen da 0,67 de top-1 y foto más título 0,89 a través del reranker; en 424 listados reales con foto, foto más título da 0,792 frente a 0,767 solo con título (+13/−2 ítems, test de signos p = 0,007). El umbral de abstención se activa cuando la masa del HS6 superior queda por debajo del valor configurado (el texto de la model card se corta en ese punto).

## Requisitos de hardware

- Inferencia en CPU: menos de 1 GB de RSS con 4 hilos; no requiere GPU.
- GPU recomendadas: no aplica; el bundle está diseñado para onnxruntime en CPU.
- Cabe en cualquier equipo de consumo: el paquete pesa 0,5 GB y se ejecuta con onnxruntime, `tokenizers` y numpy, sin torch.
- Opciones de despliegue: onnxruntime con el código de servicio `hts/serve.py` y `hts/engine.py` del repositorio del proyecto; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 30-45 ms por consulta de texto (incluido el reranking) y unos 250 ms con fotografía, en 4 hilos de CPU.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ruintheory/hts-classifier | Recuperación + reranking sobre jina-clip-v1 | no disponible (bundle de 0,5 GB) | 256 tokens de consulta | Apache 2.0 | Hugging Face, onnxruntime |
| jinaai/jina-clip-v1 | CLIP de dos torres (modelo base) | no disponible en la información | no disponible | no disponible en la información | Hugging Face |
| Clasificadores LLM zero-shot genéricos | Generativos, prompting | no disponible | según modelo | según modelo | según proveedor |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada; la comparación cuantitativa con otros clasificadores arancelarios no está disponible.

## Limitaciones y advertencias

- No es asesoramiento legal: la clasificación depende de hechos que una foto o un título pueden no mostrar (material, función, composición); la salida debe confirmarse contra el HTS y con un broker autorizado.
- Solo inglés: los títulos y descripciones en otras lenguas no están soportados de forma declarada.
- Contexto de texto limitado a 256 tokens, lo que puede truncar descripciones largas de producto.
- Riesgo de error en códigos de 10 dígitos: el top-1 a 10 dígitos es 0,415 en resoluciones CBP con descripción completa y 0,304 con descripción corta; el rendimiento a 6 dígitos es sustancialmente mejor.
- El conjunto de 500 listados reales se usó también para selección de modelo, por lo que su resultado de 0,784 puede estar optimista.
- El umbral de abstención debe respetarse en producción; ignorarlo convierte casos de baja confianza en respuestas erróneas sin aviso.
- El índice y las hojas corresponden a la revisión del HTS descargada el 12 de noviembre de 2026; cambios posteriores del arancel no se reflejan.
- El reranker se entrenó con resoluciones de 2023 y parte de un conjunto extra de CBP; los benchmarks y las resoluciones de test de 2024 en adelante nunca estuvieron en su entrenamiento, pero pueden existir sesgos derivados de la distribución de resoluciones históricas.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la clasificación arancelaria recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruintheory/hts-classifier
- Modelo base: https://huggingface.co/jinaai/jina-clip-v1
