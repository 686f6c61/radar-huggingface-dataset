# stanfordnlp/stanza-frm

## Resumen

Stanza-frm es el paquete de modelos de análisis lingüístico de Stanza para francés medio (código ISO 639-3 `frm`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas de procesamiento del lenguaje natural que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades, con modelos entrenados específicamente para cada idioma.

Este repositorio concreto corresponde a la versión 1.16.0 de Stanza y contiene los modelos necesarios para procesar texto en francés medio mediante la librería Stanza. El pipeline declarado es `token-classification`, lo que indica que el componente principal es un etiquetador de secuencias (probablemente para POS tagging y/o NER), aunque el repositorio completo de Stanza para un idioma suele incluir también tokenizador, lematizador y parser de dependencias.

Es relevante para proyectos de humanidades digitales, filología románica y procesamiento de corpus históricos, donde el francés medio requiere modelos específicos que no están cubiertos por los pipelines estándar de francés moderno. El tamaño del repositorio es de 0,5 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de etiquetado de secuencias (token-classification); arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frm (francés medio) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de Stanza (formato propio de la librería); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su clasificación como `token-classification` dentro del ecosistema Stanza. Stanza utiliza tradicionalmente redes neuronales recurrentes o basadas en transformers para sus componentes de tokenización, POS tagging, lematización, parsing de dependencias y NER, pero la model card no especifica qué arquitectura concreta emplea este paquete para francés medio.

Tampoco se proporcionan datos sobre el corpus de entrenamiento, el número de tokens utilizados, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card indica únicamente que el modelo fue preparado automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y que corresponde a la versión 1.16.0 de Stanza.

## Capacidades

- Análisis lingüístico de texto en francés medio (frm) mediante el pipeline de Stanza.
- Etiquetado de secuencias (token-classification), que en Stanza cubre típicamente POS tagging y reconocimiento de entidades nombradas.
- Integración con la librería Stanza para pipelines completos de procesamiento lingüístico (tokenización, lematización, análisis sintáctico), siempre que el repositorio incluya los componentes correspondientes.
- Procesamiento de corpus históricos en francés medio.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Filología y humanidades digitales: análisis morfosintáctico de corpus de francés medio para estudios diacrónicos, etiquetando categorías gramaticales en textos históricos que los modelos de francés moderno no cubren adecuadamente.
- Edición digital de textos medievales: tokenización y anotación automática de manuscritos transcritos para facilitar búsquedas y análisis posteriores en proyectos de edición crítica.
- Construcción de corpus anotados: generación de anotaciones preliminares de POS y entidades que luego se revisan manualmente, acelerando la creación de recursos lingüísticos para francés medio.
- Investigación en lingüística histórica: extracción de patrones gramaticales y evolución de construcciones a lo largo del tiempo mediante el etiquetado sistemático de grandes volúmenes de texto.
- Integración en pipelines de NLP para lenguas históricas: uso como componente dentro de flujos más amplios de procesamiento de texto antiguo, combinado con otros modelos de Stanza para idiomas relacionados.
- Docencia universitaria: apoyo en asignaturas de historia de la lengua o lingüística computacional para demostrar técnicas de análisis automático sobre textos en francés medio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,5 GB en disco, lo que sugiere que la inferencia en CPU es viable para modelos de este tipo.
- GPU recomendadas: no se especifican; al tratarse de un modelo de token-classification de tamaño moderado, debería ejecutarse sin problemas en CPU y en GPUs consumer.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio (0,5 GB), aunque no se confirma en la información disponible.
- Opciones de despliegue: librería Stanza (Python); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanza-frm (este modelo) | frm (francés medio) | token-classification | Apache 2.0 | Hugging Face, librería Stanza |
| stanza-fro | fro (francés antiguo) | token-classification | Apache 2.0 | Hugging Face, librería Stanza |
| stanza-fr | fr (francés moderno) | token-classification y pipeline completo | Apache 2.0 | Hugging Face, librería Stanza |

La comparativa se limita a otros paquetes de la misma familia Stanza, ya que no se dispone de información sobre modelos alternativos específicos para francés medio en la documentación proporcionada. Los tres comparten licencia y mecanismo de distribución; la diferencia principal es el idioma objetivo.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en francés medio (frm); no debe esperarse buen rendimiento en francés moderno ni en otras lenguas.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación cualitativa del rendimiento.
- La model card no documenta el corpus de entrenamiento ni su composición, lo que dificulta evaluar la cobertura dialectal y temporal del francés medio representado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los datos de entrenamiento subyacentes, no detalladas.
- Al ser un modelo de token-classification, no genera texto ni mantiene conversaciones; su uso está restringido a tareas de anotación lingüística.
- La información sobre arquitectura y parámetros es escasa, lo que limita la reproducibilidad y el análisis técnico en profundidad.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-frm
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
