# syntriq/tarn-german-pii-large

## Resumen

Tarn German PII large es un modelo de clasificación de tokens (reconocimiento de entidades nombradas) especializado en la detección de datos personales en textos en alemán. Lo desarrolla Syntriq GmbH y se distribuye con licencia Apache 2.0. Su función concreta es identificar 19 tipos de datos personales —desde nombres y direcciones hasta identificadores administrativos alemanes como la Steuer-ID, el número de la seguridad social o el número del carné de conducir— para alimentar flujos de anonimización y seudonimización conformes con el RGPD y la DSGVO.

El modelo parte de deepset/gelectra-large, un encoder ELECTRA preentrenado en alemán, y se ha afinado para token classification con nombres de entidad idénticos a los que usa Microsoft Presidio, de modo que puede sustituir o complementar los reconocedores basados en reglas de esa herramienta sin reescribir los pipelines existentes. Cuenta con 334.726.183 parámetros y un tamaño de repositorio de 3,0 GB, con pesos en safetensors y una variante ONNX para inferencia en navegador mediante transformers.js.

Su relevancia actual radica en la cobertura: frente a alternativas multilingües o basadas en reglas, cubre los 19 identificadores del esquema, incluidos los específicos del sistema administrativo alemán, con un rendimiento declarado muy alto en el benchmark sintético del propio autor. Es un modelo de una sola tarea y un solo idioma, pensado para integrarse como componente de un sistema de cumplimiento normativo, no como modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ELECTRA (fine-tune de deepset/gelectra-large) para token classification |
| Parametros totales | 334.726.183 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por ventana; el pipeline admite `stride` para cubrir textos mas largos |
| Tipos de cuantizacion | No disponible (el repo incluye safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ELECTRA de tipo large, es decir, una arquitectura de detección de tokens sustituidos (replaced token detection) en lugar del enmascaramiento clásico de MLM, lo que suele ofrecer mejor eficiencia de muestreo por token de entrenamiento. Sobre esa base preentrenada en alemán se aplica una cabeza de clasificación de tokens con 19 etiquetas de entidad más la etiqueta exterior (O). El resultado es un modelo discriminativo: no genera texto, sino que asigna una etiqueta BIO a cada token de la entrada.

El dato más relevante del entrenamiento es que se realizó exclusivamente con datos sintéticos. La model card indica que los tipos de documento, el generador de texto (un LLM distinto del usado en la evaluación) y el conjunto de nombres y calles del benchmark son distintos de los del entrenamiento, aunque los valores de los identificadores provienen de los mismos generadores. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de ajuste adicionales más allá del fine-tune supervisado. La innovación principal no es arquitectónica sino de integración: la alineación exacta de las etiquetas con el esquema de entidades de Presidio y la cobertura de identificadores administrativos alemanes que otras alternativas no contemplan.

## Capacidades

- Detección de 19 tipos de datos personales en alemán: PERSON, EMAIL_ADDRESS, PHONE_NUMBER, ADDRESS, DATE_OF_BIRTH, IBAN_CODE, CREDIT_CARD, IP_ADDRESS, CUSTOMER_ID, DE_TAX_ID, DE_TAX_NUMBER, DE_SOCIAL_SECURITY, DE_HEALTH_INSURANCE, DE_ID_CARD, DE_PASSPORT, DE_FUEHRERSCHEIN, DE_KFZ, DE_LANR y DE_BSNR.
- Reconocimiento de identificadores administrativos alemanes específicos: Steuerliche Identifikationsnummer, Steuernummer, Rentenversicherungsnummer, Krankenversichertennummer, Personalausweisnummer, Reisepassnummer, Führerscheinnummer, matrícula (KFZ), Lebenslange Arztnummer y Betriebsstättennummer.
- Distinción de fechas de nacimiento frente a otras fechas del texto (etiqueta DATE_OF_BIRTH dedicada).
- Integración directa en Microsoft Presidio mediante configuración YAML con mapeo de etiquetas incluido.
- Procesamiento de documentos largos mediante ventanas deslizantes con `stride` configurable (el quickstart recomienda `stride=128`; la configuración de Presidio usa `stride=16`).
- Inferencia en navegador sin salida de datos del dispositivo mediante transformers.js y el formato ONNX.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo exclusivamente discriminativo de etiquetado.

## Casos de uso

- Anonimización en pipelines de Presidio: el modelo se declara como motor NER para alemán en la configuración de Presidio y sustituye o complementa los reconocedores basados en reglas, que en el benchmark del autor obtienen un recall enmascarado de 0,348 frente al 0,999 del modelo. Es el caso de uso principal y para el que está diseñado.
- Cumplimiento del RGPD/DSGVO en tratamiento de documentos: redacción de datos personales en expedientes, contratos y formularios antes de almacenarlos o enviarlos a terceros, cubriendo identificadores fiscales y de seguridad social que las herramientas genéricas no detectan.
- Seudonimización en el sector sanitario: detección de Krankenversichertennummer, LANR y BSNR en informes médicos y facturación, permitiendo mantener la trazabilidad clínica sin exponer identificadores del paciente o del facultativo.
- Preparación de datasets para entrenamiento: limpieza de corpus alemanes antes de usarlos en el ajuste de otros modelos, reduciendo el riesgo de memorización de datos personales en el modelo resultante.
- Redacción de comunicaciones y atención al cliente: filtrado de nombres, direcciones, teléfonos, correos e IBAN en tickets y transcripciones antes de su análisis o archivado, con la ventana de 512 tokens y `stride` cubriendo conversaciones de varias páginas.
- Procesamiento en el borde o en el navegador: la variante ONNX con transformers.js permite anonimizar texto en la propia máquina del usuario, lo que resulta adecuado para entornos donde el texto no puede salir del dispositivo por requisitos regulatorios o de confidencialidad.
- Auditoría de bases de datos y ficheros: pasada por lotes sobre campos de texto libre para localizar datos personales no inventariados en registros de clientes, proveedores o recursos humanos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `syntriq/german-pii-benchmark` (687 documentos de 26 tipos no vistos en entrenamiento):

| Modelo | Tamano | Etiquetas cubiertas | Recall enmascarado | Precision enmascarada | F1 estricto |
|---|---|---|---|---|---|
| syntriq/tarn-german-pii-large | 335M | 19 de 19 | 0,999 | 0,995 | 0,992 |
| bardsai/eu-pii-anonimization-multilang | no disponible | 10 de 19 | 0,978 | 0,772 | 0,677 |
| urchade/gliner_multi_pii-v1 | no disponible | 19 de 19 | 0,892 | 0,875 | 0,687 |
| openai/privacy-filter | no disponible | 5 de 19 | 0,887 | 0,671 | 0,462 |
| tabularisai/eu-pii-safeguard | no disponible | 12 de 19 | 0,788 | 0,892 | 0,539 |
| Presidio 2.2.366, solo reconocedores alemanes | reglas | reglas | 0,348 | 0,970 | 0,474 |

F1 estricto por etiqueta sobre el mismo benchmark:

| Etiqueta | F1 | Soporte |
|---|---|---|
| PERSON | 0,990 | 2957 |
| ADDRESS | 0,992 | 1063 |
| EMAIL_ADDRESS | 1,000 | 961 |
| PHONE_NUMBER | 0,997 | 837 |
| CUSTOMER_ID | 0,974 | 469 |
| DATE_OF_BIRTH | 0,996 | 448 |
| IBAN_CODE | 0,994 | 262 |
| IP_ADDRESS | 0,997 | 166 |
| DE_TAX_ID | 1,000 | 141 |
| DE_ID_CARD | 0,972 | 110 |
| CREDIT_CARD | 1,000 | 103 |
| DE_KFZ | 0,995 | 97 |
| DE_HEALTH_INSURANCE | 0,994 | 80 |
| DE_TAX_NUMBER | 0,987 | 76 |
| DE_FUEHRERSCHEIN | 1,000 | 66 |
| DE_PASSPORT | 0,961 | 61 |
| DE_LANR | 0,990 | 51 |
| DE_SOCIAL_SECURITY | 0,990 | 49 |
| DE_BSNR | 0,974 | 38 |

Advertencia del propio autor: el benchmark es sintético y los valores de los identificadores provienen de los mismos generadores que los datos de entrenamiento, por lo que en documentos reales la puntuación será inferior. Recomienda validar sobre una muestra de datos propios.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 1,3 GB solo de pesos (335M parámetros); en fp16, aproximadamente 0,7 GB. Con activaciones y overhead del runtime, un presupuesto de 2 a 4 GB de VRAM es suficiente para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM sirve para inferencia en fp16. Para procesamiento por lotes de alta concurrencia, una A100, H100 o L4 ofrecen mayor throughput; una RTX 4090 o RTX 3090 es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante, e incluso GPUs de gama baja con 4 GB). También se puede ejecutar en CPU con latencias aceptables dado el tamaño del modelo.
- Opciones de despliegue: transformers pipeline (forma documentada en el quickstart), Microsoft Presidio como motor NER, ONNX Runtime y transformers.js para navegador. No se documentan en la información disponible integraciones específicas con vLLM o TGI, que están orientadas a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un encoder de 335M parámetros, el coste por documento de 512 tokens es bajo en GPU y moderado en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Etiquetas PII | F1 estricto (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| syntriq/tarn-german-pii-large | 335M | 512 tokens por ventana, ampliable con stride | 19 de 19 | 0,992 | Apache 2.0 | Hugging Face, ONNX, Presidio |
| urchade/gliner_multi_pii-v1 | no disponible | no disponible | 19 de 19 | 0,687 | no disponible en la informacion | Hugging Face |
| bardsai/eu-pii-anonimization-multilang | no disponible | no disponible | 10 de 19 | 0,677 | no disponible en la informacion | Hugging Face |
| tabularisai/eu-pii-safeguard | no disponible | no disponible | 12 de 19 | 0,539 | no disponible en la informacion | Hugging Face |
| Presidio 2.2.366 (reconocedores alemanes) | basado en reglas | no aplica | reglas | 0,474 | MIT (herramienta) | Open source |

La comparación debe leerse con cautela: el benchmark es del propio autor del modelo, los identificadores sintéticos comparten generadores con el entrenamiento y las alternativas no cubren el mismo conjunto de etiquetas, lo que penaliza su F1 estricto. La métrica más justa según el autor es el recall enmascarado, donde el modelo lidera con 0,999.

## Limitaciones y advertencias

- Modelo monolingüe: solo alemán. No debe esperarse un comportamiento fiable en textos en otros idiomas ni en fragmentos mixtos alemán-inglés.
- Entrenamiento exclusivamente sintético: aunque el benchmark use tipos de documento y generador de texto distintos, los identificadores provienen de los mismos generadores, por lo que el rendimiento en documentos reales será inferior al reportado. Es imprescindible validar con datos propios antes de desplegar.
- Ventana de 512 tokens: sin configurar `stride`, el pipeline trunca el texto y pierde todos los datos personales posteriores al corte. El propio autor lo advierte en el quickstart.
- Post-procesado necesario: hay que recortar espacios en blanco al inicio y final de los spans y fusionar spans contiguos con la misma etiqueta para obtener resultados correctos.
- Cobertura limitada por diseño: nombres de empresa, ciudades aisladas, números de factura, números de expediente y NIF-IVA (USt-IdNr.) no se etiquetan como datos personales en este esquema. Si el caso de uso los requiere, hay que complementar con otras reglas o modelos.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación; la precisión enmascarada de 0,995 indica que los falsos positivos son poco frecuentes en el benchmark, no necesariamente en datos reales.
- Sesgos: no se documentan análisis de sesgo por origen del nombre, género o variantes regionales del alemán (alemán de Austria o Suiza). Los nombres y calles sintéticos pueden no representar la diversidad real de la población.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y conservación del aviso de licencia. No se documentan restricciones adicionales de uso aceptable en la información disponible.
- Dependencia de la base deepset/gelectra-large: hereda las limitaciones de ese modelo preentrenado, incluida su fecha de corte de datos y su dominio de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syntriq/tarn-german-pii-large
- Demo en el navegador (transformers.js): https://huggingface.co/spaces/syntriq/tarn-german-pii-demo
- Repositorio con código, script de evaluación y fuente de la demo: https://github.com/Syntriq-GmbH/tarn
- Benchmark alemán de PII: https://huggingface.co/syntriq/german-pii-benchmark
- Modelo base: https://huggingface.co/deepset/gelectra-large
