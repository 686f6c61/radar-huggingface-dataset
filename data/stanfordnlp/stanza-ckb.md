# stanfordnlp/stanza-ckb

## Resumen

Stanza-ckb es el paquete de modelos lingüísticos de Stanza para el sorani (kurdo central, código ISO `ckb`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, y este repositorio concreto empaqueta los modelos entrenados para una de las lenguas con menos recursos dentro del ecosistema. El modelo se publica bajo licencia Apache 2.0 y se distribuye a través de la librería `stanza` (versión 1.16.0), con un tamaño de repositorio de aproximadamente 0,5 GB.

El problema que resuelve es la ausencia de pipelines de procesamiento del lenguaje natural (NLP) funcionales para el sorani, una lengua indoirania hablada principalmente en el Kurdistán iraquí e Irán, que carece de herramientas maduras en comparación con lenguas de altos recursos. Stanza ofrece un pipeline completo y preentrenado que permite segmentar, etiquetar morfosintácticamente, lematizar, analizar dependencias y reconocer entidades en texto sorani sin necesidad de entrenar modelos desde cero.

La relevancia actual radica en que este tipo de paquetes multimodelo permite a investigadores y desarrolladores incorporar el sorani en aplicaciones multilingües con un coste de integración mínimo, usando la API unificada de Stanza. La información disponible no detalla la arquitectura interna ni el volumen de datos de entrenamiento, por lo que las secciones siguientes indican explícitamente los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline de Stanza con modelos neuronales; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sorani (kurdo central, `ckb`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (paquete de la libreria `stanza`, version 1.16.0) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura de los modelos neuronales subyacentes, el número de parámetros ni la composición del corpus de entrenamiento. Stanza se describe a sí misma como una colección de herramientas de análisis lingüístico que cubre desde el texto en bruto hasta el análisis sintáctico y el reconocimiento de entidades, con modelos de última generación para cada lengua soportada. El paquete incluye los componentes necesarios para el pipeline completo de sorani: tokenización, etiquetado de partes de la oración, lematización, análisis de dependencias y reconocimiento de entidades nombradas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste fino supervisado o preferencias (RLHF/DPO). Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. El repositorio se genera automáticamente mediante el script `hugging_stanza.py` del proyecto `stanfordnlp/huggingface-models`, lo que sugiere una publicación estandarizada de los artefactos de cada versión de Stanza.

## Capacidades

- Tokenización y segmentación de oraciones en texto sorani.
- Etiquetado de partes de la oración (POS tagging) y etiquetado morfosintáctico.
- Lematización de formas superficiales.
- Análisis de dependencias sintácticas (parseo).
- Reconocimiento de entidades nombradas (NER), según la descripción general de Stanza.
- Integración con la API unificada de Stanza para pipelines multilingües.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- Capacidad multilingüe limitada al sorani en este repositorio concreto (el ecosistema Stanza cubre muchas otras lenguas mediante paquetes separados).

## Casos de uso

- Análisis lingüístico de corpus en sorani: investigadores pueden procesar colecciones de texto y obtener anotaciones morfosintácticas y sintácticas para estudios descriptivos o comparativos, aprovechando el pipeline preentrenado sin necesidad de anotar datos propios.
- Construcción de árboles de dependencias para estudios sintácticos: el componente de parseo permite extraer relaciones gramaticales y analizar estructuras oracionales en textos sorani.
- Extracción de entidades nombradas en documentos: útil para tareas de indexación o búsqueda en medios de comunicación y archivos en kurdo central, identificando personas, organizaciones y lugares.
- Preprocesamiento para sistemas de búsqueda y recuperación de información: la tokenización, lematización y etiquetado POS permiten normalizar y enriquecer índices sobre texto sorani.
- Enriquecimiento de aplicaciones multilingües: al integrarse en la API de Stanza, el paquete permite añadir el sorani a pipelines que ya procesan otras lenguas, manteniendo una interfaz común.
- Investigación en lenguas con pocos recursos: sirve como línea base reproducible (versión 1.16.0, licencia permisiva) para comparar con modelos entrenados específicamente para sorani.
- Docencia y prototipado en NLP: la licencia Apache 2.0 y la instalación vía librería facilitan su uso en cursos y pruebas de concepto sobre lenguas iranias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa aproximadamente 0,5 GB en disco, pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. Al tratarse de modelos de análisis lingüístico de tamaño moderado, es probable que funcione en CPU, pero la información proporcionada no lo confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la vía documentada es la librería `stanza` (versión 1.16.0); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-ckb | Sorani (`ckb`) | Pipeline NLP completo (tokenización, POS, lematización, dependencias, NER) | Apache 2.0 | Hugging Face, librería `stanza` |
| Otros paquetes de Stanza por lengua | Diversas lenguas | Pipeline NLP completo | Apache 2.0 | Hugging Face, librería `stanza` |
| Herramientas alternativas para sorani | Sorani | No disponible en la informacion proporcionada | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La información disponible no documenta sesgos conocidos del modelo; al entrenarse sobre corpus lingüísticos, puede reflejar sesgos presentes en las fuentes utilizadas.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí posible en errores de etiquetado, lematización o reconocimiento de entidades, especialmente en dominios alejados de los datos de entrenamiento.
- Cobertura limitada al sorani: no procesa otras variedades del kurdo (kurmanji, sorani frente a otras) ni otras lenguas en este repositorio.
- No se especifican limitaciones de longitud de contexto; los textos muy largos pueden requerir segmentación previa.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los recursos subyacentes empleados en el entrenamiento, que no se detallan.
- El repositorio se genera automáticamente y la model card es mínima; para producción conviene validar el rendimiento en el dominio concreto de aplicación.
- No se documentan garantías de mantenimiento ni hoja de ruta más allá de la versión 1.16.0.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-ckb
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
