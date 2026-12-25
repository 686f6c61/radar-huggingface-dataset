# turkish-nlp-suite/tr_core_news_md

## Resumen

`tr_core_news_md` es el pipeline medio de spaCy para turco publicado por turkish-nlp-suite (Duygu Altinok) dentro del ecosistema TrSpaCy. No es un modelo generativo: es un conjunto de componentes de procesamiento linguistico (etiquetado POS, morfologia, lematizacion, analisis de dependencias y reconocimiento de entidades nombradas) que se ejecuta sobre CPU y devuelve anotaciones estructuradas para texto en turco. La version del pipeline es la 3.4.2 y requiere spaCy `>=3.4.2,<3.5.0`.

El modelo integra vectores de palabra Floret de 300 dimensiones (50.000 vectores unicos, entrenados sobre el corpus MC4 en turco) para alimentar la cadena de componentes `tok2vec`, `tagger`, `morphologizer`, `trainable_lemmatizer`, `parser` y `ner`. El repositorio ocupa aproximadamente 0,5 GB, acumula mas de 3.600 descargas y se distribuye bajo licencia CC-BY-SA-4.0.

Su relevancia radica en que cubre una combinacion de tareas linguisticas para un idioma de morfologia rica y aglutinante, con resultados publicados de F-score 0,889 en NER y 0,905 de precision UPOS, lo que lo convierte en un modelo de referencia asequible en CPU para pipelines de PLN en turco sin necesidad de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de spaCy (tok2vec + tagger + morphologizer + trainable_lemmatizer + parser + ner) con vectores Floret estaticos |
| Parametros totales | No disponible (modelo basado en spaCy 3.4.2; no se explicita recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento a nivel de documento en spaCy, sin ventana de contexto publicada) |
| Tipos de cuantizacion | No disponible (pesos como pipeline spaCy; no se publican variantes cuantizadas) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | Pipeline de spaCy (`spacy load tr_core_news_md`), modelo de libreria `spacy` |

## Arquitectura y entrenamiento

El pipeline combina un componente `tok2vec` que produce representaciones contextuales de tokens con cinco cabezales entrenados de forma supervisada: `tagger` (etiquetas XPOS especificas del esquema turco de Universal Dependencies), `morphologizer` (rasgos morfologicos UFeats y UPOS), `trainable_lemmatizer`, `parser` (dependencias sintacticas) y `ner` (entidades nombradas). El esquema de etiquetas es amplio: la model card declara 1.572 etiquetas repartidas entre los cuatro componentes de prediccion, lo que refleja la complejidad morfologica del turco.

Las fuentes de entrenamiento declaradas son cuatro: Universal Dependencies Turkish BOUN (sintaxis y etiquetas gramaticales), el Turkish Wiki NER dataset de Duygu Altinok, PANX/WikiANN (para NER) y los vectores Floret medios de turco entrenados sobre el corpus MC4 (50.000 vectores de 300 dimensiones). No se indica en la informacion disponible el numero de tokens totales, ni si hubo etapas de RLHF o DPO (no esperables en un modelo discriminativo de este tipo).

## Capacidades

- Reconocimiento de entidades nombradas (NER) en turco con F-score 0,889.
- Etiquetado gramatical POS con precision UPOS 0,905 y XPOS 0,914.
- Analisis morfologico con precision UFeats de 0,889.
- Lematizacion con precision 0,817.
- Analisis de dependencias sintacticas con UAS 0,728 y LAS 0,636.
- Segmentacion de oraciones con F-score 0,835.
- Procesamiento sobre CPU, adecuado para cargas de trabajo de la libreria spaCy.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de anotacion lingüistica, no un LLM.
- Solo idioma turco.

## Casos de uso

- Extraccion de entidades en noticias turcas: el componente `ner` permite identificar personas, organizaciones y lugares en articulos para sistemas de indexacion tematica o alertas de monitorizacion.
- Analisis de opinion y clasificacion posterior: disponer de POS, lemas y dependencias permite derivar atributos de caracteristicas o construir pipelines de analisis de sentimiento basados en lematizacion y estructura sintactica.
- Busqueda semantica y normalizacion de texto: la lematizacion y el tagging permiten reducir variantes morfologicas del turco antes de la indexacion en un motor de busqueda.
- Extraccion de informacion de documentos legales o administrativos: la combinacion de parser y NER sirve para localizar partes involucradas y relaciones sintacticas en contratos o resoluciones.
- Construccion de corpus anotados: como pipeline de pre-anotacion para datasets UD en turco, aprovechando su salida compatible con el esquema de Universal Dependencies.
- Preprocesado para modelos downstream: sus etiquetas POS, morfologia y lemas pueden servir de features de entrada para clasificadores o modelos de resumen sobre turco.
- Analisis gramatical en herramientas educativas: la salida del parser y del morphologizer puede alimentar aplicaciones de ensenanza de turco que muestren funciones sintacticas.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card, `verified: false`):

| Tarea | Metrica | Valor |
|---|---|---|
| NER | Precision | 0,8890 |
| NER | Recall | 0,8897 |
| NER | F1 | 0,8894 |
| TAG (XPOS) | Accuracy | 0,9142 |
| POS (UPOS) | Accuracy | 0,9052 |
| MORPH (UFeats) | Accuracy | 0,8893 |
| LEMMA | Accuracy | 0,8172 |
| Dependencias | UAS | 0,7275 |
| Dependencias | LAS | 0,6355 |
| SENT | Sentences F-score | 0,8349 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos para las mismas metricas.

## Requisitos de hardware

- Inferencia en CPU: disenado para ejecutarse en CPU; el tamano del repositorio es de aproximadamente 0,5 GB.
- VRAM estimada: no aplica; el modelo no requiere GPU para uso estandar con spaCy.
- GPU recomendadas: no disponible; cualquier GPU que soporte la version de spaCy puede ejecutar el pipeline, pero no se han publicado requisitos especificos.
- Cabe en GPU consumer: si, aunque no es necesario.
- Opciones de despliegue: carga directa mediante `spacy` con la URL `turkish-nlp-suite/tr_core_news_md`, o instalacion del paquete compatible con spaCy `>=3.4.2,<3.5.0`. No se reporta soporte para vLLM, llama.cpp, Ollama o TGI (no son aplicables a un pipeline discriminativo de spaCy).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye resultados ni fichas de modelos comparables de spaCy para turco (por ejemplo variantes `sm` o `lg` del mismo autor).

## Limitaciones y advertencias

- Solo procesa turco; no es multilingue.
- El modelo realiza predicciones linguisticas y no genera texto, por lo que no es adecuado para tareas de conversacion, agentes ni razonamiento.
- Los resultados de benchmarks son declarados por el autor con `verified: false`; la calidad real en dominio propio debe medirse en el corpus objetivo.
- El rendimiento en analisis de dependencias (LAS 0,636) es notablemente inferior al de POS y NER, por lo que el parser puede ser insuficiente en tareas de extraccion de relaciones simbolicas.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir obras derivadas bajo la misma licencia, lo que puede condicionar el uso comercial en productos que incorporen el modelo.
- Requiere una version concreta de spaCy (`>=3.4.2,<3.5.0`); otros entornos pueden no cargar el pipeline sin ajustes.
- No se especifica cobertura de dialectos ni de texto no formal (redes sociales), y los datos de entrenamiento incluyen principalmente UD, Wikipedia y PANX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkish-nlp-suite/tr_core_news_md
- Repositorio de modelos turcos de spaCy (autor): https://github.com/turkish-nlp-suite/turkish-spacy-models
- Universal Dependencies Turkish BOUN: https://github.com/UniversalDependencies/UD_Turkish-BOUN
- Turkish Wiki NER Dataset: https://github.com/turkish-nlp-suite/NER-datasets/tree/main/Turkish-Wiki-NER-Dataset
- PANX/WikiANN: http://hlt.sztaki.hu/resources/hunnerwiki.html
- Vectores Floret medios de turco: https://huggingface.co/turkish-nlp-suite/tr_vectors_web_md
