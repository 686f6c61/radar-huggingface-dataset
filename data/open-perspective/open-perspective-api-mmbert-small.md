# open-perspective/open-perspective-api-mmbert-small

## Resumen

open-perspective-api-mmbert-small es un modelo encoder multilingue desarrollado por open-perspective que destila los resultados de la API Perspective de Google, un servicio propietario de clasificacion de toxicidad. El modelo reproduce las puntuaciones de Perspective para 15 atributos (toxicidad, insulto, amenaza, profanidad, ataque de identidad, contenido sexualmente explicito y varios atributos experimentales de matiz) en 18 idiomas, incluyendo arabe, checo, aleman, ingles, espanol, frances, hindi, indonesio, italiano, japones, coreano, neerlandes, polaco, portugues, ruso, sueco y chino.

El modelo parte del encoder jhu-clsp/mmBERT-small (140M parametros) y anade una cabeza de pooling y una capa lineal compartida que proyecta a 512 dimensiones, con una capa de salida por atributo. Los textos se truncan a 256 tokens y las puntuaciones se obtienen mediante sigmoide sobre los logits, sin calibracion ni entrada explicita de idioma. Una cabeza auxiliar de identificacion de idioma (18 idiomas mas "other") permite al metodo `analyze()` determinar si un atributo esta soportado para el idioma detectado.

La relevancia del modelo radica en que ofrece una alternativa abierta y ejecutable localmente a la API Perspective, con un coste computacional muy bajo (140M parametros, 0.6 GB en el repositorio) y un rendimiento en etiquetas humanas comparable al de Perspective (ROC-AUC macro de 0.846 frente a 0.845). Su licencia es exclusivamente de investigacion, lo que limita su uso en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (jhu-clsp/mmBERT-small) con masked mean pooling, proyeccion lineal compartida Linear(384, 512) + GELU y una capa de salida por atributo; cabeza auxiliar de identificacion de idioma |
| Parametros totales | 141.525.922 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (los textos mas largos se truncan) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | 18 idiomas: ar, cs, de, en, es, fr, hi, hi-Latn, id, it, ja, ko, nl, pl, pt, ru, sv, zh |
| Licencia | Research-only (other) |
| Formato de pesos | safetensors (con codigo personalizado, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en jhu-clsp/mmBERT-small. Sobre la representacion pooled (masked mean pooling) se aplica una proyeccion lineal compartida de 384 a 512 dimensiones con activacion GELU, seguida de una capa de salida independiente para cada uno de los 15 atributos. Las puntuaciones finales son `sigmoid(logits)`, sin calibracion posterior ni condicionamiento explicito al idioma. Una cabeza de identificacion de idioma (18 idiomas mas "other") se entrena sobre el vector pooled con el modelo congelado y no altera las puntuaciones de atributos; su funcion es que `analyze()` pueda indicar cuando un atributo esta soportado para el idioma detectado.

El entrenamiento se realizo sobre 34,4 millones de textos de 146 datasets en 18 idiomas y 8 dominios (mas una categoria catch-all), todos puntuados por la API Perspective. Se usaron 691.000 textos de validacion y 349.094 de test, mas un conjunto held-out de 650.816 textos de 8 datasets nunca vistos en entrenamiento (uno por dominio). La funcion de perdida es entropia cruzada binaria contra las puntuaciones suaves de Perspective, recortadas al intervalo [0.005, 0.995] y enmascaradas donde Perspective no devolvio puntuacion. Se entrenaron 3 epocas con AdamW, batch global de 512, learning rate maximo de 2e-4 (warm-up lineal del 5 % y decaimiento lineal posterior), weight decay de 0.01 y precision bf16; el checkpoint se selecciono por MAE de validacion.

## Capacidades

- Clasificacion de toxicidad multilingue en 18 idiomas con 15 atributos: TOXICITY, SEVERE_TOXICITY, IDENTITY_ATTACK, INSULT, PROFANITY, THREAT, SEXUALLY_EXPLICIT, FLIRTATION y ocho atributos experimentales (AFFINITY, COMPASSION, CURIOSITY, NUANCE, PERSONAL_STORY, REASONING, RESPECT, y el conjunto de bridging).
- Deteccion de idioma integrada (18 idiomas mas "other") con una precision del 98,2 % sobre las etiquetas de los textos de test.
- Generacion de respuestas con formato compatible con la API Perspective mediante el metodo `analyze()`, incluyendo los seis atributos de toxicidad principales o los 15 con `attributes="all"`.
- Puntuacion por lotes de listas de textos mediante `score()`, devolviendo los 15 valores crudos por texto.
- Extraccion de caracteristicas (feature-extraction) y clasificacion de texto (text-classification) mediante la interfaz estandar de transformers.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo discriminativo de clasificacion.

## Casos de uso

- Moderacion de comentarios en plataformas multilingues: el modelo puntua en tiempo real textos en 18 idiomas con un encoder de 140M parametros, lo que permite desplegarlo en CPU o GPU de gama baja para filtrar insultos, amenazas y profanidad antes de la publicacion.
- Investigacion academica sobre toxicidad y sesgos: al reproducir las puntuaciones de Perspective de forma local y reproducible, permite analizar como varian los sesgos del clasificador propietario entre idiomas sin depender de la cuota de la API.
- Filtrado previo en pipelines de recoleccion de datos: se puede usar para descartar contenido toxico de corpus web antes de entrenar modelos generativos, aplicando umbrales sobre TOXICITY o SEVERE_TOXICITY.
- Analisis de comunidades y foros: la puntuacion por lotes y la deteccion de idioma integrada permiten agregar metricas de toxicidad por idioma y por dominio (redes sociales, noticias, foros) en estudios longitudinales.
- Evaluacion comparativa de clasificadores de toxicidad: sirve como linea base destilada de Perspective para comparar con otros modelos abiertos (por ejemplo, Smaug-Toxicity-Perspective) sobre los mismos atributos e idiomas.
- Prototipado de sistemas de seguridad en aplicaciones de mensajeria: con la licencia de investigacion se puede validar el comportamiento del modelo en un entorno controlado antes de sustituirlo por una solucion con licencia comercial.
- Deteccion de contenido sensible en ingles con atributos experimentales: los atributos de bridging, SEXUALLY_EXPLICIT y FLIRTATION permiten estudiar matices como respeto, compasion o historia personal en textos en ingles.

## Benchmarks y rendimiento

Resultados de MAE frente a Perspective sobre 349.094 textos de test y 650.816 textos held-out de 8 datasets no vistos en entrenamiento:

| Atributo | Idiomas | MAE test | MAE held-out |
|---|---|---:|---:|
| TOXICITY | 18 | 0.0226 | 0.0182 |
| SEVERE_TOXICITY | 18 | 0.0124 | 0.0083 |
| IDENTITY_ATTACK | 18 | 0.0127 | 0.0096 |
| INSULT | 18 | 0.0197 | 0.0136 |
| PROFANITY | 18 | 0.0154 | 0.0103 |
| THREAT | 18 | 0.0091 | 0.0057 |
| SEXUALLY_EXPLICIT | en | 0.0085 | 0.0053 |
| FLIRTATION | en | 0.0321 | 0.0330 |
| AFFINITY_EXPERIMENTAL | en | 0.0630 | 0.0704 |
| COMPASSION_EXPERIMENTAL | en | 0.0534 | 0.0641 |
| CURIOSITY_EXPERIMENTAL | en | 0.0552 | 0.0632 |
| NUANCE_EXPERIMENTAL | en | 0.0265 | 0.0315 |
| PERSONAL_STORY_EXPERIMENTAL | en | 0.0550 | 0.0597 |
| REASONING_EXPERIMENTAL | en | 0.0269 | 0.0314 |
| RESPECT_EXPERIMENTAL | en | 0.0479 | 0.0478 |

- MAE medio en test sobre los 15 atributos: 0,0307.
- MAE de TOXICITY por idioma: entre 0,017 (en) y 0,036 (hi).
- Etiquetas humanas (45 fuentes de toxicidad, odio y ofensividad no vistas en entrenamiento): ROC-AUC macro de 0,846 [0,841, 0,851] frente a 0,845 [0,840, 0,850] de Perspective.
- Cabeza de identificacion de idioma: coincide con la etiqueta de idioma de los textos de test en el 98,2 % de los casos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 para los pesos (141,5M parametros); en bf16 o fp16 baja a unos 0,3 GB, mas memoria para activaciones y batch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100. Tambien es viable en CPU para lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en GPUs integradas.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere transformers >= 4.57), el script `inference.py` incluido en el repositorio y el wrapper `OpenPerspective`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo y el limite de 256 tokens se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Enfoque | Licencia |
|---|---|---:|---|---|---|
| open-perspective-api-mmbert-small | 141,5M | 256 tokens | 18 | Destilacion de Perspective, 15 atributos | Research-only |
| abacusai/Smaug-Toxicity-Perspective | No disponible | No disponible | Multilingue | Clasificador abierto de toxicidad con los 7 atributos de Perspective | No disponible |
| Perspective API (Google) | No disponible (servicio propietario) | No disponible | 18 | Clasificador propietario original | Servicio con terminos de uso |

La comparativa se limita a estos modelos porque la informacion disponible no incluye otros clasificadores de toxicidad abiertos comparables en parametros y cobertura de atributos. No se dispone de datos de rendimiento de Smaug-Toxicity-Perspective ni de la API Perspective mas alla de los recogidos en la model card.

## Limitaciones y advertencias

- El modelo reproduce Perspective, incluidos sus errores y sesgos; un MAE bajo indica acuerdo con Perspective, no correccion. Los sesgos del clasificador original se heredan.
- Los atributos de bridging (`*_EXPERIMENTAL`), SEXUALLY_EXPLICIT y FLIRTATION solo estan disponibles en ingles, igual que en Perspective.
- Los textos de mas de 256 tokens se truncan, lo que puede perder contexto relevante en documentos largos.
- No se incluyen los atributos de Perspective entrenados con el New York Times.
- Las puntuaciones no estan calibradas: son `sigmoid(logits)` sin ajuste posterior, por lo que los umbrales deben validarse para cada caso de uso.
- Licencia exclusivamente de investigacion: no se permite el uso comercial. Los textos de entrenamiento y las puntuaciones del profesor no forman parte del repositorio.
- Requiere `trust_remote_code=True` por el codigo personalizado, lo que implica ejecutar codigo del autor del modelo.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos en la clasificacion, especialmente en idiomas con MAE mas alto (por ejemplo, hindi con 0,036 en TOXICITY).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-perspective/open-perspective-api-mmbert-small
- Modelo base del encoder: https://huggingface.co/jhu-clsp/mmBERT-small
- API Perspective de Google: https://perspectiveapi.com/
- Modelo comparable Smaug-Toxicity-Perspective: https://huggingface.co/abacusai/Smaug-Toxicity-Perspective
