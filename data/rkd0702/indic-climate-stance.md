# rkd0702/indic-climate-stance

## Resumen

IndicBERTv2 para deteccion de postura climatica es un modelo de clasificacion de texto desarrollado por el autor rkd0702 en el marco de la asignatura CSET 346 (Natural Language Processing) de la Universidad Bennett. El modelo resuelve una tarea concreta: clasificar en tres clases (Favour, Against, None) la postura de comentarios de redes sociales respecto a la afirmacion "el cambio climatico y el calentamiento global son una preocupacion seria". Esta construido a partir del modelo base ai4bharat/IndicBERTv2-MLM-only mediante ajuste fino supervisado.

El interes del modelo reside en su enfoque multilingue sobre lenguas indias de bajos recursos: cubre hindi, bengali, hinglish, banglish e ingles, lo que lo hace util para monitorizar discurso climatico en comunidades donde predominan estas lenguas. Con 278 millones de parametros y licencia MIT, es un modelo ligero y de uso libre que puede desplegarse en infraestructura modesta.

Se trata de un modelo BERT encoder-only de text-classification, no generativo, por lo que su funcion es exclusivamente la clasificacion de secuencias. Declara un Macro-F1 de 0,7172 y una exactitud del 74,25% sobre su conjunto de evaluacion, lo que lo situa como una herramienta practica mas que como un modelo de estado del arte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder-only (IndicBERTv2) |
| Parametros totales | 278.043.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi), bengali (bn), ingles (en); la model card anade hinglish y banglish |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | text-classification (3 clases: Favour, Against, None) |
| Modelo base | ai4bharat/IndicBERTv2-MLM-only |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura IndicBERTv2-MLM-only, un transformer encoder-only de tipo BERT entrenado originalmente con objetivos de modelado de lenguaje enmascarado sobre lenguas indias. Sobre ese backbone se realizo un ajuste fino supervisado para clasificacion de secuencias en tres clases, anadiendo una cabeza de clasificacion. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset de ajuste fino ni si se aplicaron tecnicas de RLHF, DPO o aumentacion de datos.

La tarea se formula como clasificacion de postura respecto a una afirmacion fija ("Climate change and global warming is a serious concern"), con etiquetas Favour (apoyo a la accion climatica), Against (escepticismo o negacionismo) y None (observacion neutral o fuera de tema). No se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, ya que el modelo no es generativo. Los datos de rendimiento reportados proceden del conjunto de evaluacion del propio autor.

## Capacidades

- Clasificacion de texto en tres clases de postura climatica: Favour, Against y None.
- Deteccion de escepticismo y negacionismo climatico en comentarios de redes sociales.
- Procesamiento multilingue de hindi, bengali, ingles, hinglish y banglish.
- Analisis de sentimiento/postura a nivel de secuencia (no generacion de texto).
- Integrable en pipelines de `transformers` mediante la tarea `text-classification`.
- Compatible con text-embeddings-inference y endpoints segun los tags del repositorio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo generativo).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Monitorizacion de discurso climatico en redes sociales: clasificar grandes volumenes de comentarios en hindi y bengali para medir la proporcion de posturas favorables y escepticas respecto al cambio climatico.
- Investigacion en ciencias sociales y comunicacion: etiquetar corpus de comentarios para estudiar la polarizacion del debate climatico en comunidades de habla hindi y bengali.
- Moderacion de comunidades: detectar contenido negacionista o de minimizacion del cambio climatico para su revision por parte de moderadores humanos.
- Analisis de campanas de concienciacion: evaluar la respuesta de la audiencia a mensajes sobre accion climatica clasificando la postura de las reacciones.
- Filtrado de datos para periodismo de datos: separar comentarios neutrales (por ejemplo, partes meteorologicos) de los que expresan una postura sobre el clima.
- Enriquecimiento de datasets multilingues: generar etiquetas de postura sobre textos en hinglish y banglish, variedades poco cubiertas por modelos comerciales.
- Investigacion academica en NLP de lenguas indias: servir como linea base para experimentos de deteccion de postura en lenguas de bajos recursos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 | 0,7172 |
| Exactitud (accuracy) | 74,25% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es generativo y no aplican esas evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en precision completa (fp32), y menos de 600 MB en fp16, dado el tamano del repositorio de 1,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso una GPU integrada con suficiente memoria pueden ejecutarlo.
- Cabe holgadamente en GPU consumer y en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline de text-classification), text-embeddings-inference segun los tags, y servidores de inferencia compatibles con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en GPU y adecuada para procesamiento por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rkd0702/indic-climate-stance | 278 M | no disponible | Clasificacion de postura climatica (3 clases) | MIT | Hugging Face |
| ai4bharat/IndicBERTv2-MLM-only | ~278 M | no disponible | Modelo base MLM multilingue indio | no disponible | Hugging Face |
| Modelos BERT multilingues genericos | variable | variable | Clasificacion de texto generica | variable | Hugging Face |

No se dispone en la informacion proporcionada de resultados comparativos directos con alternativas especificas de deteccion de postura climatica en lenguas indias.

## Limitaciones y advertencias

- El rendimiento reportado (Macro-F1 0,7172) procede del conjunto de evaluacion del autor; puede degradarse en dominios o registros distintos al de entrenamiento.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas en textos ambiguos, sarcasticos o con mezcla de lenguas.
- La cobertura linguistica se limita a hindi, bengali, ingles, hinglish y banglish; no se garantiza su comportamiento en otras lenguas indias.
- Es un modelo especifico de una unica afirmacion de referencia; no esta disenado para otras tareas de postura sin reentrenamiento.
- No se documentan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- Licencia MIT permite uso comercial, pero se recomienda validar el modelo en el dominio de destino antes de desplegarlo en produccion.
- El modelo no es generativo: no debe esperarse de el resumen, traduccion ni generacion de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rkd0702/indic-climate-stance
- Modelo base: https://huggingface.co/ai4bharat/IndicBERTv2-MLM-only
