# wahidullah/techdocs7-distilbert

## Resumen

techdocs7-distilbert es un modelo de clasificación de texto obtenido mediante fine-tuning de DistilBERT sobre el conjunto de datos TechDocs-7, creado por el usuario wahidullah como proyecto de aprendizaje. Su función es asignar pasajes técnicos breves en inglés (de 2 a 4 frases, entre 40 y 100 palabras) a una de siete categorías temáticas: ML&DL, LLM&NLP, RAG&IR, Agents, Cloud&DevOps, Backend&DB y Security. El modelo resuelve un problema acotado de enrutamiento temático de documentación técnica, abstracts de arXiv y descripciones de CVE.

Arquitectura DistilBERT (transformer encoder destilado de BERT) con 66.958.855 parámetros totales y una cabeza de clasificación lineal de 7 clases. La longitud máxima de secuencia empleada en entrenamiento es de 160 tokens, muy por debajo de los 512 tokens nativos de la arquitectura base. El repositorio ocupa 0,3 GB y los pesos se distribuyen en formato safetensors.

Es relevante como ejemplo de fine-tuning ligero y reproducible: el modelo entero cabe en cualquier GPU consumer y se puede servir con text-embeddings-inference o transformers. No obstante, su utilidad práctica está limitada por el tamaño del dataset de entrenamiento (233 ejemplos) y por el hecho de que el test se compone de solo 51 ejemplos, lo que hace que las métricas publicadas tengan un intervalo de confianza amplio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, destilado de BERT-base) con cabeza de clasificación lineal de 7 clases |
| Parametros totales | 66.958.855 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 160 tokens (longitud máxima de entrenamiento); arquitectura base soporta 512 |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser un modelo de 67M de parámetros, la cuantización es poco relevante) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (pesos); el dataset TechDocs-7 es CC BY-SA 4.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Etiquetas | 7 clases (ML&DL, LLM&NLP, RAG&IR, Agents, Cloud&DevOps, Backend&DB, Security) |
| Modelo base | distilbert/distilbert-base-uncased |
| Dataset de entrenamiento | wahidullah/techdocs-7 |
| Descargas | 25 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT-base-uncased, un transformer encoder de 6 capas y 66M de parámetros obtenido por destilación de BERT-base. Se sustituye la cabeza original por una capa lineal de 7 salidas y se realiza fine-tuning completo. La longitud máxima de secuencia es de 160 tokens, coherente con el rango de entrada previsto (2 a 4 frases). El entrenamiento se ejecuta con el `Trainer` de Hugging Face Transformers durante 15 épocas, con learning rate 5e-5, 45 pasos de warmup, batch size 8 en entrenamiento y 32 en evaluación, weight decay 0.01 y semilla 42. La pérdida es cross-entropy con pesos inversos a la frecuencia de clase, para compensar que las clases LLM&NLP y Agents tienen menos ejemplos. El mejor checkpoint se selecciona por macro F1 en validación y corresponde a la época 6.

El dataset TechDocs-7 contiene 334 extractos literales de abstracts de arXiv, descripciones de CVE y documentación de código abierto, divididos de forma estratificada en 233 ejemplos de entrenamiento, 50 de validación y 51 de test. No se aplica RLHF, DPO ni ninguna técnica de alineación posterior; es un fine-tuning supervisado convencional. La innovación técnica es escasa: se trata de un clasificador pequeño y reproducible, sin decodificación especulativa ni mecanismos de atención lineal. Cabe señalar que la división train/test se hizo por fila y no por documento fuente, por lo que puede haber filtración de fragmentos de una misma página entre splits.

## Capacidades

- Clasificación de texto en 7 categorías temáticas de ámbito técnico (ML&DL, LLM&NLP, RAG&IR, Agents, Cloud&DevOps, Backend&DB, Security).
- Salida de probabilidades por clase mediante `pipeline("text-classification")`, con soporte de `top_k` para recuperar las k candidatas.
- Procesamiento de pasajes de 2 a 4 frases (40 a 100 palabras) en inglés técnico.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta generación de texto: es exclusivamente un clasificador.
- No dispone de modo thinking, visión, audio ni otras modalidades.
- Capacidad multilingüe limitada al inglés (modelo base uncased, entrenado solo con datos en inglés).

## Casos de uso

- Enrutamiento de documentación técnica: dado un fragmento de documentación de una plataforma, el modelo devuelve la categoría más probable y permite dirigirlo al equipo o sección correspondiente (por ejemplo, separar contenido de Cloud&DevOps de contenido de Backend&DB).
- Etiquetado de abstracts de arXiv para un repositorio interno: clasificar automáticamente resúmenes de papers en áreas como LLM&NLP o RAG&IR para construir un índice temático navegable.
- Triage preliminar de descripciones CVE: clasificar el texto de una CVE en la categoría Security frente a otras áreas para priorizar la revisión humana, siempre como señal auxiliar y nunca como decisión de seguridad.
- Organización de un corpus de documentación open source: procesar páginas de documentación (FastAPI, Kubernetes, Docker) y agruparlas por temática para generar un mapa de contenidos.
- Demo educativa de fine-tuning de clasificadores: servir como ejemplo didáctico de pipeline completo (dataset, entrenamiento con `Trainer`, evaluación con matriz de confusión) en cursos o talleres de NLP.
- Filtro de contenidos en un foro técnico: clasificar hilos o mensajes cortos para asignarlos a la sección adecuada (Agents, RAG&IR, Cloud&DevOps) antes de la moderación humana.
- Preetiquetado en anotación humana: generar una etiqueta inicial y la distribución de probabilidad para que un anotador la revise, reduciendo el tiempo de etiquetado en proyectos de curación de documentación técnica.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de test (51 ejemplos):

| Clase | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| ML&DL | 1.00 | 1.00 | 1.00 | 8 |
| LLM&NLP | 0.88 | 1.00 | 0.93 | 7 |
| RAG&IR | 1.00 | 1.00 | 1.00 | 7 |
| Agents | 0.83 | 0.83 | 0.83 | 6 |
| Cloud&DevOps | 1.00 | 0.75 | 0.86 | 8 |
| Backend&DB | 0.80 | 1.00 | 0.89 | 8 |
| Security | 1.00 | 0.86 | 0.92 | 7 |
| Accuracy | | | 0.92 | 51 |
| Macro avg | 0.93 | 0.92 | 0.92 | 51 |

El autor reporta además un baseline de TF-IDF (1-2 gramos) más regresión logística con aproximadamente 76% de accuracy bajo validación cruzada de 5 folds sobre las 334 filas. El propio autor advierte que ambas cifras usan configuraciones de evaluación distintas y no son directamente comparables. Los 4 errores observados en test fueron: dos pasajes de Cloud&DevOps predichos como Backend&DB (referencia de la API de Kubernetes y publicación de puertos de Docker), un pasaje de Agents predicho como LLM&NLP y un pasaje de Security predicho como Agents.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (67M de parámetros, unos 268 MB de pesos) y alrededor de 0,5 GB contando activaciones y overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en T4, L4, RTX 3060, RTX 4090, A100 y H100 sin aprovechar su capacidad.
- Cabe holgadamente en GPU consumer, e incluso en CPU con latencia aceptable para clasificación por lotes.
- Opciones de despliegue: transformers (`pipeline`), text-embeddings-inference (el repo está marcado como `endpoints_compatible`), Hugging Face Inference Endpoints, ONNX Runtime y TorchScript. No se publican pesos GGUF, por lo que llama.cpp y Ollama no son opciones directas sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU y un rendimiento moderado en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| techdocs7-distilbert | 66.958.855 | 160 tokens (entrenamiento) | Clasificación temática en 7 clases | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66.955.266 (sin cabeza de 7 clases) | 512 tokens | Modelo base generalista (MLM) | Apache 2.0 | Hugging Face |
| TF-IDF + regresión logística (baseline del autor) | no aplica | no aplica | Clasificación temática en 7 clases | no aplica | No publicado como modelo |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Datos de entrenamiento muy reducidos: 233 ejemplos de entrenamiento y 51 de test, con 6 a 8 ejemplos por clase en test; el autor estima que la accuracy real podría situarse entre el 82% y el 98%.
- No existe clase "otro": cualquier texto fuera de las siete temáticas recibe una de las siete etiquetas, a menudo con alta confianza. Las puntuaciones de confianza no están calibradas.
- Solapamiento entre clases: LLM&NLP, RAG&IR y Agents comparten vocabulario, igual que Cloud&DevOps y Backend&DB; se esperan errores en textos de temática mixta.
- Sesgo de estilo de fuente: las clases 0 a 3 provienen mayoritariamente de abstracts de investigación y las clases 4 a 6 de documentación, por lo que el modelo puede usar el estilo de escritura como señal. La clase Backend&DB proviene íntegramente de documentación de FastAPI.
- Posible filtración entre splits: la división se hizo por fila y no por documento fuente, por lo que el resultado en test puede ser optimista.
- Formato de entrada restringido: espera 2 a 4 frases de prosa técnica en inglés; entradas muy cortas, muy largas, solo código o en otros idiomas quedan fuera de distribución.
- No apto para decisiones de seguridad: el propio autor prohíbe su uso para triaje de vulnerabilidades, filtrado de amenazas o cualquier decisión crítica de seguridad.
- Licencia: los pesos son Apache 2.0, pero el dataset TechDocs-7 es CC BY-SA 4.0; hay que revisar las licencias de las fuentes antes de un uso comercial.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero sí existe riesgo de clasificación errónea con alta confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wahidullah/techdocs7-distilbert
- Dataset TechDocs-7: https://huggingface.co/datasets/wahidullah/techdocs-7
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de Transformers (pipeline de text-classification): https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TextClassificationPipeline
