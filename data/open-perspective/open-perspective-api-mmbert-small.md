# open-perspective/open-perspective-api-mmbert-small

## Resumen

open-perspective-api-mmbert-small es un modelo encoder multilingue de 141,5 millones de parametros publicado por el colectivo open-perspective. Se trata de una destilacion abierta de la Perspective API de Google: un estudiante que reproduce las puntuaciones del profesor para 15 atributos de toxicidad y calidad conversacional en los 18 idiomas que soporta Perspective (ar, cs, de, en, es, fr, hi, hi-Latn, id, it, ja, ko, nl, pl, pt, ru, sv, zh). El modelo parte del encoder jhu-clsp/mmBERT-small y anade una cabeza de clasificacion multitarea.

El modelo resuelve un problema practico de dependencia: hasta ahora, quien queria puntuaciones compatibles con Perspective debia llamar a una API propietaria, con costes, latencia de red y sin control sobre el modelo. Esta version permite ejecutar la clasificacion en local, con una API HTTP compatible con el endpoint `comments:analyze` de Perspective, de modo que el codigo cliente solo necesita cambiar la URL.

Es relevante ahora porque ofrece una alternativa abierta y reproducible para moderacion de contenido en 18 idiomas, con pesos en safetensors, licencia CC BY-NC-SA 4.0 (solo uso academico no comercial) y un rendimiento medido de unas 2.800 muestras por segundo en una RTX A6000. Su tamano reducido (0,6 GB de repositorio) lo hace desplegable en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (jhu-clsp/mmBERT-small) con masked mean pooling y cabezas lineales |
| Parametros totales | 141.525.922 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado de entrada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16/fp32; no se documentan GGUF ni otras) |
| Idiomas soportados | 18: ar, cs, de, en, es, fr, hi, hi-Latn, id, it, ja, ko, nl, pl, pt, ru, sv, zh |
| Licencia | CC BY-NC-SA 4.0 (solo uso academico no comercial) |
| Formato de pesos | safetensors (custom code, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en `jhu-clsp/mmBERT-small`. Las entradas se truncan a 256 tokens y pasan por el encoder; la representacion resultante se agrega con masked mean pooling, se proyecta mediante una capa compartida `Linear(384, 512)` con activacion GELU y alimenta una capa de salida por cada uno de los 15 atributos. Las puntuaciones se obtienen como `sigmoid(logits)`, sin calibracion y sin entrada explicita de idioma. Ademas, una cabeza de identificacion de idioma (18 idiomas mas `other`) se entrena sobre el vector agrupado con el modelo congelado; no altera las puntuaciones de atributos y `analyze()` la usa para determinar si un atributo esta soportado en el idioma detectado.

El entrenamiento uso 34,4 millones de textos de 146 conjuntos de datos en 18 idiomas y 8 dominios (mas una categoria residual), todos puntuados por la Perspective API. Se empleo perdida de entropia cruzada binaria contra las puntuaciones suaves del profesor (recortadas a [0.005, 0.995]), enmascarada donde Perspective no devolvia puntuacion. Se entrenaron 3 epocas con batch global de 512, AdamW, learning rate pico de 2e-4 (warm-up lineal del 5% y decaimiento lineal posterior), weight decay de 0.01 y bf16; el checkpoint se selecciono por MAE de validacion. El conjunto de validacion tiene 691.000 textos y el de test 349.094.

## Capacidades

- Clasificacion de toxicidad multilingue en 18 idiomas con 15 atributos: TOXICITY, SEVERE_TOXICITY, IDENTITY_ATTACK, INSULT, PROFANITY, THREAT (los seis en los 18 idiomas), y SEXUALLY_EXPLICIT, FLIRTATION, AFFINITY_EXPERIMENTAL, COMPASSION_EXPERIMENTAL, CURIOSITY_EXPERIMENTAL, NUANCE_EXPERIMENTAL, PERSONAL_STORY_EXPERIMENTAL, REASONING_EXPERIMENTAL y RESPECT_EXPERIMENTAL (estos ultimos solo en ingles).
- Deteccion automatica de idioma mediante cabeza dedicada (18 idiomas mas `other`), usada para validar si un atributo esta soportado en el texto.
- Puntuacion por lotes (`score()` y endpoint `POST /v1/score`).
- Respuesta con formato compatible con Perspective API (`analyze()`, endpoint `POST /v1alpha1/comments:analyze`), incluyendo `summaryScore`, spans, `scoreThreshold` y manejo de `doNotStore`.
- No soporta generacion de texto, razonamiento generativo, codigo, matematicas, vision, audio, tool calling ni agentes: es un modelo exclusivamente de extraccion de caracteristicas y clasificacion.
- Capacidad multilingue limitada a los 18 idiomas listados; los atributos marcados como solo en ingles devuelven error de idioma no soportado si se solicitan en otro idioma.

## Casos de uso

- Moderacion de comentarios en comunidades multilingues: el modelo puntua cada mensaje con TOXICITY, INSULT, THREAT y PROFANITY en los 18 idiomas, y la deteccion de idioma integrada permite enrutar correctamente textos sin metadatos de idioma.
- Sustitucion local de la Perspective API en pipelines existentes: al exponer `server.py` el mismo endpoint `comments:analyze`, un cliente escrito para Perspective solo necesita apuntar a la nueva URL, sin reescribir la logica de negocio.
- Filtrado previo en foros y secciones de comentarios de medios: con un throughput de unas 2.800 muestras por segundo en una RTX A6000 y 70 por segundo en 8 hilos de CPU, permite clasificar en tiempo real volumenes altos de mensajes de 20 a 40 palabras.
- Investigacion academica sobre toxicidad y sesgos: la licencia CC BY-NC-SA 4.0 y la liberacion de pesos permiten reproducir experimentos y auditar las puntuaciones frente a las del profesor propietario.
- Analisis de calidad conversacional en ingles: los atributos experimentales (AFFINITY, COMPASSION, CURIOSITY, NUANCE, PERSONAL_STORY, REASONING, RESPECT) permiten medir dimensiones mas alla de la toxicidad en conversaciones y resenas en ingles.
- Deteccion de discurso de odio por identidad: IDENTITY_ATTACK en los 18 idiomas sirve para priorizar revision humana en colas de moderacion, con umbrales configurables mediante `scoreThreshold`.
- Clasificacion por lotes offline: el endpoint `POST /v1/score` acepta listas de textos y atributos, adecuado para anotar corpus de investigacion o para auditorias retrospectivas de contenido.

## Benchmarks y rendimiento

Resultados de MAE frente a Perspective en el conjunto de test (349.094 textos) y en el conjunto held-out (650.816 textos de 8 conjuntos de datos no vistos en entrenamiento):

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

- MAE medio en test sobre los 15 atributos: 0.0307.
- MAE de TOXICITY por idioma: entre 0.017 (en) y 0.036 (hi).
- Etiquetas humanas (45 fuentes de toxicidad, odio y ofensividad no vistas en entrenamiento): ROC-AUC macro de 0.846 [0.841, ...] (el intervalo completo no aparece en la informacion disponible).
- Throughput: unas 2.800 textos por segundo en una NVIDIA RTX A6000 y unas 70 por segundo en 8 hilos de CPU, para textos de 20 a 40 palabras.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 141,5 millones de parametros; en bf16 ocupa aproximadamente 0,28 GB de pesos y en fp32 unos 0,57 GB, mas activaciones y overhead de inferencia. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA RTX A6000 (referencia medida, unas 2.800 textos/s), A100/H100 para mayor throughput, y RTX 4090, 3090, 3060 o incluso GPUs de gama baja para uso interactivo.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de VRAM libre; tambien puede ejecutarse en CPU (70 textos/s con 8 hilos).
- Opciones de despliegue: `server.py` incluido en el repositorio (FastAPI + Uvicorn) con API compatible con Perspective; inferencia directa con `transformers` (requiere `transformers>=4.57` y `trust_remote_code=True`); clase `OpenPerspective` de `inference.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medidos en la model card (2.800 textos/s en RTX A6000; 70 textos/s en 8 hilos de CPU) para textos de 20 a 40 palabras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| open-perspective-api-mmbert-small | 141,5 M | 256 tokens | 18 | CC BY-NC-SA 4.0 (no comercial) | Destilacion de Perspective, 15 atributos |
| Google Perspective API (profesor) | no disponible | no disponible | 18 | propietaria, servicio de pago | Clasificacion de toxicidad en la nube |
| Encoders multilingues genericos (p. ej. XLM-R base) | ~278 M | 512 tokens | ~100 | MIT | Representaciones generales, requieren fine-tuning para toxicidad |

No se dispone en la informacion proporcionada de resultados comparativos frente a otros modelos de toxicidad abiertos con los que establecer una comparacion cuantitativa directa; los unicos datos numericos son los MAE frente a Perspective y el ROC-AUC macro de 0.846 en etiquetas humanas.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: aprobada unicamente para uso academico no comercial. El uso comercial requiere autorizacion adicional del autor; las adaptaciones deben distribuirse bajo la misma licencia y con atribucion.
- El modelo reproduce las puntuaciones de Perspective, no etiquetas humanas: hereda los sesgos y errores del profesor, y los MAE frente a Perspective no equivalen a precision frente a juicio humano.
- Los atributos experimentales (AFFINITY, COMPASSION, CURIOSITY, NUANCE, PERSONAL_STORY, REASONING, RESPECT, FLIRTATION, SEXUALLY_EXPLICIT) solo estan disponibles en ingles; solicitarlos en otro idioma devuelve el error `LANGUAGE_NOT_SUPPORTED_BY_ATTRIBUTE`.
- Las puntuaciones son `sigmoid(logits)` sin calibracion, por lo que los valores no deben interpretarse como probabilidades calibradas.
- Entrada truncada a 256 tokens: los textos largos pierden contexto y la puntuacion se calcula solo sobre el fragmento inicial.
- MAE de TOXICITY variable por idioma (de 0.017 en ingles a 0.036 en hindi), con peor rendimiento en idiomas de bajos recursos.
- Riesgo de falsos positivos y negativos en contextos ironicos, citas, discurso reportado o lenguaje recuperado; se recomienda revision humana en decisiones de moderacion de alto impacto.
- No es un modelo generativo: no debe usarse para tareas de razonamiento, codigo o dialogo.
- Los datos de entrenamiento y las puntuaciones del profesor no se distribuyen con el repositorio, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-perspective/open-perspective-api-mmbert-small
- Demo alojada (formulario web y API, CPU compartida): https://huggingface.co/spaces/kellyxu-ccc/open-perspective-api-demo
- Encoder base: https://huggingface.co/jhu-clsp/mmBERT-small
- Perspective API de Google (profesor): https://perspectiveapi.com/
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Repositorio de Transformers: https://github.com/huggingface/transformers
- No se han encontrado en la busqueda web papers, blogs ni repositorios adicionales especificos de este modelo.
