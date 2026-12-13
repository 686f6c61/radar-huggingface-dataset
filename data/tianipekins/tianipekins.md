# TianiPekins/TianiPekins

## Resumen

TianiPekins/TianiPekins es un repositorio alojado en Hugging Face bajo la cuenta del investigador Tiani Pekins Ebika, ingeniero de software y estudiante de máster en la Universidad de Buea (Camerún). A pesar del identificador y de la etiqueta de licencia Apache 2.0, el contenido publicado no es una model card de un modelo de lenguaje: es una página de presentación personal del autor, con enlaces a su portfolio, ORCID, GitHub, LinkedIn y a sus proyectos LAB 237 y LocalHands. No se describe ninguna arquitectura, ningún conjunto de pesos ni ningún proceso de entrenamiento.

El autor declara como línea de investigación activa el ajuste fino de modelos de lenguaje pequeños (SLM) para traducción texto-a-SQL en lenguajes africanos de bajos recursos y con alternancia de código, en el marco de una tesis de máster denominada KamtokSQL, codirigida por investigadores de la Universidad de Buea e IBM Research. Sin embargo, el repositorio no contiene artefactos, documentación técnica ni resultados asociados a ese trabajo.

Por tanto, esta ficha no puede documentar un modelo utilizable: no hay pipeline declarado, no hay ficheros de pesos referenciados, no hay especificaciones técnicas y el repositorio registra cero descargas y cero likes en el momento de la consulta. Se recomienda tratar el identificador como un espacio personal y no como un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (declarado en los metadatos; sin evidencia de capacidades) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura. El repositorio no incluye configuración de modelo, tokenizador, ficheros de pesos ni scripts de entrenamiento. La única referencia técnica del texto es la mención genérica a herramientas del ecosistema Hugging Face (transformers, datasets, peft) y a PyTorch como parte del stack del autor, sin que se asocien a ningún artefacto concreto del repositorio.

Tampoco hay datos sobre volumen de entrenamiento, composición del corpus, técnicas de alineación (RLHF, DPO) ni innovaciones de inferencia. La investigación declarada sobre ajuste fino de SLM para texto-a-SQL en lenguajes de bajos recursos es un proyecto académico en curso, no un modelo publicado en este espacio.

## Capacidades

- No se documenta ninguna capacidad de generación de texto, razonamiento, código o matemáticas.
- No hay evidencia de soporte de tool calling ni de function calling.
- No hay evidencia de capacidades de agente o razonamiento multi-paso.
- No hay evidencia de capacidades multilingües más allá de la etiqueta `en` en los metadatos.
- No se declaran modos especiales (thinking, visión, audio) ni etiquetas think.
- El contenido del repositorio es una presentación biográfica del autor, no un artefacto de modelo.

## Casos de uso

- Ninguno. El repositorio no contiene un modelo desplegable, por lo que no es posible aplicar casos de uso de inferencia, generación o análisis.
- A título informativo, el autor describe una línea de investigación sobre texto-a-SQL para lenguajes africanos de bajos recursos que, de materializarse en un modelo publicado, podría orientarse a consultas en lenguaje natural sobre bases de datos en contextos con alternancia de código; no obstante, no hay artefacto que permita evaluar esa aplicación.
- Consulta del perfil profesional del autor: el espacio puede usarse para localizar su portfolio, su ORCID y sus proyectos de investigación, no para ejecutar inferencia.
- Seguimiento de la investigación KamtokSQL: el repositorio no publica datasets ni checkpoints, por lo que no sirve como fuente de resultados.
- Integración en pipelines: descartada, al no existir endpoint ni pesos.
- Evaluación comparativa: descartada, al no existir métricas ni modelo base identificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al no existir pesos ni arquitectura declarada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables, no hay artefacto de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifica una categoría funcional (tamaño, tarea, arquitectura) a la que asociar este repositorio, y no existe artefacto con el que comparar parámetros, contexto, rendimiento o disponibilidad.

## Limitaciones y advertencias

- El repositorio no contiene un modelo: el identificador apunta a una página de presentación personal, no a pesos ni a documentación técnica.
- La licencia apache-2.0 declarada en los metadatos no acredita la disponibilidad de ningún artefacto licenciable; se aplica, en su caso, al contenido del repositorio, que es texto biográfico.
- Cero descargas y cero likes: no hay evidencia de uso, validación por la comunidad ni mantenimiento por parte de terceros.
- El campo de idioma (`en`) no debe interpretarse como una declaración de capacidades lingüísticas del modelo.
- No debe citarse este repositorio como fuente de resultados sobre texto-a-SQL ni sobre modelos para lenguajes africanos: la investigación mencionada es un trabajo de tesis en curso sin publicaciones asociadas en este espacio.
- Riesgo de confusión en índices y catálogos de modelos: herramientas que indexen Hugging Face por etiquetas pueden clasificar erróneamente este repositorio como un modelo Apache 2.0 en inglés.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TianiPekins/TianiPekins
- Portfolio del autor: https://tianipekins.com
- ORCID: https://orcid.org/0009-0007-2550-3797
- LAB 237: https://lab237.org
- GitHub del autor: https://github.com/Tpekins
- LinkedIn: https://cm.linkedin.com/in/tiani-pekins-ebika
- LocalHands: https://localhands.africa
- Organización LAB 237 en Hugging Face: https://huggingface.co/datasets/lab-237
