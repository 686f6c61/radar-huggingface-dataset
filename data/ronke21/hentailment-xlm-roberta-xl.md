# ronke21/HEntailment-xlm-roberta-xl

## Resumen

HEntailment-xlm-roberta-xl es un modelo de inferencia de lenguaje natural (NLI) en hebreo, desarrollado por Ron Keinan (usuario ronke21) en el marco de una investigación académica con Reut Tsarfaty, presentada en EACL 2027. Se trata de un ajuste fino completo de facebook/xlm-roberta-xl, un transformer encoder de tipo XLM-RoBERTa en su variante XL, sobre el conjunto de datos HEntailment, que agrupa cinco fuentes distintas de pares (premisa, hipótesis) etiquetados con tres clases: implicación, contradicción y neutralidad.

El modelo resuelve una tarea de clasificación de texto de tres vías específica para hebreo, un idioma con relativamente pocos recursos en el ecosistema NLI. Su relevancia radica en que demuestra que un encoder multilingüe de gran tamaño, ajustado con datos nativos en hebreo, alcanza rendimientos muy altos en conjuntos de evaluación derivados de tareas nativas (macro-F1 entre 0,837 y 0,980), mientras que su rendimiento cae drásticamente en conjuntos traducidos (0,324-0,421), lo que ilustra el fenómeno de transferencia entre tareas que da título al artículo.

Con 3.482.493.443 parámetros y un repositorio de 14 GB en formato safetensors, es un modelo pesado para ser un encoder de clasificación, lo que condiciona sus requisitos de hardware. La licencia es Apache 2.0, aunque el autor indica que también aplica la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa XL) con cabeza de clasificación de secuencias |
| Parametros totales | 3.482.493.443 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 (aplica también la del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/xlm-roberta-xl, un encoder transformer de la familia XLM-RoBERTa en su variante de mayor tamaño, y se ajusta completamente (full fine-tuning) añadiendo una cabeza de clasificación para tres clases. La entrada es un par de secuencias (premisa, hipótesis) procesado como sentence pair; las etiquetas son 0 para implicación, 1 para contradicción y 2 para neutralidad.

El entrenamiento se realizó sobre HEntailment, un conjunto que agrupa las cinco fuentes del benchmark con 15.000 filas balanceadas por clase. Los hiperparámetros indicados en la model card son: learning rate 2e-5, batch size 32, hasta 20 épocas, selección del mejor checkpoint por macro-F1 en desarrollo y semilla 42. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO (no aplicables habitualmente a un encoder de clasificación). La innovación metodológica principal del trabajo asociado es el análisis de transferencia entre tareas y del efecto de la traducción en los conjuntos de evaluación.

## Capacidades

- Clasificación de inferencia de lenguaje natural en hebreo en tres clases: implicación, contradicción y neutralidad.
- Procesamiento de pares de secuencias (premisa, hipótesis) como entrada de tipo sentence pair.
- Especialización monolingüe en hebreo; no se documenta soporte funcional para otros idiomas.
- No dispone de generación de texto, razonamiento generativo, código ni matemáticas: es un modelo discriminativo de clasificación.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- No incluye modo thinking, visión ni audio.
- Salida limitada a las tres etiquetas definidas en la cabeza de clasificación.

## Casos de uso

- Verificación de consistencia en resúmenes en hebreo: dado un documento y un resumen generado, el modelo puede clasificar si el resumen se implica, contradice o es neutral respecto al original, aprovechando su rendimiento en HeSum (0,884) y HebSummaries (0,837).
- Detección de contradicciones en bases de conocimiento: comparar pares de afirmaciones extraídas de fuentes distintas para señalar inconsistencias, útil en tareas de curación de datos.
- Filtrado de pares de preguntas y respuestas: evaluar si una respuesta candidata se implica respecto a una pregunta o a una respuesta de referencia, apoyándose en el resultado en QASem (0,918).
- Búsqueda semántica y reordenación de resultados: usar la puntuación de implicación como señal de relevancia entre una consulta y documentos candidatos en hebreo.
- Evaluación de paráfrasis: identificar reformulaciones equivalentes gracias al rendimiento en Hebrew-Paraphrase (0,961), por ejemplo para deduplicar contenidos.
- Anotación asistida de corpus NLI: preetiquetar pares para revisión humana en proyectos de construcción de datos en hebreo, reduciendo el coste de anotación manual.
- Control de calidad en pipelines de traducción o generación: detectar si un texto derivado contradice la fuente original, con la advertencia de que el rendimiento en conjuntos traducidos es bajo.

## Benchmarks y rendimiento

Resultados de macro-F1 en test según la model card. La columna "este modelo" corresponde al checkpoint con semilla 42; la columna "artículo" es la media ± desviación típica sobre las semillas 42, 43 y 44.

| Conjunto de test | Este modelo (semilla 42) | Artículo (media ± SD) |
|---|---:|---:|
| HeQ | 0,980 | 0,976 ± 0,001 |
| QASem | 0,918 | 0,913 ± 0,009 |
| HeSum | 0,884 | 0,882 ± 0,002 |
| HebSummaries | 0,837 | 0,832 ± 0,006 |
| Hebrew-Paraphrase | 0,961 | 0,959 ± 0,004 |
| HebNLI (traducido) | 0,421 | 0,462 ± 0,042 |
| LCHAIM (traducido) | 0,324 | 0,326 ± 0,011 |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a un encoder de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): en torno a 14 GB solo para los pesos, más memoria para activaciones y el tokenizador; se recomienda al menos 16-20 GB.
- En fp16/bf16 los pesos ocuparían aproximadamente 7 GB, aunque no se documentan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: A100, H100 o GPUs de 24 GB o más (RTX 3090, RTX 4090) para trabajar con comodidad en fp32; en consumer GPU de 8-12 GB sería necesario cuantizar o usar precisión reducida, sin garantía documentada.
- Opciones de despliegue: transformers con AutoModelForSequenceClassification (uso indicado en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ronke21/HEntailment-xlm-roberta-xl | 3.482.493.443 | no disponible | NLI hebreo (3 clases) | Apache 2.0 | Hugging Face |
| facebook/xlm-roberta-xl (base) | 3.482.493.443 | no disponible | encoder multilingüe general | MIT (modelo base) | Hugging Face |
| Alternativas NLI en hebreo de menor tamaño | no disponible | no disponible | NLI hebreo | no disponible | no disponible |

No se dispone en la información proporcionada de resultados comparativos con otros modelos NLI específicos para hebreo; la model card solo compara el checkpoint con la media de semillas del mismo artículo.

## Limitaciones y advertencias

- Rendimiento muy bajo en conjuntos traducidos: macro-F1 de 0,421 en HebNLI y 0,324 en LCHAIM, lo que indica escasa robustez ante datos traducidos automáticamente.
- Especialización monolingüe: solo hebreo; no debe esperarse un comportamiento fiable en otros idiomas.
- Modelo puramente discriminativo: no genera texto ni razona de forma generativa; usarlo fuera de la clasificación de pares no es adecuado.
- Riesgo de sesgos heredados del corpus HEntailment y de las fuentes que lo componen; no se documenta un análisis de sesgos en la información disponible.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas en dominios alejados de los datos de entrenamiento.
- Longitud de contexto no documentada; los pares largos pueden requerir truncamiento.
- Licencia Apache 2.0, pero el autor señala que también aplica la licencia del modelo base; conviene verificar las condiciones de facebook/xlm-roberta-xl antes de un uso comercial.
- Repositorio de 14 GB y más de 3.400 millones de parámetros: coste de despliegue elevado para una tarea de clasificación.
- Solo 20 descargas y ningún "like" en el momento de la consulta: modelo muy reciente y con poca validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/HEntailment-xlm-roberta-xl
- Modelo base: https://huggingface.co/facebook/xlm-roberta-xl
- Artículo (arXiv): https://arxiv.org/abs/2611.37176
- Conjunto de datos: https://huggingface.co/datasets/ronke21/HEntailment
