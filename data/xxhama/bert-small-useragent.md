# xxhama/bert-small-useragent

## Resumen

bert-small-useragent es un modelo de clasificación de texto en ingles que asigna una cadena de user-agent a una de cuatro categorias: `browser`, `crawler`, `script` o `scanner`. Lo desarrolla el usuario xxhama y parte de `google/bert_uncased_L-4_H-512_A-8`, un BERT pequeno (28,8 millones de parametros) con 4 capas, 8 cabezas de atencion y dimension oculta de 512. El problema que aborda es el triaje de trafico web: distinguir navegadores reales de bots, clientes HTTP y escaneres de vulnerabilidades a partir del campo user-agent de los logs.

El modelo no pretende ser un detector de escaneres fiable, sino un clasificador de primera pasada. El propio autor lo describe como "traffic sorter, not a scanner detector" y documenta que captura menos de la mitad de los escaneres en una prueba fresca. Su utilidad real esta en enriquecer logs o indices de Elasticsearch con una etiqueta barata y rapida, combinada con listas de nombres de herramientas y otras senales.

Es relevante por su tamano minimo (repo de 0,1 GB), su licencia Apache 2.0 y su integracion directa con el ecosistema Elastic (eland), lo que permite desplegarlo como modelo de clasificacion de texto en un cluster sin infraestructura GPU dedicada. La ventana de contexto es de 512 tokens, aunque el entrenamiento se hizo con longitud maxima de 128 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (encoder), 4 capas, 8 cabezas, hidden 512 |
| Parametros totales | 28.765.700 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrenado con maximo de 128) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Es un BERT uncased pequeno fine-tuneado para clasificacion de secuencias (4 etiquetas). El modelo base, `google/bert_uncased_L-4_H-512_A-8`, es un encoder transformer de 4 capas con atencion bidireccional completa y vocabulario WordPiece en minusculas. La cabeza de clasificacion se anade sobre el token `[CLS]`.

El entrenamiento uso 571.000 filas durante 2 epocas, con learning rate 5e-5, batch size 128 y longitud maxima de 128 tokens. Los datos combinan patrones de crawlers de `crawler-user-agents` (MIT), listas de user-agents de SecLists (MIT, una de ellas procedente de whatismybrowser.com) y user-agents generados sinteticamente que incluyen nombres de escaneres y cadenas de ataque. Las listas originales no se distribuyen en el repositorio. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; es un fine-tuning supervisado convencional.

## Capacidades

- Clasificacion de cadenas de user-agent en cuatro etiquetas: `browser`, `crawler`, `script` y `scanner`.
- Distincion de navegadores de escritorio, moviles, TV y navegadores in-app dentro de `browser`.
- Identificacion de crawlers de busqueda, IA y redes sociales, monitores de uptime y lectores de feeds dentro de `crawler`.
- Deteccion de bibliotecas HTTP, clientes de linea de comandos, SDKs y la mayoria de apps dentro de `script`.
- Reconocimiento parcial de escaneres de vulnerabilidades, escaneres de internet y cadenas de ataque embebidas en el user-agent.
- Integracion con Elasticsearch mediante eland como tarea `text_classification`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es un clasificador puro.
- Capacidad multilingue limitada al ingles; no se documentan otros idiomas.

## Casos de uso

- Enriquecimiento de logs web: clasificar cada peticion por tipo de cliente antes de almacenarla, de modo que los analistas puedan filtrar por `scanner` o `crawler` sin parsear expresiones regulares manualmente. Su tamano minimo permite procesar grandes volumenes con coste bajo.
- Indexacion en Elasticsearch: usar el comando de eland documentado para registrar el modelo y aplicar inferencia dentro del cluster sobre el campo user-agent, generando un campo adicional consultable en Kibana.
- Analitica de trafico y deteccion de bots: separar trafico humano de automatizado para calcular metricas de audiencia mas limpias, aceptando que la etiqueta es una senal debil y debe combinarse con otras.
- Priorizacion de alertas de seguridad: marcar peticiones con user-agent de tipo `scanner` para revision manual o para alimentar reglas de rate limiting, sin bloquear automaticamente.
- Monitorizacion de crawlers de IA y buscadores: identificar que bots de indexacion o de entrenamiento acceden a un sitio y en que proporcion, usando la etiqueta `crawler`.
- Clasificacion de trafico en APIs y servicios internos: etiquetar las peticiones de SDKs y clientes de linea de comandos (`script`) para segmentar el uso por tipo de integracion.
- Preprocesado en pipelines de datos: como paso barato de feature engineering antes de modelos mas costosos de deteccion de fraude o de analisis de comportamiento.

## Benchmarks y rendimiento

Prueba fresca construida despues del entrenamiento y puntuada una sola vez, segun la model card:

| Prueba | Filas | Resultado |
|---|---|---|
| Trafico normal etiquetado erroneamente como `scanner` | 750 | 2,8 % (menor es mejor) |
| Escaneres detectados por el modelo | 146 | 47 % |
| Escaneres detectados por el modelo mas lista de herramientas conocidas | 146 | 53 % |
| Escaneres cuyo nombre no estaba en entrenamiento | 107 | 43 % |
| Navegadores etiquetados como `browser` | 250 | 100 % |
| Crawlers y monitores etiquetados como `crawler` | 250 | 81 % |

El trafico normal y 60 de los escaneres proceden de los datos de test de Matomo Device Detector, excluyendo cadenas presentes en entrenamiento; los otros 86 escaneres son de elaboracion manual. No se publican resultados de MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (28,8 M de parametros, unos 115 MB de pesos) y menos de 300 MB en fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; una RTX 3060, RTX 4090, T4, A100 o H100 son sobredimensionadas para este modelo. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con pipeline `text-classification`, Text Embeddings Inference (tag `text-embeddings-inference`), Elasticsearch via eland, y exportacion a ONNX si se necesita. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano y longitud de entrada (128 tokens), se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xxhama/bert-small-useragent | 28,8 M | 512 | Clasificacion de user-agent en 4 clases | Apache 2.0 | Hugging Face |
| google/bert_uncased_L-4_H-512_A-8 | 28,8 M | 512 | BERT base sin fine-tuning | Apache 2.0 | Hugging Face |
| Matomo Device Detector | no aplica (reglas) | no aplica | Parser de user-agent basado en reglas y listas | GPL/OSS | GitHub |
| crawler-user-agents | no aplica (listas) | no aplica | Lista de patrones de crawlers | MIT | GitHub |

La comparacion con modelos neuronales equivalentes no esta disponible: no se conocen otros clasificadores de user-agent publicados con el mismo proposito y tamano en la informacion proporcionada. Frente a los enfoques basados en reglas, este modelo generaliza parcialmente a cadenas no vistas, pero pierde precision en escaneres desconocidos (43 % de deteccion cuando el nombre no estaba en entrenamiento).

## Limitaciones y advertencias

- El user-agent es modificable por cualquiera: la etiqueta debe tratarse como una senal debil y nunca como unica base para bloquear trafico.
- Los escaneres desconocidos suelen etiquetarse como `script` o `crawler`; conviene mantener una lista de nombres de herramientas junto al modelo.
- `node-fetch` se etiqueta a veces como `scanner`; hay que anadirlo a una allowlist junto con los clientes internos propios.
- Algunos clientes de dispositivos y medios (dispositivos Amazon, GStreamer, ESP32) y ciertos lectores de feeds tambien reciben la etiqueta `scanner`.
- Las apps pueden clasificarse como `script`, `browser` o `crawler` de forma inconsistente.
- El modelo solo entiende ingles y fue entrenado con cadenas en ese idioma; user-agents con texto en otros idiomas pueden degradar el resultado.
- La longitud de entrenamiento fue de 128 tokens; cadenas mas largas se truncan, lo que puede perder informacion relevante.
- No distingue un escaner que envia el user-agent de un navegador real.
- La exportacion a Elasticsearch se ha verificado solo en local; el autor indica que el modelo no se ha ejecutado aun en un cluster real.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero se recomienda conservar el aviso de licencia y citar el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xxhama/bert-small-useragent
- Modelo base: https://huggingface.co/google/bert_uncased_L-4_H-512_A-8
- Matomo Device Detector: https://github.com/matomo-org/device-detector
- crawler-user-agents: https://github.com/monperrus/crawler-user-agents
- SecLists: https://github.com/danielmiessler/SecLists
- whatismybrowser.com: https://www.whatismybrowser.com
