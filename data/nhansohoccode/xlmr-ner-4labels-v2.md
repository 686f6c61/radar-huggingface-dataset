# NhanSoHocCode/xlmr-ner-4labels-v2

## Resumen

xlmr-ner-4labels-v2 es un modelo de reconocimiento de entidades nombradas (NER) especializado en descripciones de puestos de trabajo en vietnamita, desarrollado por el usuario NhanSoHocCode. Se trata de un ajuste fino de XLM-RoBERTa (277 millones de parametros) sobre un corpus de anuncios de empleo, con el objetivo de extraer automaticamente cuatro categorias de entidades relevantes para el sector de reclutamiento: habilidades tecnicas (HARD_SKILL), habilidades blandas (SOFT_SKILL), nivel educativo (EDUCATION) y especialidad academica (MAJOR).

La version v2 parte del checkpoint anterior `NhanSoHocCode/xlmr-ner-4labels` y se reentrena sobre un conjunto de datos actualizado (`data-job3`) con un learning rate de 1.5e-05, lo que segun el autor mejora la delimitacion de entidades de tipo habilidad y educacion. El modelo reporta un F1 de 0.8638 sobre el conjunto de test.

Su relevancia practica radica en la automatizacion de pipelines de reclutamiento en vietnamita: parsing de CV y ofertas de empleo, indexacion semantica de candidatos y filtrado estructurado por competencias. Es un modelo pequeno, de licencia MIT y formato safetensors, lo que facilita su despliegue en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion de tokens |
| Parametros totales | 277.459.977 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa base soporta hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER, sequence labeling) |
| Etiquetas | HARD_SKILL, SOFT_SKILL, EDUCATION, MAJOR |
| Tamano del repositorio | 31,1 GB |

## Arquitectura y entrenamiento

El modelo se basa en XLM-RoBERTa, un transformer encoder multilingue preentrenado con objetivos de masked language modeling. Sobre esa base se anade una cabeza de clasificacion token a token para el etiquetado BIO de cuatro tipos de entidad. El ajuste fino se realizo sobre un dataset de descripciones de empleo en vietnamita denominado `data-job3`, que constituye una actualizacion del corpus usado en la v1.

La model card indica que la v2 se obtiene continuando el entrenamiento desde el checkpoint v1 con un learning rate de 1.5e-05, ajustado especificamente para mejorar los limites de las entidades de habilidad y educacion. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de regularizacion o aumentacion de datos. Tampoco se documenta el uso de RLHF, DPO ni innovaciones arquitectonicas adicionales; se trata de un ajuste fino supervisado convencional.

## Capacidades

- Reconocimiento de entidades nombradas en vietnamita sobre texto de reclutamiento.
- Extraccion de habilidades tecnicas: lenguajes, frameworks, bases de datos y herramientas (Python, Java, Docker, PySpark, SQL, Apache Spark, etc.).
- Extraccion de habilidades blandas: comunicacion, trabajo en equipo, gestion del tiempo, pensamiento critico, etc.
- Deteccion de nivel educativo: licenciatura, master, ingenieria, doctorado.
- Deteccion de especialidad academica: ciencias de la computacion, tecnologias de la informacion, sistemas de informacion, etc.
- Salida con puntuacion de confianza por entidad mediante el pipeline `ner` de Transformers con `aggregation_strategy="simple"`.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No tiene capacidades de vision, audio ni generacion de texto libre: es exclusivamente un modelo discriminativo de etiquetado.

## Casos de uso

- Parsing automatizado de ofertas de empleo: el modelo extrae habilidades requeridas, nivel educativo y especialidad de cada anuncio, permitiendo construir un indice estructurado y buscable de vacantes en portales de empleo vietnamitas.
- Enriquecimiento de CV y perfiles de candidatos: al procesar el texto libre de un curriculum, se obtienen entidades normalizadas que alimentan sistemas de matching candidato-vacante.
- Filtrado y ranking de candidatos: las entidades HARD_SKILL y EDUCATION permiten aplicar filtros booleanos o puntuaciones de afinidad antes de pasar a una revision humana, reduciendo el volumen de candidatos a revisar.
- Analisis de mercado laboral: agregando las entidades extraidas de miles de ofertas se pueden medir tendencias de demanda por tecnologia, nivel educativo o especialidad en el tiempo.
- Normalizacion de taxonomias de competencias: las entidades detectadas se pueden mapear a un catalogo interno de skills, facilitando la reconciliacion entre distintas fuentes de ofertas.
- Moderacion y control de calidad de anuncios: detectar si una oferta declara requisitos de educacion o habilidades de forma incompleta o incoherente, y generar avisos al publicador.
- Integracion en pipelines de RRHH: como modelo ligero de 277M de parametros, puede ejecutarse en CPU o GPU modesta dentro de un flujo batch de ingestion nocturna sin costes elevados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| F1-Score (conjunto de test) | 0.8638 |
| Precision | no disponible |
| Recall | no disponible |

La model card solo reporta el F1 global sobre el conjunto de test. No se publican resultados desagregados por etiqueta, ni comparaciones con otros modelos, ni metricas de precision y recall pese a que las etiquetas del repositorio las mencionan.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB para los pesos (277M parametros x 4 bytes), mas overhead de activaciones.
- VRAM estimada en fp16: aproximadamente 0,55 GB para los pesos.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para cargas batch moderadas.
- GPU recomendadas para produccion de alto throughput: A10, L4, A100 o H100 si se necesita procesar grandes volumenes en paralelo.
- Opciones de despliegue: pipeline `ner` de Transformers, vLLM (soporte de modelos encoder para clasificacion limitado, verificar), TGI, ONNX Runtime, o exportacion a llama.cpp no aplicable por ser encoder.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el repositorio ocupa 31,1 GB, muy por encima del tamano de los pesos, lo que sugiere la presencia de checkpoints intermedios u otros artefactos; conviene descargar solo los ficheros safetensors necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| xlmr-ner-4labels-v2 | 277M | no disponible (base XLM-R: 512) | vi | MIT | NER de reclutamiento |
| XLM-RoBERTa base | 278M | 512 | 100 idiomas | MIT | encoder generico |
| PhoBERT base | 135M | 256 | vi | MIT | encoder vietnamita |
| NhanSoHocCode/xlmr-ner-4labels (v1) | 277M | no disponible | vi | MIT | NER de reclutamiento |

No se dispone de resultados de benchmarks comparativos publicados entre estos modelos en la informacion proporcionada. PhoBERT esta especializado en vietnamita y podria ser una alternativa mas ligera, pero no se ha evaluado en esta tarea segun los datos disponibles.

## Limitaciones y advertencias

- Entrenado exclusivamente en vietnamita: su rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Dominio restringido a descripciones de empleo y reclutamiento; el rendimiento fuera de ese dominio (texto legal, medico, conversacional) es desconocido.
- Solo cuatro tipos de entidad; no cubre nombres de empresas, ubicaciones, salarios, fechas ni datos de contacto.
- Riesgo de alucinacion de entidades: como todo modelo discriminativo, puede etiquetar fragmentos de texto como habilidades o educacion cuando no lo son, especialmente con abreviaturas o jerga.
- No se publican metricas desagregadas por etiqueta ni analisis de sesgos; se desconoce si el modelo favorece ciertas especialidades o niveles educativos.
- El F1 reportado (0.8638) corresponde a un unico conjunto de test no descrito; la generalizacion a otras fuentes de ofertas es incierta.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio de 31,1 GB incluye artefactos que no son necesarios para inferencia; conviene revisar los ficheros antes de descargar.
- No apto para generacion de texto, resumen ni respuesta a preguntas: es un modelo de etiquetado de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NhanSoHocCode/xlmr-ner-4labels-v2
- Checkpoint previo v1: https://huggingface.co/NhanSoHocCode/xlmr-ner-4labels
- Documentacion de XLM-RoBERTa en Transformers: https://huggingface.co/docs/transformers/model_doc/xlm-roberta
- Pipeline de NER en Transformers: https://huggingface.co/docs/transformers/tasks/token_classification
- Paper de XLM-RoBERTa (Unsupervised Cross-lingual Representation Learning at Scale): https://arxiv.org/abs/1911.02116
