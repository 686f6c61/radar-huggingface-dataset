# stanfordnlp/stanza-he

## Resumen

Stanza para hebreo (stanza-he) es el paquete de modelos linguisticos de la suite Stanza desarrollada por el Stanford NLP Group, publicada en el repositorio stanfordnlp. No se trata de un modelo generativo ni de un LLM: es un conjunto de modelos de procesamiento del lenguaje natural entrenados especificamente para el hebreo, orientados a tareas de analisis linguistico clasico como tokenizacion, lematizacion, etiquetado morphosintactico (POS y rasgos), analisis de dependencias y reconocimiento de entidades nombradas (NER).

El modelo se distribuye a traves de la libreria Stanza, que actua como orquestador de los distintos componentes neuronales. La ficha de Hugging Face esta etiquetada como token-classification y el repositorio ocupa 18,4 GB, un tamano que refleja la inclusion de los multiples modelos (tokenizer, lemmatizer, POS, depparse y NER) junto con sus embeddings y vocabularios.

Su relevancia actual es la de ofrecer un pipeline linguistico completo y mantenido para el hebreo, un idioma con recursos limitados en comparacion con el ingles, dentro de una licencia Apache 2.0 que permite uso comercial. Resulta util como componente determinista y ligero en pipelines de NLP que necesitan analisis gramatical estructurado antes de pasar a un modelo generativo, o como alternativa cuando no se requiere generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos neuronales de la suite Stanza (BiLSTM/CNN para tokenizacion, POS, lematizacion, dependencias y NER); no es un transformer generativo |
| Parametros totales | no disponible (repositorio de 18,4 GB con multiples submodelos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa documentos por frases; sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos PyTorch nativos de Stanza; no se publican variantes GGUF/AWQ) |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch (`.pt`) gestionados por la libreria Stanza; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

Stanza combina varios modelos neuronales especializados que se encadenan en un pipeline: un tokenizador, un lematizador, un etiquetador de POS y rasgos morphologicos, un analizador de dependencias y un reconocimiento de entidades. Historicamente estos componentes se basan en redes BiLSTM con embeddings de palabras y caracteres, entrenados sobre treebanks y corpus anotados para el hebreo. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La innovacion practica de Stanza no reside en un unico modelo sino en la integracion: un unico paquete permite ejecutar todo el analisis linguistico de una frase con una API coherente, con modelos mantenidos y actualizados por el equipo de Stanford. El repositorio fue regenerado automaticamente (segun la model card, con el script `hugging_stanza.py`), lo que indica un proceso de publicacion reproducible y versionado.

## Capacidades

- Tokenizacion y segmentacion de texto en hebreo.
- Lematizacion: reduccion de formas flexionadas a su lema.
- Etiquetado POS (part-of-speech) y rasgos morphologicos (genero, numero, persona, etc.).
- Analisis de dependencias sintacticas (depparse).
- Reconocimiento de entidades nombradas (NER) en hebreo.
- Procesamiento por frases dentro de un pipeline unificado de Stanza.
- No incluye generacion de texto, razonamiento, codigo ni vision.
- No soporta tool calling ni function calling.
- No esta orientado a agentes ni a razonamiento multi-paso.
- Capacidades multilingues limitadas al hebreo en este paquete concreto.

## Casos de uso

- Analisis gramatical de corpus en hebreo: extraer POS, lemas y dependencias de grandes colecciones de texto para estudios linguisticos o construccion de datasets anotados.
- Preprocesamiento para busqueda y recuperacion: la lematizacion y el etiquetado permiten normalizar consultas y documentos en hebreo antes de indexarlos en un motor de busqueda.
- Extraccion de entidades en documentos: aplicar el componente NER sobre noticias, informes o contratos en hebreo para poblar bases de datos estructuradas con nombres de personas, organizaciones y lugares.
- Enriquecimiento de pipelines de NLP: usar Stanza como etapa determinista previa a un LLM generativo, aportando estructura sintactica que reduzca ambiguedad en tareas posteriores.
- Analisis de sentimiento y topicos basado en reglas: el etiquetado POS y las dependencias permiten construir reglas linguisticas para clasificacion sin necesidad de un modelo generativo.
- Investigacion en linguistica computacional del hebreo: comparar anotaciones, evaluar treebanks o generar features morphologicas para modelos supervisados.
- Moderacion y filtrado de contenido: el analisis de dependencias y entidades ayuda a detectar menciones y relaciones en texto hebreo de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall ni F1 para las tareas del pipeline (POS, lematizacion, dependencias o NER) en hebreo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; al no ser un LLM, la huella en memoria es muy inferior a la de un modelo generativo, aunque el repositorio completo ocupa 18,4 GB en disco.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente para acelerar el pipeline; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en tarjetas consumer (por ejemplo, RTX 3060 o superiores) con margen amplio, ya que los submodelos son ligeros individualmente.
- Opciones de despliegue: la libreria Stanza (Python) es la via oficial; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| stanza-he (este modelo) | Pipeline linguistico Stanza | Hebreo | no disponible | no disponible | Apache 2.0 | Hugging Face + Stanza |
| spaCy (modelos he) | Pipeline linguistico | Hebreo (cobertura variable) | no disponible | no disponible | MIT | spaCy |
| Stanza otros idiomas | Pipeline linguistico Stanza | Multiples | no disponible | no disponible | Apache 2.0 | Hugging Face + Stanza |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; la comparacion se limita a tipo de modelo, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo generativo: no puede redactar texto, responder preguntas ni razonar; solo realiza analisis linguistico.
- Cobertura limitada al hebreo; no procesa otros idiomas.
- Posibles sesgos heredados de los corpus de entrenamiento (treebanks y datasets anotados), que pueden infrarepresentar registros coloquiales o dominios especializados.
- Riesgo de errores en texto ruidoso, sin puntuacion o con ortografia no estandar.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus subyacentes si se redistribuyen los pesos.
- El repositorio de 18,4 GB puede ser costoso de descargar y almacenar en entornos con recursos limitados.
- No se documentan en la model card los detalles de entrenamiento ni las metricas, lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-he
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
