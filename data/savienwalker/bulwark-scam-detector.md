# SavienWalker/bulwark-scam-detector

## Resumen

Bulwark Scam Detector es un clasificador de texto multilingue especializado en la deteccion de mensajes fraudulentos, spam y mensajes legitimos, con un enfoque particular en turco. Lo desarrolla SavienWalker como un fine-tune de Horizon-Labs/phishing-scam-detector-base, un modelo mmBERT-base de 307 millones de parametros. Su proposito es corregir un fallo concreto del modelo base: la elevada tasa de falsos positivos sobre mensajes institucionales turcos reales (bancos, envio de paquetes, e-Devlet, operadores de telefonia, notificaciones OTP), que el modelo original marcaba como no deseados en aproximadamente la mitad de los casos.

El modelo resuelve un problema practico de produccion en sistemas de filtrado de SMS y correo: distinguir entre un mensaje publicitario legitimo, una estafa y una comunicacion autentica de una institucion. Para ello emplea una clasificacion en tres clases (legitimate, spam, fraud) con una regla de decision recomendada que suma las probabilidades de spam y fraude frente a un umbral de 0,6.

Es relevante ahora porque demuestra que un ajuste fino pequeno y dirigido sobre un modelo base de 307M parametros puede reducir drasticamente los falsos positivos en un dominio concreto sin sacrificar la capacidad de deteccion, y porque ofrece pesos en formato safetensors y ONNX (fp16) que permiten inferencia en navegador mediante transformers.js con decisiones practicamente identicas a las de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-base, base de ModernBERT) |
| Parametros totales | 307.532.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card trunca a 256 tokens en los ejemplos) |
| Tipos de cuantizacion | fp16 (ONNX); int8 desaconsejado por el autor (cambia ~4% de decisiones) |
| Idiomas soportados | turco (especialidad), ingles, multilingue (probado en de, fr, es, pt, ru, ar) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (model_fp16.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo mmBERT-base con 307 millones de parametros, adaptado para clasificacion de secuencias con tres etiquetas de salida. Se obtiene mediante fine-tuning del modelo Horizon-Labs/phishing-scam-detector-base, que a su vez fue entrenado con estafas sinteticas y texto web generico. El ajuste de Bulwark se centra en incorporar ejemplos de mensajes institucionales turcos reales para que el modelo aprenda a distinguir una notificacion autentica de una imitacion fraudulenta.

El entrenamiento utilizo el dataset SavienWalker/bulwark-bench-tr y datos de replay del corpus UCI SMS Spam Collection (la mitad del conjunto se empleo como datos de entrenamiento, lo que explica que la mejora en ingles sea in-distribution). El umbral de decision de 0,6 se selecciono sobre el split de desarrollo y se almacena en bulwark_config.json. La model card no detalla el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos no estan disponibles. Una innovacion destacable es la publicacion de un ONNX en fp16 que reproduce las decisiones de PyTorch con una diferencia maxima de probabilidad de 0,008 sobre 536 mensajes reales y dificiles.

## Capacidades

- Clasificacion de texto en tres clases: legitimate, spam y fraud.
- Deteccion de phishing, smishing, estafas de fraude y spam publicitario.
- Especializacion en mensajes institucionales turcos: bancos, envio de paquetes, e-Devlet, operadores y notificaciones OTP.
- Capacidad multilingue conservada del modelo base, con resultados perfectos en una sonda sintetica de seis idiomas (de, fr, es, pt, ru, ar).
- Soporte de inferencia en navegador y Node.js mediante transformers.js con el ONNX fp16.
- No dispone de tool calling, function calling, capacidades de agente ni generacion de texto: es exclusivamente un clasificador.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtrado de SMS en aplicaciones de mensajeria: el modelo clasifica cada mensaje entrante y aplica la regla p(spam) + p(fraud) > 0,6 para moverlo a una carpeta de no deseados, reduciendo los falsos positivos sobre notificaciones bancarias y de envio reales.
- Moderacion de correo electronico corporativo: integrado en una pasarela de correo, permite etiquetar mensajes de phishing dirigido antes de que lleguen a la bandeja del empleado, con especial utilidad en organizaciones con plantilla turca.
- Proteccion de clientes bancarios: un banco puede desplegar el modelo para advertir a los usuarios cuando reciben un mensaje que imita una comunicacion oficial, apoyandose en la capacidad de distinguir pares de contraste (mensaje falso frente al autentico).
- Deteccion de smishing en operadores de telefonia: clasificacion en tiempo real de mensajes SMS en la red, con inferencia ONNX fp16 de baja latencia y sin enviar el contenido a servidores externos.
- Extension de navegador o cliente de mensajeria con privacidad local: el ONNX fp16 permite ejecutar el modelo en el dispositivo del usuario mediante transformers.js, de modo que los mensajes no se suben a ningun servidor.
- Analisis forense y triaje de incidentes: clasificacion por lotes de mensajes reportados por usuarios para priorizar la investigacion de campanas de fraude activas.
- Filtrado de comentarios y mensajes en plataformas de comercio: separar spam publicitario de mensajes legitimos de compradores y vendedores en mercados con presencia turca.

## Benchmarks y rendimiento

| Conjunto | Tipo | Metrica | Base | Bulwark |
|---|---|---|---|---|
| SMS reales, mitad de test (212) | real, held out | falsa alarma | 53% | 14% |
| | | no deseados detectados | 100% | 98% |
| Correo real (40) | real, desarrollo | falsa alarma | 33% | 19% |
| Hard set v2 (60) | sintetico, revisado | fraude detectado | 82% | 95% |
| | | falsa alarma | 25% | 0% |
| | | pares de contraste correctos | 9/13 | 12/13 |
| Hard set v1 (42) | sintetico, revisado | pares de contraste correctos | 5/7 | 7/7 |
| UCI SMS Spam, mitad held-out (2.787) | real, ingles | no deseados detectados | 87% | 96% |
| Sonda multilingue (54) | sintetico, facil | exactitud 3 clases | 54/54 | 54/54 |

En la mitad de test de SMS reales, la precision de tres clases pasa del 64% al 87% y el porcentaje de mensajes legitimos etiquetados como fraude baja del 26% al 9%. El autor advierte que los conjuntos sinteticos y las plantillas de entrenamiento fueron escritos por el mismo autor (un LLM, Claude), por lo que puede existir solapamiento de estilo que infle esas puntuaciones; el unico dato completamente limpio en el mundo real es la mitad de test de SMS.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp32 (307M parametros) y unos 0,6 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060 o superior ejecuta el modelo con holgura. Para despliegue por lotes a gran escala, A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers (PyTorch), transformers.js con ONNX fp16 en navegador y Node.js, y servidores de inferencia compatibles con modelos de clasificacion de Hugging Face. El autor no menciona vLLM, llama.cpp ni Ollama, que no son adecuados para este tipo de clasificador.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo trunca a 256 tokens, lo que limita el coste por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bulwark Scam Detector | 307M | no disponible | Clasificacion de estafas, especializado en turco | apache-2.0 | Hugging Face, ONNX fp16 |
| Horizon-Labs/phishing-scam-detector-base | 307M | no disponible | Clasificacion de estafas generica | no disponible | Hugging Face |
| Clasificadores de spam genericos basados en BERT | variable | variable | Spam binario | variable | Hugging Face |

La comparativa directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El unico comparable documentado es el modelo base del que deriva, sobre el que Bulwark mejora en falsos positivos (53% a 14%) manteniendo la deteccion de no deseados (100% a 98%) en SMS reales turcos.

## Limitaciones y advertencias

- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de errores de clasificacion en dominios no vistos: el modelo esta especializado en turco y su rendimiento en otros idiomas se ha validado solo con una sonda sintetica facil.
- El conjunto de test de SMS reales no contiene fraude real no ambiguo (el fraude real en una bandeja personal es casi todo apuestas ilegales), por lo que la recall de fraude se mide unicamente sobre conjuntos sinteticos.
- Los conjuntos hard set y las plantillas de entrenamiento fueron escritos por el mismo autor que el modelo, lo que puede inflar las puntuaciones por solapamiento de estilo.
- La mitad del corpus UCI SMS Spam se uso como datos de entrenamiento, de modo que la mejora en ingles es in-distribution y no debe extrapolarse a otros dominios en ingles.
- La cuantizacion int8 cambia aproximadamente el 4% de las decisiones y aumenta las falsas alarmas; el autor recomienda usar fp16.
- El umbral de decision de 0,6 esta calibrado sobre el split de desarrollo y puede requerir reajuste en dominios distintos.
- Licencia apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de entrenamiento.
- El modelo es un clasificador puro: no genera explicaciones ni texto, por lo que en produccion conviene acompanarlo de una capa de presentacion o de umbrales por clase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SavienWalker/bulwark-scam-detector
- Demo en navegador: https://huggingface.co/spaces/SavienWalker/bulwark-demo
- Codigo: https://github.com/SavienWalker/bulwark
- Dataset de benchmark: https://huggingface.co/datasets/SavienWalker/bulwark-bench-tr
- Modelo base: https://huggingface.co/Horizon-Labs/phishing-scam-detector-base
- transformers.js: https://github.com/huggingface/transformers.js
