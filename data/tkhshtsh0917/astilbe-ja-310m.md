# tkhshtsh0917/astilbe-ja-310m

## Resumen

`astilbe-ja-310m` es un modelo de recuperación de información en japonés que combina la arquitectura ModernBERT con una técnica de interacción tardía de tipo ColBERT. Desarrollado por el usuario de Hugging Face tkhshtsh0917, el modelo se construye mediante ajuste fino sobre el checkpoint `cl-nagoya/ruri-v3-pt-310m` y genera un vector de 128 dimensiones por cada token, puntuando la relevancia mediante MaxSim. Se integra de forma nativa en Sentence Transformers a través de la clase `MultiVectorEncoder`, sin necesidad de `trust_remote_code`.

El modelo resuelve el problema de la recuperación de documentos con interacción multi-vector, ofreciendo una alternativa intermedia entre los modelos densos de un solo vector y los modelos dispersos. Con 314,6 millones de parámetros, alcanza un nDCG@10 medio de 0,736 en las 11 tareas de recuperación de JMTEB-lite a 512 tokens, y mantiene un rendimiento sólido (0,889) cuando se evalúa con documentos largos de hasta 8.192 tokens, pese a haber sido entrenado a 512 tokens. Es relevante porque su conjunto de datos de ajuste fino no contiene texto derivado de MS MARCO y proviene de datasets cuyas fichas no prohíben el uso comercial, lo que facilita su adopción en entornos productivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder) con proyección lineal 768 → 128 sin sesgo; interacción tardía tipo ColBERT |
| Parametros totales | 314.611.968 (315M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens para consultas y 512 tokens para documentos por defecto; configurable hasta 8.192 tokens para documentos |
| Tipos de cuantizacion | int8 (vectores); reducción de vectores mediante clustering de Ward (mitad o un tercio); float16 como referencia |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de vectores | 128 dimensiones por token, longitud unitaria |
| Funcion de similitud | MaxSim (suma sobre tokens de la consulta de la mejor similitud coseno con un token del documento) |
| Prompts registrados | `検索クエリ: ` (query) y `検索文書: ` (document), añadidos automáticamente por `encode_query` y `encode_document` |
| Libreria | sentence-transformers >= 6.3 |
| Pipeline | feature-extraction |
| Entrenado con | Sentence Transformers 6.3.0, transformers 5.27.1, PyTorch 2.15.0 |

## Arquitectura y entrenamiento

El modelo parte del encoder `cl-nagoya/ruri-v3-pt-310m`, basado en ModernBERT con 315 millones de parámetros. Sobre la salida del encoder se aplica una proyección lineal de 768 a 128 dimensiones sin sesgo, que reduce la dimensionalidad de cada token a un vector unitario de 128 dimensiones. La puntuación de relevancia se calcula mediante MaxSim: para cada token de la consulta se toma la mejor similitud coseno con cualquier token del documento y se suman esos valores. El modelo incluye tokens especiales y tokens de prompt en la representación, de modo que la secuencia completa (texto, prompt y tokens especiales) genera vectores.

El ajuste fino se realizó con Sentence Transformers 6.3.0, transformers 5.27.1 y PyTorch 2.15.0, y el código de entrenamiento está disponible en el repositorio `tkhshtsh0917/astilbe` (v0.1.0). Los datos de entrenamiento provienen de `cl-nagoya/ruri-v3-dataset-ft`, `hpprc/mqa-ja` y `hotchpotch/JFWIR`, y las filas de ajuste fino no contienen texto derivado de MS MARCO. El modelo se entrenó a 512 tokens, pero se evaluó con documentos de hasta 8.192 tokens ajustando `model[0].document_length`. No se dispone de información detallada sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de embeddings multi-vector en japonés: un vector de 128 dimensiones por token, con similitud MaxSim para recuperación de información.
- Recuperación de documentos con interacción tardía tipo ColBERT, sin necesidad de índice aproximado en las evaluaciones publicadas.
- Soporte de documentos largos: lectura configurable hasta 8.192 tokens, aunque el entrenamiento se realizó a 512 tokens.
- Integración nativa con Sentence Transformers mediante `MultiVectorEncoder`, sin `trust_remote_code`.
- Prompts de consulta y documento registrados y aplicados automáticamente por `encode_query` y `encode_document`.
- Combinación con el modelo disperso `muscari-ja-310m-sae` para mejorar la puntuación a 512 tokens (fórmula `score = m + 0.1 × z`).
- Reducción del tamaño de índice mediante cuantización int8 o clustering de Ward (mitad o un tercio de vectores) con pérdidas de hasta 0,005 en la media.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión: es un modelo exclusivamente de extracción de características para recuperación.

## Casos de uso

- **Búsqueda semántica en corpus japoneses**: el modelo genera vectores por token y puntúa con MaxSim, lo que permite recuperar documentos relevantes en japonés con mayor precisión que un modelo denso de un solo vector en tareas de recuperación. Adecuado para motores de búsqueda internos sobre documentación técnica o normativa.
- **Recuperación de documentos largos**: con `model[0].document_length = 8192`, el modelo mantiene un nDCG@10 medio de 0,889 en cinco conjuntos de documentos largos, por lo que es apto para indexar informes, contratos o artículos extensos sin fragmentarlos en exceso.
- **Sistemas de preguntas y respuestas sobre corpus**: al combinar la recuperación multi-vector con un generador posterior, el modelo actúa como recuperador de pasajes relevantes en japonés, aprovechando los prompts `検索クエリ: ` y `検索文書: ` para distinguir consultas de documentos.
- **Búsqueda híbrida con modelo disperso**: la suma de la puntuación de `astilbe-ja-310m` con la de `muscari-ja-310m-sae` eleva la media a 512 tokens de 0,736 a 0,758, lo que permite construir pipelines de recuperación híbrida densa-dispersa en japonés.
- **Indexación con restricciones de memoria**: la cuantización int8 de los vectores reduce el tamaño del índice a aproximadamente el 51 % de los bytes de float16 con una pérdida máxima de 0,005 en la media, útil en despliegues con presupuesto de almacenamiento limitado.
- **Recuperación en entornos comerciales**: la licencia Apache 2.0 y el uso de datasets cuyas fichas no prohíben el uso comercial facilitan la integración en productos comerciales sin restricciones adicionales de licencia.
- **Evaluación de sistemas de recuperación en japonés**: el modelo sirve como referencia para comparar pipelines de recuperación en las tareas de JMTEB-lite, dado que se publican resultados por tarea y por semilla de entrenamiento.

## Benchmarks y rendimiento

| Tarea / metrica | astilbe-ja-310m | Modelo denso (mismas filas) | mLateOn | Sazanami-ColBERT-310m | ruri-v3-310m |
|---|---|---|---|---|---|
| JMTEB-lite, media nDCG@10 a 512 tokens | 0,736 (0,734–0,737 en 3 semillas) | 0,718 | 0,735 | 0,731 | 0,738 |
| Documentos largos, media a 8.192 tokens | 0,889 (0,885–0,893 en 3 semillas) | 0,829 | 0,895 | no disponible | no disponible |
| muscari-ja-310m-sae combinado a 512 tokens | 0,758 | no disponible | no disponible | no disponible | no disponible |
| JaGovFaqs | 0,714 | no disponible | no disponible | 0,782 | 0,773 |
| Mintaka | 0,270 | no disponible | no disponible | no disponible | 0,336 |
| MultiLongDoc a 512 tokens | 0,308 (0,308–0,356 en semillas) | no disponible | no disponible | no disponible | 0,359 |
| MultiLongDoc a 8.192 tokens | 0,644 | no disponible | 0,734 | no disponible | no disponible |

Nota: los conjuntos de entrenamiento de los modelos comparados difieren del de este modelo; los datos de la tabla proceden de la model card del autor.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 315 millones de parámetros en float16, el modelo requiere aproximadamente 0,63 GB solo para pesos, más memoria para activaciones y vectores de salida; en la práctica, entre 1,5 y 3 GB de VRAM según la longitud de la secuencia y el tamaño del lote.
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; modelos como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas. Para indexación a gran escala se recomienda A100 o H100 por el throughput.
- **Cabe en GPU de consumo**: sí, en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, e incluso en CPU para volúmenes pequeños.
- **Opciones de despliegue**: Sentence Transformers (>= 6.3) con `MultiVectorEncoder`; el modelo es compatible con Text Embeddings Inference (TEI) y con endpoints de Hugging Face. No se menciona soporte para llama.cpp, Ollama ni vLLM en la información disponible.
- **Latencia y throughput**: no disponibles en la información proporcionada. El autor indica que las cifras publicadas provienen de puntuar todos los documentos de un corpus sin índice aproximado, y que el comportamiento en un índice PLAID u otro no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | JMTEB-lite (512) | Documentos largos (8.192) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| astilbe-ja-310m | 315M | 512 por defecto, hasta 8.192 | Multi-vector (ColBERT, MaxSim) | 0,736 | 0,889 | Apache 2.0 | Hugging Face, Sentence Transformers |
| mLateOn | no disponible | no disponible | Multi-vector | 0,735 | 0,895 | no disponible | no disponible |
| Sazanami-ColBERT-310m | 310M | no disponible | Multi-vector (ColBERT) | 0,731 | no disponible | no disponible | no disponible |
| ruri-v3-310m | 310M | no disponible | Denso (un vector) | 0,738 | no disponible | no disponible | Hugging Face |
| muscari-ja-310m-sae | 310M (mismo encoder) | 512 | Disperso (SAE) | 0,857 en documentos largos | no disponible | no disponible | Hugging Face |

Los modelos comparados emplean datos de entrenamiento distintos: Sazanami-ColBERT-310m usó una traducción japonesa de MS MARCO, mLateOn lista MIRACL y MLDR en su ficha, y ruri-v3-310m se ajustó con aproximadamente el doble de filas del dataset del que provienen las filas de Wikipedia de este modelo.

## Limitaciones y advertencias

- **Rendimiento inferior en tareas específicas**: en JaGovFaqs obtiene 0,714 frente a 0,773 de ruri-v3-310m y 0,782 de Sazanami-ColBERT-310m; en Mintaka, 0,270 frente a 0,336 de ruri-v3-310m; en MultiLongDoc a 512 tokens, 0,308 frente a 0,359 de ruri-v3-310m; y en MultiLongDoc a 8.192 tokens, 0,644 frente a 0,734 de mLateOn.
- **Alta varianza en MultiLongDoc a 512 tokens**: el rango entre semillas es de 0,308 a 0,356, lo que indica inestabilidad en esa tarea concreta.
- **Solo japonés**: el modelo está entrenado y etiquetado exclusivamente para el idioma japonés; no se ha evaluado su rendimiento en otros idiomas.
- **Comportamiento en índices aproximados no medido**: las cifras publicadas se obtuvieron puntuando todos los documentos del corpus sin índice aproximado; el rendimiento en PLAID u otros índices no se ha medido.
- **Entrenamiento a 512 tokens**: aunque se evalúa con documentos de hasta 8.192 tokens, el entrenamiento se realizó a 512 tokens, lo que puede afectar a la generalización en documentos muy largos.
- **Riesgo de sesgo y alucinación**: no se dispone de información sobre sesgos conocidos ni sobre riesgos de alucinación en la información proporcionada; al ser un modelo de recuperación y no de generación, el riesgo de alucinación se limita a la selección de documentos irrelevantes.
- **Restricciones de licencia**: la licencia Apache 2.0 permite uso comercial, pero los datasets de entrenamiento tienen sus propias condiciones; el autor indica que las fichas de los datasets no prohíben el uso comercial, aunque conviene verificar cada caso.
- **Dependencia de la librería**: requiere Sentence Transformers >= 6.3 para cargar `MultiVectorEncoder`; versiones anteriores no son compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/astilbe-ja-310m
- Repositorio de código: https://github.com/tkhshtsh0917/astilbe (v0.1.0)
- Documentación: https://tkhshtsh0917.github.io/astilbe/
- Guía de reproducción: https://github.com/tkhshtsh0917/astilbe/blob/v0.1.0/docs/reproduce.md
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- Modelo disperso complementario: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae
- Dataset de ajuste fino: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Dataset MQA japonés: https://huggingface.co/datasets/hpprc/mqa-ja
- Dataset JFWIR: https://huggingface.co/datasets/hotchpotch/JFWIR
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
