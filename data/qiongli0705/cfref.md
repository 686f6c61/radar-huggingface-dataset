# qiongli0705/cfREF

## Resumen

cfREF es un clasificador de cancer basado en fragmentomica de ADN libre circulante (cfDNA) disenado especificamente para mantener su rendimiento cuando se aplica a cohortes distintas de aquellas con las que fue entrenado. El problema que aborda es bien conocido en el ambito clinico: un clasificador entrenado en un conjunto de cohortes puede conservar su capacidad de ranking (AUC) en una cohorte nueva, pero el umbral de decision derivado del conjunto de origen produce demasiados falsos positivos o demasiados canceres no detectados. cfREF propone una red neuronal condicionada por referencia que adapta sus predicciones en inferencia usando un pequeno conjunto de muestras no cancerosas de la cohorte objetivo, sin actualizar los parametros de la red.

El modelo lo desarrolla qiongli0705 y se distribuye como implementacion de investigacion (version 0.2.0) que acompania al manuscrito "cfREF: a reference-conditioned neural network for cross-cohort cancer detection using cell-free DNA fragmentomics", archivado en Zenodo. No es un modelo de lenguaje ni un transformer generativo: es un estimador de clasificacion tabular implementado en PyTorch que opera sobre matrices de conteo de fragmentos de 5 Mb y metadatos de muestra.

La relevancia actual del trabajo reside en su enfoque de evaluacion: compara cinco estrategias de adaptacion (regresion logistica con umbral fijo, recalibracion por cuantiles, estandarizacion de momentos a nivel de score, estandarizacion a nivel de feature y cfREF) sobre las mismas muestras de consulta mediante validacion anidada leave-one-cohort-out emparejada, lo que permite medir de forma rigurosa los compromisos entre especificidad y AUC en escenarios de cambio de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward (MLP compartido) condicionada por referencia; clasificador tabular |
| Parametros totales | no disponible (dimension oculta 128, dimension de embedding 48; numero de parametros no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de conteos de fragmentos de 5 Mb) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en punto flotante estandar; ejecucion en CPU) |
| Idiomas soportados | no aplica (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | formato propio de serializacion del estimador (`.cfref`, via `model.save` / `CFREF.load`); no safetensors ni GGUF |
| Version | 0.2.0 |
| Entrada | Matriz muestras x features (conteos de fragmentos de 5 Mb) + referencias no cancerosas de la cohorte objetivo |
| Salida | Logit no calibrado y prediccion binaria segun umbral derivado de controles de las cohortes de origen |
| Dependencias | Python >= 3.10, NumPy >= 1.23, pandas >= 1.5, scikit-learn >= 1.2, PyTorch >= 2.0 |
| Hardware de ejecucion | CPU |

## Arquitectura y entrenamiento

cfREF codifica la consulta y los controles de referencia con un perceptron multicapa compartido. La cabeza de prediccion recibe tres componentes: el embedding de la consulta `e`, su diferencia respecto a la media de los embeddings de referencia `e - muR`, y esa misma diferencia escalada por la desviacion tipica de referencia `(e - muR) / sigmaR`. De este modo, el conjunto de referencia condiciona cada prediccion en el momento de la inferencia sin ningun ajuste de los parametros de la red. La salida es un logit no calibrado que se compara con un umbral estimado a partir de controles de las cohortes de origen.

El entrenamiento utiliza episodios de cohorte de origen: en cada episodio se extraen controles de referencia y consultas disjuntas de la misma cohorte de origen. La configuracion por defecto es entropia cruzada binaria con logits, optimizador AdamW con tasa de aprendizaje 0.001 y weight decay 0.0001, 3000 episodios, lotes de consulta de hasta 32 muestras, dimension oculta 128 y dimension de embedding 48. La capacidad de la red se selecciona mediante particiones internas de las cohortes de origen dentro del flujo de validacion anidada. La construccion del umbral por defecto requiere al menos una cohorte de origen con 23 muestras no cancerosas.

La evaluacion del manuscrito empleo 361 muestras de plasma de cuatro cohortes publicadas (Cristiano, Jiang, Snyder y Sun) obtenidas a traves de FinaleDB, con diez semillas y 60 extracciones de referencia por tamano de conjunto de referencia. El paquete incluye el flujo `nested_lopo` de evaluacion emparejada y los scripts de analisis que reproducen cada resultado del manuscrito y su suplemento.

## Capacidades

- Clasificacion binaria de cancer (cancer frente a no cancer) a partir de matrices de conteo de fragmentos de cfDNA de 5 Mb.
- Adaptacion al dominio de la cohorte objetivo en inferencia mediante un pequeno conjunto de muestras no cancerosas de referencia, sin reentrenamiento.
- Condicionamiento por referencia: la prediccion incorpora la media y la desviacion tipica de los embeddings de las referencias objetivo.
- Estimacion de un score continuo (logit) ademas de la decision binaria, lo que permite analisis de ranking (AUC) y de umbral.
- Evaluacion emparejada mediante validacion anidada leave-one-cohort-out (`nested_lopo`), que compara estrategias sobre las mismas muestras de consulta.
- Serializacion y restauracion del estimador entrenado (`save` / `load`).
- Ejecucion en CPU, sin requisitos de GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues; no es un modelo generativo.

## Casos de uso

- Investigacion en deteccion temprana de cancer mediante biopsia liquida: el modelo permite estudiar como se degrada un clasificador de fragmentomica al pasar de una cohorte a otra y cuantificar cuanto se recupera con referencias objetivo.
- Adaptacion de clasificadores existentes a nuevas cohortes clinicas: con un conjunto pequeno de muestras no cancerosas del nuevo centro, cfREF ajusta el punto de operacion sin reentrenar, lo que resulta util cuando no hay canceres etiquetados en la cohorte destino.
- Evaluacion metodologica de estrategias de adaptacion de dominio: el flujo `nested_lopo` permite comparar recalibracion por cuantiles, estandarizacion de momentos y condicionamiento por referencia sobre las mismas consultas, con diez semillas y multiples extracciones.
- Control de falsos positivos en poblaciones con patologia benigna: los resultados del manuscrito muestran especificidad de 0.916 en cirrosis y 0.949 en hepatitis B dentro de la cohorte Jiang, lo que hace al modelo adecuado para estudiar cohortes con enfermedad hepatica benigna como confusor.
- Analisis de sensibilidad al tamano del conjunto de referencia: el software permite barrer tamanos de referencia (por ejemplo, cinco controles) y medir la variabilidad del punto de operacion entre extracciones.
- Reproducibilidad de resultados publicados: los scripts de `analysis/` y las matrices de conteo de 5 Mb permiten reproducir figuras y tablas suplementarias del manuscrito en trabajos de replicacion.
- Docencia y prototipado en bioinformatica: el ejemplo sintetico de `examples/quickstart.py` y la suite de tests permiten integrar el estimador en pipelines de analisis sin datos reales.

## Benchmarks y rendimiento

Los datos disponibles en la model card corresponden a los hallazgos del manuscrito, no a una tabla de benchmarks estandar. Se recogen a continuacion tal como se describen:

| Metrica / escenario | Resultado |
|---|---|
| AUC externo entre cohortes objetivo (regresion logistica con umbral de origen) | 0.690 a 1.000 |
| Especificidad con umbral de origen fijado a 95% de especificidad | 0.333 a 1.000 segun cohorte objetivo |
| Rango interpercentil 10-90 de especificidad por extraccion, Cristiano y Jiang con 5 controles de referencia, cfREF | 0.13 |
| Mismo rango, recalibracion por cuantiles | 0.37 y 0.35 |
| Especificidad de cfREF en controles de cirrosis (cohorte Jiang) | 0.916 |
| Especificidad de cfREF en controles de hepatitis B (cohorte Jiang) | 0.949 |
| AUC de cfREF frente a regresion logistica en muestras adicionales de Jiang | 0.831 frente a 0.653 |
| Validacion en 173 muestras adicionales de FinaleDB | Estabilidad reproducida |
| Validacion en conjunto curado con una muestra naive a tratamiento por participante | Estabilidad reproducida |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es linguistico.

## Requisitos de hardware

- VRAM: no aplica; el estimador se ejecuta en CPU segun la model card.
- GPU: no se requiere ninguna GPU (ni A100, ni H100, ni RTX 4090). No se documenta soporte GPU.
- Cabe en cualquier equipo de consumo: el requisito es Python 3.10 o superior con NumPy, pandas, scikit-learn y PyTorch 2.0 o superior.
- Despliegue: instalacion como paquete Python (`python -m pip install .`) e invocacion directa del estimador `CFREF`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Los scripts de analisis se ejecutan como trabajos independientes de un solo hilo.
- Memoria: el tamano del repositorio es de 0.0 GB; las matrices de conteo y metadatos se distribuyen en el repositorio y en el registro de Zenodo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque de adaptacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cfREF | MLP condicionado por referencia | no disponible (oculta 128, embedding 48) | no aplica | Referencias objetivo en inferencia | MIT | Hugging Face + Zenodo |
| Regresion logistica con umbral de origen | Modelo lineal | no disponible | no aplica | Ninguna (umbral fijo) | incluida en el repositorio | Codigo en `analysis/` |
| Regresion logistica con recalibracion por cuantiles | Modelo lineal | no disponible | no aplica | Recalibracion del umbral con cuantiles objetivo | incluida en el repositorio | Codigo en `analysis/` |
| Regresion logistica con estandarizacion de momentos (score o feature) | Modelo lineal | no disponible | no aplica | Estandarizacion con estadisticos objetivo | incluida en el repositorio | Codigo en `analysis/` |

Las cuatro alternativas se evaluan dentro del mismo marco del manuscrito, sobre las mismas muestras de consulta, lo que constituye la comparativa directa disponible. No se proporcionan comparaciones con otros clasificadores de cfDNA publicados ni con modelos de lenguaje.

## Limitaciones y advertencias

- Implementacion de investigacion: la model card declara explicitamente que cfREF es una implementacion para estudiar la clasificacion de cfDNA entre cohortes, no un producto clinico validado.
- Requiere referencias no cancerosas de la cohorte objetivo en inferencia; sin ellas no puede aplicar el condicionamiento por referencia. Sustituir las referencias objetivo por controles de las cohortes de origen reduce la especificidad en todos los objetivos evaluados.
- El umbral por defecto necesita al menos una cohorte de origen con 23 muestras no cancerosas.
- El rendimiento depende del tipo de controles: en la cohorte Cristiano, con controles de individuos sanos, las estrategias mas simples rankearon mejor las consultas que cfREF.
- La salida es un logit no calibrado; la calibracion del punto de operacion debe validarse en cada nuevo contexto.
- Evaluacion limitada a 361 muestras de plasma de cuatro cohortes publicadas mas 173 muestras adicionales de FinaleDB y un conjunto curado; la generalizacion a otras poblaciones, plataformas de secuenciacion y protocolos no esta establecida.
- No se documentan sesgos demograficos ni analisis de subgrupos en la informacion disponible.
- Riesgo de alucinacion no aplica (modelo no generativo); el riesgo relevante es la clasificacion erronea con consecuencias clinicas si se usa fuera de investigacion.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero la licencia no implica validacion regulatoria ni aptitud clinica.
- No soporta datos de texto, imagen ni audio; la entrada debe respetar el formato de matrices de conteo de fragmentos de 5 Mb y el esquema de features del entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad de usuarios establecida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qiongli0705/cfREF
- Archivo Zenodo de la version 0.2.0: https://doi.org/10.5281/zenodo.24954053
- Manuscrito de referencia: "cfREF: a reference-conditioned neural network for cross-cohort cancer detection using cell-free DNA fragmentomics" (citado en la model card; enlace directo no disponible)
- FinaleDB (origen de las cohortes): mencionado en la model card; enlace directo no disponible
- Scripts de analisis y datos suplementarios: incluidos en el repositorio (`analysis/`) y en el registro de Zenodo (Supplementary Data 1-6)
