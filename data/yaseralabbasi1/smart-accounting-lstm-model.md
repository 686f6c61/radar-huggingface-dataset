# yaseralabbasi1/Smart-Accounting-LSTM-Model

## Resumen
Smart-Accounting-LSTM-Model es un clasificador de texto en arabe basado en una red neuronal recurrente LSTM, desarrollado por el usuario yaseralabbasi1 y publicado en Hugging Face el 19 de diciembre de 2026. El modelo se entrena para asignar descripciones textuales de operaciones contables a una de cinco categorias contables, lo que permite automatizar tareas de clasificacion documental en contabilidad en arabe.

El modelo utiliza una capa de embeddings de dimension 300 inicializada con pesos FastText preentrenados para arabe, dos capas LSTM (64 y 32 unidades respectivamente), una capa de dropout de 0.2 y una capa densa de salida con activacion Softmax sobre cinco clases. Segun su model card, alcanza una precision del 96.03% y una perdida de aproximadamente 0.108 en el conjunto de prueba. El repositorio ocupa unos 0.1 GB y se distribuye bajo licencia MIT.

Su relevancia actual radica en que cubre un nicho poco atendido: el procesamiento de lenguaje natural en arabe aplicado a contabilidad, una combinacion escasa en modelos open source. No es un modelo de proposito general ni un LLM de gran escala, sino un clasificador especifico y ligero.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente LSTM (dos capas) con embeddings FastText |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | MIT |
| Formato de pesos | formato nativo Keras (.keras); tokenizer en pickle (.pkl) |

## Arquitectura y entrenamiento
El modelo es una red recurrente apilada de dos capas LSTM: una capa de embeddings de dimension 300 inicializada con pesos FastText preentrenados para arabe, seguida de una primera capa LSTM de 64 unidades con retorno de secuencias, una segunda capa LSTM de 32 unidades, una capa de dropout con tasa 0.2 para evitar el sobreajuste y una capa densa de salida con activacion Softmax sobre las cinco categorias contables.

No se dispone de informacion sobre el corpus de entrenamiento: ni el numero de tokens, ni la composicion del conjunto de datos, ni si se aplicaron tecnicas de ajuste por retroalimentacion humana (RLHF, DPO). La unica metrica publicada es la del conjunto de prueba mencionada en la model card (precision del 96.03% y perdida de 0.108).

## Capacidades
- Clasificacion de descripciones textuales de operaciones contables en cinco categorias contables distintas.
- Procesamiento de texto en arabe con representacion semantica basada en embeddings FastText preentrenados.
- Clasificacion de documentos o asientos contables a partir de su descripcion textual.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente autonomo.
- No dispone de modo de razonamiento explicito (etiquetas think).
- No tiene capacidades de vision, audio ni multimodalidad.
- Utiliza TensorFlow y Keras como librerias de inferencia.

## Casos de uso
- Clasificacion automatica de asientos contables: a partir de la descripcion textual de una operacion en arabe, el modelo asigna una de las cinco categorias contables predichas, reduciendo la revision manual en procesos de registro.
- Automatizacion de la extraccion de categorias en facturas y recibos: las descripciones textuales de documentos contables se clasifican en el momento de la entrada en un sistema ERP.
- Asistencia en la conciliacion contable: el modelo puede clasificar movimientos descritos en texto antes de cruzarlos con registros bancarios, permitiendo agrupar operaciones similares.
- Integracion en pipelines de procesamiento documental: al ejecutarse con Keras y TensorFlow, puede incluirse en un servicio de Python que procese lotes de descripciones contables de forma masiva.
- Analisis de libros contables en arabe: clasificar registros historicos para generar informes agregados por categoria sin intervencion manual.
- Triaje de informacion financiera para auditores: el modelo sirve como primera capa de clasificacion que enruta descripciones a revisores humanos o a procesos especializados.
- Prototipado rapido de soluciones de NLP contable: al ser un modelo pequeno y en formato Keras, permite experimentar con clasificacion contable en arabe sin infraestructura GPU.

## Benchmarks y rendimiento
La model card informa de una precision del 96.03% y una perdida de aproximadamente 0.108 en un conjunto de prueba, pero no detalla la composicion ni el tamano de ese conjunto. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Precision (accuracy) | 96.03% |
| Perdida (loss) | ~0.108 |

## Requisitos de hardware
- Al tratarse de una red LSTM pequena (64 y 32 unidades) con embeddings de dimension 300, la VRAM estimada para inferencia es muy reducida, del orden de menos de 1 GB si se ejecuta en CPU o GPU basica, aunque no se dispone de cifras oficiales.
- Cabe en cualquier GPU consumer de gama baja o media (por ejemplo, GTX 1060, RTX 3060, RTX 4090) y probablemente incluso en CPU con TensorFlow para inferencia por lotes.
- Opciones de despliegue: TensorFlow/Keras directamente, TensorFlow Serving o un servicio REST en Python. No se dispone de versiones GGUF, por lo que llama.cpp u Ollama no son aplicables en su estado actual.
- No se proporcionan datos de latencia o throughput.

## Comparativa con modelos similares
No se dispone de modelos comparables en la informacion proporcionada. Existen clasificadores LSTM en arabe publicados en Hugging Face y otros clasificadores contables, pero no se han facilitado datos de benchmarks ni de especificaciones que permitan una comparativa fiable.

## Limitaciones y advertencias
- El modelo esta restringido al arabe y solo cubre cinco categorias contables; no es un modelo de proposito general.
- No se proporciona informacion sobre el conjunto de entrenamiento, su tamano ni su procedencia, lo que dificulta evaluar el riesgo de sesgo y de sobreajuste.
- Como clasificador, puede predecir categorias incorrectas con alta confianza cuando la descripcion se aleja de la distribucion de entrenamiento.
- No soporta generacion de texto ni razonamiento; usarlo fuera de la clasificacion contable no esta respaldado por la documentacion.
- La licencia MIT permite uso comercial, pero la ausencia de datos sobre los corpus de entrenamiento de FastText subyacentes puede afectar a las obligaciones de atribucion o a la evaluacion legal de uso.
- El archivo de tokenizer se distribuye en formato pickle, lo que presenta riesgos de seguridad al deserializarlo en entornos no confiables.
- El repositorio ocupa unos 0.1 GB y tiene 56 descargas y 2 likes, lo que indica una validacion comunitaria muy limitada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yaseralabbasi1/Smart-Accounting-LSTM-Model
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios) en la informacion disponible.
