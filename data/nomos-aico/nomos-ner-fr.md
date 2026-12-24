# Nomos-aiCO/nomos-ner-fr

## Resumen

nomos-ner-fr es un modelo de reconocimiento de entidades nombradas (NER) en frances, desarrollado por Nomos-aiCO, especializado en detectar datos personales en documentos de un expediente de abogado: contratos, correos, cartas, actas, certificaciones, tablas y decisiones judiciales. La version publicada se identifica como v6 experimental y utiliza una arquitectura CamembertForTokenClassification afinada sobre DistilCamemBERT, con 6 capas, 768 dimensiones de ocultacion y etiquetado BIO de 31 etiquetas.

El modelo se distribuye en formatos safetensors y ONNX, con un tamano de repositorio de 1,4 GB y 67.527.967 parametros segun los metadatos del Hub. Su relevancia actual radica en que cubre un caso de uso muy concreto, la pseudonimizacion de documentos juridicos franceses sensibles, con consumo reducido en CPU (270 MB en el formato optimizado) y una velocidad declarada de aproximadamente el doble respecto a la version v5.

El autor lo presenta explicitamente como un modelo experimental de primera pasada que no anonimiza por si solo y que requiere revision humana obligatoria antes de cualquier comunicacion o transferencia a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CamembertForTokenClassification (transformer encoder, 6 capas, 768 dimensiones) |
| Parametros totales | 67.527.967 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 288 tokens durante el entrenamiento; para documentos largos se indica ventanas de unos 1.000 caracteres con 250 de solapamiento |
| Tipos de cuantizacion | safetensors en plena precision y ONNX; la cuantizacion dinamica INT8 degrada fuertemente los resultados segun el autor |
| Idiomas soportados | Frances (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un fine-tune de DistilCamemBERT (Delestre y Amar, 2022, licencia MIT), version destilada de CamemBERT (Martin et al., 2020, licencia MIT). La tarea es token-classification con etiquetado BIO y 31 etiquetas, agrupadas en personas (nombre, apellido, fecha de nacimiento), organizaciones (nombre de sociedad), direcciones (numero de via, nombre de via, codigo postal, ciudad), contacto (email, telefono), identificadores (numero de seguridad social, numero de expediente, referencia catastral, matricula de vehiculo) y datos bancarios (IBAN, que tambien cubre los numeros de IVA intracomunitario). La version v5 contaba con 40 familias de entidades; en la v6 se retiraron las que no sirven para pseudonimizar (fechas, importes, profesiones, direcciones IP, contrasenas, entre otras).

Los datos de entrenamiento se construyeron con identidades ficticias generadas a partir de listas publicas (nombres y apellidos del INSEE, sociedades y direcciones del BODACC, asociaciones del JOAFE bajo Licence Ouverte 2.0, y sociedades extranjeras de GLEIF bajo CC0), insertadas en decisiones judiciales (DILA, Judilibre) y acuerdos de empresa (DILA), ambos bajo Licence Ouverte 2.0, asi como en plantillas de documentos redactadas especificamente para el entrenamiento. La version v5 se utilizo para localizar parte de los nombres a sustituir en las decisiones. El autor no documenta el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Deteccion de entidades nombradas en frances con etiquetado BIO de 31 etiquetas.
- Reconocimiento de personas (nombre, apellido, fecha de nacimiento), sociedades, direcciones, datos de contacto, identificadores administrativos y matriculas.
- Deteccion de IBAN, incluyendo numeros de IVA intracomunitario.
- Procesamiento de documentos juridicos: contratos, correos, cartas, actas, certificaciones, tablas, conclusiones y decisiones.
- Funcionamiento en CPU con un tamano reducido (270 MB) y aproximadamente el doble de velocidad que la v5.
- No soporta tool calling, agentes, multimodalidad ni razonamiento multi-paso; es exclusivamente un modelo de clasificacion de tokens.
- No etiqueta SIREN ni SIRET (el autor recomienda expresiones regulares para esos casos) ni distingue instituciones publicas de organizaciones privadas.

## Casos de uso

- Pseudonimizacion previa de expedientes de abogado: el modelo marca nombres, direcciones, identificadores y datos bancarios en contratos, correos y escritos antes de que un humano revise y complete el proceso de anonimizacion.
- Deteccion de PII en expedientes judiciales: aplicable a decisiones y conclusiones donde la ventana de 288 tokens obliga a trocear el texto en ventanas de unos 1.000 caracteres con solapamiento de 250.
- Cumplimiento del RGPD en despachos: primera pasada para localizar datos personales en documentacion interna antes de aplicar medidas de minimizacion o comparticion controlada.
- Extraccion de datos estructurados: obtener IBAN, email, telefono y numero de expediente para indexar o alimentar sistemas de gestion documental de un despacho.
- Deteccion de matriculas y referencias catastrales en documentacion de litigios: utilidad directa en asuntos de trafico, seguros o inmobiliarios.
- Filtrado previo a publicacion de resoluciones: pasada inicial sobre textos que van a publicarse o compartirse con terceros, seguida siempre de revision humana.
- Pipelines de anonimizacion por lotes en CPU: gracias a su tamano reducido (270 MB en el formato optimizado) puede desplegarse en servidores sin GPU para procesar volumenes moderados de documentos.

## Benchmarks y rendimiento

Los resultados publicados por el autor se midieron dentro del motor NOMOS, que anade reglas alrededor del modelo; el propio autor advierte de que el modelo por si solo rinde peor.

| Juego (documentos, entidades) | Metrica | v5 | v6 |
|---|---|---|---|
| Ajuste (123 documentos, 1.883 entidades) | Entidades completamente enmascaradas | 97,8 % | 98,8 % |
| Ajuste | Fugas / enmascaramientos parciales / falsos positivos | 24 / 18 / 30 | 16 / 6 / 23 |
| Verificacion (93 documentos, 1.004 entidades) | Entidades completamente enmascaradas | 94,2 % | 95,5 % |
| Verificacion | Fugas / enmascaramientos parciales / falsos positivos | 44 / 14 / 11 | 33 / 12 / 20 |

Los textos son ficticios y los documentos publicos fueron anotados a mano. El conjunto de verificacion no se uso para el ajuste, aunque sus totales se consultaron una vez antes del ultimo entrenamiento, lo que introduce un riesgo de fuga de informacion sobre la metrica de evaluacion. No se publican MMLU, HumanEval, GSM8K ni otros benchmarks estandar, dado que la tarea del modelo no es generativa.

## Requisitos de hardware

- Inferencia en CPU: viable gracias al contenido declarado por el autor (270 MB en el formato optimizado, aproximadamente el doble de rapido que la v5 en procesador).
- VRAM estimada para inferencia en GPU: el modelo tiene 67,5 millones de parametros; en FP32 son unos 270 MB de pesos, con una necesidad adicional pequena para activaciones y tokens de entrada (no se documenta una cifra exacta).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien A10, A100 o H100 si se quiere procesar en lote a gran escala.
- Cabe holgadamente en cualquier CUDA consumer GPU disponible en el mercado, asi como en entornos sin GPU.
- Opciones de despliegue: transformers (libreria declarada en la model card), ONNX Runtime para el formato ONNX y despliegues propios con FastAPI o similares. La model card declara `inference: false` en los metadatos, sin que conste un endpoint alojado en el Hub.
- Latencia y throughput estimados: no disponibles de manera numerica en la informacion proporcionada; solo la afirmacion cualitativa de ser aproximadamente dos veces mas rapido que la v5 en CPU.
- Cuantizacion: el autor desaconseja la cuantizacion dinamica INT8 por degradacion fuerte de resultados; recomienda plena precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nomos-ner-fr v6 | 67,5 M | 288 tokens de entrenamiento; ventanas de ~1.000 caracteres | NER de PII juridica en frances | MIT | Hugging Face, safetensors y ONNX |
| Anonym-IA/V2-camembert-ner-pii-french | no disponible en la informacion | no disponible | NER de PII en frances (base de las versiones v1-v5) | no disponible en la informacion | Hugging Face |
| DistilCamemBERT (base) | no disponible en la informacion | no disponible | Modelo base en frances, sin cabeza NER | MIT | Hugging Face |
| CamemBERT | no disponible en la informacion | no disponible | Modelo base en frances | MIT | Hugging Face |

Los modelos comparables en la misma categoria concreta (NER de PII en frances) no tienen datos publicados de rendimiento en la informacion disponible. Como referencia, nomos-ner-fr hereda la arquitectura de DistilCamemBERT y se presenta como una especializacion juridica con 31 etiquetas focalizadas en pseudonimizacion, frente a versiones anteriores con 40 familias de entidades.

## Limitaciones y advertencias

- El modelo deja pasar entidades, especialmente sociedades con denominaciones inusuales, siglas, lugares citados de forma aislada y lenguaje coloquial de mensajes informales.
- Un texto procesado por este modelo no esta anonimizado: es una primera pasada que requiere revision humana cualificada antes de cualquier comunicacion, publicacion o transmision a terceros.
- No se ofrece garantia de exhaustividad en la deteccion, con especial relevancia para el RGPD y el secreto profesional.
- Solo soporta frances.
- La ventana de entrenamiento de 288 tokens obliga a trocear documentos largos en ventanas de ~1.000 caracteres con solapamiento de 250; no se garantiza continuidad de entidades entre ventanas.
- No etiqueta numeros SIREN ni SIRET (se recomienda regex).
- No distingue instituciones publicas de organizaciones privadas.
- La cuantizacion dinamica INT8 degrada fuertemente los resultados; el autor recomienda plena precision.
- Los datos de evaluacion incluyen consulta previa de los totales del conjunto de verificacion, lo que introduce riesgo de fuga sobre la metrica.
- Los resultados se obtuvieron con reglas adicionales en el motor NOMOS; el modelo aislado rinde peor.
- El propio autor califica la version como experimental (v6).
- Aunque la licencia MIT permite uso comercial, la responsabilidad sobre el cumplimiento normativo recae en quien despliega el modelo, no en el autor.
- La model card declara `inference: false`, por lo que no hay endpoint gestionado en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nomos-aiCO/nomos-ner-fr
- Base DistilCamemBERT: https://huggingface.co/cmarkea/distilcamembert-base
- Version previa usada como base de las v1-v5: https://huggingface.co/Anonym-IA/V2-camembert-ner-pii-french
- CamemBERT (proyecto original): https://camembert-model.fr/
- Resultados de la busqueda web: no se encontraron enlaces directamente relacionados con el modelo (los resultados devueltos corresponden a la marca de relojes NOMOS Glashutte y a un despacho de abogados con el mismo nombre, sin relacion con el modelo).
