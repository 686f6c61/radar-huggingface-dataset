# OpenMed/mmBERT-ClinicalScope-Spanish-Base-v1

## Resumen

mmBERT-ClinicalScope-Spanish-Base-v1 es un modelo de clasificación de texto desarrollado por OpenMed, un proyecto que publica modelos abiertos para el procesamiento de texto clínico y biomédico ejecutables en hardware propio. El modelo resuelve un problema muy concreto de la NLP clínica en español: determinar si una palabra marcada dentro de una frase clínica queda dentro de un ámbito de negación (*no se observa neumonía*), dentro de un ámbito de incertidumbre (*probable infección urinaria*) o fuera de ambos. Esta distinción es crítica para tareas posteriores como la extracción de entidades, la codificación a terminologías como SNOMED CT o la construcción de historiales clínicos estructurados.

Técnicamente es un fine-tuning del encoder jhu-clsp/mmBERT-base, un transformer de tipo ModernBERT con 307.532.547 parámetros totales, licencia Apache-2.0 y un único idioma soportado: español. El modelo recibe una frase con una única palabra delimitada por marcadores especiales y devuelve una de tres etiquetas (`negation_scope`, `uncertainty_scope`, `outside_scope`) junto con su puntuación, sin umbral de decisión: se toma siempre la clase con mayor probabilidad.

Su relevancia actual radica en que cubre una carencia habitual en el ecosistema clínico en castellano: la mayoría de los detectores de negación e incertidumbre están entrenados para inglés, y los pocos recursos en español suelen ser léxicos o basados en reglas. Este modelo ofrece una alternativa neuronal ligera que cabe en CPU, se integra con `transformers` y se distribuye bajo una licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, fine-tuning de jhu-clsp/mmBERT-base) |
| Parametros totales | 307.532.547 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantizacion estandar de transformers) |
| Idiomas soportados | Español (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto (3 clases: negation_scope, uncertainty_scope, outside_scope) |
| Entrada | Una frase en español con una palabra marcada: `Texto: ...⟦palabra⟧...` |
| Salida | Clase con mayor puntuacion y su score |
| Decodificacion | Argmax sobre las tres clases, sin umbral |
| Tamano del repositorio | 1.3 GB |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder de la familia ModernBERT, y se afina como clasificador de secuencias con tres etiquetas de salida. La tarea se formula como clasificación a nivel de palabra marcada: el texto de entrada se construye con el prefijo `Texto: ` seguido de la frase, en la que la palabra objeto de análisis se delimita con los caracteres `⟦` y `⟧`. El modelo procesa una palabra marcada por inferencia, de modo que para etiquetar una frase completa se generan tantas entradas como palabras relevantes contenga.

La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron técnicas de RLHF o DPO; al tratarse de un encoder de clasificación, el ajuste se realizó presumiblemente mediante aprendizaje supervisado sobre frases clínicas anotadas. La evaluación se llevó a cabo sobre un conjunto retenido de frases clínicas en español con 2.028 palabras marcadas. Un detalle relevante del preprocesado es que las frases de entrenamiento tenían la puntuación separada por espacios (*neumonía ;*), aunque la model card indica que la puntuación normal funciona igual. El modelo está pensado para leer etiquetas de sustantivos y adjetivos, que son las categorías sobre las que fue entrenado y evaluado; las palabras guía (*no*, *sin*, *probable*) y los verbos también reciben etiqueta, pero no fueron puntuados en la evaluación.

## Capacidades

- Detección de ámbito de negación: identifica si una palabra marcada queda bajo el alcance de un marcador negativo como *no* o *sin*.
- Detección de ámbito de incertidumbre: identifica si una palabra queda bajo el alcance de marcadores de probabilidad o especulación como *probable* o *posible*.
- Clasificación de tres clases con puntuación asociada por palabra, sin umbral configurable.
- Procesamiento por lotes de las palabras de una misma frase mediante `padding=True` en el tokenizador.
- Ejecución en CPU, sin necesidad de GPU, gracias a su tamaño de 307,5 millones de parámetros.
- Integración nativa con `transformers` mediante `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Capacidad de servir como componente previo en pipelines de extracción de entidades y normalización clínica.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido: es un clasificador discriminativo, no un modelo generativo.

## Casos de uso

- Extracción de entidades clínicas con filtrado por negación: antes de incorporar una entidad detectada (por ejemplo, *neumonía*) a un historial estructurado, se consulta al modelo si la palabra cae en un ámbito de negación y se descarta en consecuencia. Es adecuado porque resuelve exactamente esa decisión binaria dentro del pipeline.
- Codificación a terminologías médicas: al mapear menciones a SNOMED CT o CIE-10, las entidades negadas o inciertas deben marcarse con un calificador de contexto; el modelo proporciona esa etiqueta por palabra con una latencia baja en CPU.
- Construcción de resúmenes clínicos estructurados: en la generación de secciones de antecedentes, exploración o diagnóstico, el modelo permite separar hallazgos confirmados de hallazgos descartados o sospechados, evitando que una sospecha se registre como diagnóstico firme.
- Anonimización y desidentificación asistida: en el pipeline de OpenMed, la detección de ámbito ayuda a decidir si una mención de paciente o familiar está dentro de una negación y debe tratarse de forma distinta en la sustitución.
- Investigación en NLP clínica en español: sirve como línea base neuronal reproducible y con licencia permisiva para experimentos sobre negación e incertidumbre, un área con pocos recursos abiertos en castellano.
- Preprocesado para sistemas de pregunta-respuesta sobre informes: antes de responder si un paciente presenta una condición, el sistema puede filtrar menciones negadas o inciertas y reducir respuestas erróneas.
- Procesamiento por lotes de informes en servidores sin GPU: al ejecutarse en CPU, permite clasificar grandes volúmenes de frases en entornos hospitalarios con infraestructura limitada.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un conjunto retenido de frases clínicas en español con 2.028 palabras marcadas (métricas no verificadas de forma independiente):

| Metrica | Valor |
|---|---|
| Macro F1 (tres clases) | 93,42 |
| Accuracy | 95,86 |
| F1 negation_scope | 96,67 |
| F1 uncertainty_scope | 87,10 |
| F1 outside_scope | 96,50 |

La clase de incertidumbre es la que presenta un rendimiento claramente inferior, con 9,57 puntos menos de F1 que la clase de negación. No se han publicado en la información disponible resultados comparativos con otros modelos en los mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): en torno a 1,3 GB, coherente con el tamaño del repositorio.
- En fp16 o bf16, la huella se reduce aproximadamente a la mitad, alrededor de 0,7 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en GPUs de datacenter como A100 o H100, aunque en estas últimas el modelo estará infrautilizado.
- Funciona en CPU sin problemas; la model card lo presenta explícitamente como un modelo ejecutable en CPU.
- Opciones de despliegue: `transformers` con PyTorch, Text Embeddings Inference (el modelo está etiquetado como compatible con endpoints), y servidores de inferencia estándar para clasificación. No se documentan integraciones específicas con vLLM, llama.cpp u Ollama, que están orientadas a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera una latencia de milisegundos por frase en CPU y menor aún en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mmBERT-ClinicalScope-Spanish-Base-v1 | 307,5 M | No disponible | Deteccion de ambito de negacion e incertidumbre en espanol | Apache-2.0 | Hugging Face |
| jhu-clsp/mmBERT-base (modelo base) | No disponible en la informacion | No disponible | Encoder multilingue de proposito general | No disponible en la informacion | Hugging Face |
| NegEx y variantes lexicas en espanol | No aplica (basado en reglas) | No aplica | Deteccion de negacion | Variable | Bibliotecas y repositorios |

El modelo base jhu-clsp/mmBERT-base es el punto de partida y no resuelve la tarea sin un ajuste supervisado. Las aproximaciones basadas en reglas o léxicos, habituales en español, no requieren entrenamiento pero tienen menor cobertura ante formulaciones no contempladas. No se dispone en la información proporcionada de otros modelos neuronales comparables específicos para ámbito de negación e incertidumbre en español con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo solo admite español; no se ha entrenado ni evaluado en otros idiomas.
- La evaluación se realizó sobre 2.028 palabras marcadas y las métricas no están verificadas de forma independiente; el rendimiento en dominios distintos al corpus de evaluación puede diferir.
- La clase de incertidumbre obtiene un F1 de 87,10, notablemente inferior al resto, por lo que conviene revisar sus salidas en producción.
- Las puntuaciones no son probabilidades calibradas; no deben interpretarse como niveles de confianza absolutos.
- No hay umbral de decisión: siempre se asigna la clase con mayor puntuación, lo que puede producir etiquetas erróneas en casos ambiguos.
- El modelo fue entrenado y evaluado sobre sustantivos y adjetivos; las etiquetas asignadas a verbos y palabras guía no están respaldadas por la evaluación.
- La entrada debe construirse exactamente con el prefijo `Texto: ` y los delimitadores `⟦` y `⟧`, marcando una sola palabra por inferencia; un uso distinto puede degradar los resultados.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en frases con negación doble, ámbitos anidados o construcciones poco frecuentes.
- La model card no documenta sesgos específicos ni análisis de equidad; en texto clínico, los sesgos pueden manifestarse en función del tipo de informe o de la especialidad médica.
- La licencia Apache-2.0 permite uso comercial, pero el modelo es una herramienta de apoyo: no debe utilizarse como único criterio en decisiones clínicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/mmBERT-ClinicalScope-Spanish-Base-v1
- Organización OpenMed en Hugging Face: https://huggingface.co/OpenMed
- SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- Paquete OpenMed en PyPI: https://pypi.org/project/openmed/
- Modelo base jhu-clsp/mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Perfil de OpenMed en X: https://x.com/OpenMed_AI
- Paper de referencia 1: https://arxiv.org/abs/2508.01630
- Paper de referencia 2: https://arxiv.org/abs/2509.06888
