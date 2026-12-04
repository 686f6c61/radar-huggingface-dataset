# TawkaSaya/burmese-8-authorship-xlm-roberta

## Resumen

El modelo `burmese-8-authorship-xlm-roberta` es un clasificador de texto especializado en atribucion de autoria para birmano (myanmar), desarrollado por el usuario TawkaSaya y publicado en Hugging Face bajo licencia MIT. Se trata de un ajuste fino de `xlm-roberta-base` orientado a identificar cual de ocho autores literarios birmanos escribio un fragmento de texto dado, una tarea conocida como authorship attribution o analisis estilometrico.

El modelo resuelve un problema concreto y poco cubierto: la mayoria de los recursos de PLN para birmano son escasos, y las herramientas de estilometria disponibles se centran en lenguas con muchos mas recursos. Este clasificador permite automatizar el analisis de estilo literario en un corpus de ocho escritores birmanos reconocidos, con un conjunto de entrenamiento de mas de 21.718 registros y una precision reportada del 97,47% sobre un conjunto de test independiente.

Con 278 millones de parametros, el modelo se situa en la categoria de modelos base de tamanio medio, lo que lo hace desplegable en hardware modesto. Es relevante ahora porque demuestra que el ajuste fino de modelos multilingues preentrenados puede dar resultados competitivos en tareas de clasificacion especializada para lenguas de bajos recursos, y porque publica artefactos (pesos safetensors y joblib) que facilitan su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base), clasificacion de secuencias |
| Parametros totales | 278.049.800 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card usa `max_length=150` en el ejemplo) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | birmano (my), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, joblib |
| Tarea | text-classification (8 clases de autoria) |
| Tamano del repo | 6,7 GB |

## Arquitectura y entrenamiento

El modelo parte de `xlm-roberta-base`, un transformer encoder multilingue con 278 millones de parametros y vocabulario SentencePiece compartido entre mas de 100 idiomas. Sobre esa base se aniadie una cabeza de clasificacion de secuencias con 8 salidas, una por autor. El ajuste fino se realizo sobre un corpus literario birmano propio de mas de 21.718 registros, con un minimo de 150 silabas birmanas por registro, extraidos de obras de ocho autores: Shwe U Daung, Dagon Taya, Journal Kyaw Ma Ma Lay, Ju, Khin Khin Htoo, Lae Twin Thar Saw Chit, Punya Khin y Takkasuil Bhone Naing.

La particion del dataset fue 72% entrenamiento, 8% validacion y 20% test independiente. La model card indica que, para hacer mas evidentes los rasgos de estilo, se incorporaron al entrenamiento no solo palabras birmanas sino tambien marcas de discurso como las comillas de apertura y cierre. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; se trata de un ajuste fino supervisado convencional con metrica de accuracy y F1 ponderado. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del corpus mas alla de los autores citados.

## Capacidades

- Clasificacion de texto en birmano para atribucion de autoria entre ocho clases fijas.
- Analisis estilometrico: identificacion de rasgos de escritura asociados a cada autor.
- Procesamiento de fragmentos de al menos 150 silabas birmanas (requisito indicado por el autor).
- Soporte de texto en birmano e ingles segun los tags del modelo.
- Integracion con la libreria Transformers mediante `AutoModelForSequenceClassification`.
- Artefacto joblib adicional para pipelines de scikit-learn.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Analisis forense de textos literarios: dado un fragmento anonimo de literatura birmana, el modelo devuelve la clase de autor mas probable, lo que permite apoyar estudios de atribucion en humanidades digitales.
- Catalogacion y archivado de obras: en bibliotecas digitales birmanas se puede usar para sugerir la autoria de documentos sin metadatos, reduciendo el trabajo manual de catalogacion.
- Investigacion estilometrica comparada: permite medir la consistencia de estilo de un autor a lo largo de su obra clasificando capitulos o parrafos individuales y observando la distribucion de predicciones.
- Deteccion de plagio o suplantacion estilistica: si un texto atribuido a un autor se clasifica sistematicamente en otra clase, puede senialar una atribucion erronea o un cambio de estilo deliberado.
- Docencia y formacion en PLN para birmano: sirve como ejemplo practico de ajuste fino de XLM-R en una lengua de bajos recursos, con codigo de inferencia listo para usar.
- Preprocesamiento en corpus de entrenamiento: clasificar grandes volumenes de texto birmano por autor antes de construir datasets balanceados para otros modelos.
- Analisis de evolucion estilistica: clasificar obras tempranas y tardias de un mismo autor para estudiar cambios de estilo, aunque con la cautela de que el modelo solo conoce ocho autores.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 97,47% | Test independiente (20% del corpus) |
| F1 ponderado | reportado como metrica de evaluacion, sin valor numerico publicado | Test independiente |

No se han publicado resultados comparativos con otros modelos de atribucion de autoria en birmano en la informacion disponible. El unico dato numerico verificable es la accuracy del 97,47% sobre el split de test del propio corpus.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos (278 M parametros x 4 bytes), mas activaciones y overhead; en la practica entre 1,5 y 2,5 GB.
- En fp16: alrededor de 0,6 GB para pesos, con un consumo total tipico inferior a 1,5 GB.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequenos.
- GPU recomendadas para produccion de alto throughput: A100, H100 o L4; para desarrollo, cualquier GPU con 4 GB o mas.
- Opciones de despliegue: Transformers con PyTorch, pipeline de clasificacion de Hugging Face, ONNX Runtime, o integracion via joblib en scikit-learn.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de 278 M parametros con secuencias cortas (150 tokens en el ejemplo), se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TawkaSaya/burmese-8-authorship-xlm-roberta | 278 M | no disponible (ejemplo a 150 tokens) | Atribucion de autoria birmana (8 clases) | MIT | Hugging Face |
| xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingue, sin cabeza de clasificacion | MIT | Hugging Face |
| Burmese BERT / modelos birmanos especializados | no disponible | no disponible | Varias tareas de PLN birmano | no disponible | no disponible |

La comparacion directa con alternativas de atribucion de autoria en birmano no esta disponible en la informacion proporcionada. Frente a `xlm-roberta-base`, la diferencia es que este modelo aniadie una cabeza de clasificacion entrenada especificamente para ocho autores birmanos, lo que lo hace directamente utilizable en esa tarea pero inutil para otras.

## Limitaciones y advertencias

- El modelo solo distingue entre ocho autores concretos; cualquier texto de otro autor se asignara a una de esas ocho clases, con riesgo alto de falsos positivos.
- Requiere fragmentos de al menos 150 silabas birmanas; textos mas cortos pueden dar predicciones poco fiables.
- La accuracy del 97,47% procede del split de test del propio corpus del autor; no hay validacion externa independiente, por lo que el rendimiento en dominios distintos (redes sociales, prensa, texto tecnico) es desconocido.
- Riesgo de sobreajuste al estilo de las obras concretas incluidas en el corpus (genero novela y memorias), no al estilo general del autor.
- No se documentan sesgos especificos, pero al entrenarse solo con autores literarios birmanos puede no generalizar a registros formales o tecnicos.
- La licencia MIT permite uso comercial, pero el corpus de entrenamiento son obras literarias de autores fallecidos o contemporaneos; el uso comercial del modelo no exime de posibles derechos sobre los textos originales.
- No hay informacion sobre calibracion de probabilidades ni sobre el comportamiento con texto mixto birmano-ingles.
- El repositorio incluye un artefacto joblib ademas de safetensors; conviene verificar la version de las dependencias para evitar incompatibilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TawkaSaya/burmese-8-authorship-xlm-roberta
- Modelo base XLM-RoBERTa: https://huggingface.co/xlm-roberta-base
- Paper de XLM-R (Unsupervised Cross-lingual Representation Learning at Scale): https://arxiv.org/abs/1911.02116
- Documentacion de Transformers para clasificacion de secuencias: https://huggingface.co/docs/transformers/tasks/sequence_classification
