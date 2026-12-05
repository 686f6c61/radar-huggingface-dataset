# rasheq/scam-shield-distilbert

## Resumen

Scam Shield DistilBERT es un modelo de clasificación de texto en inglés desarrollado por el usuario independiente rasheq (Mohamedrasheq), pensado para detectar mensajes fraudulentos en SMS, correo electrónico y chats. Se trata de un ajuste fino de DistilBERT base uncased (66,9 millones de parámetros) que clasifica cada mensaje en una de tres categorías: `safe` (mensaje legítimo), `spam` (publicidad no deseada que vende algo real) o `scam` (intento de robar dinero, datos o acceso). La versión 2.0.0 del modelo, publicada en noviembre de 2026, sustituye el enfoque binario scam/safe de la versión 1.1.0 por una clasificación de tres clases y mejora sustancialmente la tasa de falsos positivos.

El modelo resulta relevante porque aborda un problema de seguridad cotidiano con un coste computacional mínimo: cabe en cualquier portátil y puede ejecutarse en el navegador mediante ONNX y transformers.js, con una versión cuantizada a 8 bits de solo 67 MB. Frente a alternativas basadas en LLM con prompting, el autor reporta una reducción drástica de falsos positivos (3,0 % de mensajes seguros marcados como estafa, frente al 26,9 % de la versión anterior) manteniendo una tasa de detección del 96,0 %.

La arquitectura es un transformer encoder destilado, con una longitud máxima de secuencia de 256 tokens y un pipeline de preprocesado específico que normaliza teléfonos, correos, números y enlaces antes de la inferencia. El modelo está entrenado exclusivamente en inglés y se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 66.958.851 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | float32 (ONNX, 268 MB) y 8 bits (ONNX cuantizado, 67 MB); safetensors en precisión completa |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (`model.onnx`, `model_quantized.onnx`) |
| Pipeline | text-classification |
| Etiquetas | `safe` (0), `spam` (1), `scam` (2) |
| Modelo base | distilbert/distilbert-base-uncased |
| Version | 2.0.0 |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de DistilBERT base uncased, un transformer encoder de 6 capas y 66,9 millones de parámetros obtenido por destilación de BERT base. La cabeza de clasificación se reconfigura para tres etiquetas (`safe`, `spam`, `scam`) y se añaden cuatro tokens especiales al vocabulario: `<URL>`, `<PHONE_NUMBER>`, `<EMAIL_ADDRESS>` y `<NUMBER>`. El preprocesado es parte integral del modelo: los teléfonos, correos y números largos se sustituyen por esos tokens, y los enlaces se reducen a su dominio (por ejemplo, `https://www.usps-redeliver.top/track?id=1` pasa a `usps-redeliver.top`). El código de limpieza se distribuye junto al modelo como `text_utils.py` (Python) y `clean.js` (JavaScript), y debe aplicarse de forma idéntica en producción.

El entrenamiento utilizó 44.130 mensajes (18.343 seguros, 4.247 spam y 21.540 estafa), compuestos por 29.269 SMS, 9.313 correos electrónicos y 5.548 mensajes de chat. La configuración fue: longitud máxima de 256 tokens, tamaño de lote 32, tasa de aprendizaje 3e-5 con AdamW, calentamiento del 6 % y decaimiento lineal. Los mensajes de menos de tres palabras se excluyeron por no ser evaluables de forma fiable. Para mensajes que superan los 256 tokens, la model card indica conservar los primeros 255 tokens y añadir `[SEP]` al final, replicando el tratamiento del entrenamiento. No se menciona el uso de RLHF ni DPO; es un ajuste fino supervisado clásico de clasificación.

## Capacidades

- Clasificación de texto en tres clases (`safe`, `spam`, `scam`) con puntuaciones de probabilidad por etiqueta.
- Detección de estafas por SMS (smishing), correo electrónico (phishing) y mensajes de chat.
- Distinción entre publicidad no deseada pero legítima (`spam`) y fraude real (`scam`), lo que reduce falsos positivos frente a un enfoque binario.
- Normalización integrada de entidades sensibles (teléfonos, correos, números, dominios de enlaces) mediante código auxiliar incluido en el repositorio.
- Ejecución en CPU de portátil y en navegador mediante ONNX y transformers.js, sin necesidad de GPU.
- Capacidad de responder a la pregunta derivada "¿es una estafa?" agrupando `spam` y `safe` como "no estafa".
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento; es un clasificador discriminativo, no un modelo generativo.
- Capacidades multilingües: no disponibles; solo inglés.

## Casos de uso

- Filtrado de SMS en aplicaciones de mensajería: el modelo clasifica cada mensaje entrante en el dispositivo (con la versión ONNX de 67 MB) y puede mover automáticamente los mensajes `scam` a una carpeta de cuarentena, sin enviar datos a servidores externos.
- Pasarela de correo electrónico: integrado en un pipeline de preprocesado que normaliza enlaces y remitentes, el modelo actúa como primera capa de triaje antes de filtros más costosos, etiquetando correos sospechosos para revisión humana.
- Protección en navegador o extensión web: gracias a transformers.js y al modelo cuantizado de 8 bits, puede ejecutarse del lado del cliente para advertir al usuario antes de que pulse un enlace de phishing en un correo web.
- Moderación de chats y foros: clasificación de mensajes en plataformas de mensajería para detectar intentos de fraude (por ejemplo, la estafa del "hi mum" o falsos soportes técnicos) y activar avisos automáticos.
- Análisis de fraude en atención al cliente: preclasificar los mensajes recibidos por un equipo de soporte para priorizar los casos de estafa reportados y separar el spam comercial de las amenazas reales.
- Investigación y generación de datasets: servir como etiquetador automático de grandes volúmenes de mensajes para construir corpus de fraude o para evaluar la calidad de otros sistemas de detección.
- Aplicaciones móviles sin conectividad: al caber en CPU y en formato ONNX cuantizado, permite clasificación offline en dispositivos de gama baja.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente). Conjunto de test: 2.126 mensajes reales (740 seguros, 240 spam, 1.146 estafa; 1.558 SMS y 568 correos), nunca usados en entrenamiento ni ajuste.

| Etiqueta | Precisión | Recall | F1 |
|---|---|---|---|
| safe | 95,2 % | 96,1 % | 95,6 % |
| spam | 88,9 % | 86,7 % | 87,8 % |
| scam | 96,1 % | 96,0 % | 96,0 % |
| Global | accuracy 95,0 % | | macro-F1 93,1 % |

Evaluación de la pregunta "¿es una estafa?" (spam y safe cuentan como "no estafa"), según la model card:

| Modelo | Estafas detectadas | Seguros marcados como estafa | Spam marcado como estafa |
|---|---|---|---|
| v1.1.0 | 99,3 % | 26,9 % | 90,0 % |
| gpt-6-luna (sin entrenamiento, reglas como prompt) | 80,0 % | 0,5 % | 10,8 % |
| v2.0.0 | 96,0 % | 3,0 % | 9,6 % |

En los 466 SMS de test que la versión 1.1.0 nunca vio, la precisión en "¿es una estafa?" pasa del 79,4 % (v1.1.0) al 93,1 % (v2.0.0). El autor advierte que el conjunto de test no contiene mensajes de chat, que los correos seguros son de 2000-2002 mientras que los de phishing son de 2015-2025, y que algunos informes públicos de estafa son en realidad mensajes bancarios legítimos reportados por usuarios; por tanto, el rendimiento en el mundo real será inferior.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo en float32 ocupa unos 268 MB y la versión ONNX cuantizada a 8 bits unos 67 MB.
- GPU recomendadas: ninguna imprescindible; cualquier GPU consumer (GTX 1060 o superior, RTX 3060, RTX 4090) acelera la inferencia, pero el modelo está diseñado para CPU.
- Cabe en cualquier GPU consumer y en CPU de portátil; también en el navegador mediante WebAssembly/WebGPU con transformers.js.
- Opciones de despliegue: transformers (pipeline de PyTorch), ONNX Runtime, transformers.js, Text Embeddings Inference (el tag `text-embeddings-inference` y `endpoints_compatible` indica compatibilidad con Inference Endpoints de Hugging Face); llama.cpp y Ollama no aplican porque no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (67M parámetros) se espera inferencia en decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scam-shield-distilbert v2.0.0 | 66,9 M | 256 tokens | Clasificación tri-clase (safe/spam/scam), inglés | Apache 2.0 | Hugging Face, ONNX, demo en Space |
| scam-shield-distilbert v1.1.0 | 66,9 M | 256 tokens | Clasificación binaria (scam/safe), inglés | Apache 2.0 | Hugging Face (revision v1.1.0) |
| gpt-6-luna (referencia del autor, sin entrenamiento) | no disponible | no disponible | Clasificación por prompt | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de detección de estafa en la información proporcionada; la comparativa se limita a las versiones del mismo modelo y a la referencia de gpt-6-luna citada por el autor.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado en otros idiomas, por lo que su uso en castellano u otras lenguas no está respaldado.
- Mensajes de menos de tres palabras no son evaluables de forma fiable; el modelo fue entrenado excluyendo esos casos.
- El preprocesado es obligatorio: si no se aplica la limpieza de `text_utils.py`/`clean.js` (normalización de teléfonos, correos, números y dominios), el rendimiento se degrada.
- Longitud máxima de 256 tokens; los mensajes más largos deben truncarse siguiendo la regla indicada (primeros 255 tokens más `[SEP]`).
- El conjunto de test tiene sesgos documentados por el autor: sin mensajes de chat, correos seguros mucho más antiguos que los de phishing y algunos falsos positivos en informes públicos; el rendimiento real será inferior al reportado.
- Riesgo de falsos positivos en mensajes legítimos de bancos, entregas u OTP, que pueden parecerse a estafas; se recomienda revisión humana en decisiones de bloqueo.
- Riesgo de falsos negativos ante campañas de fraude nuevas o redactadas de forma atípica, al ser un clasificador entrenado sobre datos históricos.
- Licencia Apache 2.0: permite uso comercial, pero no hay garantías ni soporte del autor; los benchmarks son declarados por el autor y no verificados de forma independiente.
- No es un modelo generativo: no puede explicar sus decisiones ni mantener conversaciones; solo devuelve etiquetas y puntuaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasheq/scam-shield-distilbert
- Dataset: https://huggingface.co/datasets/rasheq/scam-shield-sms
- Repositorio de código, entrenamiento y pipeline de datos: https://github.com/Mohamedrasheq/scam-shield
- Demo en vivo (navegador): https://huggingface.co/spaces/rasheq/scam-shield
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
- Librería transformers.js: https://github.com/huggingface/transformers.js
