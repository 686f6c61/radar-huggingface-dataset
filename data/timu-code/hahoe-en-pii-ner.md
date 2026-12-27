# Timu-code/hahoe-en-pii-ner

## Resumen

hahoe-en-pii-ner es un modelo de reconocimiento de entidades nombradas (NER) especializado en detectar datos personales (PII) en textos en ingles. Lo desarrolla Timu-code como componente del proyecto Hahoe, una herramienta que enmascara datos personales en el navegador antes de enviar el texto a un chatbot de IA.

El modelo parte de MiniLM-L12-H384-uncased (33,2 millones de parametros) y se ha ajustado mediante fine-tuning para identificar 23 categorias de datos sensibles, desde nombres y correos electronicos hasta numeros de tarjeta, secretos y documentos de identidad. Su principal valor practico es el despliegue en cliente: la version ONNX cuantizada a 4 bits ocupa 18 MB, lo que permite cargarla directamente en una pagina web a traves de Transformers.js sin enviar los datos a un servidor.

La relevancia actual radica en la creciente demanda de tecnicas de privacidad en el borde (edge privacy) para aplicaciones de IA generativa: enmascarar PII antes de que el texto salga del dispositivo reduce la exposicion de datos personales frente a proveedores de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM-L12-H384-uncased) |
| Parametros totales | 33.234.095 (33,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrada recomendada de hasta 600 caracteres) |
| Tipos de cuantizacion | 4 bits (ONNX cuantizado, 18,0 MB); pesos PyTorch en fp16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de MiniLM-L12-H384-uncased, con 12 capas, dimension oculta de 384 y un cabezal de clasificacion de tokens con 47 etiquetas BIO (23 categorias de PII con prefijos B- e I-, mas O). Una particularidad destacable es el uso de los token_type_ids para codificar informacion morfologica superficial del token (mayusculas, token en inicio de linea o tras tabulacion), compensando que el tokenizer pasa el texto a minusculas e ignora saltos de linea.

El entrenamiento fue en tres fases segun la model card: primero, tres modelos mayores (dos ELECTRA-large y uno ELECTRA-base) se entrenaron con 135.227 fragmentos etiquetados de hasta 1.200 caracteres; despues, estos modelos generaron predicciones sobre esos fragmentos y sobre 75.000 adicionales sin etiquetas; finalmente, este modelo aprendio a partir de las etiquetas emitidas por los modelos mayores (esquema de destilacion). Los datasets citados incluyen nvidia/Nemotron-PII, gretelai/gretel-pii-masking-en-v1, DataikuNLP/kiji-pii-training-data, GateNLP/broad_twitter_corpus, leondz/wnut_17 y OpenAssistant/oasst1.

## Capacidades

- Deteccion de 23 tipos de PII en ingles: NAME, EMAIL, BIRTHDATE, PHONE, ADDRESS, ZIPCODE, NATIONAL_ID, PASSPORT, DRIVER_LICENSE, VEHICLE_NUMBER, CARD_NUMBER, CARD_EXPIRY, CVC, ACCOUNT_NUMBER, SECRET, USER_ID, GENERIC_ID, IP_ADDRESS, URL, ATTRIBUTE, ORGANIZATION, PLACE y DATE.
- Etiquetado NER con esquema BIO de 47 etiquetas.
- Procesamiento de textos de hasta 600 caracteres o 512 tokens por pasada.
- Uso en navegador mediante Transformers.js con cuantizacion ONNX de 4 bits.
- Deteccion de datos de multiples paises (codigos postales, numeros de identificacion nacional, IBAN, matriculas y VIN).
- No soporta tool calling, agentes, vision ni audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Enmascarado de PII en el navegador antes de enviar texto a un chat de IA: el modelo se carga via Transformers.js (18 MB) y sustituye nombres, telefonos y tarjetas por marcadores antes de la peticion, evitando que datos personales salgan del dispositivo.
- Cumplimiento RGPD/GDPR en formularios y logs: analisis de campos de texto libre para detectar y anonimizar datos personales antes de almacenarlos o enviarlos a sistemas externos.
- Redaccion de documentos legales o medicos: policia previa (pre-flight) que senaliza o elimina identificadores antes de procesar el documento con modelos generativos en la nube.
- Filtrado de datos en pipelines de analitica: clasificacion previa de registros de soporte o correos para retirar PII antes de alimentar datasets o modelos internos.
- Deteccion de secretos debil en textos: identificacion de contrasenas, PINs, codigos y API keys en logs o transcripciones tecnicas mediante la etiqueta SECRET.
- Sistemas de redaccion para investigacion con datos de redes sociales o corpus de Twitter: uso de las categorias de identificadores genericos y nombres para evaluar o filtrar corpus antes de su publicacion.
- Prevencion de fugas en entornos educativos o de pruebas: escaneo de enunciados o datasets para comprobar si contienen datos personales antes de compartirlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en CPU/GPU. Con pesos fp16 (~66 MB) cabe holgadamente en cualquier GPU; la cuantizacion ONNX de 4 bits ocupa 18,0 MB.
- GPU recomendadas: no requiere GPU para inferencia; funciona en CPU con latencia interactiva. Cualquier GPU consumer (RTX 3060 o superior) ejecuta el modelo con holgura.
- Ejecucion en navegador: Transformers.js 4.3 con `dtype: 'q8'` sobre `onnx/model_quantized.onnx`.
- Opciones de despliegue: Transformers.js (navegador), Hugging Face Transformers (PyTorch), y ONNX Runtime para servidor o edge.
- Latencia y throughput estimados: no disponibles.
- Tamano total del repositorio: 0,1 GB.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion disponible. La model card menciona hahoe-ko-pii-ner (variante coreana del mismo proyecto) y el modelo base MiniLM-L12-H384-uncased, pero no se proporcionan datos de rendimiento para efectuar comparativas numericas.

| Modelo | Parametros | Contexto | Uso principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hahoe-en-pii-ner | 33,2 M | 512 tokens | NER de PII en ingles | Apache 2.0 | Hugging Face |
| hahoe-ko-pii-ner | no disponible | no disponible | NER de PII en coreano | no disponible | Hugging Face |
| MiniLM-L12-H384-uncased | 33,2 M | 512 tokens | Encoder general (base) | MIT (origen) | Hugging Face |

## Limitaciones y advertencias

- Cobertura limitada al ingles; no se garantiza deteccion de PII en otros idiomas.
- Ventana de contexto de 512 tokens: textos mas largos deben dividirse previamente.
- El tokenizer pasa el texto a minusculas e ignora saltos de linea, lo que degrada la precision; el modelo requiere reinyectar informacion de capitalizacion y posicion via token_type_ids con codigo personalizado para obtener el maximo rendimiento.
- Con la agregacion `simple` de Transformers.js el resultado devuelve texto en minusculas y agrega espacios alrededor de signos, y fija token_type a 0, omitiendo algunos valores respecto al pipeline Python de la model card.
- Riesgo de falsos positivos y negativos inherente a un modelo pequeno (33 M) entrenado por destilacion desde modelos mayores.
- Las categorias ORGANIZATION, PLACE y DATE se detectan pero Hahoe no las enmascara; el usuario debe decidir su tratamiento.
- Riesgo de alucinacion no aplicable (no genera texto), pero si de predicciones incorrectas en entidades ambiguas o formatos no vistos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta, recien publicado (enero 2026), por lo que no hay validacion comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero sin garantias; no se indica nada sobre sesgos fuera del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Timu-code/hahoe-en-pii-ner
- Proyecto Hahoe: https://github.com/Timu-code/hahoe
- Variante coreana: https://huggingface.co/Timu-code/hahoe-ko-pii-ner
- Modelo base: https://huggingface.co/microsoft/MiniLM-L12-H384-uncased
- Datasets citados: https://huggingface.co/datasets/nvidia/Nemotron-PII, https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1, https://huggingface.co/datasets/DataikuNLP/kiji-pii-training-data, https://huggingface.co/datasets/GateNLP/broad_twitter_corpus, https://huggingface.co/datasets/leondz/wnut_17, https://huggingface.co/datasets/OpenAssistant/oasst1
- Modelos de destilacion (ELECTRA): https://huggingface.co/google/electra-large-discriminator, https://huggingface.co/google/electra-base-discriminator
