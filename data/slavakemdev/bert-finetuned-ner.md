# SlavaKemDev/bert-finetuned-ner

## Resumen

bert-finetuned-ner es un modelo de clasificación de tokens (token classification) obtenido mediante fine-tuning del modelo de embeddings BAAI/bge-small-en-v1.5, desarrollado por el usuario SlavaKemDev. Su propósito es el reconocimiento de entidades nombradas (NER): identificar y etiquetar fragmentos de texto como personas, organizaciones, localizaciones u otras categorías de entidad. El modelo se ha publicado en Hugging Face con licencia MIT y un total de 33.215.625 parámetros, lo que lo sitúa en la gama de modelos compactos aptos para inferencia en CPU y GPU de consumo.

La relevancia de este modelo radica en su punto de partida: en lugar de partir de un BERT clásico, se apoya en bge-small-en-v1.5, un modelo optimizado para representaciones semánticas (embeddings) y recuperación de información. Ese origen puede aportar una ventaja en tareas donde la representación contextual densa importa, aunque también implica que el vocabulario y el sesgo lingüístico heredados están orientados al inglés. Con 29 descargas y ningún "like" en el momento de la consulta, se trata de un modelo de nicho, probablemente experimental o de uso interno, más que de una referencia de producción.

La model card es escasa: el autor no documenta el conjunto de datos de entrenamiento, los usos previstos ni las limitaciones, y el bloque model-index no incluye resultados de benchmarks formales. La información disponible se limita a las métricas de validación registradas durante el entrenamiento con el Trainer de Transformers, que alcanzan un F1 de 0,9109 y una precisión de 0,8982 en la época 10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), fine-tuning para token classification sobre BAAI/bge-small-en-v1.5 |
| Parametros totales | 33.215.625 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base bge-small-en-v1.5 emplea habitualmente 512 tokens, pero el autor no lo declara) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | No disponible (el modelo base está orientado al inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de tipo BERT, inicializado desde BAAI/bge-small-en-v1.5 y adaptado a clasificación de tokens mediante una cabeza de clasificación por token. El entrenamiento se realizó con la librería Transformers 4.51.3 y PyTorch 2.11.0, usando el Trainer con los siguientes hiperparámetros: learning rate de 2e-05, batch size de 16 (entrenamiento y evaluación), semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 10 épocas. El conjunto de datos de entrenamiento no se especifica en la model card ("unknown dataset"), por lo que no es posible conocer su composición, tamaño ni el esquema de etiquetas de entidades utilizado.

El entrenamiento muestra una convergencia estable: la pérdida de validación desciende de 0,1731 en la época 1 a 0,0814 en la época 10, y la pérdida de entrenamiento baja de 0,4629 a 0,0296. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa; se trata de un fine-tuning supervisado convencional. La innovación principal, si puede llamarse así, es el uso de un modelo de embeddings como punto de partida para NER, una elección poco común frente al BERT-base estándar.

## Capacidades

- Reconocimiento de entidades nombradas (NER) sobre texto en inglés: clasificación token a token en categorías de entidad (el esquema concreto no se documenta).
- Clasificación de tokens en general: la cabeza de token classification permite adaptar el modelo a otros etiquetados secuenciales (POS tagging, chunking) con reentrenamiento.
- Extracción de información estructurada a partir de texto no estructurado.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidades multilingües no documentadas; el modelo base está orientado al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Extracción de entidades en pipelines de procesamiento documental: el modelo puede etiquetar nombres de personas, organizaciones y lugares en textos en inglés antes de indexarlos en un sistema de búsqueda o base de datos, gracias a su tamaño reducido que permite ejecutarlo en lote sobre grandes volúmenes.
- Anonimización y seudonimización de datos personales: al detectar entidades de tipo persona u organización, puede integrarse en un paso previo de redacción de PII en registros, correos o transcripciones antes de su almacenamiento.
- Enriquecimiento de metadatos en motores de búsqueda: las entidades detectadas pueden añadirse como campos estructurados para mejorar la recuperación, aprovechando la herencia del modelo base bge-small-en-v1.5 en representaciones semánticas.
- Preprocesado para sistemas de extracción de relaciones: las entidades etiquetadas sirven como entrada a un módulo posterior que detecte relaciones entre ellas (por ejemplo, en grafos de conocimiento).
- Clasificación de tickets de soporte: extracción de nombres de producto, cliente o ubicación de los mensajes para enrutamiento automático, con un coste de inferencia bajo al tratarse de un modelo de 33 millones de parámetros.
- Prototipado rápido y experimentación académica: su licencia MIT y su tamaño permiten usarlo como línea base en investigación sobre NER o como punto de partida para fine-tuning en dominios específicos.

## Benchmarks y rendimiento

El bloque model-index del autor no contiene resultados formales. Las únicas métricas disponibles son las de validación registradas durante el entrenamiento:

| Epoca | Validation loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|
| 1 | 0,1731 | 0,7698 | 0,8211 | 0,7946 | 0,9629 |
| 3 | 0,0934 | 0,8609 | 0,9093 | 0,8844 | 0,9774 |
| 5 | 0,0845 | 0,8817 | 0,9185 | 0,8998 | 0,9790 |
| 7 | 0,0816 | 0,8876 | 0,9226 | 0,9048 | 0,9802 |
| 10 | 0,0814 | 0,8982 | 0,9239 | 0,9109 | 0,9814 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las métricas anteriores corresponden a un conjunto de evaluación no especificado, por lo que no son comparables con resultados de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 130 MB de pesos (33,2 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB en total.
- En FP16/BF16: alrededor de 66 MB de pesos.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU integrada son suficientes.
- Cabe holgadamente en GPU de consumo (GTX 1060, RTX 2060, RTX 3060 y superiores) e incluso en CPU para inferencia en lote.
- Opciones de despliegue: transformers con pipeline de token-classification, vLLM (si se adapta), TGI, ONNX Runtime y llama.cpp no aplica (no es un modelo generativo). Ollama no es el entorno natural para un modelo de clasificación.
- Latencia y throughput: no disponibles. Por el tamaño, se espera un throughput alto en lote, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-finetuned-ner (este) | 33,2 M | No disponible | NER / token classification | MIT | Hugging Face |
| dslim/bert-base-NER | ~110 M | 512 tokens | NER en inglés (CoNLL-2003) | MIT | Hugging Face |
| Jean-Baptiste/roberta-large-ner-english | ~355 M | 512 tokens | NER en inglés | MIT | Hugging Face |
| BAAI/bge-small-en-v1.5 (base) | ~33 M | 512 tokens | Embeddings / recuperación | MIT | Hugging Face |

La comparación de rendimiento con los modelos NER de referencia no es posible porque este modelo no publica métricas sobre un conjunto estándar como CoNLL-2003; sus cifras de validación corresponden a un dataset no identificado. Los modelos dslim/bert-base-NER y roberta-large-ner-english son alternativas consolidadas con esquemas de etiquetas documentados y evaluaciones públicas, lo que los hace más adecuados para producción sin validación adicional.

## Limitaciones y advertencias

- El conjunto de datos de entrenamiento no está documentado, por lo que se desconoce el esquema de etiquetas, el dominio y la distribución de las entidades.
- Las métricas publicadas corresponden a un conjunto de evaluación no identificado; no son comparables con benchmarks estándar de NER.
- El modelo base está orientado al inglés; el soporte multilingüe no está documentado y es probablemente nulo o muy limitado.
- Riesgo de sesgo heredado del corpus de entrenamiento y del modelo base, no evaluado por el autor.
- Riesgo de alucinación de entidades: como todo modelo de clasificación, puede etiquetar fragmentos sin entidad real, especialmente en dominios distintos al de entrenamiento.
- La licencia MIT permite uso comercial, pero al no documentarse los datos de entrenamiento no se puede garantizar la ausencia de restricciones derivadas del dataset original.
- No es un modelo generativo: no admite tool calling, agentes ni conversación multi-turno.
- Sin mantenimiento aparente ni comunidad (0 likes, 29 descargas); no hay garantías de soporte ni actualizaciones.
- Para producción se recomienda validar el modelo sobre un conjunto propio antes de desplegarlo, dado que la model card califica explícitamente varios apartados como "More information needed".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlavaKemDev/bert-finetuned-ner
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
