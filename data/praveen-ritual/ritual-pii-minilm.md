# praveen-ritual/ritual-pii-minilm

## Resumen

Ritual PII MiniLM es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en texto libre, JSON y código fuente. Lo publica el usuario praveen-ritual bajo el identificador `praveen-ritual/ritual-pii-minilm`, con una copia espejo en `Ritual-Net/ritual-pii-minilm`. Se trata de un finetune completo del checkpoint `crp4222/privaite-pii-minilm`, que a su vez se apoya en la arquitectura `microsoft/Multilingual-MiniLM-L12-H384`.

El modelo resuelve un problema concreto: etiquetar 15 tipos de entidad sensibles (nombres, direcciones, contactos, identificadores gubernamentales y financieros, secretos, etc.) con un coste computacional bajo, apto para inferencia en CPU. Con 117,5 millones de parámetros y una ventana de 256 tokens, está pensado para integrarse en pipelines de redacción, filtrado y cumplimiento normativo más que como modelo generativo.

Su relevancia actual radica en el empaquetado: además de los pesos en safetensors para Transformers, publica un grafo ONNX con cuantización dinámica INT8 por canal (118 MB) que corre en CPU con ONNX Runtime, lo que facilita el despliegue en entornos con recursos limitados. La licencia BSD-3-Clause permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (Multilingual-MiniLM-L12-H384): 12 capas, hidden size 384, 12 cabezas de atención |
| Parametros totales | 117.517.855 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (`model_max_length` del tokenizer) |
| Tipos de cuantizacion | Dinámica INT8 por canal (ONNX); pesos originales en safetensors sin cuantizar |
| Idiomas soportados | Multilingüe e inglés (según etiquetas de la model card) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (Transformers) y ONNX (`onnx/model_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT con 12 capas, dimensión oculta 384 y 12 cabezas de atención, heredado de `microsoft/Multilingual-MiniLM-L12-H384`. La cabeza de clasificación de tokens produce logits por token sobre el esquema de etiquetas BIO con 15 tipos de entidad: `PERSON`, `CONTACT`, `ADDRESS`, `GOV_ID`, `FINANCIAL`, `SECRET`, `NETWORK_ID`, `RECORD_ID`, `DATE_OF_BIRTH`, `DATE`, `LOCATION`, `ORGANIZATION`, `AGE`, `DEMOGRAPHIC` y `OTHER`.

El finetune parte de `crp4222/privaite-pii-minilm` (revisión `e5f6a01d465c9a2489a74a95ff1151359b759213`) y actualiza la red completa, incluidos los embeddings de tokens. Se realizó un barrido de hiperparámetros con cuatro configuraciones; la ganadora (run b) usó 2 épocas con learning rate 2e-5 y alcanzó un micro F1 de 0,8618 en el split de validación. El checkpoint seleccionado se exportó a ONNX con atención eager y se fusionó con `onnxruntime.transformers.optimizer` (`model_type="bert"`, 12 cabezas, hidden size 384); el archivo publicado es la versión INT8 dinámica por canal de ese grafo fusionado. No se detalla la composición exacta del dataset de entrenamiento ni el número de tokens utilizados.

## Capacidades

- Detección y etiquetado de 15 tipos de entidad PII en prosa, JSON y código fuente.
- Reconocimiento de nombres de persona, direcciones, ubicaciones, organizaciones y fechas.
- Detección de datos de contacto (email, teléfono) e identificadores gubernamentales y financieros.
- Identificación de secretos en texto: claves de API, contraseñas en texto plano y otros secretos.
- Detección de identificadores de red y de registro (`NETWORK_ID`, `RECORD_ID`).
- Etiquetado de atributos demográficos y de edad.
- Salida a nivel de token con scores por entidad, apta para umbralización configurable (por defecto 0,7 en el decodificador documentado).
- Inferencia en CPU mediante ONNX Runtime con grafo INT8.
- No soporta tool calling, agentes, visión ni audio; es un modelo exclusivamente de clasificación de tokens.

## Casos de uso

- Redacción de PII en logs y trazas: el modelo etiqueta nombres, emails, teléfonos e identificadores en texto de aplicaciones antes de persistirlo o enviarlo a un sistema de observabilidad, reduciendo el riesgo de filtrar datos personales.
- Cumplimiento de RGPD en pipelines de datos: integrado como paso previo al almacenamiento, permite detectar y enmascarar campos sensibles en documentos y registros, con umbral ajustable según la política de la organización.
- Anonimización de datasets para entrenamiento: al procesar corpus de texto antes de usarlos en el entrenamiento de otros modelos, se eliminan identificadores gubernamentales, financieros y de contacto.
- Filtrado de secretos en repositorios de código: la detección de `SECRET`, `API_KEY` y `PASSWORD_IN_TEXT` permite construir un escáner de commits o de código en producción que bloquee credenciales expuestas.
- Enmascaramiento en atención al cliente: en un pipeline de tickets o chats, el modelo marca datos personales en el texto entrante para que el sistema los oculte antes de mostrarlos a agentes o de enviarlos a un modelo generativo.
- Preprocesado para LLMs: como paso previo a un modelo generativo, se usa para sustituir entidades sensibles por marcadores y evitar que la información personal llegue al prompt.
- Auditoría de documentos JSON estructurados: al procesar campos de texto libre dentro de JSON, detecta PII que no está en campos claramente etiquetados y que podría pasar desapercibida en una validación por esquema.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre una muestra fija de 2.000 filas del split de test de `nvidia/Nemotron-PII` (semilla `random.Random(20261119)`), no usada en entrenamiento:

| Metrica | Modelo base (parent) | Este modelo |
|---|---:|---:|
| Precision | 0,8963 | 0,9330 |
| Recall | 0,8622 | 0,8735 |
| F1 | 0,8789 | 0,9023 |

Barrido de hiperparámetros (micro F1 exact-span en validación y comprobación HTTP separada de 400 documentos):

| Run | Epocas | Learning rate | Micro F1 validacion | HTTP micro F1 |
|---|---:|---:|---:|---:|
| a | 1 | 1e-5 | 0,8564 | 1,0000 |
| b | 2 | 2e-5 | 0,8618 | 1,0000 |
| c | 2 | 1e-5 | 0,8488 | 1,0000 |
| d | 2 | 2e-5 | 0,8508 | 1,0000 |

Recall por tipo de entidad destacado (gold / parent / este modelo): `PERSON` 2883/2911 frente a 2873/2911; `ADDRESS` 439/442 frente a 436/442; `FINANCIAL` 684/697 frente a 603/697 (+11,62 puntos); `AGE` 141/156 frente a 124/156 (+10,90 puntos); `RECORD_ID` 1052/1062 frente a 990/1062 (+5,84 puntos). El tipo `OTHER` no se detecta (0/254 en ambos modelos).

## Requisitos de hardware

- VRAM estimada: el modelo en fp32 ocupa aproximadamente 470 MB (117,5 M parámetros × 4 bytes); en INT8, unos 118 MB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU sin GPU.
- El grafo ONNX INT8 está diseñado para CPU; el batch dimension es 1, por lo que no admite batching nativo en esa exportación.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime con `CPUExecutionProvider`, y potencialmente vLLM/TGI para variantes encoder (aunque no es el caso de uso principal).
- Latencia y throughput: no se publican cifras concretas; el tamaño reducido y la cuantización INT8 sugieren latencias de pocos milisegundos por documento de 256 tokens en CPU moderna.
- El límite de 256 tokens obliga a trocear documentos largos en ventanas con solapamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ritual PII MiniLM | 117,5 M | 256 | Token classification PII | BSD-3-Clause | Hugging Face (Transformers + ONNX INT8) |
| crp4222/privaite-pii-minilm (parent) | no disponible | no disponible | Token classification PII | no disponible | Hugging Face |
| microsoft/Multilingual-MiniLM-L12-H384 | ~117 M | 512 | Encoder multilingüe base | MIT (según modelo original) | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables de detección de PII en la información proporcionada, por lo que la comparación de rendimiento se limita al modelo base (parent) recogido en la tabla de benchmarks.

## Limitaciones y advertencias

- Ventana de contexto de solo 256 tokens: documentos largos requieren troceado y pueden perder entidades en los bordes.
- El tipo `OTHER` no se detecta en absoluto (0/254 en la muestra evaluada).
- La detección de `NETWORK_ID` es muy baja (275/1028 de recall) y `GOV_ID` también presenta recall limitado (127/337); no debe confiarse en el modelo como única barrera para identificadores gubernamentales o de red.
- El modelo es un detector, no una determinación legal: los scores no constituyen una evaluación jurídica de cumplimiento.
- Riesgo de falsos positivos y negativos; el umbral (0,7 por defecto en el decodificador documentado) debe ajustarse a cada aplicación.
- Solo se declaran idiomas multilingüe e inglés; el rendimiento real en idiomas distintos del inglés no está cuantificado en la información disponible.
- El ONNX exportado tiene batch dimension 1, lo que limita el throughput en despliegues por lotes.
- Licencia BSD-3-Clause: permite uso comercial, pero exige conservar el aviso de copyright y la cláusula de no aval.
- No se documenta la composición del dataset de entrenamiento, lo que dificulta evaluar sesgos demográficos o de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/praveen-ritual/ritual-pii-minilm
- Copia espejo: https://huggingface.co/Ritual-Net/ritual-pii-minilm
- Modelo base del finetune: https://huggingface.co/crp4222/privaite-pii-minilm
- Arquitectura original: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- Dataset de evaluación: https://huggingface.co/datasets/nvidia/Nemotron-PII
