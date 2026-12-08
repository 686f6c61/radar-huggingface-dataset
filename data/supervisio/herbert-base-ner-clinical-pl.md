# supervisio/herbert-base-ner-clinical-pl

## Resumen

HerBERT-base-ner-clinical-pl es un modelo de reconocimiento de entidades nombradas (NER) en polaco, especializado en la pseudonimizacion de notas clinicas. Lo desarrolla el proyecto supervisio (repositorio therapist-copilot) y se distribuye con licencia CC-BY-4.0. Se trata de un fine-tune continuado sobre una cadena de checkpoints previos del mismo autor, partiendo de HerBERT NER (pczarnik/herbert-base-ner), con el objetivo de detectar nombres de personas, lugares y organizaciones en texto clinico polaco para poder sustituirlos por marcadores anonimos antes de procesar o almacenar el texto.

El modelo es un transformer encoder de tipo BERT (arquitectura HerBERT, la variante polaca de BERT) con 123.857.671 parametros totales, cabeza de token-classification y un conjunto de etiquetas reducido: PER, LOC, ORG en formato BIO. La innovacion principal no esta en la arquitectura sino en el diseno del entrenamiento: la cadena de fine-tunes ha ido incorporando casos dificiles del polaco, como apellidos en plural (u Kowalskich, z Nowakami), apellidos en posicion inicial de frase, diminutivos y nombres propios que coinciden con sustantivos comunes (Marek/marka, Lis, Kowal), ademas de negativos con sustantivos y adjetivos en flexión propia de nombres (z drewniana lawka, przez szybe) para evitar falsos positivos.

Es relevante ahora porque la pseudonimizacion de textos clinicos es un paso previo obligatorio en muchos flujos de tratamiento de datos sanitarios, y el polaco carece de modelos NER clinicos publicos y bien documentados. El checkpoint se entrena exclusivamente con datos sinteticos (plantillas sobre tablas de declinacion y paradigmas de Morfeusz/SGJP), sin texto clinico real, lo que elimina riesgos de privacidad en el propio dataset de entrenamiento, aunque traslada la validacion real a la fase de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (HerBERT, variante polaca) con cabeza de token-classification |
| Parametros totales | 123.857.671 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con longitud 128 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (no se publica pickle) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de tamano base, heredado de HerBERT y afinado para NER. La cadena de entrenamiento parte de pczarnik/herbert-base-ner y pasa por dos etapas intermedias documentadas: M4-18 (#596), que ensena apellidos en plural, apellidos al inicio de frase, diminutivos y nombres que tambien son sustantivos comunes; y #711 parte C, que anade como negativos sustantivos y adjetivos ordinarios en flexión de nombre para que una palabra comun en la posicion de un nombre no se etiquete como persona. El checkpoint final conserva el mismo conjunto de etiquetas (PER, LOC, ORG, BIO), el mismo tokenizer y la misma cabeza que el modelo base.

El entrenamiento de este checkpoint concreto usa datos sinteticos generados con scripts/gen-ner-train.py (semilla 20260916) a partir de paradigmas SGJP pl.sgjp.sgjp-2026.06.01, con 7952 frases de entrenamiento y 904 de desarrollo, separadas por lema (se retienen Kowalska, Kowalski, Nowak, Wisniewska, Wisniewski, Zielinska, Zielinski). Se congelan los embeddings y 6 capas del encoder, quedando 42.532.615 de 123.857.671 parametros entrenables. Optimizador AdamW con lr 2e-05, weight decay 0.01, grad clip 1.0, 3 epocas, warmup lineal del 10 por ciento y batch de 16 con longitud 128. El entrenamiento se ejecuto en un Apple M3 Pro (mps) en 243 segundos con torch 2.13.0 y transformers 5.14.1. No se documenta RLHF ni DPO; es un fine-tune supervisado clasico sobre etiquetas sinteticas.

## Capacidades

- Reconocimiento de entidades nombradas en polaco con tres tipos: PER (persona), LOC (lugar) y ORG (organizacion), en esquema BIO.
- Deteccion de apellidos en plural y en flexión (por ejemplo, formas como u Kowalskich o z Nowakami).
- Deteccion de apellidos en posicion inicial de frase y de diminutivos.
- Distincion entre nombres propios y sustantivos comunes homografos (Marek frente a marka, Lis, Kowal).
- Reduccion de falsos positivos ante sustantivos y adjetivos en flexión de nombre (por ejemplo, z drewniana lawka, przez szybe).
- Pseudonimizacion de notas clinicas: el modelo identifica las entidades para que un servicio posterior las sustituya por marcadores.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito; es un modelo discriminativo de etiquetado por token.

## Casos de uso

- Pseudonimizacion previa al almacenamiento de notas clinicas: el modelo etiqueta nombres de pacientes, profesionales, lugares y organizaciones para que el servicio los sustituya por marcadores antes de guardar o compartir el texto, cumpliendo con requisitos de minimizacion de datos.
- Preprocesamiento para pipelines de NLP clinico: eliminar identificadores directos antes de pasar el texto a modelos de resumen, clasificacion o extraccion de informacion, reduciendo el riesgo de reidentificacion.
- Anonimizacion en investigacion: preparar corpus de notas clinicas para estudios retrospectivos donde se necesita texto sin identificadores pero se conserva la estructura linguistica.
- Enmascarado en logs y sistemas de trazabilidad: integrar el modelo en un sidecar de NLP que intercepte texto clinico en transito y sustituya entidades antes de escribir en registros.
- Deteccion de entidades para enrutado o indexado: extraer organizaciones y lugares de documentos clinicos para clasificarlos por centro o servicio sin exponer nombres de personas.
- Evaluacion y control de calidad de anonimizadores: usar el modelo como componente de referencia para medir la tasa de entidades residuales en textos ya procesados.
- Generacion de conjuntos de prueba sinteticos: al estar entrenado con datos sinteticos y etiquetas controladas, sirve para validar el comportamiento del pipeline de pseudonimizacion sobre variantes morfologicas del polaco.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son sobre el conjunto de desarrollo sintetico, en la ultima epoca:

| Metrica (dev sintetico) | Valor |
|---|---|
| PER F1 | 1.0 |
| LOC F1 | 1.0 |
| ORG F1 | 1.0 |

Estos numeros corresponden a un dev sintetico generado con el mismo procedimiento que el entrenamiento y separado por lema, medidos en un portatil arm64 antes de fijar el checkpoint. El propio autor advierte que son numeros de candidato, no de despliegue, y que la medicion en x86 que decide la publicacion se registra en docs/testing/pseudonymization-eval.md del repositorio. No se han publicado resultados sobre texto clinico real ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 123,8 millones de parametros, en fp32 ocupa aproximadamente 0,5 GB de pesos; en fp16 alrededor de 0,25 GB. El consumo real depende del batch y de la longitud de secuencia; con longitud 128 y batches pequenos cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia en fp16; para entrenamiento o fine-tune completo se recomienda al menos 8-12 GB. El autor entreno en un Apple M3 Pro con backend mps.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (RTX 3060, RTX 4060, RTX 4090, e incluso iGPU con suficiente memoria compartida).
- Opciones de despliegue: transformers con pipeline de token-classification, y exportacion a ONNX o TorchScript para servicios de inferencia. No se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos y no a encoders de clasificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo tardo 243 segundos en un M3 Pro, lo que da una idea del orden de magnitud del coste computacional, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| supervisio/herbert-base-ner-clinical-pl | 123,8 M | no disponible | NER polaco clinico (PER, LOC, ORG) | CC-BY-4.0 | Hugging Face |
| pczarnik/herbert-base-ner | no disponible en la informacion | no disponible | NER polaco general | no disponible en la informacion | Hugging Face |
| Modelos NER clinicos en otros idiomas (p. ej. variantes en espanol o ingles) | variable | variable | NER clinico | variable | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada. El modelo base pczarnik/herbert-base-ner es el antecesor directo y comparte arquitectura y tokenizer, pero no se han publicado en esta ficha sus metricas ni su licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: no ha visto texto clinico real, por lo que su comportamiento ante abreviaturas, errores tipograficos, jerga hospitalaria o formatos reales de nota clinica no esta validado.
- Los F1 de 1.0 corresponden a un dev sintetico generado con el mismo procedimiento que el entrenamiento; no son representativos del rendimiento en produccion.
- Cobertura limitada a tres tipos de entidad (PER, LOC, ORG); no detecta identificadores como numeros de historia clinica, fechas, telefonos, direcciones completas ni identificadores de dispositivo.
- Solo soporta polaco; no es multilingue.
- Riesgo de falsos negativos en nombres poco frecuentes, extranjeros o con flexión irregular no cubierta por los paradigmas SGJP.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de etiquetado incorrecto (falsos positivos y negativos) que degrade la pseudonimizacion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario conservar la atribucion al autor y a la cadena de modelos base.
- El checkpoint se describe como local, no publicado y no fijado en el momento de la medicion; conviene verificar el hash sha256 publicado (62326ee8...) antes de desplegarlo.
- No se publica pickle; el servicio consumidor debe cargar unicamente safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/supervisio/herbert-base-ner-clinical-pl
- Repositorio del proyecto: https://github.com/supervisio/therapist-copilot
- Modelo base de la cadena: https://huggingface.co/pczarnik/herbert-base-ner
- Commit de referencia del checkpoint base: c2ece8de103839db73c4bca249f4723761b72dbf (en el repositorio del modelo)
- Documentacion de evaluacion de pseudonimizacion: docs/testing/pseudonymization-eval.md (en el repositorio del proyecto)
