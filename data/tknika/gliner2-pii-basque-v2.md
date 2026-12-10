# tknika/gliner2-PII-basque-v2

## Resumen

gliner2-PII-basque-v2 es un modelo de extraccion de informacion especializado en la deteccion de informacion personal identificable (PII) en textos en euskera, castellano y frances del ambito educativo del Pais Vasco. Lo desarrolla tknika, entidad de innovacion en formacion profesional, y deriva de un ajuste fino del modelo base fastino/gliner2-privacy-filter-PII-multi, construido sobre la arquitectura GLiNER2 con un codificador mDeBERTa-v3-base.

El modelo resuelve un problema concreto: la mayoria de detectores de PII estan optimizados para ingles y no cubren el euskera ni los identificadores propios de entornos educativos (nombres de usuario de LMS y foros, URLs personales, identificadores de estudiante). Esta segunda version anade tres tipos de entidad especificos para contextos escolares y mejora sustancialmente la precision respecto a la version anterior.

Con 307 millones de parametros totales y un peso de repositorio de 1,2 GB, el modelo es ligero y apto para despliegue en entornos con recursos limitados. Su relevancia actual radica en la combinacion de cobertura multilingue (eu/es/fr), especializacion en dominios educativos y una licencia CC BY-NC-SA 4.0 que restringe el uso comercial pero lo hace adecuado para investigacion y administracion educativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 (extractor de entidades zero-shot) con codificador mDeBERTa-v3-base |
| Parametros totales | 307.098.645 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | eu (euskera), es (castellano), fr (frances) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en GLiNER2, una arquitectura de extraccion de entidades de tipo zero-shot que permite especificar los tipos de entidad en tiempo de inferencia mediante prompts. El codificador es mDeBERTa-v3-base, multilingue, sobre el que se anaden cabezas de span, clasificador y conteo. El ajuste se realizo mediante LoRA (r = 16, alpha = 32, dropout 0) sobre las capas de atencion y feed-forward del codificador, ademas de las cabezas mencionadas. El adaptador resultante (13 MB) se fusiono en el modelo base, que es el que se distribuye en este repositorio.

El entrenamiento combino dos fuentes: por un lado, el split de entrenamiento de BasqueGLUE NERC (2.842 frases de noticias EIEC), con las etiquetas EIEC mapeadas a los tipos del modelo base (PER a `person name`, LOC a `location`, ORG a `organization`, MISC a `miscellaneous`); por otro, un replay sintetico de 5.000 frases del dataset tknika/pii-synthetic-basque-v2, que cubre 17 tipos de PII en eu/es/fr para evitar el olvido catastrofico de las categorias originales. Se entrenaron 5 epocas con batch de 16, AdamW (weight decay 0.01), learning rate de 1e-5 para el codificador y 5e-4 para las capas de tarea, schedule lineal con 10% de warmup, bf16 y semilla 42. El checkpoint se selecciono por la menor perdida en `nerc_id/validation` (epoca 3). El computo total fue de aproximadamente 6 minutos en una NVIDIA L40.

## Capacidades

- Extraccion de entidades nombradas (NER) en euskera, castellano y frances, con tipos configurables en tiempo de inferencia.
- Deteccion de PII en 17 categorias, incluyendo `person name`, `email`, `phone number`, `national id`, `bank account number`, `credit card number`, `date of birth`, `address`, `city`, `location`, `zip code`, `age`, `organization`, `user name`, `personal url` y `student id`.
- Especializacion en contextos educativos: identificadores de estudiante, nombres de usuario de LMS y foros, y URLs personales de alumnado.
- Extraccion zero-shot: el usuario define la lista de tipos de entidad en la llamada, sin necesidad de reentrenar.
- Capacidad multilingue con rendimiento declarado por idioma (eu 0.911, es 0.906, fr 0.884 en F1 micro sobre el test de plantillas retenidas).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling; es un extractor de entidades puro.

## Casos de uso

- Anonimizacion de foros y mensajes de LMS: el modelo detecta nombres de usuario, URLs personales e identificadores de estudiante en publicaciones de alumnado antes de almacenarlas o publicarlas, gracias a su especializacion en los tres tipos de entidad propios de entornos educativos.
- Cumplimiento de RGPD en plataformas escolares: integrado en un pipeline de preprocesado, permite marcar y redactar PII en textos en euskera y castellano antes de enviarlos a sistemas externos o de terceros.
- Moderacion de contenido en comunidades educativas: deteccion de datos personales en mensajes privados y notas de profesorado para evitar filtraciones accidentales, con una tasa declarada de cero predicciones sobre frases libres de PII en el conjunto de evaluacion.
- Preprocesado para entrenamiento de modelos: limpieza de corpus escolares multilingues (eu/es/fr) antes de usarlos en el entrenamiento de otros modelos, reduciendo el riesgo de memorizacion de datos personales.
- Analisis de documentacion administrativa: extraccion de nombres, direcciones y telefonos en formularios de becas y expedientes, con umbral de confianza configurable (por defecto 0.5).
- Investigacion en PLN del Pais Vasco: el modelo sirve como baseline para tareas de NER y deteccion de PII en euskera, un idioma con recursos limitados, y como punto de partida para ajustes en otros dominios.
- Auditoria de privacidad en repositorios de datos: escaneo de datasets educativos para localizar y cuantificar la presencia de PII antes de su publicacion.

## Benchmarks y rendimiento

Deteccion de PII sobre tknika/pii-synthetic-basque-v2 (test de plantillas retenidas, 1.000 frases: 573 eu, 257 es, 170 fr):

| Modelo | Precision | Recall | Micro F1 | Predicciones en 159 frases sin PII |
|---|---|---|---|---|
| Base (zero-shot) | 0.672 | 0.828 | 0.742 [0.727, 0.757] | 225 |
| v1 | 0.793 | 0.904 | 0.845 [0.832, 0.858] | 39 |
| v2 (este modelo) | 0.881 | 0.931 | 0.905 [0.895, 0.915] | 0 |

Rendimiento por idioma en el mismo test: eu 0.911, es 0.906, fr 0.884 (F1 micro). La mejora de v2 sobre v1 es de +0.061 [+0.050, +0.071] segun bootstrap pareado.

F1 por tipo de entidad en plantillas retenidas (seleccion):

| Tipo | Base | v1 | v2 | v2 P / R | Soporte |
|---|---|---|---|---|---|
| person name | 0.885 | 0.956 | 0.893 | 0.810 / 0.996 | 474 |
| phone number | 0.960 | 0.919 | 0.964 | 0.931 / 1.000 | 242 |
| user name | 0.865 | 0.766 | 0.926 | 1.000 / 0.863 | 182 |

NER en euskera sobre BasqueGLUE:

| Conjunto | Metrica | Valor |
|---|---|---|
| nerc_id (in-domain) | Micro F1 (span exacto) | 0.752 |
| nerc_id (in-domain) | F1 de nombres de persona | 0.861 |
| nerc_od (out-of-domain) | Micro F1 (span exacto) | 0.717 |
| nerc_od (out-of-domain) | F1 de nombres de persona | 0.756 |

Los resultados son declarados por el autor y no estan verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 307 millones de parametros, en fp16 requiere aproximadamente 0,6 GB solo para los pesos; con overhead de activaciones y tokenizador, el consumo realista se situa en torno a 1-2 GB. En cuantizacion de 8 bits o 4 bits cabria en menos de 1 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una NVIDIA L40 (usada en el entrenamiento) o una A100 resultan sobredimensionadas para inferencia. Una RTX 3060, RTX 4060 o superior es mas que suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: la libreria oficial es gliner2 (AutoExtractor); al estar basado en transformers, puede exportarse a ONNX o ejecutarse con el stack habitual de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo en una L40 requirio unos 6 minutos, lo que sugiere una inferencia rapida, pero no se aportan cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 PII (test plantillas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tknika/gliner2-PII-basque-v2 | 307 M | no disponible | 0.905 | CC BY-NC-SA 4.0 | Hugging Face |
| tknika/gliner2-PII-basque (v1) | no disponible | no disponible | 0.845 | no disponible | Hugging Face |
| fastino/gliner2-privacy-filter-PII-multi (base) | 205 M (segun model card) | no disponible | 0.742 (zero-shot) | no disponible | Hugging Face |

La comparativa se limita a las versiones del mismo linaje, ya que no se dispone de datos de otros detectores de PII multilingues en la informacion proporcionada. La diferencia clave de v2 frente a v1 y al base es la mejora en precision (0.881 frente a 0.793 y 0.672) y la eliminacion de falsos positivos en frases sin PII (0 predicciones frente a 39 y 225).

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: uso exclusivamente no comercial, con atribucion y obligacion de compartir derivados bajo la misma licencia. Esto impide su integracion en productos comerciales sin acuerdo adicional con el autor.
- El modelo se entrena con BasqueGLUE NERC, cuyo dataset original esta bajo CC BY-NC-SA 4.0; esta es la razon del cambio de licencia desde Apache-2.0 en octubre de 2026. Los pesos no cambiaron, pero la licencia si.
- Riesgo de alucinacion: como extractor de spans, puede generar predicciones espurias en textos sin PII; aunque en el test declarado la tasa es cero, no se garantiza en dominios distintos al educativo.
- Cobertura limitada a tres idiomas (eu, es, fr) y a contextos educativos del Pais Vasco; el rendimiento en otros dominios o variantes dialectales no esta documentado.
- El umbral de decision por defecto es 0.5; no se documenta el comportamiento con otros umbrales ni curvas precision-recall completas.
- El modelo base declara 205 M de parametros, mientras que el safetensors de este repositorio reporta 307 M; la discrepancia puede deberse a las cabezas anadidas o a diferencias de conteo, pero no se aclara en la informacion disponible.
- No se documentan sesgos de genero, origen o edad mas alla del balance de nombres por sexo en el conjunto de test (216 menciones femeninas frente a 258 masculinas).
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tknika/gliner2-PII-basque-v2
- Modelo base: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Version anterior (v1): https://huggingface.co/tknika/gliner2-PII-basque
- Dataset sintetico de PII: https://huggingface.co/datasets/tknika/pii-synthetic-basque-v2
- Dataset BasqueGLUE: https://huggingface.co/datasets/orai-nlp/basqueGLUE
- Repositorio de codigo, datos y evaluacion: https://github.com/tknika/gliner2-pii-basque
- Paper de referencia (arxiv:2605.09973): https://arxiv.org/abs/2605.09973
- Paper de referencia (arxiv:2111.09543): https://arxiv.org/abs/2111.09543
