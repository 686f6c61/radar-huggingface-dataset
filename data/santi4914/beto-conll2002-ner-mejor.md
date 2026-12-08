# Santi4914/beto-conll2002-ner-mejor

## Resumen

beto-conll2002-ner-mejor es un modelo de reconocimiento de entidades nombradas (NER) en castellano, obtenido mediante fine-tuning de BETO (BETO es la variante en castellano de BERT entrenada por el grupo dccuchile de la Universidad de Chile). El autor, Santi4914, lo publica como entregable del Taller 2 de la asignatura de Procesamiento de Lenguaje Natural de la Universidad del Valle. El modelo resuelve la tarea de etiquetado secuencial de entidades sobre el corpus CoNLL-2002, que distingue personas, organizaciones, localizaciones y miscelánea.

Se trata de un modelo encoder-only de tipo BERT con 109.267.209 parametros, publicado en formato safetensors y con un tamano de repositorio de 0,4 GB. La relevancia es acotada: es un modelo docente, sin descargas ni likes en el momento de la consulta, y sin model card que documente licencia, idiomas o pipeline de forma explicita. Aun asi, sirve como referencia de un fine-tuning de NER en castellano con metricas de test declaradas (F1 de 0,8774), lo que permite evaluar rapidamente si encaja en un prototipo de extraccion de entidades.

La informacion disponible es escasa: no hay detalle sobre el dataset de entrenamiento mas alla del nombre, ni sobre hiperparametros completos, ni sobre licencia. Todo lo que sigue se limita a lo declarado por el autor y a los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT), base dccuchile/bert-base-spanish-wwm-cased |
| Parametros totales | 109.267.209 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (BETO base admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es de castellano) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificacion de tokens sobre BETO, la version en castellano de BERT con whole word masking y entrenamiento sobre un corpus web de gran escala. La cabeza de clasificacion se anade sobre el encoder para predecir etiquetas BIO de entidades (persona, organizacion, localizacion y miscelanea, segun el esquema de CoNLL-2002).

Segun la model card, el entrenamiento se realizo durante 6 epocas con tres tamanos de batch (8, 16 y 32), seleccionando el batch 8 por su mejor F1 de validacion y quedandose con la epoca 3 como mejor checkpoint. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo tecnicas de regularizacion o ajuste adicional. La innovacion tecnica es nula: es un fine-tuning estandar de NER sin decodificacion especulativa ni atencion lineal.

## Capacidades

- Reconocimiento de entidades nombradas en castellano sobre texto plano, con etiquetas de persona, organizacion, localizacion y miscelanea.
- Clasificacion de tokens a nivel de palabra/subpalabra, adecuada para pipelines de extraccion de informacion.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo thinking ni capacidades de vision o audio.
- Capacidad multilingue limitada al castellano, segun el modelo base; no confirmada en la model card.
- No es un modelo generativo: no produce texto libre, solo etiquetas.

## Casos de uso

- Extraccion de entidades en articulos de prensa: el modelo etiqueta personas, organizaciones y lugares en textos periodisticos en castellano, permitiendo construir indices de entidades para busqueda o analisis de medios.
- Anonimizacion de datos personales: deteccion de nombres de persona en documentos para su posterior seudonimizacion en pipelines de cumplimiento de proteccion de datos.
- Enriquecimiento de bases de datos CRM: identificacion automatica de organizaciones y localizaciones en descripciones de clientes o notas de contacto.
- Procesamiento de documentos legales o administrativos: extraccion de partes implicadas y jurisdicciones en contratos y expedientes en castellano.
- Preprocesado para sistemas de extraccion de relaciones: el etiquetado NER sirve como primera etapa para construir grafos de conocimiento a partir de noticias o informes.
- Prototipado docente y evaluacion de pipelines NER: al ser un modelo ligero (0,4 GB) y con metricas declaradas, resulta util para comparar configuraciones de batch y epocas en entornos academicos.
- Moderacion o analisis de contenido generado por usuarios: deteccion de menciones a personas y organizaciones en comentarios para revisiones automaticas.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son las metricas de test sobre CoNLL-2002:

| Metrica | Valor |
|---|---|
| Precision | 0,8702 |
| Recall | 0,8849 |
| F1 | 0,8774 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se detalla el desglose por entidad ni el conjunto de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,44 GB solo de pesos (109 M parametros x 4 bytes); en fp16, unos 0,22 GB. Con overhead de activaciones, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100). Para lotes grandes, una RTX 4090 o A100 acelera el throughput.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, TorchScript, y servidores de inferencia como TGI o vLLM (aunque vLLM esta optimizado para modelos generativos; para encoder-only es mas habitual transformers u ONNX). No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos por secuencia en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beto-conll2002-ner-mejor | 109,3 M | no disponible | NER castellano | no disponible | Hugging Face (0 descargas) |
| BETO base (dccuchile/bert-base-spanish-wwm-cased) | 110 M aprox. | 512 tokens | Modelo base, sin fine-tuning NER | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Modelos NER castellano de referencia (p. ej. fine-tunes de BETO o RoBERTa-base) | 110-125 M | 512 tokens | NER castellano | variable segun autor | Hugging Face |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad. No se han publicado comparaciones directas con otros fine-tunes de NER en castellano.

## Limitaciones y advertencias

- Modelo docente sin mantenimiento ni documentacion: la model card no especifica licencia, idiomas ni pipeline, lo que impide confirmar su uso comercial.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la deteccion de entidades, especialmente en dominios distintos de CoNLL-2002 (noticias).
- Sesgos conocidos: no documentados; al entrenarse sobre CoNLL-2002, hereda los sesgos de ese corpus (predominio de entidades de prensa en castellano de Espana y Latinoamerica).
- Limitacion de contexto: el modelo base BETO admite hasta 512 tokens; textos mas largos requieren segmentacion.
- Restricciones de licencia: no disponibles, por lo que no se puede garantizar su uso comercial sin consultar al autor.
- Caveat para produccion: sin descargas ni validacion externa, el modelo no ha sido auditado; las metricas declaradas (F1 0,8774) proceden unicamente del autor y no se han replicado.
- No apto para tareas generativas, de razonamiento o de agente.

## Enlaces

- Hugging Face: https://huggingface.co/Santi4914/beto-conll2002-ner-mejor
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Dataset CoNLL-2002: no disponible en la informacion proporcionada
- Paper de BETO: no disponible en la informacion proporcionada
- Repositorio o demo: no disponible en la informacion proporcionada
