# tnsystems/pii-mask

## Resumen

pii-mask es un modelo de clasificación de tokens (token-classification) especializado en la detección y enmascaramiento de información personal identificable (PII) en textos financieros en inglés y francés. Lo desarrolla tnsystems, un estudio con sede en París, y se distribuye con licencia MIT a través de Hugging Face. El modelo resuelve un problema concreto: filtrar identificadores sensibles antes de que el texto salga del perímetro de la organización, ya sea en una llamada a un LLM, en la exportación de un ticket o en una línea de log.

Técnicamente es un fine-tuning de mmBERT-base (307 millones de parámetros, licencia MIT), un encoder multilingüe moderno de la familia ModernBERT. El modelo resultante tiene 307.551.003 parámetros y está pensado para ejecutarse en CPU: el autor reporta unos 22 ms por documento, lo que lo hace viable en pipelines de preprocesado sin GPU dedicada.

Su relevancia actual radica en que combina un coste de inferencia muy bajo con una calidad que, según los datos del autor, supera ampliamente a alternativas open source como Presidio y se acerca a detectores basados en LLM de gran tamaño, pero sin salir del perímetro y sin coste por llamada. Está orientado a entornos regulados (GDPR) y a flujos financieros y bancarios donde el enmascaramiento previo es un requisito de cumplimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmBERT-base) |
| Parametros totales | 307.551.003 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el autor recomienda trocear textos de más de ~500 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors; ejecutable en CPU) |
| Idiomas soportados | inglés (en), francés (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, construido sobre mmBERT-base (307M parámetros, licencia MIT). Se emplea como cabecera de clasificación de tokens para etiquetado de entidades (NER orientado a PII). Al ser un encoder bidireccional, no genera texto: produce etiquetas por token que luego se agregan en entidades mediante estrategias como `aggregation_strategy="simple"`.

El entrenamiento se realizó exclusivamente con datos sintéticos: documentos financieros (reclamaciones, correos y chats de soporte, formularios KYC, descripciones de transacciones, documentación de crédito) con paráfrasis generadas por LLM y ruido añadido. Las etiquetas son exactas por construcción y los identificadores incluyen checksums válidos. No se usó ningún dato real de clientes. El autor indica un único entrenamiento con una sola semilla. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de clasificación). Una muestra pública del dataset está disponible en `tnsystems/fin-pii-synth`.

## Capacidades

- Detección de PII en texto en inglés y francés: IBAN, BIC, números de tarjeta, números de cuenta, identificadores nacionales, identificadores fiscales, carteras de criptomonedas, secretos (contraseñas, claves), nombres, direcciones, correos electrónicos, teléfonos y fechas de nacimiento.
- Enmascaramiento selectivo: está entrenado para dejar legibles fechas, importes, referencias de pedido, tarjetas ya enmascaradas y números de atención al cliente, evitando el sobremascarado que destruye el texto.
- Clasificación de tokens con agregación de entidades (pipeline `token-classification` de transformers).
- Ejecución en CPU con latencia baja (unos 22 ms por documento según el autor).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de etiquetado, no un LLM generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Enmascaramiento previo a llamadas a LLM: el modelo se sitúa delante de un pipeline que envía texto a un modelo generativo externo, sustituyendo IBAN, tarjetas y nombres por placeholders antes de la llamada. Es adecuado por su latencia de ~22 ms en CPU y porque evita que la PII salga del perímetro.
- Cumplimiento GDPR en exportaciones y logs: se integra en el proceso de exportación de tickets o en la escritura de líneas de log para redactar identificadores personales antes de persistirlos o compartirlos.
- Preprocesado de correos y chats de soporte financiero: detecta y enmascara datos de clientes en conversaciones multi-turno antes de que se procesen por sistemas analíticos o de triaje.
- Procesamiento de formularios KYC: identifica identificadores nacionales, fiscales y fechas de nacimiento en documentación de alta de clientes, dejando intactos importes y referencias necesarias para la revisión.
- Detección de secretos en texto libre: localiza contraseñas y claves que aparecen en descripciones de incidencias o tickets, permitiendo su redacción antes de almacenarlos.
- Filtro de entrada en entornos regulados con requisitos de residencia de datos: al ejecutarse localmente y en CPU, encaja en arquitecturas donde no se permite enviar datos a servicios externos.
- Auditoría y revisión humana asistida: como primera pasada de redacción en flujos críticos, con verificación humana o por reglas posterior, tal como recomienda el propio autor.

## Benchmarks y rendimiento

Datos publicados por el autor. El conjunto de test independiente tiene 150 documentos etiquetados por otro LLM sin revisión humana. "Leak" es la proporción de documentos donde al menos un identificador clave queda sin enmascarar; "false masks" es la proporción de valores que deben permanecer legibles pero se enmascararon.

| Sistema | F1 estricto | Leak [IC 95%] | False masks | Tiempo mediano por documento |
|---|---|---|---|---|
| pii-mask (este modelo, CPU) | 0.879 | 15/146 = 10% [6%, 16%] | 3.9% | 22 ms |
| Presidio + reglas de checksum | 0.541 | 92/146 = 63% | 65% | 11 ms |
| OpenAI privacy-filter + reglas de checksum | 0.665 | 9/146 = 6% | 75% | 756 ms |
| Mistral Small 3.2 (24B) como detector | 0.970 | 1/146 = 1% | 1.3% | 1.4 s, coste por llamada |
| gpt-oss-120b como detector | 0.960 | 1/146 = 1% | 0% | 4.1 s, coste por llamada |

En el conjunto de validación propio del autor (800 documentos): F1 estricto 0.872, leak 5.4% y false masks 1.6%. El punto débil declarado es ACCOUNT_NUMBER, con recall de 0.68 en el conjunto independiente, especialmente en secuencias de dígitos tipo placeholder como `1234567890123456`.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo está diseñado para ejecutarse en CPU. En GPU, 307M parámetros en fp32 ocupan aproximadamente 1,2 GB de VRAM; en fp16, unos 0,6 GB.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM si se desea acelerar; no obstante, el caso de uso principal es CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: pipeline `token-classification` de transformers, servidores de inferencia compatibles con transformers (por ejemplo TGI), y exportación a ONNX para CPU. No se documenta soporte GGUF ni llama.cpp en la información disponible.
- Latencia y throughput: unos 22 ms por documento en CPU según el autor; el tamaño del repositorio es de 1,3 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 estricto (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pii-mask | 307M | no disponible (~500 tokens recomendados) | 0.879 | MIT | Hugging Face |
| Presidio + reglas de checksum | basado en reglas y NER | no aplica | 0.541 | open source | open source |
| OpenAI privacy-filter + reglas | no disponible | no disponible | 0.665 | no disponible | servicio |
| Mistral Small 3.2 (24B) como detector | 24B | no disponible | 0.970 | no disponible | servicio de pago |
| gpt-oss-120b como detector | 120B | no disponible | 0.960 | no disponible | servicio de pago |

La comparación se basa en los resultados publicados por el autor sobre su propio conjunto de test; no se dispone de evaluaciones independientes de terceros.

## Limitaciones y advertencias

- Entrenamiento y test sintéticos: el texto real de clientes diferirá, por lo que debe probarse sobre documentos propios antes de producción.
- El conjunto de test independiente es pequeño (150 documentos) y sus etiquetas provienen de un LLM sin revisión humana.
- Un único entrenamiento con una sola semilla: no hay estimación de varianza entre ejecuciones.
- Textos de más de ~500 tokens deben trocearse en fragmentos.
- Punto débil conocido en ACCOUNT_NUMBER (recall 0.68 en el test independiente), especialmente con secuencias de dígitos tipo placeholder.
- Un modelo de redacción reduce el riesgo, no lo elimina: se recomienda mantener verificación humana o por reglas en flujos críticos.
- Solo inglés y francés; no se documenta soporte de otros idiomas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos negativos (PII no detectada) y de falsos positivos (sobremascarado), aunque el autor reporta false masks del 3.9% en el test independiente.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datos sintéticos y del modelo base mmBERT-base (también MIT).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tnsystems/pii-mask
- Modelo base mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de muestra: https://huggingface.co/datasets/tnsystems/fin-pii-synth
- Sitio del autor: https://tnsystems.ai
- Contacto: info@tnsystems.ai
