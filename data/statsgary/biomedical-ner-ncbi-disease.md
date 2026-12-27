# StatsGary/biomedical-ner-ncbi-disease

## Resumen

biomedical-ner-ncbi-disease es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de nombres de enfermedades en texto biomedico en ingles. Lo publica StatsGary como tutorial de la serie hug-and-tune (cuaderno 12) y se obtiene mediante ajuste fino completo de microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext sobre el corpus publico NCBI disease en formato CoNLL.

El modelo resuelve una tarea concreta: etiquetar a nivel de palabra con esquema BIO (B-Disease, I-Disease, O) los nombres de enfermedades que aparecen en resumenes de investigacion. Con 108,89 millones de parametros y arquitectura BERT base, alcanza un F1 estricto de 0,886 (IC del 95 %: 0,868-0,903) en el conjunto de test del corpus, por encima de una linea base de diccionario (F1 0,589) y de un ModernBERT ajustado con la misma receta (F1 0,859).

Es relevante como referencia reproducible y ligera para tareas de extraccion de informacion biomedica, y como ejemplo metodologico de evaluacion rigurosa (intervalos de confianza por bootstrap, analisis de entidades vistas frente a no vistas y desglose de tipos de error). No es un modelo clinico: el propio autor advierte que no debe usarse para decisiones sobre pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer) |
| Parametros totales | 108.893.955 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por el modelo base BiomedBERT-base; el valor exacto no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Arquitectura encoder transformer tipo BERT base, heredada sin modificaciones estructurales de microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext (modelo preentrenado sobre texto biomedico: resumenes y texto completo de PubMed). La cabeza de clasificacion es de etiquetado de tokens con tres clases (B-Disease, I-Disease, O) y etiquetado por secuencia BIO a nivel de palabra.

Datos de entrenamiento: corpus NCBI disease en version CoNLL, con 5432 frases de entrenamiento y 923 de validacion segun la particion por resumenes de los autores originales (todas las frases de un resumen permanecen en el mismo split). Receta: ajuste fino completo durante 4 epocas, tamano de lote 16, tasa de aprendizaje 5e-05 con calentamiento del 10 % y decaimiento lineal, weight decay 0,01, precision fp16, conservando la epoca con mejor F1 de validacion. Las etiquetas se asignan al primer wordpiece de cada palabra y el resto de piezas se excluye de la perdida. El F1 de validacion por epoca con BiomedBERT fue [0,8379, 0,8636, 0,8656, 0,8689]; con ModernBERT, [0,8015, 0,8307, 0,8253, 0,845]. Ambos modelos se entrenaron en 5 minutos sobre una unica GPU T4. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento de entidades nombradas del tipo enfermedad en ingles biomedico, con etiquetas BIO (B-Disease, I-Disease, O).
- Extraccion a nivel de palabra y agregacion de entidades en el pipeline de transformers (aggregation_strategy="simple").
- Generacion de texto, razonamiento, codigo o matematicas: no soportado (modelo exclusivamente de etiquetado de tokens).
- Soporte de tool calling / function calling: no soportado.
- Soporte de agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: no; solo ingles.
- Capacidad especial: ninguna adicional (sin modo thinking, sin vision ni audio).

## Casos de uso

- Extraccion de menciones de enfermedades en corpus de literatura cientifica: el modelo procesa resumenes de PubMed y devuelve las menciones etiquetadas, util para construir indices de articulos por patologia.
- Anotacion asistida de conjuntos de datos biomedicos: sirve como preetiquetador de bajo coste (F1 0,886 en test) que un revisor humano corrige, reduciendo el trabajo manual en tareas de creacion de corpus.
- Preprocesamiento para normalizacion de conceptos: aunque el modelo no enlaza a identificadores, las menciones extraidas se pueden pasar a un paso posterior de entity linking hacia MeSH o UMLS.
- Filtrado y clasificacion de documentos: detectar si un resumen menciona enfermedades y cuales, para enrutar articulos en pipelines de revision sistematica o vigilancia bibliografica.
- Investigacion sobre metodologia NER: la documentacion detallada de particiones, intervalos de confianza y tipos de error permite usarlo como referencia reproducible en experimentos comparativos con otros encoders (BiomedBERT frente a ModernBERT).
- Evaluacion y docencia en NLP biomedico: incluido en la serie hug-and-tune como tutorial, sirve como caso practico de ajuste fino secuencial de tareas y evaluacion estricta.
- Extraccion de senales en repositorios de texto cientifico interno: sobre articulos con vocabulario de resumen biomedico, y trazando el rendimiento con datos propios antes de produccion, dado que el dominio de entrenamiento son solo resumenes de investigacion.

## Benchmarks y rendimiento

Resultados del autor en el conjunto de test (940 frases, 960 menciones de enfermedad), con coincidencia estricta de entidad y intervalos de confianza del 95 % por bootstrap sobre frases:

| Sistema | Precision | Recall | F1 (IC 95 %) | F1 parcial | Precision de palabra |
|---|---|---|---|---|---|
| Nunca enfermedad | 0,000 | 0,000 | 0,000 (0,000 a 0,000) | 0,000 | 0,916 |
| Busqueda en diccionario | 0,561 | 0,621 | 0,589 (0,559 a 0,619) | 0,695 | 0,948 |
| ModernBERT ajustado | 0,853 | 0,865 | 0,859 (0,836 a 0,880) | 0,947 | 0,985 |
| BiomedBERT ajustado (este modelo) | 0,866 | 0,907 | 0,886 (0,868 a 0,903) | 0,961 | 0,987 |

Comparaciones estadisticas publicadas: BiomedBERT frente a ModernBERT (misma receta), F1 superior en +0,027 (IC 95 %: +0,010 a +0,046); frente al diccionario, F1 superior en +0,297 (IC 95 %: +0,267 a +0,329). La seleccion del modelo se hizo por F1 de validacion (0,869 frente a 0,845), sin usar el conjunto de test.

Recall por tipo de mencion (598 de las 960 menciones de test, el 62 %, coinciden textualmente con un nombre anotado en entrenamiento):

| Sistema | Recall, nombres vistos | Recall, nombres no vistos |
|---|---|---|
| Busqueda en diccionario | 0,997 | 0,000 |
| ModernBERT ajustado | 0,935 | 0,749 |
| BiomedBERT ajustado (este modelo) | 0,957 | 0,826 |

Tipos de error en test (exactas, error de frontera, omitidas, falsas alarmas):

| Sistema | Exactas | Error de frontera | Omitidas | Falsas alarmas |
|---|---|---|---|---|
| Busqueda en diccionario | 596 | 99 | 265 | 353 |
| ModernBERT ajustado | 830 | 78 | 52 | 51 |
| BiomedBERT ajustado (este modelo) | 871 | 68 | 21 | 56 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB en fp32 para los 108,89 millones de parametros (mas overhead de activaciones y tokenizador); en fp16 aproximadamente 0,25 GB. Con lotes grandes o secuencias largas, la demanda de memoria de activaciones crece proporcionalmente.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo base se ajusto en una unica T4, por lo que una T4, L4, A10, A100, H100 o cualquier GPU de consumo reciente son suficientes y sobradas.
- GPU de consumo: si cabe en practicamente todas las GPU de consumo actuales (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers pipeline (token-classification); tambien formatos exportados compatibles con el ecosistema transformers (por ejemplo ONNX) aunque no se documentan en la ficha; endpoints compatibles segun los tags del Hub. No se mencionan pesos GGUF ni despliegue con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El dato de entrenamiento (5 minutos en T4 para 4 epocas sobre el corpus completo) no equivale a una medida de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (test NCBI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StatsGary/biomedical-ner-ncbi-disease (BiomedBERT ajustado) | 108,89 M | no disponible | 0,886 (0,868-0,903) | MIT | Hugging Face, 0 descargas al momento de la consulta |
| ModernBERT ajustado (misma receta, autor) | no disponible | no disponible | 0,859 (0,836-0,880) | no disponible | line base comparativa del mismo estudio; no se indica el ID en el Hub |
| Busqueda en diccionario (linea base) | no aplica | no aplica | 0,589 (0,559-0,619) | no disponible | linea base del mismo estudio |
| microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext | 110 M (aprox., modelo base) | no disponible | no aplica (no ajustado para NER) | MIT | Hugging Face |

## Limitaciones y advertencias

- Un unico tipo de entidad: solo detecta nombres de enfermedades; no drogas, genes, sintomas ni anatomia.
- Dominio restringido: entrenado sobre resumenes de investigacion; en notas clinicas, foros de pacientes o redes sociales el rendimiento es desconocido y probablemente inferior.
- Sin enlace de conceptos: no indica a que enfermedad concreta se refiere una mencion (por ejemplo, un identificador MeSH).
- Convenciones de anotacion: las fronteras siguen las guias del NCBI (por ejemplo, si "hereditary" forma parte del nombre); otros corpus dibujan las fronteras de otra forma, lo que se manifiesta como errores de frontera (68 en test).
- La precision de palabra es enganosa como metrica: el 92 % de las palabras no forma parte de un nombre de enfermedad, de modo que el F1 estricto y el F1 parcial son las metricas relevantes.
- Advertencia explicita del autor: es una herramienta de investigacion, no clinica; no diagnostica y no debe usarse para decisiones sobre pacientes.
- El modelo se evaluo con texto dividido en palabras con puntuacion como palabras separadas; el pipeline procesa texto crudo y los resultados pueden diferir ligeramente de la evaluacion a nivel de palabra.
- Sesgos de idioma y dominio: solo ingles y registros de resumen cientifico.
- Licencia MIT mantenida desde el modelo base: permite uso comercial con atribucion y conservacion del aviso; no obstante, el uso en produccion sanitaria queda descartado por la advertencia del autor.
- Menciones de nombres no vistos en entrenamiento: el recall baja a 0,826 frente a 0,957 en nombres vistos (datos del test), lo que anticipa una caida en entidades raras o nuevas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa ni mantenimiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/biomedical-ner-ncbi-disease
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Corpus NCBI disease: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3951655/
- Repositorio hug-and-tune: https://github.com/StatsGary/hug-and-tune
