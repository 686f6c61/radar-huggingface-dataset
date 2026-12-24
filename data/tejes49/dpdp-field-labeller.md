# tejes49/dpdp-field-labeller

## Resumen

DPDP field labeller es un clasificador de texto de muy pequeño tamaño desarrollado por el usuario tejes49 en Hugging Face, orientado a inferir el tipo de dato personal que contiene un campo a partir únicamente de su nombre (por ejemplo `customer.mobNo` o `patient.abha_id`), sin necesidad de acceder a los valores almacenados. El modelo está pensado para el contexto regulatorio indio (Digital Personal Data Protection Act), con etiquetas específicas para identificadores como Aadhaar, PAN, GSTIN, UPI, ABHA y otros.

Técnicamente es una red neuronal a nivel de carácter con 600.641 parámetros (unos 2,4 MB en disco), que procesa el nombre del campo junto con sus dos ancestros más cercanos en la jerarquía del esquema. El sistema combina el modelo con reglas hechas a mano: cuando la confianza del modelo es inferior al 60 %, las reglas determinan la etiqueta final. Se distribuye en formato ONNX para inferencia ligera, con licencia Apache 2.0.

Su relevancia radica en que propone un enfoque de etiquetado de esquemas para flujos de gobernanza de datos y cumplimiento normativo que funciona en CPU, sin datos de entrenamiento sensibles y con un coste de despliegue mínimo. No obstante, el propio autor advierte de que se trata de una herramienta de sugerencia, no de una solución de cumplimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal a nivel de caracter (char-CNN segun los tags del Hub); procesa el nombre del campo y sus dos padres mas cercanos |
| Parametros totales | 600.641 (~2,4 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |
| Libreria | ONNX |
| Pipeline | Text-classification |
| Etiquetas de salida | AADHAAR, PAN, GSTIN, UPI, PHONE, EMAIL, NAME, ADDRESS, DOB, BANK_ACCOUNT, CARD, GOVT_ID, HEALTH, BIOMETRIC, DEMOGRAPHIC, ONLINE_ID, NONE |

## Arquitectura y entrenamiento

El modelo es una red neuronal a nivel de carácter de aproximadamente 600.000 parámetros que recibe el nombre de un campo (por ejemplo `customer.homeAddress.pinCode`) junto con sus dos ancestros más próximos en el esquema. La salida es una etiqueta entre 17 posibles (16 categorías de datos personales más `NONE`) acompañada de una puntuación de confianza. La inferencia se expone vía ONNX, lo que permite ejecutarla en CPU sin GPU.

El sistema de etiquetado es híbrido: el modelo propone, pero si la confianza es inferior al 60 %, entran en juego reglas escritas a mano que deciden la etiqueta final. El entrenamiento se realizó con aproximadamente 70.000 nombres de campo sintéticos únicos construidos a partir de listas de palabras, más nombres de campo reales no personales extraídos de ocho proyectos open source (Apache Fineract, Apache Kafka, Spring PetClinic, OpenMRS, Kill Bill, ThingsBoard, Shopizer y Hyperswitch). No se utilizó ningún dato personal, solo nombres de campos. No se informa de fases de RLHF ni de ajuste por DPO, ni de detalles de composición del dataset más allá de lo indicado.

## Capacidades

- Clasificación de nombres de campos de esquema en 17 etiquetas: AADHAAR, PAN, GSTIN, UPI, PHONE, EMAIL, NAME, ADDRESS, DOB, BANK_ACCOUNT, CARD, GOVT_ID, HEALTH, BIOMETRIC, DEMOGRAPHIC, ONLINE_ID y NONE.
- Inferencia a partir únicamente del nombre del campo y sus dos ancestros, sin requerir el valor almacenado ni acceso a la base de datos.
- Soporte para nombres de campo en inglés con notación de punto (por ejemplo `customer.mobNo`, `patient.abha_id`).
- Detección de identificadores específicos del ecosistema indio: Aadhaar, PAN, GSTIN, UPI, ABHA, IFSC (agrupado en BANK_ACCOUNT) y PIN codes (agrupado en ADDRESS).
- Fallback determinista mediante reglas cuando la confianza del modelo es inferior al 60 %.
- Despliegue en CPU gracias al formato ONNX y al tamaño reducido (2,4 MB).
- Salida con etiqueta, confianza y origen de la decisión (modelo o reglas).
- Distinción entre nombres de persona y nombres de entidad: `customer.name` se etiqueta como NAME mientras que `product.name` se etiqueta como NONE.
- No dispone de capacidades de generación de texto, visión, audio, razonamiento multi-paso, tool calling ni agentes.

## Casos de uso

- Inventario de datos personales en bases de datos relacionales: ejecutar el labeller sobre los nombres de columnas y tablas de un esquema (por ejemplo extraídos de `information_schema`) para obtener una lista preliminar de campos que podrían contener datos personales, antes de una revisión manual. Es adecuado porque funciona sobre nombres sin tocar los valores.
- Gobernanza y cumplimiento en preparación del DPDP Act indio:Etiquetar campos de un catálogo de datos para identificar Aadhaar, PAN, UPI, ABHA y similares, y priorizar revisiones humanas o controles de acceso adicionales. El modelo ofrece sugerencias con confianza, que un revisor debe validar.
- Triaje previo en pipelines de migración de datos: en un proceso de migración, clasificar automáticamente los campos antes de aplicar enumeración o seudonimización. La ventaja es el bajo coste de cómputo en CPU.
- Análisis de código abierto de terceros: revisar esquemas de proyectos open source indios (HCX, DIGIT, Frappe, Mosip) para inventariar campos sensibles en auditorías de seguridad o revisiones de privacidad. El propio autor lo evaluó sobre proyectos de este tipo.
- Clasificación de formularios y APIs: a partir de los nombres de campos de un JSON Schema o de un formulario, identificar qué datos personales se recogen y generar alertas de minimización de datos.
- Prototipado rápido de motores de descubrimiento de datos: integrar la librería Python `FieldLabeller` en un servicio de escaneo de metadatos, con salida (label, confidence, decided_by) para construir un catálogo con umbrales de confianza configurables.
- Filtrado de columnas en herramientas de anonimización: como etapa previa a enmascarado, clasificar columnas y decidir qué política aplicar (hash, redacción, tokenización) según la etiqueta sugerida.

## Benchmarks y rendimiento

Resultados sobre un conjunto final de 305 nombres de campo reales de 6 proyectos open source indios (Swasth-Digital-Health-Foundation/hcx-platform, egovernments/punjab-mgramseva, frappe/education, frappe/lending, mosip/esignet, mosip/pre-registration):

| Sistema (test final: 305 campos, 6 proyectos) | Precision | Recall | F1 |
|---|---|---|---|
| Reglas solo | 89.9 | 90.9 | 90.4 |
| Modelo solo | 84.2 | 96.6 | 89.9 |
| Combinado (el labeller completo) | 89.5 | 96.6 | **92.9** |

Notas del autor sobre la evaluación:

- La combinación etiquetó 3 campos personales como NONE; las reglas fallaron en 8.
- La mejora sobre las reglas es modesta y podría deberse en parte al azar con un test de este tamaño (la combinación acertó por sí sola en 13 campos, las reglas solas en 9).
- El test final se etiquetó antes de puntuarlo y se puntuó una sola vez; los tres ficheros `dev_test` se usaron durante el desarrollo, por lo que sus puntuaciones (94-97 F1) no son una estimación justa.
- Las etiquetas las asignó un asistente de IA sin revisión de un experto humano.
- Las muestras contienen deliberadamente muchos campos con apariencia probable de ser personales; en una muestra aleatoria los falsos positivos serían proporcionalmente mayores.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo tiene 600.641 parámetros y ocupa unos 2,4 MB, por lo que puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna debería ejecutarlo con latencia muy baja, aunque no se publican datos de latencia o throughput.
- Cabe en consumer GPU sin dificultad (y en CPU), dado su tamaño de 2,4 MB.
- Opciones de despliegue: ONNX Runtime (formato principal), con posibilidad de cargar los safetensors mediante frameworks habituales. No se documentan integraciones específicas con vLLM, Ollama, llama.cpp ni TGI (no aplican para un clasificador de este tamaño).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la misma categoría (clasificadores de nombres de campos para privacidad en el contexto del DPDP indio). Alternativas genéricas conocidas como Presidio (detector de PII sobre contenido textual) operan sobre los valores y no sobre nombres de campos, por lo que no son directamente intercambiables; no se han encontrado datos comparativos en la información proporcionada.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tejes49/dpdp-field-labeller | Clasificador char-CNN sobre nombres de campo | 600.641 | No disponible | Apache 2.0 | Hugging Face + GitHub |
| Otros comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ofrece sugerencias, no cumplimiento: un revisor humano debe validar las etiquetas, y `NONE` no demuestra que un campo sea inocuo.
- Solo lee nombres de campos: campos como `field_7` o `remarks` que contengan datos personales no se detectan.
- Solo procesa caracteres en alfabeto latino/inglés: un nombre en tamil o hindi devuelve NONE con confianza 0 y la marca `unreadable`.
- No etiqueta salarios, contraseñas, enlaces de contacto ni identificadores opacos como `customerId`, aunque algunos puedan ser datos personales.
- Errores frecuentes documentados: nombres de empresa que terminan en `name` y palabras como `agent`.
- Sesgo de evaluación: el test contiene muchos campos con apariencia personal; en una muestra real aleatoria la proporción de falsos positivos sería mayor.
- Las etiquetas de evaluación no fueron revisadas por un experto humano, sino asignadas por un asistente de IA; las métricas de `dev_test` están sesgadas por ser usadas durante el desarrollo.
- Las categorías (NAME, ADDRESS, HEALTH, BANK_ACCOUNT, etc.) son agrupaciones prácticas del autor y no corresponden a categorías definidas por el DPDP Act.
- Licencia Apache 2.0 permite uso comercial sin restricciones relevantes, pero la ausencia de benchmarks estándar y el tamaño del conjunto de evaluación limitan las garantías de rendimiento en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; se trata de un proyecto recién publicado (creado el 24-12-2026) sin validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tejes49/dpdp-field-labeller
- Repositorio GitHub (código, versión Java y tests): https://github.com/tejes49/dpdp-field-labeller
- Proyectos usados en test: https://github.com/Swasth-Digital-Health-Foundation/hcx-platform, https://github.com/egovernments/punjab-mgramseva, https://github.com/frappe/education, https://github.com/frappe/lending, https://github.com/mosip/esignet, https://github.com/mosip/pre-registration
- Proyectos usados en desarrollo: Bahmni/bahmni-core, NHA-ABDM/ABDM-wrapper, Sunbird-Lern/userorg-service, Sunbird-RC/sunbird-rc-core, avniproject/avni-server, egovernments/DIGIT-OSS, frappe/erpnext, frappe/health, frappe/hrms, mosip/id-repository, mosip/registration-client, nammayatri/nammayatri, ohcnetwork/care, resilient-tech/india-compliance (todos en GitHub con el patrón `https://github.com/<organizacion>/<repo>`)
