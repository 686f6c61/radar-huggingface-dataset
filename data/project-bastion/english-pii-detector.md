# Project-Bastion/english-pii-detector

## Resumen

english-pii-detector es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en textos en inglés. Lo desarrolla Project-Bastion y se publica bajo licencia Apache-2.0, un punto diferencial frente a alternativas populares como piiranha, que arrastra una licencia CC-BY-NC-ND-4.0 y restringe el uso comercial. El modelo parte de distilroberta-base y cuenta con 81.539.343 parámetros (aproximadamente 82 millones), lo que lo sitúa en la categoría de modelos pequeños y desplegables en CPU.

El modelo resuelve un problema concreto: localizar y etiquetar datos sensibles (nombres, correos, teléfonos, direcciones, SSN, tarjetas, contraseñas, nombres de usuario, fechas de nacimiento, carnés de conducir, IPs, cuentas bancarias, números de identificación y secretos/API keys) para poder enmascararlos o redactarlos antes de que el texto salga de un sistema. Su relevancia actual reside en que ofrece una puntuación superior a piiranha y a gliner_multi_pii en tres benchmarks públicos de PII, con un tamaño reducido y una licencia permisiva que facilita su integración en productos comerciales.

La arquitectura es un transformer encoder (DistilRoBERTa) afinado para token classification, con un contexto máximo de 256 tokens por ventana y procesamiento por ventanas solapadas para textos largos. Se distribuye en formato safetensors y ONNX (fp32 e int8), con una demo estática que ejecuta el modelo en el navegador vía transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilRoBERTa), token classification |
| Parametros totales | 81.539.343 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens por ventana; textos largos con ventanas solapadas (stride=64) |
| Tipos de cuantizacion | ONNX fp32 (326 MB) y ONNX weight-only int8 (83 MB) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx, model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo es un DistilRoBERTa (destilación de RoBERTa, a su vez variante de BERT) con una cabeza de clasificación de tokens para etiquetado NER. Se entrenó sobre los splits de entrenamiento de tres datasets: las partes en inglés de gretelai/synthetic_pii_finance_multilingual (Apache-2.0), gretelai/gretel-pii-masking-en-v1 (Apache-2.0) y nvidia/Nemotron-PII (CC-BY-4.0). No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición precisa del dataset ni si se aplicaron técnicas de RLHF o DPO; al tratarse de un modelo encoder de token classification, el ajuste fino supervisado es el enfoque esperable, pero no se confirma explícitamente.

La innovación técnica destacable no está en la arquitectura (es un encoder estándar) sino en la ingeniería de despliegue y en la evaluación: se ofrecen pesos ONNX cuantizados a int8 que, según el autor, coinciden con PyTorch en el 99,97 % de los tokens (y el fp32 en el 100 % sobre 40 documentos comprobados), lo que permite inferencia en CPU y en navegador. El etiquetado se organiza en 14 grupos (NAME, EMAIL, PHONE, ADDRESS, SSN, CARD, PASSWORD, USERNAME, DOB, DRIVER, IP, ACCOUNT, ID_NUM, SECRET) y la evaluación se hace a nivel de carácter con micro F1 sobre los 9 grupos compartidos con los modelos comparados.

## Capacidades

- Detección de PII en inglés: nombres, correos electrónicos, teléfonos, direcciones, SSN, números de tarjeta, contraseñas, nombres de usuario, fechas de nacimiento, carnés de conducir, IPs, cuentas bancarias, números de identificación y secretos/API keys/PINs.
- Etiquetado a nivel de token con 14 grupos de entidades, apto para redacción y enmascaramiento automático.
- Procesamiento de textos largos mediante ventanas solapadas (stride=64) sobre el límite de 256 tokens.
- Inferencia en CPU y en navegador gracias a los pesos ONNX int8 (unos 83 MB) y a la demo con transformers.js.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un modelo discriminativo de etiquetado, no generativo.
- Capacidad multilingüe: no; solo inglés (el autor remite al modelo multilingual-pii-detector para otros idiomas y para IBANs).

## Casos de uso

- Redacción de logs y trazas antes de enviarlas a un sistema de observabilidad: se pasa cada línea por el pipeline de token classification y se sustituyen las entidades detectadas por etiquetas como [EMAIL] o [PHONE], evitando filtrar datos personales a herramientas de terceros.
- Cumplimiento y anonimización previa a almacenamiento: en pipelines de ingesta de documentos en inglés, el modelo actúa como paso de scrubbing antes de persistir texto en bases de datos o data lakes sujetos a RGPD u otras normativas.
- Enmascaramiento en atención al cliente: procesar transcripciones de chat o correo en inglés para eliminar nombres, correos y teléfonos antes de que el texto se use para analítica o se envíe a un LLM externo.
- Protección de datos en entornos de desarrollo: detectar API keys, contraseñas y secretos en textos copiados a tickets, wikis o prompts, gracias a las etiquetas SECRET y PASSWORD, con F1 de 0,980 en PASSWORD sobre Nemotron-PII.
- Preprocesado para entrenamiento de modelos: limpiar corpus en inglés de PII antes de usarlos para fine-tuning, reduciendo el riesgo de memorización de datos personales.
- Despliegue en el navegador o en el edge: al caber en unos 83 MB en int8 y ejecutarse con ONNX Runtime o transformers.js, permite redactar texto localmente sin que salga del dispositivo del usuario, útil en herramientas de escritorio o extensiones.
- Filtrado en formularios y aplicaciones: validar o señalar en tiempo real la presencia de datos sensibles en campos de texto libre antes de su envío.

## Benchmarks y rendimiento

Resultados declarados por el autor (micro F1 a nivel de carácter, sobre los 9 grupos compartidos; documentos tomados en orden de hash fijo de cada split de test):

| Benchmark | english-pii-detector | piiranha | gliner_multi_pii |
|---|---|---|---|
| nvidia/Nemotron-PII test (1.000 docs) | 0,976 | 0,780 | 0,871 |
| gretelai/gretel-pii-masking-en-v1 test (1.000 docs) | 0,967 | 0,706 | 0,846 |
| gretelai/synthetic_pii_finance_multilingual test, inglés (1.000 docs) | 0,900 | 0,685 | 0,650 |

F1 por grupo en nvidia/Nemotron-PII:

| Grupo | english-pii-detector | piiranha | gliner_multi_pii |
|---|---|---|---|
| NAME | 0,984 | 0,788 | 0,572 |
| EMAIL | 0,999 | 0,739 | 0,985 |
| PHONE | 0,956 | 0,764 | 0,945 |
| ADDRESS | 0,890 | 0,840 | 0,833 |
| SSN | 0,981 | 0,800 | 0,989 |
| CARD | 0,913 | 0,931 | 0,945 |
| PASSWORD | 0,980 | 0,455 | 0,779 |
| USERNAME | 0,992 | 0,660 | 0,807 |
| DOB | 1,000 | 0,939 | 0,989 |

El autor advierte que estos resultados son sobre documentos sintéticos y que parte de la ventaja frente a los competidores se debe a entrenamiento in-domain (el modelo se entrenó con los splits de train de esos mismos datasets), por lo que el rendimiento en texto real puede ser inferior.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo fp32 ocupa unos 326 MB y la versión int8 unos 83 MB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1060 en adelante, RTX 3060/4090, etc.) acelera la inferencia, pero no es necesaria.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos ~1 GB de memoria libre; también en dispositivos móviles y navegador.
- Opciones de despliegue: transformers (pipeline de token-classification), ONNX Runtime (fp32 e int8), transformers.js para navegador; compatible con servidores de inferencia estándar basados en transformers. No se menciona soporte específico de vLLM, llama.cpp, Ollama o TGI (son para modelos generativos).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor indica únicamente que int8 coincide con PyTorch en el 99,97 % de los tokens y fp32 en el 100 % sobre 40 documentos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Descargas (HF) | F1 Nemotron-PII |
|---|---|---|---|---|---|
| Project-Bastion/english-pii-detector | ~82 M | 256 tokens/ventana | Apache-2.0 | 44 | 0,976 |
| iiiorg/piiranha-v1-detect-personal-information | no disponible | no disponible | CC-BY-NC-ND-4.0 | ~247k | 0,780 |
| urchade/gliner_multi_pii-v1 | no disponible | no disponible | no disponible | ~89k | 0,871 |
| Project-Bastion/multilingual-pii-detector | no disponible (mayor, ~3x) | no disponible | no disponible | no disponible | iguala a este en Nemotron-PII |

El modelo destaca por su licencia permisiva frente a piiranha (que prohíbe uso comercial y obras derivadas), por su tamaño reducido y por su mayor F1 global en los tres benchmarks, aunque pierde frente a gliner_multi_pii en CARD y SSN en Nemotron-PII. El modelo multilingual de la misma familia es unas tres veces mayor y cubre más idiomas.

## Limitaciones y advertencias

- Solo inglés: no cubre otros idiomas ni IBANs; el autor remite al modelo multilingual para esos casos.
- Punto débil en números de tarjeta y direcciones: F1 de 0,913 en CARD y 0,890 en ADDRESS, por debajo de gliner_multi_pii en CARD; conviene verificar recall en texto propio antes de usarlo con fines de cumplimiento.
- Riesgo de falsos negativos y positivos: al ser un clasificador, puede dejar pasar PII no vista en entrenamiento o marcar como PII texto inocente; no debe ser el único control en flujos regulados.
- Evaluación sobre datos sintéticos: los benchmarks son documentos sintéticos y parte de la ventaja es in-domain; el rendimiento en texto real puede ser inferior.
- Contexto limitado a 256 tokens por ventana: textos largos requieren ventanas solapadas (stride=64), lo que añade complejidad y posible duplicación de entidades en los bordes.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base (distilroberta-base) también es Apache-2.0; los datos de entrenamiento incluyen Nemotron-PII bajo CC-BY-4.0, cuyos términos de atribución conviene revisar.
- Sin garantías de exactitud: el autor no verifica los resultados (verified: false en el model-index) y no se han publicado métricas de latencia o throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Bastion/english-pii-detector
- Demo en el navegador: https://huggingface.co/spaces/Project-Bastion/english-pii-detector-demo
- Modelo multilingual de la misma familia: https://huggingface.co/Project-Bastion/multilingual-pii-detector
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- Dataset nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset gretelai/gretel-pii-masking-en-v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset gretelai/synthetic_pii_finance_multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Modelo comparado piiranha: https://huggingface.co/iiiorg/piiranha-v1-detect-personal-information
- Modelo comparado gliner_multi_pii: https://huggingface.co/urchade/gliner_multi_pii-v1
