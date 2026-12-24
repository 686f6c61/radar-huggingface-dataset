# stanfordnlp/stanza-pro

## Resumen

Stanza-pro es el paquete de modelos lingüísticos de Stanza para occitano antiguo (código de idioma ISO 639-3 `pro`), distribuido por el grupo Stanford NLP en Hugging Face. Stanza es una biblioteca de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, y este repositorio contiene los modelos entrenados específicamente para el occitano antiguo en su versión 1.16.0.

El modelo se publica principalmente como un pipeline de `token-classification` (etiquetado a nivel de token) dentro del ecosistema Stanza, e incluye las piezas necesarias para el procesamiento morfosintáctico del occitano antiguo. El repositorio ocupa aproximadamente 0,4 GB y está disponible bajo licencia Apache 2.0, lo que permite su uso comercial y su integración en proyectos de investigación y producción.

Su relevancia actual radica en que el occitano antiguo es una lengua histórica con recursos NLP escasos; disponer de un modelo Stanza entrenado y empaquetado de forma reproducible (generado automáticamente con `hugging_stanza.py`) facilita el análisis de corpus medievales a investigadores y desarrolladores sin necesidad de entrenar modelos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de redes neuronales de Stanza para tokenizacion, POS, lematizacion, dependencias y NER; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Occitano antiguo (`pro`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de Stanza empaquetados en el repositorio de Hugging Face (tamano del repo: 0,4 GB); el formato exacto de los ficheros no se detalla en la informacion disponible |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna ni sobre los datos de entrenamiento: no especifica si los modelos usan redes neuronales recurrentes, transformers o una combinacion, ni indica el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas como RLHF o DPO. Lo unico que se indica es que el repositorio se preparo automaticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, que empaqueta modelos de Stanza entrenados para el idioma `pro` en la version 1.16.0 (tag `v1.16.0`).

No hay innovaciones tecnicas destacables documentadas en la informacion disponible (no se mencionan decodificacion especulativa, atencion lineal ni tecnicas similares).

## Capacidades

- Tokenizacion de texto en occitano antiguo como paso previo al analisis linguistico.
- Etiquetado a nivel de token (pipeline `token-classification`), que en Stanza cubre tareas como POS tagging, lematizacion y reconocimiento de entidades nombradas, segun el pipeline configurado en el paquete.
- Analisis sintactico de dependencias, segun las capacidades generales de Stanza descritas en la model card ("from raw text to syntactic analysis and entity recognition").
- Procesamiento de texto de lenguas historicas; el idioma declarado es exclusivamente occitano antiguo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta soporte multilingue mas alla del occitano antiguo.

## Casos de uso

- Analisis de corpus medievales en occitano antiguo: aplicar el pipeline de Stanza para tokenizar y anotar morfosintacticamente textos historicos, facilitando la construccion de corpus anotados para investigacion filologica.
- Investigacion en linguistica historica: usar las etiquetas POS y los lemas generados para estudiar la evolucion morfologica y sintactica del occitano antiguo con datos cuantitativos.
- Extraccion de entidades nombradas en documentos historicos: identificar nombres de personas, lugares y organizaciones en textos medievales digitalizados para construir indices y bases de datos prosopograficas.
- Integracion en pipelines de humanidades digitales: incorporar el modelo dentro de flujos de procesamiento de colecciones digitales (por ejemplo, transcripciones de manuscritos) mediante la libreria Stanza.
- Enriquecimiento de archivos y bibliotecas digitales: anadir anotaciones linguisticas automatizadas a ediciones digitales de textos en occitano antiguo para mejorar la busqueda y la navegacion.
- Baseline para modelos de lenguas historicas de bajos recursos: servir como referencia reproducible (version fija 1.16.0) en experimentos de NLP historico y para comparar con modelos propios en occitano antiguo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,4 GB, lo que sugiere un consumo de memoria modesto, pero no se detallan requisitos oficiales.
- GPU recomendadas: no disponible. Stanza puede ejecutarse en CPU o GPU, pero la model card no especifica hardware recomendado.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por el tamano del paquete (0,4 GB) es plausible que quepa en GPUs de consumo modestas, pero no hay datos oficiales.
- Opciones de despliegue: libreria Stanza (Python) y su integracion con los modelos de Hugging Face mediante el flujo de `hugging_stanza.py`. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-pro | Occitano antiguo (`pro`) | No disponible | No disponible | Apache 2.0 | Hugging Face (143 descargas) |
| Otros paquetes Stanza por idioma | Diversos | No disponible | No disponible | Apache 2.0 | Hugging Face y web de Stanza |
| Modelos NLP para lenguas historicas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Cobertura linguistica limitada: el modelo esta entrenado unicamente para occitano antiguo (`pro`); no debe esperarse buen rendimiento en occitano moderno ni en otras lenguas.
- Ausencia de documentacion sobre el entrenamiento: no se detalla el corpus, el numero de tokens ni la metodologia, lo que dificulta evaluar posibles sesgos del modelo y su dominio de aplicacion.
- Riesgo de alucinacion y errores de anotacion: no se han publicado metricas que permitan cuantificar el error en tareas de etiquetado; conviene validar las salidas en corpus especificos.
- Sin datos de benchmarks: no existe evidencia publicada en la informacion disponible sobre el rendimiento en tareas concretas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, siempre que se mantengan los avisos de licencia y atribucion correspondientes.
- Caveat de produccion: el repositorio se genera automaticamente y tiene muy pocas descargas (143); conviene fijar la version (v1.16.0) en entornos de produccion para evitar cambios no controlados.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-pro
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
