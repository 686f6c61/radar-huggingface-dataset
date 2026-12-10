# stanfordnlp/stanza-cu

## Resumen

Stanza-cu es el paquete de modelos linguisticos de Stanza para el antiguo eslavo eclesiastico (codigo ISO 639-3 `cu`), desarrollado por el Stanford NLP Group. Stanza es una coleccion de herramientas de analisis linguistico que cubre desde la tokenizacion hasta el analisis sintactico y el reconocimiento de entidades, y este repositorio contiene los pesos concretos para ese idioma, no un modelo generativo de lenguaje.

El modelo se distribuye a traves de la libreria Stanza y su pipeline de `token-classification`, e incluye los componentes necesarios para el procesamiento linguistico completo del antiguo eslavo eclesiastico: segmentacion de frases y palabras, lematizacion, etiquetado morfosintactico (POS y rasgos morfologicos), analisis de dependencias y reconocimiento de entidades nombradas. Esta pensado para investigadores de linguistica historica y eslava que necesitan anotar corpus de esta lengua liturgica.

La relevancia de este paquete radica en su especializacion: el antiguo eslavo eclesiastico es una lengua historica con escasos recursos computacionales, y Stanza ofrece un pipeline entrenado especificamente para ella con licencia Apache 2.0, lo que facilita su uso en investigacion y en proyectos de humanidades digitales. El repositorio ocupa 2,5 GB y corresponde a la version 1.16.0 del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (tokenizacion, etiquetado y parsing); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Antiguo eslavo eclesiastico (`cu`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de Stanza (repositorio de 2,5 GB); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de los componentes. Stanza es un toolkit que combina redes neuronales para las distintas tareas del pipeline linguistico (tokenizacion, lematizacion, etiquetado POS, analisis de dependencias y NER), y este repositorio contiene los modelos entrenados para el antiguo eslavo eclesiastico dentro de ese marco. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

El repositorio se genera de forma automatica mediante el script `hugging_stanza.py` del proyecto `stanfordnlp/huggingface-models`, y esta etiquetado como version 1.16.0 (tag `v1.16.0`). No se documentan innovaciones tecnicas especificas para este paquete linguistico.

## Capacidades

- Tokenizacion y segmentacion de frases en antiguo eslavo eclesiastico.
- Lematizacion de formas historicas.
- Etiquetado morfosintactico (POS y rasgos morfologicos).
- Analisis de dependencias sintacticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto crudo de extremo a extremo mediante el pipeline de Stanza.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Anotacion linguistica de corpus historicos: el pipeline permite procesar textos liturgicos en antiguo eslavo eclesiastico y obtener lemas, categorias gramaticales y arboles de dependencias para su analisis.
- Investigacion en linguistica eslava historica: los investigadores pueden usar el etiquetado POS y el parsing para estudiar la evolucion morfosintactica de la lengua.
- Humanidades digitales: integracion en proyectos de digitalizacion y enriquecimiento de manuscritos y ediciones criticas con anotacion automatica.
- Construccion de treebanks y recursos anotados: el modelo sirve como preanotador para acelerar la creacion de corpus con revision humana.
- Busqueda y recuperacion de informacion en textos antiguos: la lematizacion facilita la indexacion y busqueda por formas base en colecciones de textos eslavos.
- Docencia universitaria de filologia eslava: permite a estudiantes analizar morfologia y sintaxis de textos con asistencia automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 2,5 GB, pero no se detalla el consumo en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: la libreria Stanza (Python) es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-cu | Antiguo eslavo eclesiastico (`cu`) | Pipeline linguistico (token-classification) | Apache 2.0 | Hugging Face |
| Otros paquetes de Stanza por idioma | Multiples idiomas | Pipeline linguistico | Apache 2.0 | Hugging Face |
| Modelos de linguistica historica alternativos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de analisis linguistico, no un modelo generativo: no debe emplearse para generacion de texto, dialogo ni razonamiento general.
- Los sesgos y la calidad dependen del corpus de entrenamiento, que no se documenta en la model card.
- Riesgo de errores en la anotacion de formas historicas poco representadas o de ortografia variable.
- Cobertura limitada a un unico idioma (`cu`); no es multilingue.
- No se especifican limitaciones de longitud de contexto ni de tamano de entrada.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar la procedencia y calidad de las anotaciones para produccion.
- El repositorio se actualiza de forma automatica; conviene fijar la version (v1.16.0) para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-cu
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de generacion de modelos: https://github.com/stanfordnlp/huggingface-models
