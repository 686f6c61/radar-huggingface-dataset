# Physics-LLM/grobid-0.9.1-wapiti-mirror

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un espejo no oficial de cuatro modelos CRF (conditional random fields) empleados por GROBID, la herramienta de extraccion y estructuraccion de documentos cientificos en PDF. Los ficheros se copian sin modificar desde la etiqueta de release `0.9.1` del repositorio oficial de GROBID y solo cambian de nombre. El autor del repositorio no los ha entrenado ni alterado.

La relevancia es operativa: permite que la aplicacion PHYStruct descargue todos sus modelos desde un unico punto, evitando depender de rutas dispersas dentro del arbol de GROBID. No es una release oficial ni cuenta con el respaldo del proyecto GROBID.

Tecnicamente son modelos Wapiti de tipo CRF, no transformers: no tienen parametros neuronales, ni contexto en tokens, ni pesos en safetensors. Cada fichero resuelve una tarea concreta de segmentacion o etiquetado sobre texto cientifico (zonas del documento, referencias, campos bibliograficos y nombres de autores).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRF (conditional random field) sobre Wapiti |
| Parametros totales | no disponible (no es un modelo neuronal; el tamano depende de las features del CRF) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud de las secuencias de features por documento) |
| Tipos de cuantizacion | no aplica (no hay pesos neuronales que cuantizar) |
| Idiomas soportados | no disponible en la informacion proporcionada (GROBID se usa principalmente con literatura cientifica en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ficheros `.wapiti` (modelos Wapiti), no safetensors ni GGUF |

## Arquitectura y entrenamiento

Los cuatro ficheros son modelos CRF entrenados con Wapiti, el toolkit de CRF que GROBID utiliza para sus tareas de extraccion. No hay transformer, ni atencion, ni capas densas en el sentido habitual: el modelo aprende pesos de features sobre secuencias de tokens y decodifica con algoritmos tipo Viterbi. Las tareas cubiertas son la segmentacion del documento en zonas (`segmentation.wapiti`), el corte de la lista de referencias en referencias individuales (`reference_segmenter.wapiti`), el etiquetado de campos de una referencia (`citation.wapiti`) y la separacion de una lista de autores en nombres (`name_citation.wapiti`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo ajuste posterior. El autor indica que los modelos se copiaron sin cambios desde GROBID `0.9.1`; por tanto, el entrenamiento es el original del proyecto GROBID. GROBID declara que sus datos anotados estan bajo CC-BY 4.0, pero no especifica una licencia separada para los modelos entrenados, que forman parte de su repositorio.

## Capacidades

- Segmentacion de documentos cientificos en PDF en zonas estructurales (cabecera, cuerpo, referencias, etc.).
- Segmentacion de listas de referencias bibliograficas en referencias individuales.
- Etiquetado de campos dentro de una referencia (autores, titulo, revista, ano, etc.).
- Separacion de listas de autores en nombres individuales.
- Integracion en pipelines de extraccion de metadatos cientificos mediante GROBID.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No dispone de modo thinking ni capacidades multimodales.
- El soporte multilingue no esta documentado en la informacion disponible.

## Casos de uso

- Extraccion de metadatos bibliograficos en repositorios academicos: se ejecuta GROBID con estos CRF para obtener titulo, autores, revista y ano de cada PDF, lo que permite indexar publicaciones de forma automatica.
- Construccion de bases de datos de citas: el modelo `citation.wapiti` etiqueta los campos de cada referencia y facilita el enlace entre articulos y sus fuentes.
- Normalizacion de autorias: `name_citation.wapiti` separa listas de autores en nombres individuales, util para deduplicar autores en sistemas de gestion bibliografica.
- Segmentacion previa en pipelines de mineria de texto: `segmentation.wapiti` divide el documento en zonas antes de aplicar otros extractores o modelos de NLP.
- Despliegue autocontenido en aplicaciones como PHYStruct: al reunir los cuatro ficheros en un solo repositorio, se simplifica la descarga y el versionado de dependencias en entornos sin acceso al arbol completo de GROBID.
- Procesamiento por lotes de literatura cientifica: al ser modelos CRF ligeros, pueden ejecutarse en CPU sobre grandes volumenes de PDF sin necesidad de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; son modelos CRF que se ejecutan en CPU.
- GPU recomendadas: no aplica; no requieren aceleracion por GPU.
- Caben en cualquier equipo convencional, incluidos portatiles de gama baja.
- Despliegue: a traves de GROBID (Java) y su runtime Wapiti; no son compatibles con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del tamano del documento y del hardware de CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| GROBID 0.9.1 Wapiti (este repositorio) | CRF (Wapiti) | Extraccion de metadatos cientificos | Apache 2.0 | Espejo no oficial en Hugging Face |
| GROBID oficial (release 0.9.1) | CRF (Wapiti) | Extraccion de metadatos cientificos | Apache 2.0 | Repositorio oficial en GitHub |
| Modelos tipo transformer para extraccion de entidades cientificas | Transformer | NER y extraccion de campos | variable | Hugging Face, varios autores |

La comparacion con modelos neuronales no es directa: los CRF de GROBID no compiten en generacion ni en razonamiento, sino en tareas acotadas de etiquetado secuencial con bajo coste computacional. Frente a la release oficial de GROBID, este repositorio solo difiere en los nombres de fichero y en la ubicacion.

## Limitaciones y advertencias

- No es una release oficial de GROBID ni cuenta con su respaldo; el autor lo indica explicitamente.
- Los ficheros se copian sin modificar, pero el mantenimiento y la actualizacion dependen del autor del espejo, no del proyecto original.
- No es un modelo de lenguaje: no genera texto ni responde a prompts.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica en la documentacion disponible.
- La licencia Apache 2.0 cubre el codigo y los ficheros de GROBID, pero GROBID no declara una licencia separada para los modelos entrenados; conviene revisar los terminos del proyecto original antes de un uso comercial.
- Al ser modelos CRF, su rendimiento depende de la calidad del texto extraido del PDF; PDFs mal formados o escaneados pueden degradar los resultados.
- No se deben usar como sustituto de un LLM para tareas de comprension o generacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Physics-LLM/grobid-0.9.1-wapiti-mirror
- GROBID (repositorio oficial): https://github.com/grobidOrg/grobid
- GROBID (web del proyecto): https://grobid.readthedocs.io/
