# SakinaSaif/Arabic-NLP-Laboratory

## Resumen

`SakinaSaif/Arabic-NLP-Laboratory` no es un modelo de lenguaje entrenado, sino un cuaderno de Colab de un proyecto universitario individual que evalúa cinco modelos árabes ya existentes y compara dos clasificadores de sentimiento sobre un conjunto de 60 frases. El repositorio contiene únicamente el cuaderno `Arabic_NLP_Laboratory_Individual_Project.ipynb`; el autor indica explícitamente que no incluye pesos ni entrenamiento propio.

El valor del recurso es didáctico y de evaluación: ofrece un protocolo reproducible para medir CAMeLBERT Mix Sentiment (tres clases) y MARBERT Sentiment (dos clases) sobre una muestra propia, además de demostrar el uso de AraBERT v0.2 para predicción de palabra enmascarada, CAMeLBERT Mix NER para extracción de entidades y OPUS-MT ar-en para traducción árabe-inglés.

Es relevante ahora únicamente como referencia metodológica para evaluación ligera de PLN árabe. Al no publicar un modelo ni resultados sobre corpus estandarizados, su utilidad en producción o como base para comparativas serias es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: el repositorio contiene un cuaderno de Colab, no un modelo entrenado |
| Parametros totales | No disponible (no hay pesos propios) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | No disponible |
| Formato de pesos | No disponible (solo `.ipynb`) |

## Arquitectura y entrenamiento

No existe una arquitectura propia: el proyecto no entrena ningún modelo. El cuaderno carga cinco checkpoints de terceros con la librería de Transformers y los ejecuta en inferencia: CAMeLBERT Mix Sentiment, MARBERT Sentiment, AraBERT v0.2, CAMeLBERT Mix NER y OPUS-MT ar-en. Todos son modelos BERT-base o encoder-decoder estándar de tipo transformer, con tamaños en el orden de 110-140 millones de parámetros según el checkpoint (dato no publicado en la página del proyecto).

No se documenta proceso de entrenamiento, número de tokens, composición del dataset de entrenamiento, ni uso de RLHF, DPO o decodificación especulativa. El único dato de datos es el conjunto de evaluación `SakinaSaif/Arabic-Sentiment-Evaluation-Samples`, formado por 60 frases de las que el autor advierte que son pequeñas y artificiales.

## Capacidades

- Clasificación de sentimiento en árabe con tres etiquetas (positivo, negativo, neutro) mediante CAMeLBERT Mix Sentiment.
- Clasificación de sentimiento binaria (positivo/negativo) mediante MARBERT Sentiment.
- Predicción de palabra enmascarada en árabe con AraBERT v0.2.
- Extracción de entidades nombradas (personas, lugares, organizaciones) con CAMeLBERT Mix NER.
- Traducción automática árabe a inglés con OPUS-MT ar-en.
- Evaluación reproducible de modelos de sentimiento con métricas de exactitud y F1 macro.
- No se documentan capacidades de tool calling, agentes, razonamiento multiturno ni modo de pensamiento (no hay etiquetas think en la model card).

## Casos de uso

- **Docencia en PLN árabe:** el cuaderno sirve como práctica guiada para que estudiantes ejecuten cinco modelos de Hugging Face, comparen predicciones y calculen métricas con un dataset pequeño y controlado.
- **Evaluación rápida de clasificadores de sentimiento:** permite reproducir una comparación binaria CAMeLBERT frente a MARBERT sobre las mismas 40 frases y verificar diferencias de F1 macro.
- **Validación de entidades nombradas en textos árabes:** usando CAMeLBERT Mix NER se puede ilustrar la extracción de personas, lugares y organizaciones para un artículo, una práctica de asignatura o un prototipo de análisis de noticias.
- **Experimentación con predicción de palabra enmascarada:** AraBERT v0.2 permite demostrar técnicas de cloze testing para análisis lingüístico y detección de cobertura léxica en árabe.
- **Primer contacto con traducción automática neuronal:** OPUS-MT ar-en dentro del cuaderno permite mostrar un pipeline mínimo árabe-inglés en Colab sin infraestructura propia.
- **Diseño de conjuntos de evaluación propios:** el dataset de 60 frases sirve como plantilla para que equipos pequeños construyan sus propias muestras etiquetadas de evaluación y las compartan en Hugging Face.

## Benchmarks y rendimiento

Los resultados publicados en la model card son únicamente sobre la muestra propia del autor y no corresponden a benchmarks estándar como MMLU, HumanEval o GSM8K.

| Modelo evaluado | Frases | Exactitud | F1 macro |
|---|---:|---:|---:|
| CAMeLBERT, positivo y negativo | 40 | 82,50 % | 90,39 % |
| MARBERT, positivo y negativo | 40 | 82,50 % | 82,49 % |
| CAMeLBERT, tres clases | 60 | 88,33 % | 88,63 % |

No se han publicado resultados de benchmarks en la información disponible más allá de esta tabla interna.

## Requisitos de hardware

- No aplica un requisito específico de pesos del proyecto, porque no hay modelo propio.
- Los cinco modelos de terceros son del orden de BERT-base, por lo que caben holgadamente en una GPU de consumo (por ejemplo, una RTX 3060 de 12 GB o superior) y pueden ejecutarse en CPU con tiempos razonables para evaluaciones de decenas de frases.
- Ejecución prevista en Google Colab, según indica el propio proyecto, lo que sugiere entornos sin GPU dedicada o con GPU gratuita.
- No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI, ni mediciones de latencia o throughput.

## Comparativa con modelos similares

| Aspecto | `SakinaSaif/Arabic-NLP-Laboratory` | CAMeLBERT Mix Sentiment | MARBERT Sentiment | AraBERT v0.2 |
|---|---|---|---|---|
| Tipo de artefacto | Cuaderno de Colab | Modelo de clasificación | Modelo de clasificación | Modelo MLM |
| Parámetros | No disponible | ~110 M (BERT-base) | ~110 M (BERT-base) | ~136 M (BERT-base) |
| Contexto | No disponible | 512 tokens (estándar BERT) | 512 tokens (estándar BERT) | 512 tokens (estándar BERT) |
| Licencia | No disponible | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |
| Uso previsto | Comparación y evaluación educativa | Sentimiento de 3 clases en árabe | Sentimiento binario en árabe | Representación y MLM en árabe |

## Limitaciones y advertencias

- No contiene pesos ni código de entrenamiento: no debe citarse como un modelo. La model card insiste en que la página solo contiene el cuaderno.
- La muestra de evaluación son 60 frases artificiales, lo que impide generalizar los resultados a un uso real.
- No se especifica licencia para el repositorio, por lo que no se puede asumir ni uso académico ni comercial libre sin consultar al autor.
- Cada uno de los cinco modelos empleados mantiene sus propios términos de uso; es obligatorio revisarlos antes de reutilizar el cuaderno en proyectos derivados.
- Los resultados de F1 macro publicados corresponden a una única partición y no se acompañan de intervalos de confianza, validación cruzada ni análisis de errores.
- Riesgo de alucinación y sesgos: no aplica al repositorio en sí, pero el uso directo de los modelos referenciados (especialmente NER y traducción) puede producir errores sobre dialectos, texto informal y variedades árabes distintas a las del entrenamiento.
- No hay documentación sobre idioma dialectal: los modelos listados trabajan principalmente sobre árabe moderno estándar, aunque la página no lo explicita.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SakinaSaif/Arabic-NLP-Laboratory
- Cuaderno de Colab: https://huggingface.co/SakinaSaif/Arabic-NLP-Laboratory/blob/main/Arabic_NLP_Laboratory_Individual_Project.ipynb
- Demo (Space): https://huggingface.co/spaces/SakinaSaif/Arabic-NLP-Laboratory
- Dataset de evaluación: https://huggingface.co/datasets/SakinaSaif/Arabic-Sentiment-Evaluation-Samples
- CAMeLBERT Mix Sentiment: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix-sentiment
- MARBERT Sentiment: https://huggingface.co/iMeshal/arabic-sentiment-classifier-marbert
- AraBERT v0.2: https://huggingface.co/aubmindlab/bert-base-arabertv02
- CAMeLBERT Mix NER: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix-ner
- OPUS-MT ar-en: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
