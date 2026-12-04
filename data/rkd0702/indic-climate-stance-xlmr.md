# rkd0702/indic-climate-stance-xlmr

## Resumen

`rkd0702/indic-climate-stance-xlmr` es un modelo de clasificación de texto desarrollado en el marco de un trabajo academico de la asignatura CSET 346 (Natural Language Processing) de la Bennett University (grupo J03). Consiste en un ajuste fino de `xlm-roberta-base` para la deteccion de postura (stance detection) en tres clases —`Favour`, `Against` y `None`— respecto a la afirmacion "el cambio climatico y el calentamiento global son una preocupacion seria". El modelo esta orientado especificamente a comentarios de redes sociales en hindi, bengali, hinglish, banglish e ingles.

Con 278 millones de parametros, el modelo cubre un nicho poco atendido: la clasificacion de postura climatica en lenguas indias, donde la mayoria de los recursos existentes se centran en ingles. Su relevancia practica radica en que permite monitorizar discurso publico sobre cambio climatico en comunidades linguisticas del subcontinente indio, un ambito con escasa cobertura de herramientas automaticas.

Se distribuye bajo licencia MIT en formato safetensors, con un tamano de repositorio de 1,1 GB, y es compatible con la infraestructura de text-embeddings-inference de Hugging Face. El modelo reporta un Macro-F1 de 0,6714 y una exactitud del 70,05% sobre su conjunto de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion |
| Parametros totales | 278.045.955 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa base soporta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi), bengali (bn), ingles (en); la model card menciona tambien hinglish y banglish |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `xlm-roberta-base`, un encoder transformer multilingue preentrenado con enmascaramiento de tokens sobre corpus multilingues. Sobre esta base se anade una cabeza de clasificacion de secuencias con tres etiquetas de salida (`Favour`, `Against`, `None`) y se realiza un ajuste fino supervisado para la tarea de deteccion de postura respecto a una afirmacion climatica fija.

La model card no detalla el volumen de datos de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras estrategias de alineacion (no aplicables habitualmente en clasificacion). Tampoco se especifican hiperparametros de entrenamiento, numero de epocas ni estrategia de validacion. La informacion disponible se limita al modelo base, los idiomas objetivo, las tres clases y las metricas finales reportadas.

## Capacidades

- Clasificacion de texto en tres clases de postura climatica: `Favour` (apoya la accion climatica y valida la realidad del calentamiento global), `Against` (escepticismo, negacionismo o minimizacion) y `None` (observacion neutra, partes meteorologicos o comentarios fuera de tema).
- Procesamiento multilingue limitado a hindi, bengali e ingles, con mencion explicita a variantes code-mixed (hinglish y banglish).
- Deteccion de postura sobre una afirmacion climatica concreta y fija; no es un modelo de proposito general.
- No soporta tool calling ni function calling.
- No implementa razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento explicito (thinking mode), vision ni audio.
- Integracion directa con el pipeline `text-classification` de `transformers`.

## Casos de uso

- Monitorizacion de discurso publico en redes sociales: el modelo permite clasificar grandes volumenes de comentarios en hindi y bengali sobre cambio climatico para medir la proporcion de posturas favorables, escepticas y neutras en una comunidad concreta.
- Analisis de campanas de desinformacion climatica: al identificar comentarios `Against`, organizaciones y medios pueden detectar focos de negacionismo climatico en plataformas dirigidas a audiencias del subcontinente indio.
- Investigacion en ciencias sociales y comunicacion: investigadores pueden cuantificar la polarizacion del debate climatico en corpus de redes sociales sin necesidad de anotacion manual, usando las tres categorias predefinidas.
- Moderacion de comunidades online: foros y plataformas pueden usar el modelo como filtro previo para etiquetar contenido climatico y priorizar la revision humana de mensajes potencialmente desinformativos.
- Analisis de sentimiento climatico para politicas publicas: organismos y ONG pueden emplear el modelo para evaluar la recepcion de politicas medioambientales en comunidades de habla hindi y bengali.
- Enriquecimiento de datasets multilingues: el modelo sirve para etiquetar automaticamente corpus no anotados de hindi, bengali o ingles y construir conjuntos de datos de stance detection climatica para entrenar modelos posteriores.
- Investigacion academica en NLP de lenguas indias: sirve como linea base para experimentos de deteccion de postura en lenguas de bajos recursos y para comparar con modelos multilingues mas grandes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 | 0,6714 |
| Exactitud (accuracy) | 70,05% |

No se han publicado resultados desglosados por clase, por idioma ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en precision completa (fp32) para los 278 millones de parametros; alrededor de 0,6 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior ofrece margen amplio.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con pipeline `text-classification`, text-embeddings-inference (compatible segun los tags), y servidores de inferencia estandar de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| `rkd0702/indic-climate-stance-xlmr` | 278 M | no disponible | hi, bn, en | MIT | Stance climatico (3 clases) |
| `xlm-roberta-base` (base sin ajustar) | 278 M | 512 tokens | 100 idiomas | MIT | Representaciones generales |
| `cardiffnlp/twitter-xlm-roberta-base-sentiment` | 278 M | 512 tokens | multilingue | MIT | Analisis de sentimiento (3 clases) |

No se dispone de datos de rendimiento de modelos comparables de stance climatico en lenguas indias en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- El Macro-F1 de 0,6714 indica un rendimiento moderado; es probable que exista confusion entre clases, especialmente entre `None` y las otras dos, aunque no se detalla por clase.
- El modelo solo detecta postura respecto a una afirmacion climatica fija; no generaliza a otras afirmaciones ni a otros temas sin reentrenamiento.
- Cobertura linguistica limitada a hindi, bengali e ingles (con variantes code-mixed mencionadas); no se ha validado en otras lenguas indias.
- Riesgo de alucinacion no aplicable en sentido estricto (es un clasificador), pero si de clasificaciones erroneas en textos ironicos, sarcasticos o ambiguos.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a dominios distintos de las redes sociales.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo procede de un proyecto academico sin validacion en produccion.
- No se especifican limitaciones de longitud de entrada mas alla del maximo de XLM-RoBERTa (habitualmente 512 tokens), no confirmado en la model card.
- El modelo tiene un numero muy bajo de descargas (24) y ningun like, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rkd0702/indic-climate-stance-xlmr
- Modelo base XLM-RoBERTa: https://huggingface.co/xlm-roberta-base
- Paper de XLM-RoBERTa (Conneau et al., 2019): https://arxiv.org/abs/1911.02116
- Documentacion de pipelines de transformers: https://huggingface.co/docs/transformers/main_classes/pipelines
