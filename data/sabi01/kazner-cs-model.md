# Sabi01/kazner-cs-model

## Resumen

KazNER-CS es un modelo de reconocimiento de entidades nombradas (NER) para kazajo, obtenido mediante ajuste fino de `xlm-roberta-base` sobre el corpus KazNERD. Lo desarrolla el usuario Sabi01 y se publica bajo licencia CC BY 4.0. Su función es etiquetar texto en kazajo con 25 tipos de entidad distintos (51 etiquetas en formato IOB2), una tarea de token-classification que resulta crítica para la extracción de información estructurada en un idioma de bajos recursos como el kazajo.

El modelo parte de la arquitectura XLM-RoBERTa base, un transformer encoder multilingüe de 277.492.275 parámetros, y se ha especializado en una única tarea y un único idioma. En la partición de test de KazNERD alcanza un micro-F1 de 0.9610 (precisión 0.9572, recall 0.9648), muy por encima de la línea base de etiqueta más frecuente (F1 0.4925). El macro-F1 de 0.8621 refleja que las entidades raras siguen siendo el punto débil.

Es relevante ahora porque demuestra que un ajuste fino contenido (3 épocas, una sola GPU de consumo como la RTX 4080 SUPER) sobre un encoder multilingüe puede llevar el NER en kazajo a un rendimiento cercano a la saturación en entidades frecuentes, con un coste de despliegue muy bajo. No es un modelo generativo: no produce texto libre ni razonamiento, solo secuencias de etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base), token-classification |
| Parametros totales | 277.492.275 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (XLM-RoBERTa base); entrenamiento con max length 256 subwords |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors fp32/fp16) |
| Idiomas soportados | kazajo (kk) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa base con una cabeza de clasificación de tokens por encima. XLM-RoBERTa es un transformer bidireccional multilingüe preentrenado con enmascaramiento de tokens; aquí se ha ajustado de forma supervisada para etiquetar cada token con una de las 51 etiquetas IOB2 que cubren 25 tipos de entidad. Las etiquetas se asignan al primer subword de cada palabra, lo que evita fragmentar entidades en subpalabras y simplifica la decodificación con agregación por palabra.

El ajuste fino se realizó sobre el dataset KazNERD (Yeshpanov, Khassanov, Varol; LREC 2022), con AdamW, learning rate 5e-05, batch de 16, warmup lineal del 10 % seguido de decaimiento lineal, weight decay 0.01, hasta 3 épocas con early stopping sobre el F1 de validación, longitud máxima de 256 subwords y precisión mixta fp16 en una NVIDIA GeForce RTX 4080 SUPER. El checkpoint publicado corresponde a la semilla 42. No se documenta en la información disponible el número exacto de tokens de entrenamiento ni si hubo aumentación de datos más allá del propio corpus.

## Capacidades

- Reconocimiento de entidades nombradas en kazajo con 25 tipos de entidad y 51 etiquetas IOB2.
- Etiquetado a nivel de palabra mediante asignación al primer subword y `aggregation_strategy="first"` en el pipeline de transformers.
- Extracción de entidades en texto periodístico y de televisión, dominio principal de KazNERD.
- Integración directa con la librería `transformers` mediante `pipeline("token-classification")`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio: es un modelo exclusivamente discriminativo de etiquetado.
- No dispone de tool calling, function calling ni capacidades de agente o razonamiento multi-paso.
- Capacidad multilingüe limitada al kazajo; el backbone es multilingüe, pero el ajuste fino está restringido a este idioma.

## Casos de uso

- Extracción de entidades en medios de comunicación: procesar corpus de noticias y transcripciones de televisión en kazajo para poblar bases de datos de personas, organizaciones y lugares mencionados, aprovechando que el modelo se entrenó precisamente en ese dominio.
- Enriquecimiento de archivos periodísticos: indexar artículos históricos por entidades para permitir búsquedas facetadas y construcción de grafos de conocimiento sobre figuras públicas kazajas.
- Monitorización de medios y clipping: detectar automáticamente menciones de organizaciones, cargos y localizaciones en flujos de noticias para alertas y resúmenes editoriales.
- Anonimización y seudonimización de documentos: localizar nombres de personas y contactos antes de publicar o compartir textos, con la advertencia de que las entidades de tipo CONTACT y NON_HUMAN tienen menos ejemplos de entrenamiento.
- Preprocesado para pipelines de PLN en kazajo: servir como etapa de NER previa a sistemas de resumen, traducción o análisis de sentimiento que necesiten identificar sujetos y lugares.
- Investigación lingüística y evaluación de recursos: usar el checkpoint como referencia reproducible (semilla 42) para comparar futuros modelos de NER en kazajo sobre KazNERD.
- Prototipado rápido en aplicaciones locales: al ser un encoder de 277 M de parámetros, puede ejecutarse en una GPU de consumo para demos y pruebas de concepto sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la partición de test de KazNERD (entity-level exact match, seqeval, semilla 42):

| Metrica | Valor |
|---|---|
| Micro-F1 | 0.9610 |
| Precision | 0.9572 |
| Recall | 0.9648 |
| Macro-F1 | 0.8621 |
| Baseline de etiqueta mas frecuente (F1) | 0.4925 |

No se han publicado en la información disponible resultados comparativos con otros modelos de NER en kazajo ni desgloses por tipo de entidad.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,6 GB para los pesos (277 M de parámetros), más el overhead de activaciones y del tokenizer; en la práctica cabe holgadamente en 2-4 GB.
- En fp32, los pesos ocupan aproximadamente 1,1 GB, coherente con el tamaño del repo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes, A10G, L4 o A100 aportan margen.
- Cabe en GPU de consumo: sí, en prácticamente cualquier tarjeta moderna, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con `pipeline`, TorchServe, Triton Inference Server, ONNX Runtime, o exportación a GGUF para llama.cpp si se convierte el encoder.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento se realizó en una RTX 4080 SUPER, lo que sugiere inferencia interactiva en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KazNER-CS (este modelo) | 277 M | 512 tokens | NER kazajo, 25 tipos | CC BY 4.0 | Hugging Face |
| xlm-roberta-base sin ajustar | 278 M | 512 tokens | Representaciones multilingües; NER solo tras ajuste | MIT | Hugging Face |
| kaz-roberta (variantes de la comunidad) | no disponible | no disponible | Modelo de lenguaje kazajo; NER tras ajuste | no disponible | Hugging Face |

No se dispone en la información proporcionada de resultados de benchmarks de alternativas comparables sobre KazNERD, por lo que la comparación cuantitativa de rendimiento no está disponible. La comparación con `xlm-roberta-base` es estructural (mismo backbone), no de rendimiento en la tarea.

## Limitaciones y advertencias

- Entrenado sobre texto de noticias y televisión: la calidad cae en redes sociales y en texto con code-switching kazajo-ruso, según advierte el propio autor.
- Las entidades raras (por ejemplo NON_HUMAN, ADAGE, CONTACT) tienen pocos ejemplos de entrenamiento y un F1 notablemente inferior, como refleja el macro-F1 de 0.8621 frente al micro-F1 de 0.9610.
- Riesgo de alucinación estructural bajo al ser un modelo discriminativo, pero puede producir etiquetas incorrectas o fragmentadas en entidades no vistas y en dominios distintos al periodístico.
- Cobertura monolingüe: no debe esperarse un buen rendimiento en ruso, inglés ni en mezclas de idiomas dentro de la misma frase.
- Ventana de 512 tokens del backbone; los documentos largos requieren segmentación con solapamiento y reconciliación de entidades en los límites.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar al autor del modelo y respetar la atribución de KazNERD y de XLM-RoBERTa (MIT).
- El modelo tiene muy poca tracción (24 descargas, 0 likes) y un único checkpoint por semilla; conviene validar su comportamiento en el dominio concreto de producción antes de desplegarlo.
- No sustituye a un sistema generativo: no responde preguntas ni redacta; solo etiqueta tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sabi01/kazner-cs-model
- Modelo base XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset KazNERD: https://huggingface.co/datasets/issai/KazNERD
- Paper de KazNERD (Yeshpanov, Khassanov, Varol; LREC 2022): no disponible en la información proporcionada
- Repositorio del proyecto con el stress test mencionado: no disponible en la información proporcionada
