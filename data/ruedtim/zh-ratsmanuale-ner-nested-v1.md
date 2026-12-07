# ruedtim/zh-ratsmanuale-ner-nested-v1

## Resumen

zh-ratsmanuale-ner-nested-v1 es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de lugares anidados dentro de personas y organizaciones en documentos historicos. Lo desarrolla Tim Rudiger para el Staatsarchiv des Kantons Zurich (Archivo Estatal del Canton de Zurich) y constituye la segunda etapa de una arquitectura en cascada que complementa a ruedtim/zh-ratsmanuale-ner-v1. Su proposito es resolver un fenomeno linguistico frecuente en los Ratsmanuale zuriqueses de los siglos XVI-XVIII: menciones como "Undervogt Maagen zu Oberglatt", donde un toponimo aparece embebido dentro de la mencion de una persona.

El modelo se construye sobre un encoder BERT (hmBERT, dbmdz/bert-base-historic-multilingual-cased) afinado mediante un LM intermedio (ruedtim/zh-ratsmanuale-lm-v1) y posteriormente especializado en clasificacion de tokens. Cuenta con 110.032.135 parametros y se distribuye en formato safetensors con licencia MIT, lo que facilita su reutilizacion en proyectos de humanidades digitales.

La relevancia actual del modelo radica en que aborda un caso que los esquemas NER planos no capturan: aproximadamente el 9 % de los spans de entidad del corpus presentan anidamiento, y el 96 % de ellos corresponden a lugares dentro de personas u organizaciones. Alcanza un F1 estricto de 0,797 sobre los lugares anidados del conjunto de test, frente al 0,713 obtenido por la primera etapa en modo end-to-end.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base_model: ruedtim/zh-ratsmanuale-lm-v1, derivado de dbmdz/bert-base-historic-multilingual-cased) |
| Parametros totales | 110.032.135 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | de (aleman, con foco en aleman historico de los siglos XVI-XVIII) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens estandar sobre un encoder BERT de tipo base, heredado de hmBERT (modelo multilingue historico de dbmdz) a traves del LM intermedio ruedtim/zh-ratsmanuale-lm-v1. Emplea el mismo conjunto de etiquetas que la primera etapa del pipeline, aunque en la practica solo se utiliza la etiqueta `LOC` para los lugares anidados. El entrenamiento se realizo sobre la vista "interna" de la anotacion del dataset staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii, con 2.119 instancias de lugar anidadas.

Los hiperparametros documentados son: 10 epocas, tasa de aprendizaje 5e-5, tamano de lote 16 y semilla 42, con registro en metadata.json. La innovacion tecnica no reside en la arquitectura sino en el diseno del pipeline: en inferencia, los spans `LOC` predichos por esta segunda etapa solo se conservan si caen estrictamente dentro de un span `PER` u `ORG` detectado por la primera etapa y son mas cortos que este. Este filtrado post-procesado convierte un NER plano en un reconocimiento de entidades anidadas sin necesidad de un modelo con decodificacion estructurada.

## Capacidades

- Reconocimiento de entidades nombradas de tipo lugar (`LOC`) anidadas en menciones de persona (`PER`) y organizacion (`ORG`).
- Clasificacion de tokens sobre texto historico aleman de los siglos XVI-XVIII, incluyendo grafias y ortografia de la epoca.
- Integracion en cascada con ruedtim/zh-ratsmanuale-ner-v1 para un pipeline NER completo con soporte de anidamiento.
- Extraccion de toponimos embebidos en menciones personales y organizativas (por ejemplo, "Undervogt Maagen zu Oberglatt").
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de tokens puro.
- Capacidad multilingue limitada al aleman (tag de idioma: de).
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Digitalizacion de actas municipales historicas: procesar los Ratsmanuale del Canton de Zurich para extraer menciones de personas y organizaciones junto con los toponimos anidados, alimentando bases de datos prosopograficas y geograficas.
- Construccion de indices geograficos en archivos historicos: identificar lugares dentro de menciones personales permite enlazar registros con un gazetteer historico sin perder la relacion con el individuo u organismo citado.
- Investigacion en humanidades digitales: analisis de redes de poder local reconstruyendo que personas y cargos se asocian a que localidades a lo largo de dos siglos de documentacion.
- Enriquecimiento de corpus para busqueda semantica: anotar entidades anidadas para que un motor de busqueda pueda responder consultas del tipo "actos del Undervogt de Oberglatt" recuperando documentos donde el toponimo solo aparece dentro de una mencion personal.
- Pipeline de preservacion digital en archivos: uso como componente de un flujo de anotacion automatica supervisado por archiveros, reduciendo el esfuerzo manual de marcado de entidades en colecciones de gran volumen.
- Extraccion de datos para genealogia y estudios locales: vinculacion de nombres de cargos con sus jurisdicciones para reconstruir trayectorias institucionales y familiares.
- Formacion y evaluacion de modelos NER historicos: servir como referencia de anidamiento en benchmarks de NER sobre aleman historico, dado que publica F1 estricto sobre un conjunto de test anotado por el equipo del archivo.

## Benchmarks y rendimiento

Evaluacion con F1 estricto sobre los lugares anidados de los volumenes de test (201 instancias anotadas por el equipo del proyecto):

| Origen de los spans externos | F1 |
|---|---|
| La anotacion de referencia | 0,797 |
| ruedtim/zh-ratsmanuale-ner-v1 (end-to-end) | 0,713 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es un NER especializado y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamano del modelo (110 M de parametros). En fp32 ocupa aproximadamente 440 MB; en fp16 unos 220 MB; en int8 unos 110 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien es viable en CPU para volumenes moderados.
- Cabe holgadamente en GPU consumer y en entornos sin GPU dedicada.
- Opciones de despliegue: transformers (pipeline de token-classification), ONNX Runtime, y servidores de inferencia compatibles con modelos transformers como TGI o vLLM (aunque el modelo es pequeno y no requiere estos ultimos).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zh-ratsmanuale-ner-nested-v1 | 110 M | no disponible | NER de lugares anidados en aleman historico | MIT | Hugging Face |
| ruedtim/zh-ratsmanuale-ner-v1 | no disponible | no disponible | NER plano (primera etapa del pipeline) | no disponible | Hugging Face |
| dbmdz/bert-base-historic-multilingual-cased (hmBERT) | no disponible | no disponible | Modelo base historico multilingue (no NER) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparables de otros modelos NER especializados en anidamiento sobre aleman historico en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de segunda etapa: no debe usarse de forma aislada. Sus predicciones solo tienen sentido filtradas por los spans `PER`/`ORG` de ruedtim/zh-ratsmanuale-ner-v1.
- Dominio muy restringido: entrenado exclusivamente sobre los Ratsmanuale zuriqueses de los siglos XVI-XVIII; su rendimiento fuera de ese corpus o de esa variante de aleman historico no esta garantizado.
- Solo reconoce la etiqueta `LOC` de forma efectiva; el resto de etiquetas del esquema no se aprovechan en esta etapa.
- Riesgo de alucinacion de spans: como cualquier NER, puede generar falsos positivos en menciones ambiguas o con ortografia irregular.
- Sesgos: no documentados por el autor; el corpus refleja la perspectiva institucional del archivo y de la administracion zuriquesa de la epoca.
- Limitaciones de idioma: tag de idioma unico `de`; no se ha evaluado en otras lenguas ni en aleman moderno.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion; se recomienda validacion humana en contextos criticos.
- El conjunto de test es pequeno (201 instancias) y fue anotado una sola vez por el equipo, lo que limita la robustez estadistica de las metricas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruedtim/zh-ratsmanuale-ner-nested-v1
- Primera etapa del pipeline: https://huggingface.co/ruedtim/zh-ratsmanuale-ner-v1
- Modelo LM intermedio: https://huggingface.co/ruedtim/zh-ratsmanuale-lm-v1
- Dataset de anotacion: https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii
- Modelo base hmBERT: https://huggingface.co/dbmdz/bert-base-historic-multilingual-cased
- Contacto: tim.ruediger@zh.ch
