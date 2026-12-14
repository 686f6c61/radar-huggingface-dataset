# ScienceOne-AI/HiSciBench

## Resumen

HiSciBench no es un modelo de lenguaje, sino un benchmark jerarquico y multidisciplinar disenado para evaluar la inteligencia cientifica de modelos fundacionales, tanto LLM como MLLM. Lo desarrolla ScienceOne-AI en colaboracion con el Institute of Automation de la Chinese Academy of Sciences (CASIA) y la University of the Chinese Academy of Sciences. El problema que aborda es la falta de evaluaciones que reflejen el flujo de trabajo cientifico real, ya que la mayoria de benchmarks existentes miden tareas aisladas y no la progresion completa desde la comprension de conocimiento basico hasta el descubrimiento cientifico.

El benchmark se estructura en cinco niveles cognitivos (L1 a L5) que replican el proceso de investigacion: alfabetizacion cientifica, analisis de literatura, question answering sobre literatura, generacion de revisiones y descubrimiento cientifico. Contiene 8.735 instancias cuidadosamente curadas que cubren seis disciplinas principales (matematicas, fisica, quimica, biologia, geografia y astronomia), con soporte para entradas multimodales (texto, ecuaciones, figuras y tablas) y evaluacion translinguistica.

Su relevancia actual radica en que proporciona un marco de diagnostico integrado y consciente de dependencias entre niveles, lo que permite identificar en que etapa del razonamiento cientifico falla un modelo. El repositorio ocupa 26,1 GB, coherente con el volumen de datos multimodales que contiene, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (benchmark de evaluacion, no modelo de lenguaje) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Evaluacion translinguistica (idiomas concretos no especificados en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; el repositorio contiene datos de evaluacion (26,1 GB) |

## Arquitectura y entrenamiento

Al tratarse de un benchmark y no de un modelo entrenado, no existe arquitectura de red neuronal ni proceso de entrenamiento asociado. La "arquitectura" del recurso es su diseno jerarquico en cinco niveles cognitivos con subniveles: L1 (cuestiones de conocimiento cientifico general), L2.1 (OCR de literatura cientifica con reconstruccion de formulas, tablas y diagramas), L2.2 (traduccion cientifica translinguistica preservando terminologia y simbologia), L3.1 (QA monolingue sobre literatura), L3.2 (QA translinguistico), L4 (generacion de revisiones de literatura) y L5 (descubrimiento cientifico basado en datos).

La innovacion tecnica del benchmark reside en su caracter consciente de dependencias: cada nivel se apoya en las capacidades evaluadas en el anterior, lo que permite diagnosticar si un fallo en descubrimiento cientifico proviene de una deficiencia en comprension lectora, en extraccion multimodal o en conocimiento factual. Incluye tareas de OCR cientifico con reconocimiento de estructuras quimicas y formulas matematicas complejas, asi como evaluacion de alineacion estructural en traduccion tecnica. No se detalla en la informacion disponible el proceso de construccion del dataset ni los criterios de anotacion mas alla de la mencion a instancias "cuidadosamente curadas".

## Capacidades

- Evaluacion de conocimiento cientifico factual y conceptual en matematicas, fisica, quimica, biologia, geografia y astronomia (L1).
- Evaluacion de OCR cientifico multimodal: extraccion de texto, tablas, formulas matematicas, estructuras quimicas y diagramas especializados desde PDFs e imagenes, con preservacion de la integridad estructural (L2.1).
- Evaluacion de traduccion cientifica translinguistica con preservacion de semantica tecnica, precision simbolica y alineacion estructural (L2.2).
- Evaluacion de comprension lectora y razonamiento sobre documentos cientificos multimodales en el idioma original (L3.1).
- Evaluacion de comprension y transferencia translinguistica cuando la consulta y el material fuente estan en idiomas distintos (L3.2).
- Evaluacion de sintesis e innovacion mediante generacion de revisiones de literatura (L4).
- Evaluacion de resolucion de problemas practicos mediante tareas de descubrimiento cientifico basadas en datos (L5).
- Soporte de entradas multimodales: texto, ecuaciones, figuras y tablas.
- Marco de diagnostico con dependencias entre niveles para localizar deficiencias cognitivas.

## Casos de uso

- Seleccion de modelos para pipelines de investigacion cientifica: un equipo puede usar HiSciBench para comparar MLLM candidatos antes de desplegarlos en tareas de extraccion de informacion de articulos cientificos, evaluando especificamente el nivel L2.1 de OCR cientifico con formulas y estructuras quimicas.
- Auditoria de capacidades de lectura de literatura: investigadores que necesitan un modelo capaz de responder preguntas sobre papers multimodales pueden evaluar candidatos en L3.1 y L3.2, incluyendo escenarios donde la consulta y el documento estan en idiomas distintos.
- Validacion de sistemas de traduccion cientifica: el subnivel L2.2 permite medir si un modelo preserva terminologia tecnica y notacion matematica al traducir articulos, algo critico para editoriales cientificas y plataformas de acceso abierto.
- Desarrollo de asistentes de revision bibliografica: el nivel L4 evalua la capacidad de sintetizar multiples fuentes en una revision coherente, util para equipos que construyen herramientas de apoyo a la escritura cientifica.
- Evaluacion de agentes de descubrimiento cientifico: el nivel L5 permite medir si un sistema puede resolver problemas practicos basados en datos, relevante para laboratorios que exploran automatizacion del analisis experimental.
- Benchmarking interno de modelos propios: organizaciones que desarrollan MLLM especializados en dominios cientificos pueden usar la jerarquia L1-L5 para identificar en que etapa de la cadena de razonamiento se concentran sus puntos debiles y orientar el siguiente ciclo de entrenamiento.
- Comparativa entre modelos generalistas y especializados: el diseno multidisciplinar (seis areas) y translinguistico permite evaluar si un modelo especializado en un dominio sacrifica rendimiento en otros o en traduccion tecnica.

## Benchmarks y rendimiento

La model card incluye una seccion de leaderboard de modelos STEM organizada por niveles (L1 a L5), pero los resultados numericos concretos no estan incluidos en la informacion proporcionada. No se dispone de cifras de MMLU, HumanEval, GSM8K ni de las metricas propias del benchmark para presentar en tabla.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- HiSciBench es un conjunto de datos de evaluacion (26,1 GB), no un modelo de inferencia, por lo que no requiere VRAM para pesos de red neuronal.
- El espacio en disco necesario para descargar el repositorio completo es de aproximadamente 26,1 GB.
- El hardware requerido depende del modelo que se evalue con el benchmark, no del benchmark en si.
- Para modelos multimodales evaluados en L2.1 (OCR cientifico de documentos complejos) se recomienda GPU con memoria suficiente para procesar imagenes de alta resolucion, aunque no se especifican requisitos concretos en la informacion disponible.
- Opciones de despliegue del benchmark: no disponible en la informacion proporcionada (no se detalla el framework de evaluacion ni scripts de ejecucion).
- Latencia y throughput: no disponibles, al depender del modelo evaluado.

## Comparativa con modelos similares

| Benchmark | Enfoque | Numero de instancias | Disciplinas | Niveles cognitivos | Multimodal | Translinguistico | Licencia |
|---|---|---|---|---|---|---|---|
| HiSciBench | Jerarquico, flujo cientifico completo | 8.735 | 6 (matematicas, fisica, quimica, biologia, geografia, astronomia) | 5 (L1-L5) | Si | Si | Apache 2.0 |
| Alternativas de benchmark cientifico | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos sobre benchmarks cientificos comparables (por ejemplo, variantes de MMLU cientifico, GPQA o ScienceQA) que permitan una comparativa cuantitativa rigurosa. Se indica "no disponible" para evitar inferencias sin respaldo.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede usarse para generacion de texto, codigo ni ninguna tarea de inferencia directa; su unico proposito es la evaluacion.
- Los resultados del leaderboard no estan incluidos en la informacion disponible, por lo que no es posible verificar el rendimiento de los modelos evaluados sin consultar el repositorio o el paper (arXiv:2512.22899).
- La cobertura linguistica concreta del apartado translinguistico no se especifica; no se puede confirmar que idiomas estan representados ni en que proporcion.
- El benchmark cubre seis disciplinas cientificas; areas como ingenieria, medicina clinica o ciencias sociales no aparecen mencionadas, lo que limita su uso para evaluar modelos orientados a esos dominios.
- El repositorio tiene 26,1 GB, lo que puede suponer una barrera para entornos con almacenamiento limitado.
- No se detallan en la informacion disponible los criterios de anotacion, los acuerdos entre anotadores ni los controles de calidad del dataset, lo que dificulta valorar su fiabilidad inter-anotador.
- Aunque la licencia es Apache 2.0, conviene verificar en el repositorio las condiciones de uso de los documentos cientificos originales subyacentes, que pueden tener licencias propias.
- Al evaluar modelos multimodales con OCR cientifico, los resultados pueden verse afectados por la resolucion y el preprocesado de las imagenes, no solo por la capacidad del modelo.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/ScienceOne-AI/HiSciBench
- Paper en arXiv: https://arxiv.org/abs/2512.22899
- README en ingles: https://huggingface.co/ScienceOne-AI/HiSciBench/blob/main/README.md
- README en chino: https://huggingface.co/ScienceOne-AI/HiSciBench/blob/main/README_zh.md
- Imagen de vision general del benchmark: https://cdn-uploads.huggingface.co/production/uploads/67c8119abb1ec857e1f17fe6/UYf2hmkzeNUOmoeqELVns.png
