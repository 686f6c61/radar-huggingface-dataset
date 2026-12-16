# xhd521/LLMCPNER

## Resumen

LLMCPNER es un modelo de reconocimiento de entidades nombradas (NER) especializado en textos paleontológicos en inglés, desarrollado por el autor xhd521. Se trata de un modelo de clasificación de spans construido sobre el encoder SciBERT (`allenai/scibert_scivocab_uncased`), que combina supervisión débil generada con modelos de lenguaje y aprendizaje curricular para etiquetar entidades en siete categorías: taxones, localización, sección, estratigrafía, litología, facies y edad.

El modelo no es un modelo generativo ni un repositorio estándar de Transformers: se distribuye como diccionarios de estado de PyTorch personalizados (`model.pt` y tres votantes), acompañados de la configuración y el tokenizador del encoder. Su relevancia radica en abordar un dominio muy específico (literatura paleontológica) donde los corpus anotados son escasos, empleando etiquetado débil y currículos de confianza por tipo de entidad para refinar el entrenamiento.

El repositorio ocupa 1,8 GB e incluye el modelo final, tres votantes entrenados con muestras bootstrap, métricas registradas y ficheros de verificación. La longitud máxima de entrada es de 512 tokens y la licencia declarada es MIT, con la advertencia de que los textos fuente y los componentes preentrenados tienen sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder SciBERT con clasificador de spans (representaciones de token inicial, token final y embedding de anchura) |
| Parametros totales | No disponible (el checkpoint es un state dict; el encoder base es SciBERT, tamano exacto no indicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens máximo por instancia |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en punto flotante, sin versiones cuantizadas publicadas) |
| Idiomas soportados | Inglés (textos paleontológicos) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`model.pt`, `voter_0.pt` a `voter_2.pt`); no es compatible con `AutoModel.from_pretrained()` |

## Arquitectura y entrenamiento

El modelo utiliza el encoder SciBERT (`allenai/scibert_scivocab_uncased`) para representar cada span candidato mediante la representación del token de inicio, la del token final y un embedding de anchura, seguido de un clasificador feed-forward. La anchura máxima de span es de 12 tokens. Los identificadores de etiqueta son `O=0`, `taxa=1`, `location=2`, `section=3`, `strata=4`, `lithology=5`, `facies=6` y `age=7`, donde `strata` corresponde a la categoría "unidad estratigráfica" del manuscrito.

El entrenamiento emplea supervisión débil y aprendizaje curricular. Se entrenaron tres votantes durante dos épocas cada uno sobre muestras bootstrap del 60 % del corpus inicialmente anotado de forma débil; su puntuación se calcula en modo evaluación sin MC dropout. El modelo final aplica currículos de confianza por tipo de entidad con pesos positivos de confianza fijos, negativos muestreados siempre activos y enmascaramiento de spans positivos no admitidos. Cada etapa tiene un mínimo de dos épocas y paciencia de tres evaluaciones de desarrollo sin mejora. El checkpoint seleccionado es la etapa 3, época 5, con longitudes reales de etapa de 5, 4 y 8 épocas.

## Capacidades

- Reconocimiento de entidades nombradas en textos paleontológicos en inglés con siete tipos: taxones, localización, sección, estratigrafía, litología, facies y edad.
- Clasificación de spans con coincidencia estricta (fronteras y tipo exactos) y parcial (mismo tipo e IoU de span >= 0,5).
- Extracción sobre texto no etiquetado mediante una lista JSON de objetos con campo `text` y la opción `--unlabeled`.
- Evaluación en GPU (`--device cuda:0`) o CPU (`--device cpu`).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Extracción de taxones en publicaciones paleontológicas: el modelo identifica nombres de organismos fósiles en artículos científicos, facilitando la construcción de bases de datos taxonómicas a partir de literatura no estructurada.
- Indexación de localidades y secciones estratigráficas: permite poblar catálogos geográficos y estratigráficos extrayendo menciones de localización, sección y unidad estratigráfica de manuscritos.
- Caracterización litológica y de facies: útil para minería de datos sobre descripciones sedimentológicas, extrayendo litología y facies de informes de campo o artículos.
- Datación y cronología: la etiqueta de edad permite extraer rangos temporales y edades geológicas citadas en textos, alimentando bases de datos cronoestratigráficas.
- Anotación asistida de corpus: el modelo puede preetiquetar textos nuevos para que revisores humanos corrijan, acelerando la creación de conjuntos de datos anotados en paleontología.
- Investigación en supervisión débil: los tres votantes y los currículos de confianza sirven como referencia reproducible para estudiar el impacto de la supervisión débil en NER de dominio específico.
- Procesamiento por lotes de documentos largos: aunque el límite es de 512 tokens, los documentos pueden segmentarse y procesarse en lotes para extracción a escala de corpus.

## Benchmarks y rendimiento

Resultados registrados sobre la referencia manual de 188 textos y 1.281 entidades:

| Metrica | Valor (%) |
|---|---:|
| Precision estricta | 83,08 |
| Recall estricto | 86,26 |
| F1 estricto | 84,64 |
| F1 parcial | 89,54 |

Advertencia del autor: estos textos se usaron también para early stopping y selección de modelo, por lo que las cifras no constituyen una estimación independiente en held-out. La coincidencia estricta exige fronteras de caracteres y tipo exactos; la parcial exige el mismo tipo e IoU de span >= 0,5 con emparejamiento uno a uno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un encoder tipo BERT-base con clasificador de spans, la inferencia cabe holgadamente en GPUs consumer (estimación orientativa de pocos GB, sin dato publicado).
- GPU recomendadas: no disponible; el autor documenta ejecución en `cuda:0` o CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con suficiente memoria para un modelo tipo BERT-base (no se especifica modelo concreto).
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI; requiere el código del repositorio de GitHub y PyTorch. La evaluación se realiza con `src/evaluate.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia estructural, el modelo se basa en SciBERT (`allenai/scibert_scivocab_uncased`), un encoder de dominio científico en inglés, pero no se ofrecen datos comparativos de rendimiento frente a otros sistemas de NER paleontológico.

## Limitaciones y advertencias

- Las métricas registradas se calcularon sobre los mismos textos usados para selección de modelo; no son una estimación independiente y probablemente estén optimistas.
- Los votantes pueden compartir errores aprendidos de la misma fuente de etiquetas débiles; la confianza es una señal relativa de fiabilidad, no una probabilidad calibrada de corrección.
- Límite estricto de 512 tokens por instancia; los documentos más largos requieren segmentación.
- Cobertura limitada a siete tipos de entidad en inglés y a textos paleontológicos; no es un NER generalista.
- El checkpoint es un state dict personalizado, no un repositorio estándar de Transformers; no funciona con `AutoModel.from_pretrained()`.
- Entrenar nuevos votantes o un modelo principal nuevo requiere los pesos preentrenados de SciBERT.
- La licencia MIT del código no licencia automáticamente los textos fuente externos ni los componentes preentrenados; deben consultarse las condiciones de `allenai/scibert_scivocab_uncased`.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y negativos en la clasificación de spans.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xhd521/LLMCPNER
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/xhd521/LLMCPNER-data
- Repositorio de código: https://github.com/goodXHD/LLMCPNER-Integrating-Large-Language-Models-and-Curriculum-Learning-for-Paleontological-Named-Entity
- Modelo base SciBERT: https://huggingface.co/allenai/scibert_scivocab_uncased
