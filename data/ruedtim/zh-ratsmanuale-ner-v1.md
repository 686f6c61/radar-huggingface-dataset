# ruedtim/zh-ratsmanuale-ner-v1

## Resumen

zh-ratsmanuale-ner-v1 es un modelo de reconocimiento de entidades nombradas (NER) especializado en documentos historicos alemanes: concretamente los Zürcher Ratsmanuale (StAZH B II, 1514-1798), los libros de actas del consejo de la ciudad de Zúrich. Lo desarrolla Tim Rüdiger, del Staatsarchiv des Kantons Zürich (Archivo Estatal del Cantón de Zúrich), y deriva de hmBERT, un BERT base multilingue preentrenado sobre texto historico, que fue sometido a un preentrenamiento adicional sobre el corpus de los Ratsmanuale (ruedtim/zh-ratsmanuale-lm-v1) y despues ajustado fino para etiquetado de tokens.

El modelo resuelve un problema muy concreto de las humanidades digitales: extraer automaticamente personas, lugares y organizaciones de transcripciones diplomaticas de documentos del siglo XVI al XVIII, donde la ortografia es variable, abundan las abreviaturas y el aleman difiere del actual. Frente a modelos NER genericos, que rinden muy mal en este dominio (flair/ner-german-large cae a un F1 micro de 0,322), este modelo alcanza un F1 estricto de entidad de 0,778 en el conjunto de test, una mejora de 3,5 puntos sobre hmBERT ajustado directamente.

Arquitectura transformer encoder (BERT base), 110 millones de parametros, contexto de 512 tokens y licencia MIT. Es un modelo pequeno, entrenable y desplegable en CPU, pensado para integrarse en pipelines de archivo y proyectos de investigacion sobre fuentes historicas alemanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, derivado de hmBERT / dbmdz/bert-base-historic-multilingual-cased) |
| Parametros totales | 110.032.135 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (limite estandar de BERT) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion estandar via transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | aleman (de), en su variante historica de los siglos XVI-XVIII |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un BERT base (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion, ~110 M de parametros) con una cabeza de clasificacion de tokens de 7 etiquetas: O, B-PER, I-PER, B-LOC, I-LOC, B-ORG, I-ORG, siguiendo el esquema de Transkribus (person, place, organization). Parte de hmBERT (dbmdz/bert-base-historic-multilingual-cased), que fue preentrenado de nuevo sobre el corpus de los Ratsmanuale en el checkpoint intermedio ruedtim/zh-ratsmanuale-lm-v1, y despues se ajusto fino sobre las anotaciones de entidades de los volumenes de entrenamiento.

Los datos de entrenamiento son los volumenes de train del dataset staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii, divididos por volumen en 80/10/10 y estratificados por siglo, de modo que los volumenes de test quedaron fuera del entrenamiento. El texto de pagina se construye uniendo lineas (las palabras cortadas con el caracter ¬ al final de linea se unen) y las palabras se segmentan con la expresion regular \w+|[^\w\s], asignando la etiqueta al primer subtoken de cada palabra. Los hiperparametros son 10 epocas, tasa de aprendizaje 5e-5, batch de 16 y semilla 42. Los spans anidados se aplanan durante el entrenamiento (gana el span externo); para detectar lugares dentro de personas u organizaciones existe un modelo complementario, ruedtim/zh-ratsmanuale-ner-nested-v1.

## Capacidades

- Reconocimiento de entidades nombradas en texto historico aleman: personas (PER), lugares (LOC) y organizaciones (ORG).
- Etiquetado a nivel de token con esquema BIO y etiquetas compatibles con la anotacion de Transkribus.
- Procesamiento de transcripciones diplomaticas con ortografia historica, abreviaturas y palabras cortadas por salto de linea.
- Inferencia por palabras (is_split_into_words=True) para mantener la alineacion entre tokens y etiquetas.
- Procesamiento de paginas completas mediante ventanas deslizantes (150 palabras con stride de 100, conservando la prediccion del centro de cada ventana).
- No soporta tool calling, function calling, agentes, vision ni audio: es un modelo puramente de clasificacion de tokens.
- Capacidad multilingue limitada: solo aleman historico; no se ha evaluado en otras lenguas.

## Casos de uso

- Indexacion de fondos de archivo: procesar automaticamente los volumenes digitalizados de los Ratsmanuale para generar indices de personas, lugares y organizaciones que faciliten la busqueda en el catalogo del archivo.
- Construccion de grafos de prosopografia historica: extraer menciones de personas y sus cargos o lugares asociados para reconstruir redes sociales y trayectorias de los miembros del consejo zuriques.
- Enriquecimiento de ediciones digitales: anadir capas de anotacion NER a transcripciones publicadas en plataformas de humanidades digitales, con enlaces a autoridades (GND, Wikidata).
- Busqueda semantica sobre corpus historicos: usar las entidades extraidas como metadatos para filtrar y recuperar documentos por persona, lugar u organizacion en un buscador de archivo.
- Analisis cuantitativo de series documentales: medir la frecuencia de menciones de lugares y organizaciones a lo largo de los siglos XVI-XVIII para estudios de historia economica y administrativa.
- Preanotacion asistida para investigadores: generar etiquetas automaticas que los historiadores revisan y corrigen, reduciendo el coste de la anotacion manual de nuevos volumenes.
- Pipeline OCR/NER completo: encadenar el modelo con un motor de reconocimiento de escritura manuscrita (por ejemplo Transkribus) para pasar de la imagen a entidades estructuradas sin intervencion manual.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index), sobre las 139 paginas de test de los volumenes de test del dataset. F1 estricto de entidad, micro, con precision (P) y recall (R). El autor advierte que las anotaciones de referencia tienen inconsistencias propias, por lo que las cifras mezclan errores del modelo y errores de anotacion.

| Modelo | PER | LOC | ORG | F1 micro | P | R |
|---|---|---|---|---|---|---|
| zh-ratsmanuale-ner-v1 (este modelo) | 0,787 | 0,787 | 0,704 | 0,778 | 0,770 | 0,786 |
| hmBERT ajustado directamente | 0,756 | 0,745 | 0,674 | 0,743 | 0,729 | 0,757 |
| deepset/gbert-base ajustado | 0,729 | 0,735 | 0,638 | 0,721 | 0,697 | 0,748 |
| flair/ner-german-large, tal cual | 0,210 | 0,588 | 0,027 | 0,322 | 0,309 | 0,336 |
| dh-unibe/hgb-ner-v1, tal cual (otro esquema de etiquetas) | 0,092 | 0,047 | 0,036 | 0,077 | 0,066 | 0,093 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (110 M de parametros, ~440 MB de pesos); en fp16 o int8 baja a unos 220-110 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en tarjetas consumer como GTX 1650, RTX 3060, RTX 4090, y tambien en CPU.
- Cabe holgadamente en GPU consumer y en entornos sin GPU; el cuello de botella es el preprocesado, no el modelo.
- Opciones de despliegue: transformers (AutoModelForTokenClassification), pipeline de token-classification, ONNX Runtime, TorchScript; compatible con endpoints de Hugging Face (tag endpoints_compatible). No requiere vLLM ni TGI, orientados a modelos generativos.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 micro (test Ratsmanuale) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zh-ratsmanuale-ner-v1 | 110 M | 512 | 0,778 | MIT | Hugging Face |
| hmBERT ajustado directamente | ~110 M | 512 | 0,743 | MIT | Hugging Face (dbmdz) |
| deepset/gbert-base ajustado | ~110 M | 512 | 0,721 | MIT | Hugging Face |
| flair/ner-german-large | ~440 M | 512 | 0,322 | MIT | Hugging Face |

La comparacion se limita al dominio de los Ratsmanuale; los modelos genericos de NER aleman (flair, gbert) rinden mucho peor sobre texto historico sin ajuste especifico. No se dispone de datos comparativos en otros corpus historicos.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre los Ratsmanuale de Zúrich (1514-1798); el rendimiento fuera de este corpus o en otras series documentales no esta evaluado.
- Solo aleman historico: no se ha validado en aleman contemporaneo ni en otras lenguas.
- Riesgo de alucinacion estructural: como clasificador de tokens no genera texto, pero puede etiquetar como entidad fragmentos que no lo son, especialmente en abreviaturas y formulas diplomaticas.
- Las etiquetas de referencia del dataset tienen inconsistencias reconocidas por el autor, de modo que el F1 de 0,778 es una cota mixta entre error del modelo y error de anotacion.
- Los spans anidados se aplanan (gana el span externo); para entidades contenidas en otras hay que usar el modelo complementario ner-nested-v1.
- El corte en ventanas de 512 tokens puede partir entidades en los bordes; el autor recomienda ventanas de 150 palabras con stride de 100 y conservar solo la prediccion central.
- Licencia MIT en el repositorio, heredada de hmBERT (dbmdz, MIT); no obstante, conviene verificar las condiciones de uso de las transcripciones del dataset subyacente para usos comerciales.
- Sin datos publicados de latencia, throughput ni comportamiento en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruedtim/zh-ratsmanuale-ner-v1
- Modelo de lenguaje base (preentrenamiento adicional): https://huggingface.co/ruedtim/zh-ratsmanuale-lm-v1
- Modelo complementario para entidades anidadas: https://huggingface.co/ruedtim/zh-ratsmanuale-ner-nested-v1
- Dataset: https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii
- Modelo base hmBERT: https://huggingface.co/dbmdz/bert-base-historic-multilingual-cased
- Modelo de referencia gbert-base: https://huggingface.co/deepset/gbert-base
- Modelo de referencia flair/ner-german-large: https://huggingface.co/flair/ner-german-large
- Modelo de referencia dh-unibe/hgb-ner-v1: https://huggingface.co/dh-unibe/hgb-ner-v1
- Contacto: Tim Rüdiger, tim.ruediger@zh.ch
