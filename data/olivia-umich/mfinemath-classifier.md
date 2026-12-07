# Olivia-umich/mfinemath-classifier

## Resumen

mFineMath-classifier es un clasificador de calidad de documentos matemáticos multilingüe desarrollado por Olivia-umich. Su función es puntuar un documento en cualquier idioma en la escala FineMath de 0 a 5, que mide el contenido matemático educativo y paso a paso, de modo que los corpus web multilingües puedan filtrarse con los mismos criterios que FineMath aplica al inglés. Es, por tanto, una versión multilingüe del clasificador original de HuggingFaceTB.

Técnicamente no es un transformer completo, sino un perceptrón multicapa (MLP) de 11,8 millones de parámetros que opera sobre embeddings congelados de jhu-clsp/mmBERT-base (768 dimensiones). Se entrenó con el método de transferencia basado en traducción descrito por Sabolčec et al. en el artículo sobre adaptación de clasificadores de calidad ingleses para la selección de datos de preentrenamiento multilingües.

Su relevancia es acotada pero concreta: si ya se dispone de los embeddings mmBERT de un corpus, puntuarlo cuesta solo el forward del MLP. Conviene leer su evaluación antes de confiar en él, porque el propio autor advierte que, sobre texto web multilingüe sin filtrar, no supera al clasificador original aplicado directamente a texto no inglés; la recomendación es promediar ambas puntuaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 768 → 3072 → 3072 → 1 (ReLU) sobre embeddings congelados de mmBERT-base con mean pooling |
| Parametros totales | 11.805.697 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 8192 tokens en el encoder; el profesor solo vio los primeros 512 tokens de la traducción |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingüe (pares de entrenamiento en 311 idiomas); lista exhaustiva no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y PyTorch (.pt), ambos con las mismas claves `classifier.{0,2,4}.{weight,bias}` |

## Arquitectura y entrenamiento

El modelo es un clasificador ligero: un MLP de tres capas (768 → 3072 → 3072 → 1, con activación ReLU) que recibe un vector de 768 dimensiones obtenido por mean pooling del último estado oculto de jhu-clsp/mmBERT-base sobre los tokens no de padding. El encoder está congelado y se usa en bf16, en la revisión `c5955035435e2bf121cde7f3c8863ef52ff35d82`, con hasta 8192 tokens de entrada. La receta de entrada debe reproducirse exactamente para obtener puntuaciones comparables.

El entrenamiento siguió el método de transferencia por traducción del artículo de Sabolčec et al. Se partió de 544.030 pares (documento original, traducción al inglés) en 311 idiomas procedentes de FineTranslations-Edu, un subconjunto filtrado por educación de FineTranslations, cuyas traducciones fueron generadas por Hugging Face con Gemma 3 27B en la construcción del dataset original. La etiqueta de cada documento en su idioma original es la puntuación que el clasificador FineMath original asignó a su traducción inglesa (primeros 512 tokens). Como ancla se añadieron 975.887 documentos en inglés puntuados directamente por FineMath: positivos de FineMath 3+ e InfiWebMath 3+, más muestras de MegaMath, FineWeb-edu y DCLM-edu. El reparto es por documento (90% entrenamiento, 5% validación, 5% test), con 489.286 documentos multilingües y 878.133 ingleses en el conjunto de entrenamiento. La optimización usó pérdida de regresión L1, AdamW con pico de 3e-4, calentamiento lineal del 10% y decaimiento coseno, tamaño de lote 1024, 6 épocas y semilla 0.

## Capacidades

- Puntuación de calidad matemática de documentos en una escala continua de 0 a 5, alineada con los criterios FineMath de contenido educativo y paso a paso.
- Clasificación multilingüe: cubre documentos en los 311 idiomas representados en los pares de entrenamiento, aunque con calidad desigual.
- Filtrado de corpus a gran escala: si los embeddings mmBERT del corpus ya existen, el coste por documento es solo el forward del MLP.
- Puntuación por lotes mediante la clase `MFineMathScorer` incluida en el repositorio.
- Umbrales configurables: 2,5 corresponde a FineMath 3+ y 3,5 a FineMath 4+.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de corpus multilingües para preentrenamiento: puntuar documentos web en varios idiomas y conservar los que superan el umbral de calidad matemática antes de incorporarlos a un dataset de entrenamiento.
- Construcción de datasets matemáticos multilingües: seleccionar contenido educativo paso a paso en idiomas distintos del inglés para equilibrar la mezcla de datos.
- Reutilización de embeddings existentes: en pipelines que ya calculan embeddings mmBERT para otras tareas, añadir el filtro FineMath con coste computacional mínimo.
- Puntuación combinada con el clasificador original: promediar las puntuaciones de ambos modelos para mejorar la precisión del filtrado, como recomienda el autor.
- Auditoría de calidad de corpus: estimar qué proporción de un corpus web contiene contenido matemático educativo real mediante un muestreo puntuado.
- Experimentación en investigación sobre selección de datos: comparar estrategias de transferencia de clasificadores entre idiomas con una implementación de referencia ligera.

## Benchmarks y rendimiento

Acuerdo con el profesor sobre 27.589 documentos multilingües reservados (617 de ellos 3+). El objetivo es la puntuación del clasificador FineMath sobre la traducción inglesa; la línea base es el clasificador original aplicado al texto en su idioma original.

| Puntuador | MAE | Spearman | F1 a 3+ | Precisión | Recall | Average precision |
|---|---|---|---|---|---|---|
| Este modelo | 0,154 | 0,848 | 0,804 | 0,883 | 0,737 | 0,889 |
| Clasificador original sobre texto original | 0,168 | 0,841 | 0,828 | 0,799 | 0,859 | 0,916 |
| Mismo MLP entrenado solo con datos ingleses | 0,257 | 0,606 | 0,568 | 0,870 | 0,421 | 0,727 |

En seis idiomas excluidos del entrenamiento (japonés, turco, persa, hindi, finlandés y griego), el F1 cayó de 0,78 (línea base) a 0,63.

Evaluación con juez LLM independiente (Llama-3.1-70B-Instruct con el prompt oficial de anotación FineMath) sobre una muestra estratificada de 6.739 documentos de texto web multilingüe sin filtrar (una porción de 1,5 millones de documentos de FineWeb2):

| Regla de selección | Proporción del corpus conservada | Precisión | Documentos matemáticos conservados |
|---|---|---|---|
| Este modelo ≥ 2,5 | 0,190% | 0,46 | 0,85 |
| Clasificador original ≥ 2,5 | 0,196% | 0,45 | 0,85 |
| Media de ambos ≥ 2,5 | 0,159% | 0,55 | 0,84 |
| Media de ambos ≥ 3,0 | 0,076% | 0,74 | 0,55 |
| Media de ambos ≥ 3,5 | 0,034% | 0,90 | 0,29 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el encoder mmBERT-base en bf16 ocupa del orden de 0,3 GB y el MLP apenas unos megabytes. El cuello de botella es el encoder, no el clasificador.
- GPU recomendadas: cualquier GPU con suficiente memoria para mmBERT-base a 8192 tokens; una RTX 4090 o incluso GPUs consumer menores son suficientes.
- Cabe en GPU consumer: sí, con holgura.
- Opciones de despliegue: el repositorio proporciona `mfinemath.py` con la clase `MFineMathScorer`, que carga los pesos vía `huggingface_hub`. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada; el autor señala únicamente que, con embeddings precalculados, el coste es solo el forward del MLP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mFineMath-classifier (este) | 11,8 M (MLP) + encoder mmBERT-base congelado | 8192 tokens | Clasificador de calidad matemática multilingüe | Apache 2.0 | Hugging Face |
| HuggingFaceTB/finemath-classifier | no disponible | no disponible | Clasificador de calidad matemática para inglés, con encoder multilingual-e5-small | no disponible | Hugging Face |
| Mismo MLP entrenado solo con datos ingleses (referencia interna) | 11,8 M | 8192 tokens | Variante de ablación sin pares multilingües | no disponible | no disponible |

El clasificador original de FineMath es la alternativa directa: según la evaluación del autor, aplicado de forma zero-shot a texto no inglés rinde de forma comparable a este modelo, con mayor recall y mejor average precision pero menor precisión. La media de ambos puntuadores es la opción recomendada.

## Limitaciones y advertencias

- Empatado con el clasificador original zero-shot sobre texto web sin filtrar; el uso recomendado es promediar ambas puntuaciones.
- Con el umbral estándar de 3+, menos de la mitad de los documentos web seleccionados son realmente 3+ según el juez LLM; conviene subir el umbral cuando prime la precisión.
- Sobresecciona vietnamita, indonesio y tailandés (precisión del juez de 0,15 a 0,34 con umbral 3+).
- Rendimiento más débil en idiomas ausentes de los pares de entrenamiento: el F1 cae de 0,78 a 0,63 en los seis idiomas excluidos.
- Las etiquetas provienen de un clasificador inglés aplicado a traducciones automáticas de Gemma 3 27B, cuya calidad varía entre idiomas, y el profesor solo vio los primeros 512 tokens de la traducción mientras que el embedding cubre hasta 8192.
- Solo el 2,2% de los pares multilingües son 3+ según el profesor, por lo que la mayoría de ejemplos positivos son ingleses.
- Riesgo de alucinación no aplica al no ser un modelo generativo; el riesgo es de falsos positivos y negativos en la clasificación.
- Licencia Apache 2.0, que permite uso comercial sin restricciones adicionales conocidas.
- La receta de entrada debe reproducirse exactamente (revisión concreta del encoder, bf16, mean pooling sobre tokens no de padding); desviarse de ella invalida las puntuaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Olivia-umich/mfinemath-classifier
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Clasificador FineMath original: https://huggingface.co/HuggingFaceTB/finemath-classifier
- Dataset FineTranslations-Edu: https://huggingface.co/datasets/HuggingFaceFW/finetranslations-edu
- Artículo de referencia (Sabolčec et al., arXiv 2610.11585): no disponible como enlace directo en la información proporcionada
