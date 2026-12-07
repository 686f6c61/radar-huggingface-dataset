# stanfordnlp/stanza-sl

## Resumen

Stanza-sl es el paquete de modelos de procesamiento del lenguaje natural para esloveno (código ISO `sl`) desarrollado por el Stanford NLP Group dentro del proyecto Stanza. No se trata de un unico modelo generativo, sino de una coleccion de pipelines neuronales especializados en analisis linguistico: tokenizacion, segmentacion de frases, analisis morfologico (POS y rasgos), lematizacion, analisis de dependencias y reconocimiento de entidades nombradas. El repositorio se publica como un artefacto de la libreria `stanza` y se consume a traves de su API Python.

El modelo resuelve el problema del analisis linguistico profundo para esloveno, un idioma eslavo con morfologia rica y orden de palabras flexible, donde los enfoques basados en reglas o en modelos multilingues genericos rinden por debajo de un pipeline entrenado especificamente. La relevancia actual radica en que ofrece anotaciones de calidad investigadora (procedentes de treebanks UD) con una licencia permisiva Apache 2.0, algo poco habitual en recursos linguisticos de alta calidad.

El repositorio ocupa 8,7 GB, lo que refleja que contiene todos los componentes del pipeline (incluido el lexico del lematizador derivado de Sloleks 3.1) y no un unico conjunto de pesos. La ficha se centra en lo que la informacion disponible permite afirmar con rigor; los detalles de arquitectura interna de cada componente no se documentan en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (tokenizacion, POS, lematizacion, dependencias, NER); arquitectura interna por componente no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por frase/oracion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | esloveno (`sl`) |
| Licencia | Apache 2.0 (con datos externos del lematizador bajo CC BY-SA 4.0) |
| Formato de pesos | artefactos de la libreria `stanza` (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza es un toolkit de analisis linguistico que encadena varios modelos neuronales especializados, cada uno entrenado para una tarea concreta sobre corpus anotados (tipicamente Universal Dependencies y corpus de NER). El paquete `stanza-sl` agrupa los modelos correspondientes al esloveno y se invoca mediante la API de Stanza, que descarga y orquesta los componentes segun la tarea solicitada. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

Una particularidad documentada es el uso de datos externos en el lematizador: su diccionario incorpora entradas derivadas del Lexico Morfologico del Esloveno Sloleks 3.1 (CLARIN.SI), cuyas entradas estan bajo licencia CC BY-SA 4.0. La model card enlaza una descripcion de las modificaciones aplicadas en `stanfordnlp.github.io/stanza/combined_models.html#sloleks`. Este detalle es relevante para el cumplimiento de licencias en uso comercial.

## Capacidades

- Tokenizacion y segmentacion de frases en texto esloveno.
- Etiquetado morfologico (POS) y rasgos gramaticales (token-classification).
- Lematizacion, apoyada en un lexico derivado de Sloleks 3.1.
- Analisis de dependencias sintacticas (parseo).
- Reconocimiento de entidades nombradas (NER).
- Procesamiento por oracion, adecuado para anotacion por lotes de corpus.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- Soporte de tool calling / function calling: no disponible (no aplica).
- Capacidades de agente o razonamiento multi-paso: no aplica.
- Multilingue: no; exclusivamente esloveno.

## Casos de uso

- Anotacion linguistica de corpus: uso del pipeline completo para generar treebanks con POS, lemas y dependencias a partir de texto en bruto, aprovechando que Stanza esta disenado para anotacion por lotes.
- Preprocesamiento para busqueda y recuperacion: lematizacion y normalizacion de terminos en esloveno antes de indexar documentos, lo que mejora la coincidencia en buscadores sobre un idioma con alta flexión morfologica.
- Extraccion de entidades en dominios especializados: identificacion de personas, organizaciones y lugares en noticias o informes en esloveno mediante el componente NER.
- Analisis de sentimiento y mineria de opiniones: uso de POS y dependencias como caracteristicas de entrada para clasificadores posteriores en resenas o redes sociales.
- Construccion de recursos lexicograficos: generacion de listas de lemas y formas flexionadas a partir de corpus para diccionarios o correctores ortograficos.
- Investigacion en linguistica computacional: reproduccion de experimentos sobre esloveno con un pipeline estandar y comparable con resultados publicados de Stanza.
- Ensenanza de idiomas asistida: analisis sintactico y morfologico de oraciones para herramientas de aprendizaje del esloveno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall ni F1 para los componentes del pipeline.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del componente invocado y del lote. El paquete completo ocupa 8,7 GB en disco.
- GPU recomendadas: no especificadas en la informacion disponible. Stanza puede ejecutarse en CPU o GPU; para lotes grandes se recomienda una GPU con memoria suficiente para el componente activo.
- Cabe en GPU de consumo: previsiblemente si para los componentes individuales, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: API Python de `stanza`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de pipeline).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanza-sl | Esloveno | Tokenizacion, POS, lemas, dependencias, NER | Apache 2.0 (lematizador con datos CC BY-SA 4.0) | Hugging Face, libreria stanza |
| Stanza para otros idiomas (p. ej. stanza-es, stanza-en) | Cada uno un idioma | Mismo pipeline | Apache 2.0 | Hugging Face, libreria stanza |
| Modelos multilingues de NER/POS genericos | Varios | Principalmente NER/POS | Variable | Variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Cobertura limitada a un unico idioma: esloveno; no procesa otros idiomas.
- No es un modelo generativo: no puede usarse para chat, resumen ni generacion de texto.
- Riesgo de error en texto ruidoso, dominios muy especializados o variedades no representadas en los corpus de entrenamiento; no hay metricas publicadas que acoten este riesgo.
- El lematizador incorpora datos de Sloleks 3.1 bajo CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y comparticion si se redistribuyen derivados; conviene revisar la nota de modificaciones enlazada en la model card antes de un uso comercial.
- El repositorio de 8,7 GB implica costes de descarga y almacenamiento; en entornos con recursos limitados conviene descargar solo los componentes necesarios.
- Sesgos conocidos: no documentados en la informacion disponible.
- No hay garantias de mantenimiento ni hoja de ruta publicada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-sl
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub: https://github.com/stanfordnlp/stanza
- Nota sobre modelos combinados y Sloleks: https://stanfordnlp.github.io/stanza/combined_models.html#sloleks
- Lexico Sloleks 3.1 (CLARIN.SI): http://hdl.handle.net/11356/2080
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Repositorio de preparacion de modelos: https://github.com/stanfordnlp/huggingface-models
