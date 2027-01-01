# Neontks/spamshield-distilbert

## Resumen

SpamShield es un modelo de clasificación binaria de texto en inglés desarrollado por el usuario Neontks, obtenido mediante fine-tuning de `distilbert/distilbert-base-uncased` sobre el dataset `ucirvine/sms_spam` (SMS Spam Collection de la Universidad de California, Irvine). Clasifica mensajes cortos en dos etiquetas: `ham` (mensaje legítimo) y `spam`.

El modelo tiene 66.955.010 parámetros, una arquitectura DistilBERT (transformer encoder destilado, 6 capas) con una cabeza de clasificación de secuencia, y una ventana de contexto de 512 tokens. Se distribuye en formatos safetensors y ONNX, con una variante cuantizada a 8 bits preparada para `transformers.js`, lo que permite ejecutarlo tanto en servidores con `transformers`/`text-embeddings-inference` como en el navegador.

Su relevancia radica en ofrecer una línea base ligerísima (repo de 0,3 GB) para filtrado de spam, con una F1 de 0,9508 para la clase spam sobre 516 mensajes de test. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas), cabeza de clasificación de secuencia |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (valor estándar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | 8 bits (variante "web model"); safetensors en precisión completa |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

SpamShield parte de `distilbert/distilbert-base-uncased`, un encoder transformer de 6 capas y 66 M de parámetros obtenido por destilación de conocimiento de BERT-base. Sobre ese backbone se añade una cabeza de clasificación token a token (sequence classification) con dos clases, `ham` y `spam`, y se hace fine-tuning supervisado con el dataset `ucirvine/sms_spam`.

La model card no detalla hiperparámetros de entrenamiento, número de épocas, tamaño del conjunto de entrenamiento ni si se aplicó regularización adicional. Sí reporta la métrica de evaluación: F1 de 0,9508 para la clase spam con el modelo completo y 0,9516 con la variante cuantizada a 8 bits, calculada sobre 516 mensajes reservados para test. No consta uso de RLHF o DPO (no aplica en una tarea de clasificación supervisada). La innovación práctica del modelo es la doble distribución safetensors/ONNX, que habilita inferencia en navegador vía `transformers.js`.

## Capacidades

- Clasificación binaria de texto corto en inglés: `ham` vs. `spam`.
- Inferencia en navegador mediante ONNX + `transformers.js`.
- Compatible con pipelines de `transformers` (`text-classification`) y con `text-embeddings-inference`.
- Endpoints compatibles con la API de Hugging Face (tag `endpoints_compatible`).
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No tiene capacidades multimodales (visión, audio) ni modo "thinking".
- Capacidades multilingües: solo inglés (tag `en`).

## Casos de uso

- Filtrado de spam en gateways de SMS: el modelo clasifica cada mensaje entrante en milisegundos en CPU, integrándose en un servidor SMTP/SMPP previo a la entrega al usuario; su tamaño de 66 M parámetros permite procesar miles de mensajes por segundo.
- Moderación de formularios de contacto y comentarios cortos: al aceptar textos de hasta 512 tokens, puede aplicarse a mensajes de formularios web en inglés para bloquear intentos de phishing o publicidad no deseada.
- Clasificación en el navegador con `transformers.js`: la variante ONNX de 8 bits permite ejecutar el filtro en el cliente sin enviar el contenido a un servidor, útil para aplicaciones de mensajería con requisitos de privacidad.
- Pre-filtro en pipelines de email: como primera etapa de bajo coste en un sistema antispam más amplio, descartando la mayoría del correo basura antes de pasar a modelos más grandes y caros.
- Etiquetado asistido de datasets: para anotar automáticamente grandes volúmenes de mensajes cortos en inglés y reducir el trabajo manual de revisión humana.
- Detección de spam en chat de soporte: clasificar mensajes de usuarios en un sistema de atención al cliente para derivar automáticamente los que contienen publicidad o enlaces sospechosos.
- Microservicio de inferencia con `text-embeddings-inference`: desplegar el modelo como endpoint HTTP compatible con la API de Hugging Face en un contenedor ligero.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| F1 (clase spam), modelo completo | 0,9508 | 516 mensajes de test |
| F1 (clase spam), modelo 8-bit web | 0,9516 | 516 mensajes de test |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en precisión completa (66 M parámetros en fp32 ≈ 270 MB), ~135 MB en fp16 y ~70 MB en la variante ONNX de 8 bits.
- GPU recomendadas: cualquier GPU consumer sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 es sobrada.
- Cabe en CPU: sí, y es el escenario habitual para este modelo; también cabe en Raspberry Pi.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime, `transformers.js` (navegador), `text-embeddings-inference`, y conversión a GGUF para `llama.cpp`/Ollama si se desea (no se distribuye GGUF oficialmente).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se esperan latencias de decenas de milisegundos en CPU y throughput de miles de inferencias por segundo en GPU batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neontks/spamshield-distilbert | 66,9 M | 512 tokens | Clasificación spam (inglés) | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base (MLM) | apache-2.0 | Hugging Face |
| Modelos de spam SMS basados en BERT-base | ~110 M | 512 tokens | Clasificación spam | apache-2.0 | no disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento con otros clasificadores de spam en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con mensajes recogidos antes de 2012: el autor advierte explícitamente de que los tipos de spam más recientes pueden no detectarse correctamente.
- Solo soporta inglés (`en`); no está validado para otros idiomas.
- Contexto limitado a 512 tokens: los mensajes o documentos más largos se truncarán.
- Riesgo de falsos positivos en mensajes legítimos con enlaces, promociones o números de teléfono; conviene calibrar el umbral de decisión.
- El dataset `ucirvine/sms_spam` tiene una distribución de clases muy desbalanceada (mayoría de `ham`), lo que puede sesgar el modelo hacia esa clase.
- Sesgos demográficos y culturales heredados de los datos de origen (mensajes de origen principalmente europeo/anglosajón de la década de 2000-2010).
- Licencia Apache 2.0: permite uso comercial, pero no se ofrece ninguna garantía de precisión en producción.
- Con 0 descargas y 0 likes en el Hub, el modelo no cuenta con validación de la comunidad; conviene evaluarlo con datos propios antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neontks/spamshield-distilbert
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/ucirvine/sms_spam
