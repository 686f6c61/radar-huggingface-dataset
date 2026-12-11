# tinylens/pii-detection-small

## Resumen

`tinylens/pii-detection-small` es un modelo de deteccion de informacion personal identificable (PII) en texto en ingles, desarrollado por tinylens. Se trata de un modelo de clasificacion de tokens (token classification) construido sobre `google/electra-small-discriminator`, con 13,5 millones de parametros, que identifica y etiqueta fragmentos de texto correspondientes a datos personales como nombres, correos electronicos, telefonos, direcciones, numeros de tarjeta, SSN o fechas de nacimiento, entre un total de 55 tipos de entidad.

El modelo resuelve un problema concreto de privacidad: detectar PII antes de registrar, indexar o enviar texto a un LLM, permitiendo enmascarar o redactar esos datos. Su relevancia radica en la combinacion de tamano muy reducido (14M parametros) con una precision declarada de F1 estricto de 93,70 sobre 5.000 documentos de test de Nemotron-PII, superando en esa metrica a modelos mucho mayores como los OpenMed PII de 141M y 434M parametros.

La arquitectura es un transformer tipo ELECTRA discriminador, con una ventana de contexto de 512 tokens y distribucion en formatos PyTorch (safetensors) y ONNX (fp32 e int8), lo que permite inferencia en CPU y en navegador mediante Transformers.js. La licencia es Apache-2.0 y el modelo solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ELECTRA (discriminador), token classification |
| Parametros totales | 13.511.535 (aproximadamente 14M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp32 y dynamic int8 (ONNX); pesos PyTorch en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx fp32, model_quantized.onnx int8) |
| Etiquetas de salida | 111 columnas (O + B-/I- para cada uno de los 55 tipos) |
| Modelo base | google/electra-small-discriminator |
| Dataset de entrenamiento | nvidia/Nemotron-PII |
| Metrica declarada | F1 estricto de span 93,70 |

## Arquitectura y entrenamiento

El modelo parte de `google/electra-small-discriminator`, un transformer encoder de tipo ELECTRA en su variante discriminadora, y se afina como clasificador de tokens con esquema BIO (B- e I- por cada tipo de entidad, mas la etiqueta O). La cabeza de clasificacion produce 111 columnas de logits, correspondientes a 55 tipos de PII mas la clase fuera de entidad. El modelo se entreno sobre el dataset `nvidia/Nemotron-PII`, cuyos tipos de entidad y nomenclatura reutiliza, de modo que es compatible a nivel de codigo con los modelos OpenMed PII.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un modelo de token classification de este tamano). La model card indica que las versiones ONNX int8 quedan a 0,02 puntos del rendimiento en PyTorch, y que el modelo pequeno iguala en precision al modelo base de 65M (93,70 frente a 93,45) siendo aproximadamente 3,2 veces mas rapido en CPU.

## Capacidades

- Deteccion y clasificacion de PII en texto en ingles con 55 tipos de entidad (nombres, apellidos, email, telefono, direccion, SSN, tarjeta de credito/debito, fecha de nacimiento, numeros de cuenta, entre otros).
- Salida a nivel de span con offsets de caracteres (start/end), lista para enmascarar o redactar directamente.
- Clasificacion de tokens con esquema BIO, compatible con el pipeline `token-classification` de Transformers.
- Inferencia en CPU con onnxruntime y en navegador con Transformers.js (cuantizacion q8).
- Compatibilidad de etiquetas con los modelos OpenMed PII (54 de los 55 tipos compartidos), lo que permite sustituir el modelo sin cambiar el codigo que lee los grupos de entidades.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; es un modelo especializado exclusivamente en NER/PII.
- Multilingue: no, solo ingles.

## Casos de uso

- Enmascarado previo a logging: interceptar texto de aplicacion antes de escribirlo en logs y sustituir cada span de PII por una etiqueta como `[EMAIL]` o `[PHONE_NUMBER]`, reduciendo el riesgo de filtracion en sistemas de observabilidad.
- Saneamiento antes de enviar a un LLM: redactar nombres, correos y numeros de tarjeta en prompts de usuario antes de reenviarlos a un proveedor externo, cumpliendo requisitos de minimizacion de datos.
- Anonimizacion de datasets: procesar corpus en ingles por lotes para eliminar PII antes de publicarlos o usarlos en entrenamiento, con la ventaja de que el modelo cabe en CPU y procesa 100 documentos en torno a 1,7 segundos en 8 hilos.
- Cumplimiento de RGPD/GDPR en pipelines de datos: integrar el modelo como paso de validacion en ETL para detectar y marcar registros con datos personales antes de almacenarlos o exportarlos.
- Moderacion y revision de contenido generado por usuarios: detectar si un mensaje contiene datos personales de terceros (telefonos, direcciones, SSN) y aplicar politicas de redaccion automatica.
- Procesamiento en el navegador: usar la version ONNX int8 con Transformers.js para detectar PII en el cliente sin enviar el texto a un servidor, adecuado para formularios y herramientas de privacidad.
- Indexacion y busqueda segura: enmascarar PII antes de generar embeddings o indices de busqueda sobre documentos, evitando que datos sensibles queden recuperables en el indice.

## Benchmarks y rendimiento

Resultados declarados en la model card: F1 estricto de span (0 a 100) sobre 5.000 documentos del split de test de Nemotron-PII, con el mismo codigo de evaluacion para todos los modelos. La columna principal puntua sobre los 54 tipos compartidos con los modelos OpenMed.

| Modelo | Parametros | Licencia | Tipos | F1 (54 tipos) | Precision | Recall | F1 (55 tipos) | ms CPU / 100 docs |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| tinylens/pii-detection-small (este modelo) | 14M | Apache-2.0 | 55 | 93,70 | 94,90 | 92,54 | 93,70 | 1762 |
| tinylens/pii-detection-base | 65M | Apache-2.0 | 55 | 93,45 | 95,07 | no disponible | no disponible | no disponible |
| OpenMed/OpenMed-PII-SuperClinical-Small-44M-v1 | 141M | no disponible | 54 | 89,25 | no disponible | no disponible | no disponible | no disponible |
| OpenMed/OpenMed-PII-SuperClinical-Large-434M-v1 | 434M | no disponible | 54 | 89,99 | no disponible | no disponible | no disponible | no disponible |

Notas: la model card senala que los modelos OpenMed se leyeron sobre el primer sub-token de cada palabra y que sus propias model cards reportan 95,39 y 96,08 sobre 2.000 documentos con su propio sistema de puntuacion, por lo que las cifras no son directamente comparables. La version int8 ONNX queda a 0,02 puntos de la version PyTorch segun el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (13,5M parametros); en la practica puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo RTX 3060 o superior) lo ejecuta con latencia despreciable. En servidor, A100 o H100 no aportan ventaja significativa frente a CPU para este tamano.
- Cabe en cualquier GPU consumer y en dispositivos de borde; el archivo ONNX int8 ocupa 14 MB y el fp32 54 MB.
- Opciones de despliegue: pipeline de Transformers (PyTorch), onnxruntime (CPU/GPU), Transformers.js en navegador, y servidores de inferencia compatibles con el pipeline `token-classification` (por ejemplo TGI). Para vLLM o llama.cpp no aplica, al no ser un modelo generativo.
- Latencia y throughput declarados: 1.762 ms para leer 100 documentos de test en CPU con PyTorch (8 hilos, batch 16), aproximadamente 7,5 veces mas rapido que el modelo OpenMed Small de 44M en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (54 tipos) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| tinylens/pii-detection-small | 14M | 512 | 93,70 | Apache-2.0 | Hugging Face, ONNX, Transformers.js |
| tinylens/pii-detection-base | 65M | 512 | 93,45 | Apache-2.0 | Hugging Face |
| OpenMed/OpenMed-PII-SuperClinical-Small-44M-v1 | 141M | 512 | 89,25 | no disponible | Hugging Face |
| OpenMed/OpenMed-PII-SuperClinical-Large-434M-v1 | 434M | 512 | 89,99 | no disponible | Hugging Face |

El modelo pequeno ofrece la mayor precision de la comparativa declarada con el menor numero de parametros y la menor latencia en CPU, con licencia permisiva Apache-2.0. El modelo base de 65M presenta una precision ligeramente superior (95,07 frente a 94,90) a costa de mas computo.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado ni documentado.
- Ventana de contexto de 512 tokens: los documentos mas largos deben dividirse en fragmentos y reajustar los offsets, lo que puede partir entidades en los bordes.
- Riesgo de falsos negativos y falsos positivos inherente a la deteccion de PII; el recall declarado es 92,54, por lo que aproximadamente un 7,5% de los spans de PII pueden no detectarse. No debe usarse como unica barrera de cumplimiento normativo.
- Los numeros de benchmark son los declarados por el autor con su propio codigo y conjunto de evaluacion; no son directamente comparables con las cifras publicadas por OpenMed.
- El modelo solo detecta las 55 categorias de Nemotron-PII; PII fuera de ese catalogo (por ejemplo identificadores poco comunes o formatos locales) puede pasar desapercibida.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del dataset de entrenamiento (nvidia/Nemotron-PII) para usos derivados.
- No es un modelo generativo: no puede explicar ni razonar sobre las detecciones, solo etiquetar spans.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/pii-detection-small
- Modelo base de 65M: https://huggingface.co/tinylens/pii-detection-base
- Demo en navegador: https://huggingface.co/spaces/tinylens/pii-detection
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Modelo base ELECTRA: https://huggingface.co/google/electra-small-discriminator
- Modelo comparable OpenMed Small: https://huggingface.co/OpenMed/OpenMed-PII-SuperClinical-Small-44M-v1
- Modelo comparable OpenMed Large: https://huggingface.co/OpenMed/OpenMed-PII-SuperClinical-Large-434M-v1
