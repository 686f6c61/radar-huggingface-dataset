# syntriq/tarn-german-pii-base

## Resumen

Tarn German PII base es un modelo de clasificación de tokens (token classification) especializado en la detección de datos personales en textos en alemán. Lo desarrolla Syntriq GmbH y se construye mediante fine-tuning sobre GeistBERT_base, un encoder tipo RoBERTa de 125 millones de parámetros adaptado previamente al alemán. El modelo resuelve un problema concreto y regulatoriamente sensible: identificar y permitir el enmascarado de información personal identificable (PII) en documentos germanoparlantes, un requisito habitual en flujos de cumplimiento del RGPD (DSGVO en alemán).

Su principal valor diferencial es la cobertura: detecta 19 tipos de entidad, incluyendo identificadores específicos del sistema administrativo alemán (Steuer-ID, Steuernummer, número de la seguridad social, seguro de salud, DNI, pasaporte, permiso de conducir, matrícula, LANR y BSNR) además de entidades genéricas como personas, direcciones, correo, teléfono, IBAN, tarjeta de crédito, IP, fecha de nacimiento y números de cliente. Emplea los nombres de entidad de Microsoft Presidio, de modo que puede integrarse directamente en pipelines de anonimización existentes sin remapeo.

El modelo se ha entrenado exclusivamente con datos sintéticos y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial. Con 125 millones de parámetros y un repositorio de 1,1 GB, está pensado para despliegue en CPU o GPU modesta, y el autor publica además una demo ejecutable en el navegador mediante transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (GeistBERT_base), token classification |
| Parametros totales | 125.424.423 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (ventana estándar de entrada del pipeline; el autor recomienda `stride=128` para textos largos) |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y exportación ONNX; no se documentan cuantizaciones específicas) |
| Idiomas soportados | Alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Etiquetas / salida | 19 etiquetas de entidad con nombres de Microsoft Presidio |
| Modelo base | GeistBERT/GeistBERT_base |
| Pipeline | token-classification |
| Descargas | 161 |
| Tamaño del repo | 1,1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo RoBERTa (GeistBERT_base) con una cabeza de clasificación de tokens para reconocimiento de entidades nombradas. GeistBERT es un modelo preentrenado específicamente para alemán, lo que proporciona una base léxica y morfológica adecuada para el dominio. La tarea se formula como etiquetado BIO/secuencial sobre 19 clases de entidad más la clase exterior (O).

El entrenamiento se realizó únicamente con datos sintéticos. Según la model card, los tipos de documento, el generador (un LLM distinto) y el conjunto de nombres y calles del benchmark de evaluación están fuera del conjunto de entrenamiento, aunque los valores de identificadores provienen de los mismos generadores que los datos de entrenamiento. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en token classification). La innovación principal no es arquitectónica sino de cobertura y compatibilidad: alineación con el esquema de entidades de Presidio y validación sobre un benchmark propio (`syntriq/german-pii-benchmark`) de 687 documentos y 26 tipos documentales.

## Capacidades

- Detección de 19 tipos de PII en alemán: PERSON, EMAIL_ADDRESS, PHONE_NUMBER, ADDRESS, DATE_OF_BIRTH, IBAN_CODE, CREDIT_CARD, IP_ADDRESS, CUSTOMER_ID, DE_TAX_ID, DE_TAX_NUMBER, DE_SOCIAL_SECURITY, DE_HEALTH_INSURANCE, DE_ID_CARD, DE_PASSPORT, DE_FUEHRERSCHEIN, DE_KFZ, DE_LANR y DE_BSNR.
- Reconocimiento de identificadores administrativos alemanes específicos (Steuer-ID, Steuernummer, Rentenversicherungsnummer, Krankenversichertennummer, Personalausweis, Reisepass, Führerschein, matrícula, LANR, BSNR).
- Integración directa con Microsoft Presidio mediante configuración YAML y mapeo de etiquetas.
- Procesamiento de textos largos mediante ventana deslizante con `stride`, evitando la pérdida de entidades tras los primeros 512 tokens.
- Ejecución en navegador vía transformers.js (demo pública), sin envío de texto a servidores externos.
- Exportación ONNX para despliegue optimizado.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Anonimización de expedientes de recursos humanos: el modelo detecta nombres, direcciones, fechas de nacimiento, IBAN y números de la seguridad social en contratos y nóminas, permitiendo enmascarar antes de almacenar o compartir con terceros.
- Cumplimiento del RGPD/DSGVO en atención al cliente: integrado en Presidio, filtra PII de transcripciones de correo y chat antes de enviarlas a sistemas de analítica o a modelos generativos externos.
- Redacción de documentos legales y notariales: identifica partes, direcciones y números de identificación en escrituras y contratos para producir versiones públicas o pseudonimizadas.
- Preprocesamiento para entrenamiento de modelos: elimina PII de corpus alemanes antes de usarlos en fine-tuning, reduciendo riesgo de memorización de datos personales.
- Gestión documental en el sector sanitario: detecta números de asegurado (Krankenversichertennummer), LANR y BSNR en informes médicos y facturación, facilitando la desidentificación.
- Envío seguro de datos a proveedores cloud: como paso previo en pipelines ETL, enmascara identificadores alemanes antes de que los documentos salgan del perímetro de la organización.
- Verificación de matrículas y datos vehiculares: detecta DE_KFZ en partes de accidentes o expedientes de flotas para anonimizar antes de análisis.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `syntriq/german-pii-benchmark` (687 documentos, 26 tipos documentales no vistos en entrenamiento):

| Modelo | Tamaño | Etiquetas cubiertas | Masked recall | Masked precision | Strict F1 |
|---|---|---|---|---|---|
| syntriq/tarn-german-pii-base | 125M | 19 de 19 | 0,999 | 0,993 | 0,989 |
| bardsai/eu-pii-anonimization-multilang | no disponible | 10 de 19 | 0,978 | 0,772 | 0,677 |
| urchade/gliner_multi_pii-v1 | no disponible | 19 de 19 | 0,892 | 0,875 | 0,687 |
| openai/privacy-filter | no disponible | 5 de 19 | 0,887 | 0,671 | 0,462 |
| tabularisai/eu-pii-safeguard | no disponible | 12 de 19 | 0,788 | 0,892 | 0,539 |
| Presidio 2.2.366 (solo reconocedores alemanes) | reglas | reglas | 0,348 | 0,970 | 0,474 |

Resultados por etiqueta (strict F1) del modelo:

| Etiqueta | F1 | Soporte |
|---|---|---|
| PERSON | 0,992 | 2957 |
| ADDRESS | 0,992 | 1063 |
| EMAIL_ADDRESS | 0,997 | 961 |
| PHONE_NUMBER | 0,999 | 837 |
| CUSTOMER_ID | 0,938 | 469 |
| DATE_OF_BIRTH | 0,997 | 448 |
| IBAN_CODE | 1,000 | 262 |
| IP_ADDRESS | 0,988 | 166 |
| DE_TAX_ID | 0,983 | 141 |
| DE_ID_CARD | 0,964 | 110 |
| CREDIT_CARD | 1,000 | 103 |
| DE_KFZ | 0,995 | 97 |
| DE_HEALTH_INSURANCE | 1,000 | 80 |
| DE_TAX_NUMBER | 0,948 | 76 |
| DE_FUEHRERSCHEIN | 1,000 | 66 |
| DE_PASSPORT | 0,968 | 61 |
| DE_LANR | 0,981 | 51 |
| DE_SOCIAL_SECURITY | 0,980 | 49 |
| DE_BSNR | 0,962 | 38 |

Advertencia del autor: el benchmark es sintético y los valores de identificadores provienen de los mismos generadores que los datos de entrenamiento, por lo que documentos reales obtendrán puntuaciones inferiores. Se recomienda validar sobre una muestra propia.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,5 GB para los pesos (125M parámetros); en fp16, alrededor de 0,25 GB. Con overhead de activaciones y batch pequeño, cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; en entornos de servidor, T4, L4, A10, A100 o H100 no aportan ventaja significativa por el tamaño reducido.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU con latencia aceptable para lotes pequeños.
- Opciones de despliegue: pipeline de transformers, ONNX Runtime (incluido en el repo), integración con Microsoft Presidio, transformers.js para navegador, y servidores de inferencia estándar (TGI, vLLM) aunque el modelo es pequeño para justificar su uso.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño (125M, encoder), se espera inferencia de decenas de milisegundos por documento corto en GPU y de cientos de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Etiquetas PII | Masked recall | Strict F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| syntriq/tarn-german-pii-base | 125M | 512 tokens (con stride) | 19 | 0,999 | 0,989 | Apache 2.0 | Hugging Face, ONNX, demo navegador |
| bardsai/eu-pii-anonimization-multilang | no disponible | no disponible | 10 | 0,978 | 0,677 | no disponible | Hugging Face |
| urchade/gliner_multi_pii-v1 | no disponible | no disponible | 19 | 0,892 | 0,687 | no disponible | Hugging Face |
| openai/privacy-filter | no disponible | no disponible | 5 | 0,887 | 0,462 | no disponible | Hugging Face |
| Presidio 2.2.366 (reconocedores alemanes) | reglas | no aplica | reglas | 0,348 | 0,474 | MIT (Presidio) | open source |

La comparación se basa en el benchmark del propio autor; los modelos alternativos se evaluaron con mapeo de etiquetas y, en el caso de GLiNER, con ventanas solapadas. La cobertura de etiquetas penaliza el strict F1 de los competidores, por lo que el masked recall es la métrica más justa según el autor.

## Limitaciones y advertencias

- El benchmark de evaluación es sintético; el rendimiento en documentos reales será inferior al publicado. Es imprescindible validar con una muestra representativa del dominio propio.
- Solo soporta alemán; no debe usarse con textos en otros idiomas.
- La ventana de entrada es de 512 tokens; sin configurar `stride` se pierden entidades tras ese límite. El autor recomienda `stride=128` en el pipeline de transformers y `stride=16` en Presidio.
- Requiere postprocesado: recortar espacios en blanco de los spans y fusionar spans contiguos con la misma etiqueta.
- No detecta como PII nombres de empresas, ciudades aisladas, números de factura, números de expediente ni NIF-IVA (VAT IDs); quedan sin etiquetar por diseño del esquema.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación; la precisión enmascarada de 0,993 sugiere bajo ruido, aunque en dominios distintos puede degradarse.
- Sesgos: al entrenarse con datos sintéticos, puede no cubrir variantes ortográficas, dialectos, formatos regionales o nombres poco frecuentes de la población real.
- Licencia Apache 2.0 permite uso comercial, pero el cumplimiento normativo (RGPD) es responsabilidad del implementador; el modelo es una ayuda, no una garantía legal.
- El repositorio incluye exportación ONNX y safetensors; no se documentan cuantizaciones GGUF ni versiones para llama.cpp/Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syntriq/tarn-german-pii-base
- Demo en navegador (transformers.js): https://huggingface.co/spaces/syntriq/tarn-german-pii-demo
- Repositorio de código, script de evaluación y demo: https://github.com/Syntriq-GmbH/tarn
- Benchmark alemán de PII: https://huggingface.co/syntriq/german-pii-benchmark
- Modelo base GeistBERT: https://huggingface.co/GeistBERT/GeistBERT_base
- Microsoft Presidio: https://github.com/microsoft/presidio
