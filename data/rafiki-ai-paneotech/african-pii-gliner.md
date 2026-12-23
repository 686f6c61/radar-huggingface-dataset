# rafiki-ai-paneotech/african-pii-gliner

## Resumen

African PII recogniser es un modelo de reconocimiento de entidades nombradas (NER) especializado en datos personales presentes en mensajes de negocios africanos, desarrollado por Rafiki AI (PANEOTECH) como publicacion de investigacion. Se trata de un fine-tune de GLiNER sobre el modelo base urchade/gliner_multi_pii-v1, con un encoder de texto mdeberta-v3-base y aproximadamente 290 millones de parametros.

El modelo aborda un problema concreto: la deteccion de identificadores personales propios de paises africanos (numeros de telefono de una docena de paises, documentos nacionales de identidad de Kenia, Tanzania, Uganda, Ruanda, Nigeria, Sudafrica, Ghana y Senegal, el KRA PIN keniata, el BVN nigeriano, codigos de transacciones tipo M-Pesa, cuentas bancarias y direcciones locales) en ingles, kiswahili y frances. Es relevante porque la mayoria de los detectores de PII existentes estan entrenados para formatos occidentales y fallan con identificadores y direcciones africanas.

La arquitectura es la de GLiNER: un modelo de etiquetado de spans zero-shot que permite especificar las etiquetas en tiempo de inferencia. El modelo se distribuye en safetensors float32 (1,16 GB) bajo licencia Apache-2.0 y esta pensado para usarse junto a reconocedores basados en patrones y checksums (por ejemplo, Microsoft Presidio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (span-based NER zero-shot) con encoder mdeberta-v3-base |
| Parametros totales | 288.949.504 (~290 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32 safetensors) |
| Idiomas soportados | en, sw (kiswahili), fr |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32, 1,16 GB) |
| Modelo base | urchade/gliner_multi_pii-v1 (revision 1fcf13e8) |
| Pipeline | token-classification |
| Umbral de span | 0.9 (threshold.json) |
| Libreria | gliner (entrenado con 0.2.30) + torch |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLiNER: un encoder mdeberta-v3-base (MIT) que codifica el texto y las etiquetas de entidad consultadas en tiempo de inferencia, seguido de un modulo de puntuacion de spans que predice la probabilidad de que cada span corresponda a una de las etiquetas solicitadas. Esta formulacion permite usar etiquetas arbitrarias sin reentrenar, lo que resulta adecuado para un dominio tan especifico como los identificadores personales africanos.

El fine-tune parte de urchade/gliner_multi_pii-v1 (Apache-2.0), que a su vez deriva de urchade/gliner_multi-v2.1 y fue entrenado sobre urchade/synthetic-pii-ner-mistral-v1. El entrenamiento se realizo sobre 666 frases sinteticas generadas por un script con semilla a partir de plantillas escritas a mano en ingles, kiswahili y frances, con nombres y valores ficticios; 120 de esas frases son senuelos sin datos personales. Se entrenaron 240 pasos con batch 8, learning rate 1e-5 para el encoder y 3e-5 para el resto de capas, funcion de perdida focal (alpha 0.75, gamma 2), en CPU durante 14 minutos. El umbral de span de 0.9 se selecciono como el mejor F1 en una particion de validacion con precision de al menos 0.9.

## Capacidades

- Deteccion de entidades de datos personales con etiquetas configurables en tiempo de inferencia: `person`, `phone number`, `email address`, `national id number`, `tax identification number`, `bank verification number`, `mobile money transaction code`, `bank account number`, `address`.
- Reconocimiento de numeros de telefono de una docena de paises africanos.
- Reconocimiento de documentos nacionales de identidad: Kenia, Tanzania (NIDA), Uganda (NIN), Ruanda, Nigeria (NIN), Sudafrica, Ghana Card y Senegal.
- Reconocimiento de identificadores fiscales y financieros: KRA PIN (Kenia), BVN (Nigeria), codigos de transaccion tipo M-Pesa y numeros de cuenta bancaria.
- Reconocimiento de direcciones locales en formatos africanos (por ejemplo, "P.O. Box ...-00100", "Mtaa wa ..., nyumba namba ...", "Rue 10 x 15, Medina, Dakar").
- Soporte multilingue en ingles, kiswahili y frances.
- Capacidad zero-shot sobre etiquetas no vistas durante el entrenamiento, gracias a la formulacion GLiNER.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido (es un modelo de etiquetado de spans).

## Casos de uso

- Redaccion de datos personales antes de registrar mensajes: el modelo puede aplicarse como paso previo al logging de conversaciones de atencion al cliente para enmascarar nombres, telefonos, correos e identificadores nacionales antes de que los mensajes lleguen a sistemas de analitica o se compartan con terceros.
- Cumplimiento de proteccion de datos en mercados africanos: en despliegues que deben cumplir normativas locales de privacidad (por ejemplo, en Kenia o Nigeria), el modelo permite auditar y anonimizar textos de negocio antes de almacenarlos o procesarlos.
- Deteccion de identificadores financieros en mensajes de pago: el reconocimiento de codigos M-Pesa, BVN y numeros de cuenta bancaria permite enmascarar o extraer estos datos en flujos de conciliacion de pagos y soporte transaccional.
- Analisis de investigacion sobre PII en lenguas africanas: el modelo sirve como linea base para estudiar la deteccion de datos personales en kiswahili y en formatos de identificacion africanos, un area con poca cobertura en la literatura.
- Integracion con Microsoft Presidio: el modelo puede combinarse con reconocedores basados en patrones y checksums para cubrir identificadores de forma fija (como el KRA PIN o el NIN ruandes) que el modelo por si solo no detecta con fiabilidad.
- Enmascaramiento de direcciones en envios y logistica: el reconocimiento de direcciones locales africanas permite anonimizar direcciones de entrega en registros de pedidos y envios.
- Filtrado de datos en pipelines de anonimizacion previos a entrenamiento: el modelo puede usarse para marcar y eliminar PII de corpus de texto antes de reutilizarlos en entrenamiento de otros modelos.

## Benchmarks y rendimiento

Conjunto de prueba: 332 frases sinteticas en ingles, kiswahili y frances generadas el 22 de diciembre de 2026 por otro equipo con su propio generador y semilla (322 entidades y 24 frases senuelo con importes, numeros de pedido, de caja y de factura). Ninguna secuencia de seis palabras ni valor de identificador del conjunto de prueba aparece en los datos de entrenamiento. Se cuenta como acierto una prediccion que solapa con el span gold y cuyo tipo pertenece a la misma familia (persona, telefono, correo, ID, codigo de dinero movil); direcciones, lugares y fechas no se evaluan. Medicion realizada el 23 de diciembre de 2026.

| Modelo | Recall | Precision | Aciertos en 24 senuelos | Recall en / fr / sw |
|---|---|---|---|---|
| urchade/gliner_multi_pii-v1, mismas etiquetas, umbral 0.5 (base) | 78 % | 86 % | 9 | 80 / 89 / 67 % |
| Este modelo, umbral 0.9 | 92 % | 96 % | 5 | 93 / 90 / 93 % |

| Recall por entidad | Base | Este modelo |
|---|---|---|
| Persona (53) | 53 | 53 |
| Telefono (53) | 50 | 52 |
| Correo (26) | 17 | 26 |
| ID nacional de Kenia (22) | 20 | 22 |
| KRA PIN de Kenia (22) | 0 | 11 |
| Codigo M-Pesa (22) | 13 | 19 |
| NIN de Nigeria (18) / BVN (18) | 17 / 13 | 18 / 18 |
| ID de Ruanda (26) | 13 | 16 |
| ID de Sudafrica (18) | 13 | 18 |
| NIDA de Tanzania (22) / NIN de Uganda (22) | 22 / 21 | 22 / 22 |

La particion de validacion (98 frases del mismo generador) dio precision 0.97 y recall 0.99, lo que refleja la cercania de los datos de validacion a los de entrenamiento y no la precision real.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~290 M de parametros en float32 (1,16 GB de pesos), la inferencia en GPU requiere aproximadamente 2-3 GB de VRAM contando activaciones y overhead.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el modelo cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en CPU: el autor indica un tiempo mediano de 0.30 s por frase en CPU, lo que lo hace viable en entornos sin GPU.
- Opciones de despliegue: la libreria `gliner` (version 0.2.30) con `torch` es la via oficial; tambien puede integrarse con Microsoft Presidio como reconocedor personalizado. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI (no es un modelo generativo).
- Latencia y throughput estimados: 0.30 s medianos por frase en CPU segun el autor; no se publican datos de latencia en GPU ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el test del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rafiki-ai-paneotech/african-pii-gliner | ~290 M | no disponible | Recall 92 %, precision 96 % | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| urchade/gliner_multi_pii-v1 | ~290 M (misma base) | no disponible | Recall 78 %, precision 86 % (umbral 0.5) | Apache-2.0 | Hugging Face (modelo base) |
| urchade/gliner_multi-v2.1 | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo base del anterior) |

La comparativa principal es contra su propio modelo base: el fine-tune mejora el recall de 78 % a 92 % y la precision de 86 % a 96 % en el conjunto de prueba sintetico del autor, con mejoras especialmente marcadas en KRA PIN (0 a 11 aciertos), correo (17 a 26) y codigo M-Pesa (13 a 19). No se dispone de comparativas con otros detectores de PII especializados en Africa en la informacion proporcionada.

## Limitaciones y advertencias

- La mitad de los KRA PIN se siguen perdiendo (11 de 22) y 10 de 26 identificadores ruandeses. Para identificadores con forma fija o checksum conviene usar patrones con verificacion junto al modelo, por ejemplo en Microsoft Presidio, y reservar el modelo para nombres, direcciones e identificadores escritos de forma laxa.
- Se producen 5 falsos positivos en 24 frases senuelo (numeros de caja, paybill, factura y pedido leidos como cuentas o identificadores).
- Los conjuntos de entrenamiento y prueba son ambos sinteticos (valores ficticios en formatos reales), cortos y limpios. Los mensajes reales contienen erratas, espaciado irregular y numeros partidos entre lineas; es imprescindible medir sobre datos propios antes de confiar en el modelo.
- La particion de validacion (precision 0.97, recall 0.99) refleja la cercania a los datos de entrenamiento, no la precision real.
- No debe usarse para demostrar que un texto no contiene datos personales: el recall no es del 100 %.
- Uso fuera de alcance: identificar personas, elaborar perfiles o cualquier uso que recoja datos personales en lugar de protegerlos.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y avisos; el modelo base y el encoder tienen licencias compatibles (Apache-2.0 y MIT), detalladas en el archivo NOTICE.
- Caveat de publicacion: el modelo se entreno con 26 correos generados con un dominio `.co.ke` que resulto ser un dominio registrado; los datos publicados usan `kenya.example`, pero el modelo se entreno con la cadena original.
- El codigo incluido en `code/` es solo de lectura y no se ejecuta tal cual se publica (faltan helpers como `common.py`).
- El modelo tiene 0 descargas y 0 likes en el Hub, lo que indica que es una publicacion de investigacion reciente sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rafiki-ai-paneotech/african-pii-gliner
- Modelo base: https://huggingface.co/urchade/gliner_multi_pii-v1
- Modelo base del anterior: https://huggingface.co/urchade/gliner_multi-v2.1
- Dataset sintetico de entrenamiento: https://huggingface.co/urchade/synthetic-pii-ner-mistral-v1
- Encoder de texto: https://huggingface.co/microsoft/mdeberta-v3-base
- Repositorio GLiNER: https://github.com/urchade/GLiNER
- Microsoft Presidio: https://github.com/microsoft/presidio
- Paper de referencia (arXiv:2311.08526): https://arxiv.org/abs/2311.08526
