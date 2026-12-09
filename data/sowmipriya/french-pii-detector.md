# Sowmipriya/french-pii-detector

## Resumen

El French PII detector es un modelo de clasificación de tokens (token-classification) desarrollado por Sowmipriya, afinado a partir de almanach/camembert-base, disenado para detectar datos personales en texto en frances antes de que se envien a un LLM, se escriban en logs o se compartan con terceros. Con 110 millones de parametros y un peso de repositorio de 0,4 GB, es un modelo ligero pensado para ejecutarse en CPU con una latencia de aproximadamente 47 ms por mensaje, lo que lo hace viable en pipelines de preprocesamiento en tiempo real.

El modelo detecta 11 tipos de entidades sensibles: PERSON, ADDRESS, PHONE, EMAIL, IBAN, NIR (numero de seguridad social frances), SIREN, SIRET, PASSPORT, ID_CARD y DATE_OF_BIRTH. Su rasgo diferencial es que se combina con una capa de validacion por checksum (mod-97 para IBAN, clave para NIR, Luhn para SIREN/SIRET) que corrige predicciones invalidas y recupera identificadores validos que el modelo haya podido pasar por alto, elevando la F1 en phrasings no vistos de 0,860 a 0,977.

Es relevante ahora porque la presion regulatoria del RGPD sobre el tratamiento de datos personales en sistemas de IA y logs de aplicaciones exige soluciones de anonimizacion eficientes y desplegables en local. Al estar bajo licencia Apache 2.0 y no requerir GPU, ofrece una alternativa pragmatica para equipos que necesitan cumplimiento sin depender de servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (CamemBERT, tipo RoBERTa adaptado al frances) |
| Parametros totales | 110.049.047 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por CamemBERT base, tipicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Modelo base | almanach/camembert-base |
| Tamano del repositorio | 0,4 GB |
| Etiquetas de tarea | pii, gdpr, rgpd, anonymization, privacy, ner, french |

## Arquitectura y entrenamiento

El modelo es un encoder CamemBERT base (arquitectura transformer tipo RoBERTa adaptada al frances) con una cabeza de clasificacion de tokens para NER. Se entreno durante 3 epocas con learning rate 5e-5 y batch de 16 sobre almanach/camembert-base. El corpus de entrenamiento consta de 40.000 ejemplos de dos fuentes: 15.000 frases reales extraidas de Wikipedia francesa (CC BY-SA 4.0) con nombres de persona etiquetados por Jean-Baptiste/camembert-ner (solo predicciones de alta confianza, eliminando frases con fechas de nacimiento o numeros tipo identificador), y 22.000 mensajes sinteticos de negocio (emails, tickets de soporte, formularios, SMS, cartas y prompts de LLM) con valores falsos insertados en posiciones conocidas: nombres, direcciones en formato frances real, telefonos franceses, IBAN/NIR/SIREN/SIRET con checksum valido, pasaportes, DNIs y fechas de nacimiento. Se anadieron negativos duros (numeros de pedido, importes, fechas ordinarias, ciudades sueltas, nombres de empresa) para que el modelo aprenda a no marcarlos. Un quinto de los fragmentos se reservo para test, garantizando que la evaluacion use phrasings no vistos. No se uso ningun dato personal real.

La innovacion tecnica principal no esta en la arquitectura sino en la capa de post-procesamiento por checksum: los IBAN deben pasar mod-97, los NIR su clave de control y los SIREN/SIRET el algoritmo de Luhn. Las predicciones que fallan el checksum se reetiquetan segun su formato o se descartan, y los identificadores validos que el modelo no detecto se anaden. Esta hibridacion modelo + reglas eleva sustancialmente la F1 en identificadores estructurados (IBAN, NIR, SIREN y SIRET alcanzan F1 de 1,000).

## Capacidades

- Deteccion de entidades nombradas de tipo PII en texto frances: PERSON, ADDRESS, PHONE, EMAIL, IBAN, NIR, SIREN, SIRET, PASSPORT, ID_CARD y DATE_OF_BIRTH.
- Redaccion automatica de datos personales (metodo `redact`), sustituyendo cada entidad por su etiqueta entre corchetes.
- Deteccion con metadatos (metodo `detect`), devolviendo posiciones de inicio y fin, etiqueta, texto, score y fuente de la prediccion.
- Validacion por checksum de identificadores estructurados (IBAN mod-97, NIR, SIREN/SIRET Luhn) y recuperacion de identificadores validos no detectados por el modelo.
- Diferenciacion de fechas de nacimiento frente a fechas ordinarias (aunque con precision limitada, 0,80).
- Uso standalone mediante el pipeline estandar de transformers con `aggregation_strategy="simple"`.
- Ejecucion en CPU con latencia de aproximadamente 47 ms por mensaje.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues mas alla del frances.

## Casos de uso

- Anonimizacion previa a LLM: interceptar mensajes de usuario antes de enviarlos a una API de modelo de lenguaje y redactar nombres, telefonos, IBAN y demas PII, reduciendo la exposicion de datos a terceros. La latencia de 47 ms en CPU permite hacerlo en linea sin penalizar la experiencia.
- Cumplimiento RGPD en logs: filtrar y redactar datos personales en logs de aplicaciones, tickets de soporte o trazas antes de almacenarlos o enviarlos a sistemas de observabilidad, usando la capa de checksum para garantizar que IBAN y NIR validos no se escapen.
- Atencion al cliente automatizada: preprocesar conversaciones multi-turno para eliminar PII antes de que se procesen por modelos generativos o se archiven, manteniendo trazabilidad con las posiciones detectadas.
- Deteccion de fraude documental: validar la coherencia de identificadores franceses (SIREN, SIRET, IBAN, NIR) en formularios y documentos, aprovechando la capa de checksum para descartar numeros invalidos.
- Enmascaramiento en entornos de desarrollo y test: sustituir datos personales reales por etiquetas en datasets de prueba o dumps de produccion antes de compartirlos con equipos externos.
- Preprocesamiento en pipelines de datos: integrar el detector como paso previo en ETL o en colas de mensajes para clasificar y separar registros con PII de los que no la contienen.
- Analisis de documentos juridicos o administrativos: extraer y redactar nombres, direcciones y numeros de identificacion en contratos o expedientes antes de su revision por personal no autorizado.

## Benchmarks y rendimiento

Los scores son a nivel de span (coincidencia exacta de inicio, fin y tipo) y todos los conjuntos de test estan reservados del entrenamiento.

| Conjunto de test | Entidades | F1 solo modelo | F1 modelo + capa checksum |
|---|---|---|---|
| Mensajes sinteticos con phrasings nunca vistos en entrenamiento | 6.883 | 0,860 | 0,977 |
| Frases reales de Wikipedia francesa, solo nombres de persona (articulos reservados) | 499 | 0,915 | 0,915 |
| 40 mensajes escritos a mano, incluidos 11 sin datos personales | 55 | 0,920 | 1,000 |

F1 por tipo sobre phrasings no vistos con la capa de checksum:

| Tipo | F1 | Tipo | F1 |
|---|---|---|---|
| ADDRESS | 0,999 | SIREN | 1,000 |
| EMAIL | 0,999 | SIRET | 1,000 |
| IBAN | 1,000 | ID_CARD | 0,963 |
| NIR | 1,000 | PASSPORT | 0,955 |
| PHONE | 0,990 | PERSON | 0,975 |
| DATE_OF_BIRTH | 0,888 | | |

El autor advierte que las reglas de la capa de checksum se escribieron tras observar errores en estos mismos conjuntos de test, por lo que los scores "+ capa checksum" deben considerarse optimistas. Recomienda evaluar con datos reales propios antes de usar el modelo en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 110 M de parametros (aproximadamente 440 MB en fp32, 220 MB en fp16, 110 MB en int8). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta con al menos 1-2 GB de VRAM es suficiente (GTX 1050, RTX 3050, RTX 4090, A100, H100, todas sobradas).
- Cabe en GPU consumer: si, en practicamente cualquier modelo, incluida una GTX 1650 o integradas con suficiente memoria compartida.
- Opciones de despliegue: pipeline de transformers (`pipeline("token-classification")`), el wrapper propio `pii.detector.PIIDetector` del repositorio, y potencialmente ONNX Runtime o TGI por ser un modelo transformers estandar (no confirmado en la model card).
- Latencia y throughput: aproximadamente 47 ms por mensaje en CPU segun el autor. Throughput no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Tarea | Licencia |
|---|---|---|---|---|---|
| Sowmipriya/french-pii-detector | 110 M | no disponible | fr | PII + checksum | Apache 2.0 |
| Jean-Baptiste/camembert-ner | ~110 M (CamemBERT) | 512 tokens | fr | NER general | no disponible en esta ficha |
| Modelos NER multilingues tipo XLM-R base | ~278 M | 512 tokens | multilingue | NER general | MIT (XLM-R) |

No se dispone de datos de rendimiento comparativos publicados en la informacion proporcionada para estos modelos alternativos. El detector de Jean-Baptiste se uso para etiquetar nombres en el corpus de entrenamiento de este modelo, lo que sugiere que su rendimiento en nombres de persona es comparable, pero este modelo anade deteccion de identificadores estructurados con validacion por checksum, algo que los NER genericos no ofrecen.

## Limitaciones y advertencias

- Fechas de nacimiento: precision de 0,80, ya que algunas fechas ordinarias cercanas a un nombre se marcan erroneamente como fechas de nacimiento (F1 de 0,888).
- Nombres en contextos inusuales: recall de aproximadamente 0,93 para nombres en texto enciclopedico, alfabetos extranjeros y nombres artisticos.
- Direcciones: solo se detectan direcciones en formato frances.
- Deteccion parcial: el modelo reduce el riesgo pero no lo elimina; debe combinarse con controles de acceso. No constituye asesoramiento legal sobre cumplimiento del RGPD.
- Scores optimistas: la capa de checksum se diseno tras inspeccionar errores en los conjuntos de test, por lo que las metricas con capa de checksum estan sesgadas al alza. Es imprescindible evaluar con datos reales propios.
- Solo frances: no soporta otros idiomas; el texto en castellano u otras lenguas no sera detectado correctamente.
- Sin datos publicados sobre sesgos demograficos, robustez ante adversarial examples o comportamiento con texto malformado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sowmipriya/french-pii-detector
- Modelo base: https://huggingface.co/almanach/camembert-base
- Modelo usado para etiquetar nombres en entrenamiento: https://huggingface.co/Jean-Baptiste/camembert-ner
- Codigo: https://github.com/sowmipriya/french-pii-detector
