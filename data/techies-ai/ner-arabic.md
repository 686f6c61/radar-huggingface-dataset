# techies-ai/ner-arabic

## Resumen

ner-arabic es una conversion a ONNX con cuantizacion int8 del modelo Davlan/distilbert-base-multilingual-cased-ner-hrl, publicada por Techies Technologies (techies-ai) para la deteccion de nombres en dispositivos locales dentro de su producto pry. No se ha reentrenado ni modificado el modelo mas alla de la cuantizacion: todos los pesos y el merito del modelo original corresponden a David Adelani (Davlan). El modelo realiza reconocimiento de entidades nombradas (NER) con tres etiquetas en formato BIO: persona (PER), organizacion (ORG) y localizacion (LOC).

Arquitectonicamente es un DistilBERT multilingue con vocabulario cased, exportado a ONNX fp32 con Optimum y cuantizado dinamicamente a int8 (QInt8, por canal, rango reducido) mediante ONNX Runtime. El resultado pesa aproximadamente 135 MB en su fichero ONNX cuantizado y esta pensado para ejecutarse con transformers.js en el navegador o en el borde, sin GPU. La ventana de contexto y el numero exacto de parametros no se detallan en la informacion disponible.

Su relevancia actual radica en que ofrece una alternativa ligera y reproducible (el script convert.py esta incluido) para NER multilingue en produccion sobre entornos con recursos limitados. Cubre diez idiomas, entre ellos el arabe, el ingles y el espanol, y se distribuye bajo la licencia Academic Free License v3.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT multilingue (transformer encoder), exportado a ONNX |
| Parametros totales | no disponible (el fichero ONNX cuantizado ocupa 135.338.119 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (QInt8, por canal, rango reducido); se exporta primero a ONNX fp32 |
| Idiomas soportados | ar, en, fr, de, es, it, lv, nl, pt, zh |
| Licencia | AFL-3.0 (Academic Free License v3.0) |
| Formato de pesos | ONNX (model_quantized.onnx); tokenizer.json, vocab.txt, config.json |

## Arquitectura y entrenamiento

El modelo subyacente es Davlan/distilbert-base-multilingual-cased-ner-hrl, un DistilBERT multilingue con casing, destilado de un modelo mayor y afinado para token classification con etiquetas PER, ORG y LOC en formato BIO. Segun la model card, fue entrenado sobre texto de estilo periodistico en diez idiomas, incluido el arabe. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion de esta ficha es puramente de ingenieria de conversion: se descargo el modelo original en el commit d421f57d5b1d36b375408588669e9340f9b11a89 usando solo safetensors (sin cargar ficheros pickle), se exporto a ONNX fp32 con Optimum para la tarea token-classification, se aplico cuantizacion dinamica int8 con ONNX Runtime y se verifico que el tokenizador rapido produjera los mismos ids que el tokenizador lento original. La concordancia a nivel de token medida frente al modelo PyTorch fp32 en frases en arabe y en alfabeto latino es del 97,2 %. No hay innovaciones arquitectonicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de entidades nombradas con tres tipos: PER (persona), ORG (organizacion) y LOC (localizacion), en formato BIO.
- Procesamiento multilingue en diez idiomas: arabe, ingles, frances, aleman, espanol, italiano, leton, neerlandes, portugues y chino.
- Inferencia en el navegador y en el borde mediante transformers.js y ONNX Runtime, sin necesidad de GPU.
- Extraccion de entidades sobre texto de estilo periodistico, dominio para el que fue entrenado el modelo base.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling ni de agentes multi-paso; es un modelo discriminativo de etiquetado, no generativo.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Deteccion de nombres en dispositivos locales: el modelo se ejecuta dentro de pry para identificar personas, organizaciones y lugares en texto del usuario sin enviar datos a un servidor, gracias a su formato ONNX int8 de unos 135 MB.
- Anonimizacion y desidentificacion de textos: se puede usar para localizar menciones de PER y ORG antes de redactarlas en documentos que vayan a compartirse o publicarse.
- Etiquetado de noticias y contenidos editoriales: al estar entrenado sobre texto periodistico, es adecuado para extraer entidades de articulos y alimentar indices o bases de datos de personas y organizaciones.
- Enriquecimiento de pipelines de busqueda: extraer entidades de documentos para construir filtros facetados por persona, organizacion o lugar en un motor de busqueda interno.
- Procesamiento de texto multilingue en el navegador: aplicaciones web que necesiten NER en varios idiomas sin backend, usando transformers.js directamente en el cliente.
- Preprocesado para tareas de NLP posteriores: servir como primer paso de extraccion de entidades en un pipeline mayor de analisis de sentimiento, resumen o vinculacion de entidades.
- Moderacion y analisis de contenido en el borde: detectar menciones a personas u organizaciones en flujos de texto entrantes con recursos de computo limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la concordancia a nivel de token del 97,2 % frente al modelo original en PyTorch fp32, medida sobre frases en arabe y en alfabeto latino. La model card indica que la precision del modelo convertido se evalua por separado sobre un conjunto etiquetado antes de su publicacion, pero no se incluyen los resultados.

## Requisitos de hardware

- El fichero ONNX cuantizado ocupa aproximadamente 135 MB, por lo que la inferencia cabe holgadamente en CPU y en memoria de dispositivos moviles o navegadores.
- No requiere GPU; esta disenado para ejecucion en CPU mediante ONNX Runtime.
- Cabe en cualquier GPU de consumo, aunque no es su escenario objetivo.
- Opciones de despliegue: transformers.js (libreria declarada), ONNX Runtime y, de forma indirecta, cualquier runtime compatible con ONNX.
- No se dispone de datos de latencia ni de throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| techies-ai/ner-arabic | no disponible (ONNX int8 de 135 MB) | no disponible | 10 | AFL-3.0 | ONNX int8 |
| Davlan/distilbert-base-multilingual-cased-ner-hrl | no disponible | no disponible | 10 | AFL-3.0 | safetensors / PyTorch |
| Modelos NER multilingues basados en XLM-R | no disponible | no disponible | variable | variable | safetensors / ONNX |

La comparacion directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El modelo original de Davlan es la referencia inmediata: esta ficha es una version cuantizada del mismo con una concordancia del 97,2 % a nivel de token.

## Limitaciones y advertencias

- Solo reconoce tres tipos de entidad (PER, ORG, LOC); no cubre fechas, cantidades, miscelanea ni otras categorias.
- Esta entrenado sobre texto de estilo periodistico; su rendimiento puede degradarse en dominios muy distintos (clinico, legal, conversacional informal).
- La cuantizacion int8 introduce una perdida de concordancia del 2,8 % a nivel de token frente al modelo fp32 original.
- Riesgo de alucinacion no aplica en sentido generativo, pero si puede producir etiquetas erroneas o limites de entidad imprecisos en texto ambiguo.
- La licencia AFL-3.0 permite uso comercial, pero impone condiciones de atribucion y de redistribucion; conviene revisar sus terminos antes de integrarlo en un producto.
- No se documentan sesgos especificos, aunque al derivar de un corpus periodistico multilingue puede heredar los sesgos de cobertura de ese tipo de fuente.
- La longitud de contexto no esta documentada; se desconoce el limite maximo de tokens por inferencia.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/techies-ai/ner-arabic
- Modelo base: https://huggingface.co/Davlan/distilbert-base-multilingual-cased-ner-hrl
- Commit del modelo base: d421f57d5b1d36b375408588669e9340f9b11a89
- Script de conversion: convert.py incluido en el repositorio del modelo
- Libreria de inferencia: https://www.npmjs.com/package/@huggingface/transformers.js
