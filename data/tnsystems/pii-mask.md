# tnsystems/pii-mask

## Resumen

pii-mask es un modelo de clasificación de tokens (token-classification) desarrollado por tnsystems (Paris) para detectar y enmascarar identificadores personales y financieros en textos en inglés y francés. Está afinado sobre mmBERT-base (307 millones de parámetros, licencia MIT) y se distribuye con licencia MIT. Su propósito es ejecutarse localmente, incluso en CPU, para redactar datos sensibles antes de que el texto salga del perímetro: antes de una llamada a un LLM, de una exportación de tickets o de una línea de log.

La versión 2.0 (17 de diciembre de 2026) se destila a partir de tres profesores LLM (Mistral Small 3.2, Qwen3.8-27B y gpt-oss-120b) con etiquetas suaves sobre 1.200 textos adicionales. Detecta IBAN, BIC, números de tarjeta, números de cuenta, identificadores nacionales, identificadores fiscales, carteras cripto, secretos (contraseñas, claves), nombres, direcciones, correos, teléfonos y fechas de nacimiento, y está entrenado para dejar legibles fechas, importes, referencias de pedido, tarjetas enmascaradas y números de atención al cliente.

Es relevante porque, según la model card, iguala en su conjunto de test independiente a LLM de 24B a 120B usados como detectores (0 de 146 documentos con fuga de identificador clave, frente a 15 de 146 en la v1.0), con un coste de unos 22 ms por documento en CPU y sin coste por llamada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmBERT-base) |
| Parametros totales | 307.551.003 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la model card recomienda trocear textos de más de ~500 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), francés (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT afinado para clasificación de tokens (NER orientado a PII) sobre mmBERT-base, con 307 millones de parámetros y licencia MIT. La tarea es etiquetado a nivel de token con agregación de entidades; el pipeline declarado es `token-classification` y la librería es `transformers`.

El entrenamiento combina dos fuentes. Primero, documentos financieros sintéticos generados por tnsystems (reclamaciones, correos y chats de soporte, formularios KYC, descripciones de transacciones, documentos de crédito) con paráfrasis y ruido generados por LLM; las etiquetas son exactas por construcción y los identificadores tienen checksums válidos. Una muestra pública es el dataset `tnsystems/fin-pii-synth`. Segundo, 1.200 textos adicionales en inglés y francés sobre temas nuevos, etiquetados por tres profesores LLM (Mistral Small 3.2, Qwen3.8-27B y gpt-oss-120b), donde el estudiante aprende de la proporción de profesores que marcaron cada token (etiquetas suaves). Se entrenaron tres semillas y tres tasas de aprendizaje, y se publica la mejor de tres semillas a la tasa elegida. No se usaron datos reales de clientes.

## Capacidades

- Detección de entidades PII y financieras: IBAN, BIC, números de tarjeta, números de cuenta, identificadores nacionales, identificadores fiscales, carteras cripto, secretos (contraseñas y claves), nombres, direcciones, correos electrónicos, teléfonos y fechas de nacimiento.
- Redacción selectiva: deja legibles fechas, importes, referencias de pedido, tarjetas enmascaradas y números de atención al cliente para no destruir el texto.
- Clasificación de tokens con etiquetas por entidad, agregables mediante `aggregation_strategy="simple"`.
- Multilingüe limitado a inglés y francés.
- Inferencia en CPU con latencia baja (unos 22 ms por documento según la model card).
- No dispone de tool calling, modo de razonamiento, visión ni audio: es un modelo de etiquetado, no generativo.

## Casos de uso

- Redacción previa a llamadas a LLM: pasar el texto por pii-mask antes de enviarlo a un modelo externo para eliminar IBAN, tarjetas y nombres, reduciendo la exposición de datos personales.
- Cumplimiento GDPR en exportaciones de tickets y logs: filtrar correos, teléfonos y direcciones antes de exportar registros de soporte o volcar líneas de log a sistemas de observabilidad.
- Atención al cliente en banca: enmascarar identificadores en correos y chats de reclamaciones manteniendo legibles importes, fechas y referencias de pedido, que son necesarios para la gestión.
- Procesamiento de formularios KYC: detectar identificadores nacionales, fiscales y direcciones en formularios antes de almacenarlos o compartirlos con terceros.
- Enmascarado de descripciones de transacciones: sustituir números de cuenta y tarjetas en extractos manteniendo visibles importes y fechas para análisis financiero.
- Anonimización de datasets sintéticos o de evaluación: preparar corpus de prueba en inglés y francés sin datos personales reales para entrenar o evaluar otros modelos.
- Filtro en pipelines de CI/CD o ETL: ejecutar el modelo en CPU dentro del propio perímetro para redactar documentos antes de que salgan a servicios externos, con coste nulo por llamada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test independiente (150 documentos, etiquetas revisadas a mano: 818 valores, 814 confirmados, 4 eliminados, 15 añadidos). "Leak" es la proporción de documentos con al menos un identificador clave sin enmascarar; "false masks" es la proporción de valores que deben quedar legibles y se enmascararon.

| Sistema | Strict F1 | Leak [IC 95%] | False masks | Tiempo mediano por documento |
|---|---|---|---|---|
| pii-mask v2.0 (CPU) | 0.958 | 0/146 = 0% [0%, 3%] | 0% (0/232) | 22 ms |
| pii-mask v1.0 | 0.888 | 15/146 = 10% [6%, 16%] | 3.9% | 22 ms |
| Presidio + reglas de checksum | 0.55 | 92/146 = 63% | 65% | 11 ms |
| OpenAI privacy-filter + reglas de checksum | 0.67 | 9/146 = 6% | 75% | 756 ms |
| Mistral Small 3.2 (24B) como detector | 0.97 | 1/146 = 1% | 1.3% | 1.4 s, pago por llamada |
| Qwen3.8 (27B) como detector | 0.97 | 2/146 = 1% | 0% | pago por llamada |
| gpt-oss-120b como detector | 0.96 | 1/146 = 1% | 0% | 4.1 s, pago por llamada |

En el conjunto held-out propio (800 documentos, 573 con identificadores clave): strict F1 0.904, leak 12/573 = 2.1% [1.2%, 3.6%] (v1.0: 5.4%), false masks 0.9% (v1.0: 1.6%). La clase más débil es PERSON, con recall 0.92 en el conjunto independiente, principalmente nombres de pila aislados en saludos y firmas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 307 millones de parámetros en fp32 el peso ronda 1,2 GB, y en fp16/bf16 unos 0,6 GB (estimación a partir del número de parámetros, no publicada).
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse en CPU.
- Cabe en cualquier GPU de consumo, incluso en CPU sin GPU, según la model card.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), con integración compatible con endpoints del Hub (`endpoints_compatible`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unos 22 ms por documento en CPU según la model card; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| pii-mask v2.0 | Encoder token-classification | 307M | en, fr | MIT | Strict F1 0.958, leak 0%, 22 ms en CPU |
| Presidio + reglas de checksum | Reglas + NER | no disponible | multilingüe | MIT (open source) | Strict F1 0.55, leak 63%, false masks 65% |
| OpenAI privacy-filter + reglas | Detector | no disponible | no disponible | no disponible | Strict F1 0.67, leak 6%, false masks 75%, 756 ms |
| Mistral Small 3.2 (24B) como detector | LLM generativo usado como detector | 24B | multilingüe | no disponible en la información | Strict F1 0.97, leak 1%, 1,4 s, pago por llamada |
| gpt-oss-120b como detector | LLM generativo usado como detector | 120B | multilingüe | no disponible en la información | Strict F1 0.96, leak 1%, 4,1 s, pago por llamada |

## Limitaciones y advertencias

- Entrenamiento y test sintéticos: el texto real de clientes será distinto; hay que probar el modelo con documentos propios antes de desplegarlo.
- El conjunto de test independiente es pequeño (150 documentos, un único revisor humano) y fue escrito por gpt-oss-120b, que también es uno de los profesores; el estudiante puede compartir sus hábitos. La afirmación de "igualar a los LLM" aplica a ese conjunto, no es una garantía general.
- La semilla se eligió sobre el conjunto held-out propio, por lo que el 2,1% de fuga es optimista; las otras dos semillas fugaron un 5,8% y un 8,0%.
- Textos de más de unos 500 tokens deben trocearse en fragmentos.
- Un modelo de redacción reduce el riesgo, no lo elimina: conviene mantener una comprobación humana o por reglas en flujos críticos.
- Clase más débil: PERSON (recall 0.92 en el conjunto independiente), sobre todo nombres de pila aislados en saludos y firmas.
- Solo inglés y francés; no hay soporte declarado para otros idiomas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datos y modelos base (mmBERT-base es MIT).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tnsystems/pii-mask
- Dataset de muestra: https://huggingface.co/datasets/tnsystems/fin-pii-synth
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Demo en navegador: https://demo.tnsystems.ai
- Web del autor: https://tnsystems.ai
- Contacto: info@tnsystems.ai
