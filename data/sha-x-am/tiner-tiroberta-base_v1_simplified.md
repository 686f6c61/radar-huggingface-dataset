# Sha-X-aM/TiNER-TiRoBERTa-base_v1_simplified

## Resumen

TiNER-TiRoBERTa-base_v1_simplified es un modelo de reconocimiento de entidades nombradas (NER) para tigriña (ti), una lengua semítica etíope hablada por unos 9 millones de personas en Eritrea y el norte de Etiopía. Lo desarrolla el autor Sha-X-aM a partir del modelo base fgaim/tiroberta-base, un encoder tipo RoBERTa adaptado al tigriña, y se publica como un ajuste fino para clasificación de tokens con una cabeza lineal de 25 etiquetas en esquema BIO más O.

El modelo resuelve la tarea de etiquetado secuencial de entidades sobre texto en tigriña, un idioma con recursos escasos y con muy pocos sistemas NER publicados. Su relevancia radica en que amplía el ecosistema de herramientas de procesamiento del lenguaje natural para lenguas de bajos recursos, permitiendo extraer personas, organizaciones, lugares y otras categorías de entidades a partir de corpus en tigriña.

Arquitectura transformer encoder de 12 capas y 768 dimensiones ocultas, con unos 125 millones de parámetros y una longitud de secuencia de 512 tokens. El repositorio ocupa 5,0 GB y se distribuye en formato safetensors bajo licencia Apache 2.0. La model card es en gran medida una plantilla sin rellenar, por lo que buena parte de los detalles de entrenamiento y evaluación no están documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (TiRoBERTa-base) con cabeza lineal de clasificación de tokens |
| Parametros totales | ~125 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantización no documentada) |
| Idiomas soportados | tigriña (ti) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de fgaim/tiroberta-base, un encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, con una ventana máxima de 512 tokens. Sobre este backbone se añade una cabeza lineal de clasificación de tokens con num_labels=25, correspondiente al esquema BIO más la etiqueta O. El objetivo de entrenamiento es entropía cruzada a nivel de token sobre las etiquetas de entidad.

El ajuste fino se realizó sobre una única GPU NVIDIA RTX 4070 con 8 GB de VRAM, con un consumo de cómputo declarado de unos 15 minutos y una huella estimada de ~0,017 kg CO2eq. El stack utilizado incluye Python 3.10, PyTorch 2.x, transformers, datasets, seqeval y accelerate. La composición exacta del dataset de entrenamiento, el número de tokens, el régimen de precisión y si hubo etapas de RLHF o DPO no están documentados en la model card. El trabajo asociado se publica en el artículo de Berhane et al. (2025) en Language Resources and Evaluation, centrado en la construcción de un corpus NER a gran escala para tigriña.

## Capacidades

- Reconocimiento de entidades nombradas (NER) a nivel de token sobre texto en tigriña.
- Clasificación en 25 etiquetas en esquema BIO más O, con categorías que incluyen persona (P), organización (OR), lugar (L), localización (B), cantidad (N), miscelánea (MISC), entre otras etiquetas del esquema (ART, CR).
- Extracción de menciones de entidades para tareas de indexación, búsqueda y análisis documental.
- No soporta generación de texto, razonamiento, código ni matemáticas: es un modelo discriminativo de etiquetado.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingüe limitada al tigriña; no se documenta transferencia a otras lenguas.
- Sin capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Extracción de entidades en corpus periodísticos en tigriña: el modelo permite identificar personas, organizaciones y lugares en artículos y construir índices temáticos o bases de datos de actores mencionados, aprovechando su ventana de 512 tokens para párrafos y secciones cortas.
- Anonimización y seudonimización de documentos: al detectar menciones de persona y organización, se pueden enmascarar datos sensibles en textos administrativos o clínicos antes de su publicación o compartición.
- Construcción de bases de conocimiento y grafos de entidades: las salidas BIO pueden procesarse para enlazar entidades con Wikidata u ontologías locales, útil en proyectos de humanidades digitales sobre lenguas etíopes.
- Búsqueda y recuperación de información en tigriña: indexar documentos por las entidades extraídas mejora la precisión de motores de búsqueda internos o de sistemas de preguntas y respuestas sobre corpus específicos.
- Análisis de redes de actores en medios: agregar las entidades detectadas a lo largo de un corpus permite estudiar coocurrencias y relaciones entre personas y organizaciones en cobertura informativa.
- Preprocesamiento para pipelines de traducción o resumen: marcar entidades antes de traducir o resumir ayuda a preservar nombres propios y topónimos, y a validar la consistencia terminológica en la salida.
- Etiquetado asistido y ampliación de datasets: el modelo puede generar preanotaciones que revisores humanos corrigen, acelerando la creación de nuevos corpus NER en tigriña.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara métricas f1, accuracy, precision y recall como parte de los metadatos, pero no incluye valores numéricos ni el conjunto de evaluación utilizado.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para los ~125 M de parámetros (aproximadamente 500 MB de pesos), con overhead adicional de activaciones y tokenizador; en fp16 o bf16 se reduce a unos 250 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el propio autor entrenó y ajustó el modelo en una RTX 4070 Laptop de 8 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline de token-classification), vLLM no aplica de forma habitual para encoder de clasificación, ONNX Runtime, TorchScript, y exportación a GGUF para llama.cpp si se convierte el encoder. El tag endpoints_compatible sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por secuencia de 512 tokens en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TiNER-TiRoBERTa-base_v1_simplified | ~125 M | 512 | NER en tigriña | Apache 2.0 | Hugging Face |
| fgaim/tiroberta-base | ~125 M | 512 | Encoder base para tigriña (preentrenamiento) | no disponible | Hugging Face |
| XLM-RoBERTa-base | ~278 M | 512 | Multilingüe, ajustable a NER | MIT | Hugging Face |
| mBERT | ~178 M | 512 | Multilingüe, ajustable a NER | Apache 2.0 | Hugging Face |

La comparación con XLM-RoBERTa-base y mBERT es aproximada: ambos son encoders multilingües que cubren parcialmente lenguas de bajos recursos y pueden ajustarse para NER en tigriña, pero no existe una comparación directa publicada con este modelo en la información disponible.

## Limitaciones y advertencias

- La model card es una plantilla sin rellenar en la mayoría de secciones: no hay documentación sobre datos de entrenamiento, hiperparámetros, sesgos ni evaluación, lo que dificulta auditar su comportamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la detección de entidades, especialmente en dominios distintos al corpus de entrenamiento.
- Sesgos potenciales derivados del corpus de entrenamiento (fuentes, géneros textuales y variedades dialectales del tigriña) no documentados.
- Limitación de contexto a 512 tokens: documentos largos deben segmentarse, lo que puede romper menciones de entidad a caballo entre fragmentos.
- Cobertura monolingüe: no se espera un rendimiento aceptable en amhárico, árabe u otras lenguas emparentadas sin reentrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero al ser un ajuste fino sobre un modelo base cuya licencia no está confirmada en la información disponible, conviene verificar la licencia de fgaim/tiroberta-base antes de desplegarlo en producción.
- Sin métricas publicadas: no es posible justificar su elección frente a alternativas sin una evaluación propia en el dominio objetivo.
- Repositorio de 5,0 GB para un modelo de 125 M de parámetros: el tamaño incluye probablemente checkpoints y artefactos adicionales; conviene revisar los archivos antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sha-X-aM/TiNER-TiRoBERTa-base_v1_simplified
- Modelo base: https://huggingface.co/fgaim/tiroberta-base
- Artículo asociado: https://doi.org/10.1007/s10579-025-09825-4
- Plantilla de model card de Hugging Face: https://github.com/huggingface/huggingface_hub/blob/main/src/huggingface_hub/templates/modelcard_template.md
- Calculadora de impacto de carbono (Lacoste et al., 2019): https://mlco2.github.io/impact
- Referencia arXiv citada en los tags: https://arxiv.org/abs/1910.09700
