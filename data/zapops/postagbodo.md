# zapops/postagbodo

## Resumen

`zapops/postagbodo` es un modelo de etiquetado morfosintáctico (part-of-speech tagging) para el idioma bodo escrito en escritura devanagari. Lo publica el usuario zapops en Hugging Face y se distribuye en un repositorio de 1,2 GB que contiene dos variantes: una basada en XLM-RoBERTa base y otra neuronal de caracteres (Char-BiLSTM-CRF) con vectores FastText. La tarea es de clasificación de tokens (`token-classification`), con 35 etiquetas POS posibles por token.

El problema que resuelve es la ausencia de herramientas de etiquetado POS de calidad para bodo, un idioma de la familia sino-tibetana hablado en Assam con recursos de PLN limitados. Ambos modelos se entrenaron sobre 25.133 frases del corpus Alayaran Bodo POS, curado a partir de datos CoNLL, y se evaluaron sobre 39.139 tokens en 2.967 frases de validación pre-tokenizadas. La variante XLM-RoBERTa obtiene un 79,98 % de precisión de validación y un 52,14 % de macro F1, mientras que la variante de caracteres alcanza un 71,25 % de precisión y un 46,18 % de macro F1, con una caída acusada (9,62 %) en palabras no vistas.

El modelo es relevante para la comunidad de PLN de bajos recursos porque publica tanto el checkpoint transformer como una alternativa ligera entrenada desde cero, con los informes de validación incluidos por carpeta. La licencia no está indicada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (XLM-RoBERTa base) y Char-BiLSTM-CRF con FastText (dos variantes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada a nivel de frase pre-tokenizada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bodo (código `brx`), escritura devanagari |
| Licencia | no disponible |
| Formato de pesos | safetensors (PyTorch); el repositorio incluye código de inferencia propio |

## Arquitectura y entrenamiento

La variante principal parte de XLM-RoBERTa base, un transformer encoder multilingüe, y le añade una cabeza de clasificación de tokens para 35 etiquetas POS. La segunda variante es un Char-BiLSTM-CRF (red bidireccional LSTM a nivel de carácter con capa condicional de campo aleatorio) inicializado con vectores FastText aprendidos a partir del texto de entrenamiento y de IndicCorpV2 Bodo.

Ambos modelos se entrenaron con 25.133 frases del corpus Alayaran Bodo POS limpio, con validación sobre 2.967 frases pre-tokenizadas (39.139 tokens). La mejor época se seleccionó por macro F1 de validación. No se indica número de tokens de entrenamiento, composición detallada del dataset, ni si hubo RLHF, DPO o cualquier otra técnica de ajuste por preferencias. Tampoco se documenta decodificación especulativa ni optimizaciones de atención.

## Capacidades

- Etiquetado POS token a token sobre texto bodo en devanagari, con 35 etiquetas posibles.
- Clasificación de tokens mediante pipeline `token-classification` de Hugging Face.
- Inferencia local con Python 3.11, PyTorch, safetensors y transformers 4.57.6, mediante el código incluido (`bodo.Predictor`).
- Dos opciones de modelo: una más precisa (XLM-RoBERTa, 79,98 % acc.) y una más ligera basada en caracteres.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento.
- No se documenta capacidad multilingüe más allá del bodo.

## Casos de uso

- Anotación automática de corpus bodo: el modelo permite pre-etiquetar frases en devanagari con las 35 etiquetas POS, reduciendo el trabajo manual en la construcción de nuevos corpus CoNLL.
- Análisis lingüístico y morfosintáctico: útil para investigadores que estudian estructura gramatical del bodo y necesitan etiquetas POS consistentes sobre conjuntos de validación.
- Entrenamiento de modelos descendentes: las etiquetas POS sirven como características de entrada para tareas de análisis sintáctico o reconocimiento de entidades nombradas en bodo.
- Búsqueda y recuperación en bodo: el etiquetado POS permite filtrar o ponderar términos según su categoría gramatical en índices de texto.
- Herramientas de didáctica de la lengua: los docentes pueden usar las etiquetas para generar ejercicios de identificación de categorías gramaticales sobre frases reales.
- Evaluación comparativa de enfoques: el repositorio incluye dos modelos (transformer y Char-BiLSTM-CRF) con informes de validación, lo que permite comparar metodologías en un idioma de bajos recursos.
- Procesamiento por lotes de datos IndicCorpV2 Bodo: el modelo Char-BiLSTM-CRF, entrenado con FastText sobre ese corpus, encaja en pipelines de anotación de gran volumen con recursos limitados.

## Benchmarks y rendimiento

Resultados de validación sobre 39.139 tokens en 2.967 frases pre-tokenizadas:

| Variante | Precisión de validación | Macro F1 | Precisión en palabras no vistas |
|---|---:|---:|---:|
| XLM-RoBERTa base | 79,98 % | 52,14 % | 65,26 % |
| Char-BiLSTM-CRF con FastText | 71,25 % | 46,18 % | 9,62 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores son exclusivamente de validación interna del propio autor.

## Requisitos de hardware

- El repositorio ocupa 1,2 GB, lo que incluye los pesos de ambas variantes; el tamaño de cada checkpoint individual no está detallado.
- XLM-RoBERTa base ronda los 278M de parámetros según la arquitectura base, aunque el dato exacto de este checkpoint no está disponible; la VRAM de inferencia depende de la longitud de las frases.
- No se proporcionan GPU recomendadas específicas (A100, H100, RTX 4090) ni si cabe en GPU de consumo, aunque un modelo base de esta familia es ejecutable en GPU de consumo con cuantización o en CPU para inferencia por lotes.
- No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI; la única vía documentada es el código de inferencia incluido (`bodo.Predictor`) con PyTorch y transformers 4.57.6.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Macro F1 (validación) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| zapops/postagbodo XLM | POS bodo | no disponible (base XLM-R) | 52,14 % | no disponible | Hugging Face |
| zapops/postagbodo Char-CRF | POS bodo | no disponible | 46,18 % | no disponible | Hugging Face |
| XLM-RoBERTa base (FacebookAI) | Encoder multilingüe base, no específico de POS | 278M aprox. | no aplica | MIT (según su model card pública) | Hugging Face |

No se dispone de datos de otros modelos POS específicos para bodo en la información proporcionada. Las cifras de XLM-RoBERTa base se incluyen solo como referencia de arquitectura, no como comparativa de tarea POS.

## Limitaciones y advertencias

- La macro F1 de validación es baja (52,14 % en la variante transformer y 46,18 % en la de caracteres), lo que indica dificultad para etiquetas poco frecuentes; el autor señala que algunas etiquetas son raras.
- La variante Char-BiLSTM-CRF cae al 9,62 % de precisión en palabras no vistas, por lo que generaliza mal fuera del vocabulario de entrenamiento.
- Las predicciones sobre texto sin pre-tokenizar dependen del esquema de tokenización, según indica el propio autor.
- No se documenta licencia, por lo que el uso comercial y la redistribución son inciertos y requieren contacto con el autor o consulta legal.
- No se documentan sesgos conocidos, pero el modelo se limita al dominio del corpus Alayaran Bodo POS y al registro escrito en devanagari.
- No cubre idiomas distintos del bodo (`brx`), ni variantes dialectales no representadas en el corpus.
- Riesgo de alucinación estructural: al ser un etiquetador, puede asignar etiquetas gramaticales incorrectas a tokens ambiguos o raros.
- El código de inferencia incluido está en el repositorio del propio autor y debe revisarse antes de importarse, tal como advierte la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zapops/postagbodo
- Dataset de entrenamiento: https://huggingface.co/datasets/alayaran/bodo-pos-conll
- Modelo base XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset IndicCorpV2 Bodo: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
