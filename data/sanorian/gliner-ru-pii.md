# Sanorian/gliner-ru-pii

## Resumen

GLiNER Russian PII es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de datos personales (PII) en textos en ruso. Lo desarrolla Sanorian (Krainov Aleksandr Vitalievich) y se construye mediante fine-tuning del modelo base urchade/gliner_multi, que emplea una arquitectura mdeberta-v3-base con el paradigma GLiNER de NER zero-shot: el modelo recibe una lista de etiquetas en tiempo de inferencia y predice los spans correspondientes sin necesidad de reentrenar.

El modelo resuelve un problema concreto de cumplimiento normativo: la anonimizacion de textos en ruso que contienen identificadores personales propios del contexto regulatorio ruso (SNILS, INN, polizas OMS, numeros de pasaporte, etc.). A diferencia de un NER clasico con etiquetas fijas, GLiNER permite definir las categorias en la llamada, lo que facilita adaptar el pipeline a distintos requisitos de anonimizacion sin reentrenar.

Es relevante ahora porque la desidentificacion de datos es un paso obligatorio en muchos flujos de tratamiento de informacion personal, y este modelo se publica con licencia MIT, lo que permite uso comercial sin restricciones. El repositorio ocupa 1,2 GB y el modelo se entrena exclusivamente con datos sinteticos, sin emplear datos personales reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER sobre encoder mdeberta-v3-base (transformer encoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 1,2 GB, libreria gliner) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLiNER, un enfoque de NER zero-shot que combina un encoder de texto (en este caso mdeberta-v3-base, heredado de urchade/gliner_multi) con un mecanismo de matching entre representaciones de spans y representaciones de las etiquetas proporcionadas en inferencia. Esto permite consultar el modelo con un conjunto arbitrario de etiquetas sin reentrenamiento, a costa de cierta perdida de precision frente a un NER supervisado con clases fijas.

El entrenamiento se realizo exclusivamente sobre datos sinteticos del dataset Sanorian/ru-pii-synthetic: 2.223 textos generados con GLM 5.3 Flash (Z.AI) a partir de plantillas de mensajes (spam, anuncios, notificaciones) que incorporan formatos de PII rusos: nombres completos, direcciones, telefonos, SNILS, INN, polizas OMS, numeros de documentos, URL y email. La sintesis cubre variaciones de escritura reales (distintos separadores, erratas en nombres de tipos de documento, puntuacion laxa en URL y email). No se emplearon datos personales reales en el entrenamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles.

## Capacidades

- Deteccion zero-shot de entidades nombradas en ruso: el usuario define las etiquetas en la llamada a `predict_entities`.
- Etiquetas soportadas de forma nativa: `person`, `organization`, `location`, `profession`, `age`, `date`, `money`, `group code`, `phone`, `email`, `url`, `passport`, `doc number`.
- Extraccion de identificadores regulatorios rusos: SNILS, INN, polizas OMS, numeros de documentos y pasaporte.
- Anonimizacion y desidentificacion de textos: pensado para integrarse en pipelines que sustituyen o enmascaran PII.
- Capacidad de definir etiquetas personalizadas en inferencia gracias al paradigma GLiNER.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito; es un modelo de token-classification.
- Capacidad multilingue limitada en la practica: aunque el modelo base es multilingue, el fine-tuning se realizo solo sobre ruso y la model card declara unicamente `ru`.

## Casos de uso

- Anonimizacion de correos y mensajes de atencion al cliente: el modelo detecta nombres, telefonos, emails y direcciones en textos rusos para enmascararlos antes de almacenarlos o enviarlos a sistemas externos, apoyandose en las etiquetas contextuales que el modelo resuelve mejor.
- Cumplimiento normativo en tratamiento de datos personales: integrado en un pipeline con validadores regex para SNILS, INN y OMS, permite desidentificar registros antes de procesos de analitica o entrenamiento de modelos.
- Preprocesado de datasets para publicacion: extraccion de spans de PII en corpus rusos para su sustitucion por placeholders y publicacion de datasets sin datos personales.
- Moderacion de contenido en plataformas rusoparlantes: deteccion de datos de contacto y numeros de documento en anuncios clasificados o mensajes de spam para su filtrado o bloqueo.
- Enriquecimiento de sistemas CRM: extraccion de entidades (persona, organizacion, fecha, importe) de comunicaciones para poblar campos estructurados, con validacion posterior de los spans.
- Redaccion de documentos legales o medicos: localizacion de identificadores personales en informes para su anonimizacion antes de compartirlos con terceros.
- Investigacion en NLP ruso: modelo de referencia ligero para experimentos de NER zero-shot y de deteccion de PII, con licencia permisiva para uso academico y comercial.

## Benchmarks y rendimiento

La model card reporta resultados del pipeline completo de anonimizacion (regex + GLiNER + Natasha) sobre el benchmark redmadrobot-rnd/pii_benchmark (2.703 textos), medidos como overlap F1:

| Categoria | Overlap F1 |
|---|---|
| email | 0,99 |
| url | 0,98 |
| oms | 0,93 |
| doc_number | 0,88 |
| card | 0,88 |
| inn | 0,86 |
| snils | 0,86 |
| MICRO (pipeline completo) | 0,88 |

Estos valores corresponden al pipeline completo, no al modelo aislado. La propia model card indica que las categorias estructuradas quedan cubiertas en gran medida por los validadores regex del pipeline, mientras que el modelo aporta las entidades contextuales (person, location, organization, profession, date, age, money). No se han publicado resultados de benchmarks del modelo aislado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,2 GB, por lo que en precision FP32 el modelo cabe holgadamente en GPUs de consumo, y en cuantizacion de 8 o 4 bits el requisito seria aun menor.
- GPU recomendadas: no hay recomendaciones publicadas; por tamano, una GPU consumer (RTX 3060 o superior) es suficiente para inferencia en precision completa.
- Cabe en GPU consumer: si, dado el tamano del repositorio.
- Opciones de despliegue: libreria `gliner` (metodo `GLiNER.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sanorian/gliner-ru-pii | no disponible (base mdeberta-v3-base) | no disponible | ru | NER zero-shot con GLiNER | MIT | Hugging Face |
| urchade/gliner_multi | no disponible (base mdeberta-v3-base) | no disponible | multilingue | NER zero-shot con GLiNER | MIT | Hugging Face |
| GLiNER PII en otros idiomas | no disponible | no disponible | segun modelo | NER zero-shot con GLiNER | variable | Hugging Face |

La comparativa se limita al modelo base y a variantes GLiNER de PII, ya que no se dispone de datos de benchmarks del modelo aislado que permitan una comparacion cuantitativa con alternativas. No disponible informacion adicional sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos (2.223 textos): puede generalizar peor ante distribuciones reales no representadas en las plantillas de generacion.
- La model card advierte de alucinaciones en datos estructurados: el modelo puede etiquetar "SNILS" como url o "PDF" como email; se recomienda validar la forma de los spans con regex para categorias estructuradas.
- Solo cubre ruso: aunque el modelo base es multilingue, el fine-tuning se limita a ruso y no se garantiza calidad en otros idiomas.
- Los resultados de benchmarks publicados corresponden al pipeline completo (regex + GLiNER + Natasha), no al modelo aislado, por lo que no deben atribuirse unicamente al modelo.
- Riesgo de sesgo derivado de los datos sinteticos: los formatos y plantillas generados pueden no reflejar la diversidad de nombres, direcciones y variantes regionales reales.
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso; su uso esta acotado a extraccion de entidades.
- Licencia MIT: permite uso comercial y modificacion, pero conviene verificar las condiciones de la licencia del modelo base urchade/gliner_multi, tambien MIT segun la model card.
- Para produccion, se recomienda combinar el modelo con validadores deterministas y un umbral de confianza ajustado (la model card usa threshold=0,45 en el ejemplo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sanorian/gliner-ru-pii
- Modelo base: https://huggingface.co/urchade/gliner_multi
- Dataset de entrenamiento: https://huggingface.co/datasets/Sanorian/ru-pii-synthetic
- Benchmark de evaluacion: https://huggingface.co/datasets/redmadrobot-rnd/pii_benchmark
- Perfil del autor: https://huggingface.co/Sanorian
