# Project-Bastion/url-phishing-classifier

## Resumen

url-phishing-classifier es un clasificador binario de URLs de phishing desarrollado por Project-Bastion. Se trata de un fine-tuning de distilroberta-base, un transformer encoder de 82 millones de parametros, que evalua exclusivamente la cadena de la URL (sin descargar la pagina, sin seguir redirecciones y sin consultar reputacion externa) y devuelve una puntuacion de riesgo. El modelo resuelve un problema concreto de seguridad: filtrar enlaces maliciosos en correo, mensajeria, navegadores o pipelines de TI con un coste computacional minimo y latencia de milisegundos.

Su relevancia practica radica en la relacion entre rendimiento y huella. Con 82M de parametros y una version ONNX int8 de 86 MB, alcanza un AUROC de 0,9915 en el test de pirocheto/phishing-url (3.772 URLs) y de 0,994 en una muestra de 6.000 URLs de flwrlabs/fed-phishing-urls, con una tasa de falsos positivos del 3,8 % y el 3,5 % respectivamente en el umbral por defecto. Ademas, el autor publica una demo estatica que ejecuta el modelo en el navegador mediante transformers.js, de modo que la URL analizada no sale del dispositivo del usuario.

La licencia Apache-2.0 y la disponibilidad de pesos en safetensors y ONNX lo hacen apto para integracion comercial sin restricciones adicionales. El modelo esta pensado como una senal mas dentro de una defensa en profundidad, no como un unico mecanismo de decision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilRoBERTa, 6 capas, fine-tuning para clasificacion de secuencias) |
| Parametros totales | 82.119.938 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncacion configurada en el ejemplo de uso) |
| Tipos de cuantizacion | int8 con cuantizacion solo de pesos (ONNX, 86 MB); fp32 (ONNX, 329 MB); pesos PyTorch originales |
| Idiomas soportados | en (ingles; las URLs son en gran medida independientes del idioma, pero el modelo se entreno y evaluo con datos en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx fp32 y model_quantized.onnx int8) |

## Arquitectura y entrenamiento

El modelo es un DistilRoBERTa, es decir, una version destilada de RoBERTa-base con 6 capas y 82M de parametros, adaptada mediante fine-tuning supervisado a una tarea de clasificacion binaria: la etiqueta 0 corresponde a URL legitima y la etiqueta 1 a URL de phishing. La entrada es la cadena de la URL tokenizada con un maximo de 128 tokens, suficiente para la inmensa mayoria de URLs. La salida es un par de logits; el autor recomienda usar el margen entre logits (phishing menos legitimo) como puntuacion continua, donde 0 equivale a probabilidad 0,5.

El entrenamiento se realizo sobre el split de entrenamiento de flwrlabs/fed-phishing-urls (Apache-2.0) y el split de entrenamiento de pirocheto/phishing-url (CC-BY-4.0). No se documenta en la informacion disponible el numero exacto de tokens, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de una tarea de clasificacion supervisada, es esperable un entrenamiento puramente supervisado con entropia cruzada, pero esto no se confirma en la model card. El corpus fed-phishing-urls se describe con 1,1 millones de URLs. No se mencionan innovaciones como decodificacion especulativa ni atencion lineal, ya que no aplican a un encoder de clasificacion.

La model card incluye una validacion de la cuantizacion: sobre 300 URLs comprobadas, la version fp32 coincide con PyTorch en todas las decisiones, y la int8 en el 99,3 %, con una diferencia maxima de margen de 0,8.

## Capacidades

- Clasificacion binaria de URLs en legitima o phishing a partir exclusivamente de la cadena de la URL.
- Puntuacion continua mediante margen de logits, lo que permite ajustar el umbral segun el coste relativo de falsos positivos y falsos negativos.
- Deteccion de patrones tipicos de phishing en el texto de la URL: dominios similares a marcas conocidas, subdominios enganosos, TLDs sospechosos, rutas con palabras clave de verificacion de cuentas, etc.
- Inferencia local en el navegador mediante transformers.js y ONNX int8, sin enviar la URL a un servidor.
- Ejecucion en CPU con latencia muy baja gracias al tamano reducido del modelo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es un clasificador, no un modelo generativo.
- No tiene capacidades de vision, audio ni modo thinking.
- Capacidad multilingue limitada: el modelo se entreno con datos en ingles, aunque la estructura de las URLs no depende estrictamente del idioma.

## Casos de uso

- Filtrado de enlaces en correo electronico corporativo: el modelo se situa como una etapa previa al analisis de adjuntos y contenido, clasificando cada URL del cuerpo del mensaje en milisegundos y derivando los casos con margen positivo a un sandbox o a un analista. Su bajo coste permite procesar volumenes altos sin infraestructura GPU.
- Proteccion en clientes de mensajeria y navegadores: integrado como WebAssembly u ONNX Runtime en el propio cliente, advierte al usuario antes de abrir un enlace sin que la URL abandone el dispositivo, lo que preserva la privacidad y elimina la dependencia de un servicio de reputacion en la nube.
- Pasarelas de seguridad web (secure web gateway) y proxies DNS: como primera capa de clasificacion en el pipeline de filtrado, con umbral ajustado a la politica de la organizacion para controlar la tasa de falsos positivos.
- Analisis de logs y threat hunting: procesamiento por lotes de millones de URLs historicas de logs de proxy, correo o EDR para priorizar las sospechosas y alimentar reglas de deteccion o listas de bloqueo.
- Enriquecimiento de alertas SOC: cada URL de una alerta recibe una puntuacion de riesgo que ayuda al analista a triar rapidamente entre incidentes y ruido, con un margen interpretable y ajustable.
- Analisis de dominios en campanas de phishing dirigidas: extraccion de URLs de correos reportados por usuarios y clasificacion automatica antes de la revision manual, reduciendo el tiempo de respuesta.
- Verificacion en formularios y APIs de terceros: validacion de URLs introducidas por usuarios en plataformas que aceptan enlaces (marketplaces, redes sociales, herramientas de colaboracion) para bloquear contenido malicioso en el momento de la publicacion.

## Benchmarks y rendimiento

Los resultados son los declarados por el autor del modelo (metrica AUROC, con recall a una tasa de falsos positivos del 1 % entre parentesis). Todos los modelos se puntuaron con el mismo codigo sobre las mismas URLs.

| Benchmark (URLs) | url-phishing-classifier | kmack/malicious-url-detection | CrabInHoney/urlbert-tiny-v4-phishing-classifier | ealvaradob/bert-finetuned-phishing | cybersectony/phishing-email-detection-distilbert_v2.4.1 |
|---|---|---|---|---|---|
| pirocheto/phishing-url test (3.772) | 0,9915 (0,885) | 0,9903 (0,838) | 0,9921 (0,897) | 0,9555 (0,235) | 0,573 (0,004) |
| flwrlabs/fed-phishing-urls, muestra de test (6.000) | 0,994 (0,881) | 0,9774 (0,745) | 0,8944 (0,046) | 0,9624 (0,525) | 0,599 (0,038) |

Tasa de falsos positivos sobre URLs legitimas en el umbral por defecto (margen 0): 3,8 % en pirocheto y 3,5 % en fed-phishing-urls, frente al 8,8 % y el 10,6 % de kmack/malicious-url-detection. El autor advierte de que la muestra de test de fed-phishing-urls procede del mismo corpus que los datos de entrenamiento, por lo que es el benchmark mas facil de los dos, y que los corpus publicos de URLs contienen ruido de etiquetado.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (329 MB de pesos ONNX mas activaciones y tokenizador); aproximadamente 150-250 MB en int8.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo no necesita GPU dedicada. Una T4, L4 o RTX 4090 ofrece throughput muy alto en lotes grandes, pero el caso de uso tipico es CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU y en el navegador. La demo oficial usa ONNX int8 de 86 MB descargado una sola vez.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), transformers.js en el navegador, Hugging Face Text Embeddings Inference (el tag text-embeddings-inference aparece en el repo), vLLM no aplica por ser un encoder de clasificacion, llama.cpp/Ollama no aplican al no ser un modelo generativo GGUF.
- Latencia y throughput: no se publican cifras concretas en la informacion disponible. Por el tamano (82M de parametros, 128 tokens de entrada) es razonable esperar latencias de milisegundos por URL en CPU moderna y throughput de miles de URLs por segundo en GPU por lotes, pero estos valores no estan verificados en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUROC (pirocheto / fed) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| url-phishing-classifier | 82M | 128 tokens | 0,9915 / 0,994 | Apache-2.0 | Hugging Face, ONNX y safetensors |
| kmack/malicious-url-detection | no disponible | no disponible | 0,9903 / 0,9774 | no disponible | Hugging Face |
| CrabInHoney/urlbert-tiny-v4-phishing-classifier | no disponible (urlbert-tiny) | no disponible | 0,9921 / 0,8944 | no disponible | Hugging Face |
| ealvaradob/bert-finetuned-phishing | no disponible (BERT base) | no disponible | 0,9555 / 0,9624 | no disponible | Hugging Face |

La comparativa se limita a los datos publicados por el autor. url-phishing-classifier es el mas equilibrado de los cuatro: lidera en el corpus grande y diverso (fed-phishing-urls) y queda practicamente empatado con CrabInHoney en el benchmark pequeno, con una tasa de falsos positivos notablemente inferior a la de kmack en ambos conjuntos.

## Limitaciones y advertencias

- Solo analiza la cadena de la URL: no ve el contenido de la pagina, las redirecciones ni la reputacion del dominio, por lo que debe usarse como una senal mas dentro de una defensa en capas.
- Alrededor del 3-4 % de las URLs legitimas se marcan como phishing en el umbral por defecto; conviene subir el umbral o calibrarlo con URLs propias antes de desplegar en produccion.
- Los corpus publicos de URLs contienen ruido de etiquetado, lo que introduce incertidumbre en las metricas declaradas; estas no estan verificadas por un tercero (verified: false en el model-index).
- El benchmark de fed-phishing-urls comparte corpus con los datos de entrenamiento, por lo que su resultado es optimista respecto a un escenario completamente fuera de distribucion.
- Riesgo de alucinacion no aplica en sentido estricto al ser un clasificador, pero si existe riesgo de clasificaciones erroneas por sobreajuste a patrones superficiales de las URLs de entrenamiento (por ejemplo, TLDs o cadenas concretas).
- Sesgos posibles: los datos de entrenamiento estan en ingles y pueden sobrerrepresentar ciertos tipos de phishing; el rendimiento en URLs con IDN, caracteres no ASCII o esquemas poco comunes no esta documentado.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero los datasets de origen tienen sus propias licencias (Apache-2.0 y CC-BY-4.0) que conviene respetar en caso de redistribucion de datos derivados.
- El modelo fue creado en noviembre de 2026 y cuenta con 50 descargas y 0 likes en el momento de la consulta: es un proyecto reciente con poca validacion independiente de la comunidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Project-Bastion/url-phishing-classifier)
- [Demo en el navegador (Hugging Face Spaces)](https://huggingface.co/spaces/Project-Bastion/url-phishing-classifier-demo)
- [Modelo base: distilroberta-base](https://huggingface.co/distilbert/distilroberta-base)
- [Dataset flwrlabs/fed-phishing-urls](https://huggingface.co/datasets/flwrlabs/fed-phishing-urls)
- [Dataset pirocheto/phishing-url](https://huggingface.co/datasets/pirocheto/phishing-url)
- [Baseline kmack/malicious-url-detection](https://huggingface.co/kmack/malicious-url-detection)
- [Baseline CrabInHoney/urlbert-tiny-v4-phishing-classifier](https://huggingface.co/CrabInHoney/urlbert-tiny-v4-phishing-classifier)
- [Baseline ealvaradob/bert-finetuned-phishing](https://huggingface.co/ealvaradob/bert-finetuned-phishing)
