# pmgiessler/pii-de-dialog-v1

## Resumen

pmgiessler/pii-de-dialog-v1 es un modelo de clasificacion de tokens (token classification) especializado en la deteccion de informacion personal identificable (PII) en conversaciones en aleman. Lo desarrolla el usuario independiente pmgiessler y parte de un ajuste fino (fine-tuning) sobre bardsai/eu-pii-anonimization-multilang-v3, un modelo multilingue de anonimizacion para la Union Europea. Su proposito es servir como componente de des-identificacion en pipelines de datos conversacionales, especialmente en transcripciones de ASR (reconocimiento automatico del habla), donde la deteccion de nombres, direcciones, telefonos o identificadores es un requisito de cumplimiento del RGPD.

El modelo emplea la arquitectura ModernBERT, un transformer encoder con atencion optimizada, y cuenta con 307.572.535 parametros totales (aproximadamente 307 millones), lo que lo situa en la gama de encoders de tamano medio aptos para inferencia en CPU y GPU de consumo. Esta especializado exclusivamente en aleman (codigo de idioma `de`) y su tarea es la clasificacion BIO de entidades PII dentro de dialogos.

Es relevante porque la mayoria de los modelos de PII estan entrenados sobre texto escrito y rinden peor sobre transcripciones habladas, con disfluencias, puntuacion ausente y errores de ASR. Este modelo se presenta explicitamente orientado a ese dominio, aunque su adopcion es todavia muy baja (2 descargas y 0 likes en el momento de la consulta) y el acceso esta restringido mediante gating en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, token classification) |
| Parametros totales | 307.572.535 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1.3 GB |
| Tarea (pipeline) | token-classification |
| Modelo base | bardsai/eu-pii-anonimization-multilang-v3 |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, una familia de encoders transformer que incorpora mejoras de eficiencia respecto a BERT clasico: atencion con rotatory positional embeddings (RoPE), alternancia entre atencion global y local, y kernels optimizados para secuencias largas. Al ser un modelo de token classification, la cabeza de salida produce etiquetas por token (esquema BIO u equivalente) para marcar entidades PII dentro del texto.

El entrenamiento parte del modelo bardsai/eu-pii-anonimization-multilang-v3 mediante fine-tuning. Segun los tags del repositorio, los datos de entrenamiento incluyen DataikuNLP/kiji-pii-training-data, gretelai/synthetic_pii_finance_multilingual y ai4privacy/pii-masking-openpii-1m. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion final del dataset tras el filtrado, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en token classification). Tampoco se documenta en la informacion disponible ninguna innovacion adicional mas alla del uso de ModernBERT y del ajuste al dominio de dialogo/ASR.

## Capacidades

- Deteccion de entidades PII en texto aleman mediante etiquetado por token (token classification).
- Orientacion especifica a dialogos y transcripciones de ASR, segun el nombre y los tags del modelo.
- Etiquetado de categorias PII propias del dataset ai4privacy (nombres, direcciones, telefonos, identificadores, datos financieros, etc., segun el esquema heredado del modelo base).
- Integracion directa con la libreria transformers mediante `AutoModelForTokenClassification` y `pipeline("token-classification")`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling: es un encoder discriminativo.
- Capacidad multilingue limitada: solo aleman declarado, aunque el modelo base sea multilingue.

## Casos de uso

- Anonimizacion de transcripciones de call centers: el modelo etiqueta nombres, telefonos y direcciones en transcripciones ASR en aleman antes de almacenarlas o enviarlas a sistemas analiticos, reduciendo el riesgo de incumplimiento del RGPD.
- Preprocesado de datasets conversacionales para entrenamiento: se aplica sobre corpus de dialogos alemanes para enmascarar PII antes de reutilizar los datos en el entrenamiento de otros modelos.
- Cumplimiento en pipelines de datos de salud o finanzas: deteccion de identificadores personales en notas de voz o chats transcritos antes de la persistencia en bases de datos reguladas.
- Redaccion automatica en herramientas de soporte: integracion como paso previo a la indexacion o busqueda semantica de conversaciones, sustituyendo entidades por placeholders.
- Auditoria de fuga de datos: ejecucion por lotes sobre repositorios de transcripciones para localizar segmentos con PII no tratada.
- Enmascarado en tiempo casi real en aplicaciones de dictado o asistentes de voz: al ser un modelo de 307 M de parametros, puede desplegarse en CPU o GPU modesta, lo que permite su uso en entornos con requisitos de latencia moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos; en fp16/bf16, alrededor de 0,6 GB; en int8, en torno a 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16 (GTX 1650, T4, RTX 3060 en adelante); A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers con `pipeline("token-classification")`, Text Embeddings Inference no aplica (es clasificacion), ONNX Runtime, o servidores propios; vLLM y llama.cpp no estan orientados a este tipo de modelo encoder.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| pmgiessler/pii-de-dialog-v1 | 307 M | no disponible | de | Apache 2.0 | gated |
| bardsai/eu-pii-anonimization-multilang-v3 (base) | no disponible | no disponible | multilingue UE | no disponible en esta ficha | publico |
| ai4privacy/pii-masking-openpii-1m (dataset, no modelo) | no aplica | no aplica | multilingue | no disponible | publico |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en aleman; su uso sobre otros idiomas no esta validado y probablemente degrade.
- Al ser un encoder de clasificacion, puede heredar sesgos del dataset ai4privacy y del modelo base, especialmente en nombres y entidades de determinadas regiones o culturas.
- Riesgo de falsos negativos en PII poco frecuente o mal transcrita por ASR; no debe usarse como unica capa de proteccion en entornos regulados.
- Riesgo de falsos positivos sobre palabras comunes que coincidan con nombres propios.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatizacion en CI/CD.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base bardsai y de los datasets utilizados, cuyas licencias no se detallan en la informacion disponible.
- Comunidad y adopcion muy bajas (2 descargas, 0 likes): no hay validacion externa ni reportes de produccion.
- No se documenta la longitud maxima de contexto soportada, dato critico para dialogos largos.

## Enlaces

- Hugging Face: https://huggingface.co/pmgiessler/pii-de-dialog-v1
- Modelo base: https://huggingface.co/bardsai/eu-pii-anonimization-multilang-v3
- Dataset: https://huggingface.co/datasets/DataikuNLP/kiji-pii-training-data
- Dataset: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1m
