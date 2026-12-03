# permissive-models/multilingual-forward-looking-statements-base

## Resumen
El modelo `permissive-models/multilingual-forward-looking-statements-base` es un clasificador de texto multilingüe especializado en detectar y tipificar declaraciones prospectivas (forward-looking statements, FLS) en comunicados de empresas y noticias financieras. Lo desarrolla el colectivo permissive-models como un fine-tune del encoder `jhu-clsp/mmBERT-base`, y su propósito es etiquetar cada frase en una de tres categorías: declaración prospectiva específica, declaración prospectiva no específica o declaración no prospectiva.

El modelo resuelve un problema concreto del análisis financiero automatizado: separar las afirmaciones sobre el futuro que incluyen datos verificables (cifras, fechas, acciones concretas) de las meras declaraciones de intenciones sin contenido comprobable, y de las frases puramente retrospectivas o descriptivas. Es relevante porque permite automatizar tareas de extracción de guías de resultados, análisis de riesgo y vigilancia regulatoria en siete idiomas europeos con un único modelo de 307 millones de parámetros y licencia Apache-2.0, lo que facilita su uso comercial sin restricciones.

Arquitectura transformer tipo encoder (ModernBERT), 307.532.547 parámetros, contexto nativo de 8.192 tokens según la familia mmBERT, licencia Apache-2.0 y disponibilidad en safetensors y ONNX. El modelo se publicó en noviembre de 2026 y cuenta con una variante pequeña (`-small`) para despliegues con menos recursos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, fine-tune de jhu-clsp/mmBERT-base) |
| Parámetros totales | 307.532.547 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la familia mmBERT soporta 8.192 tokens; no confirmado para este fine-tune) |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en safetensors y ONNX; cuantizaciones INT8/FP16 no documentadas) |
| Idiomas soportados | en, de, fr, es, it, pt, nl, ja (japonés solo con datos sintéticos y sin conjunto de test) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
El modelo es un fine-tune de clasificación sobre `jhu-clsp/mmBERT-base`, un encoder ModernBERT multilingüe. La cabeza de clasificación produce tres etiquetas: `specific_fls` (afirmación sobre el futuro con cifra, fecha o acción nombrada), `non_specific_fls` (afirmación sobre el futuro sin nada verificable) y `not_fls` (no trata del futuro). Las etiquetas equivalen semánticamente a las de `yiyanghkust/finbert-fls` (`Specific FLS`, `Non-specific FLS`, `Not FLS`), aunque con nombres distintos y en orden de índice diferente, por lo que hay que mapear por significado y no por posición.

El entrenamiento se realizó sobre frases de comunicados de empresas y noticias financieras en siete idiomas (inglés, alemán, francés, español, italiano, portugués y neerlandés), con texto real en cada uno. Las etiquetas de entrenamiento son aquellas en las que dos modelos de pesos abiertos coinciden, según indica la model card. El japonés solo dispone de frases sintéticas de entrenamiento y carece de conjunto de test. La model card menciona explícitamente que se usaron las etiquetas de un modelo cerrado de pago, lo que conviene tener en cuenta al evaluar la procedencia de los datos.

## Capacidades
- Clasificación de frases financieras en tres clases: declaración prospectiva específica, no específica y no prospectiva.
- Detección de declaraciones con contenido verificable (cifras, fechas, acciones nombradas) frente a declaraciones genéricas sobre el futuro.
- Procesamiento multilingüe real en inglés, alemán, francés, español, italiano, portugués y neerlandés.
- Manejo de japonés únicamente con datos sintéticos de entrenamiento, sin garantías de rendimiento.
- Clasificación a nivel de frase, pensada para ejecutarse sobre segmentos previamente divididos de comunicados o noticias.
- Exportación a ONNX para inferencia optimizada en producción.
- No es un modelo generativo: no produce texto, no soporta tool calling, ni razonamiento multi-paso, ni agentes.

## Casos de uso
- Extracción de guías de resultados en comunicados de resultados trimestrales: el modelo identifica qué frases contienen previsiones con cifras o fechas (`specific_fls`) para alimentar sistemas de seguimiento de guidance, separándolas de las declaraciones genéricas.
- Vigilancia regulatoria y cumplimiento: en el análisis de comunicados al mercado, permite localizar declaraciones prospectivas que requieren las advertencias legales correspondientes (safe harbor) y marcar las que carecen de ellas.
- Análisis de riesgo reputacional y de litigios: detectar afirmaciones específicas sobre el futuro que luego no se cumplen, comparando el texto histórico con resultados reales.
- Procesamiento de noticias financieras multilingües: clasificar titulares y párrafos en siete idiomas con un único modelo, simplificando pipelines que antes requerían un modelo por idioma.
- Enriquecimiento de bases de datos de documentos corporativos: etiquetar frases de informes anuales y presentaciones de inversores para búsqueda semántica y filtrado por tipo de declaración.
- Preprocesado para modelos generativos: usar las etiquetas como señal previa para que un LLM posterior se centre solo en las frases prospectivas relevantes, reduciendo coste y ruido.
- Investigación académica en finanzas computacionales: generar datasets etiquetados de FLS en varios idiomas europeos con licencia permisiva para estudios reproducibles.

## Benchmarks y rendimiento
Resultados declarados por el autor en el model-index (no verificados de forma independiente). El conjunto de test son documentos retenidos de la misma fuente que los datos de entrenamiento, con etiquetas en las que coinciden dos modelos de pesos abiertos.

| Idioma | Accuracy | Macro F1 |
|---|---|---|
| Global (7 idiomas) | 0,9501 | 0,9128 |
| Inglés (en) | 0,9694 | 0,9347 |
| Alemán (de) | 0,9551 | 0,8958 |
| Francés (fr) | 0,9513 | 0,9230 |
| Neerlandés (nl) | 0,9660 | 0,9250 |
| Italiano (it) | 0,9456 | 0,9006 |
| Portugués (pt) | 0,9170 | 0,9055 |
| Español (es) | 0,8763 | 0,8447 |

No se han publicado resultados de benchmarks en la información disponible para comparaciones con otros modelos (MMLU, HumanEval, GSM8K no aplican a un clasificador de este tipo).

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 0,6 GB para los pesos (307 M de parámetros); en FP32, alrededor de 1,2 GB. Con overhead de activaciones y batch, un despliegue típico requiere entre 1 y 2 GB de VRAM.
- Cabe en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, así como en CPU para lotes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesamiento por lotes de grandes volúmenes de documentos.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (hay pesos ONNX en el repo), Text Embeddings Inference (el tag `text-embeddings-inference` está presente), y servidores compatibles con endpoints. No se documenta soporte específico de vLLM o llama.cpp para este modelo de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un encoder de 307 M de parámetros, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Tarea | Licencia | Contexto |
|---|---|---|---|---|---|
| multilingual-forward-looking-statements-base | 307,5 M | 7 (+ ja sintético) | Clasificación FLS (3 clases) | Apache-2.0 | no disponible |
| yiyanghkust/finbert-fls | no disponible | principalmente inglés | Clasificación FLS (3 clases, mismas categorías semánticas) | no disponible en la información | no disponible |
| permissive-models/multilingual-forward-looking-statements-small | no disponible | 7 (+ ja sintético) | Clasificación FLS | Apache-2.0 | no disponible |
| jhu-clsp/mmBERT-base (modelo base) | no disponible | multilingüe | encoder general, sin cabeza de clasificación | no disponible en la información | 8.192 tokens (familia) |

El modelo se diferencia de `finbert-fls` por su cobertura multilingüe real y su licencia Apache-2.0 explícita para uso comercial. Frente a su variante `-small`, ofrece presumiblemente mayor precisión a costa de más parámetros, aunque no hay datos comparativos publicados.

## Limitaciones y advertencias
- El conjunto de test procede de la misma fuente que los datos de entrenamiento, por lo que las métricas pueden sobreestimar el rendimiento en dominios nuevos.
- Las etiquetas de entrenamiento se basan en el acuerdo entre dos modelos abiertos, no en anotación humana; esto puede introducir sesgos sistemáticos heredados de esos modelos.
- La model card reconoce el uso de las etiquetas de un modelo cerrado de pago en el entrenamiento, lo que plantea dudas sobre la procedencia y posibles restricciones de los datos.
- El español es el idioma con peor rendimiento (accuracy 0,8763, macro F1 0,8447), notablemente por debajo del resto.
- El japonés solo tiene datos sintéticos y ningún conjunto de test: no hay evidencia de su calidad en ese idioma.
- Las definiciones de las clases difieren de las de `finbert-fls`; no se deben mapear por índice sino por significado.
- Es un clasificador a nivel de frase: requiere segmentación previa y no maneja documentos completos ni relaciones entre frases.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente en frases ambiguas o con ironía.
- No se documentan sesgos demográficos ni de otro tipo; al entrenarse sobre comunicados corporativos, puede estar sesgado hacia el registro formal de grandes empresas cotizadas.
- Licencia Apache-2.0 permite uso comercial, modificación y redistribución sin pago, pero conviene revisar la sección de disclaimer de la model card para responsabilidades.

## Enlaces
- Hugging Face: https://huggingface.co/permissive-models/multilingual-forward-looking-statements-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Variante pequeña: https://huggingface.co/permissive-models/multilingual-forward-looking-statements-small
- Modelo de referencia con las mismas clases: https://huggingface.co/yiyanghkust/finbert-fls
