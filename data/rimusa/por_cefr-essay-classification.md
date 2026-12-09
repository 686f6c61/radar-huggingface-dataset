# rimusa/por_CEFR-essay-classification

## Resumen

El modelo `rimusa/por_CEFR-essay-classification` es un clasificador de texto basado en RoBERTa, afinado a partir de PortBERT_base, disenado para asignar niveles del Marco Comun Europeo de Referencia (CEFR) a redacciones escritas en portugues por estudiantes de segunda lengua. Lo desarrolla el grupo Computational SLA de Språkbanken Text (Universidad de Gotemburgo) y lo publica Ricardo Muñoz Sánchez. Resuelve un problema concreto de evaluacion automatica de competencia linguistica: dado un texto de aprendiz, predecir su nivel CEFR (A1 a C2) de forma aproximada.

El modelo tiene 125.989.638 parametros y una ventana de contexto heredada de PortBERT_base (tipicamente 512 tokens, aunque no se explicita en la model card). Se entreno siguiendo el procedimiento descrito en el paper de NLP4CALL 2024 sobre la version UniversalCEFR del corpus COPLE2 de portugues. Es relevante ahora porque forma parte del esfuerzo abierto por estandarizar la evaluacion de niveles CEFR en distintas lenguas y porque sirve como componente de demos y herramientas pedagogicas, no como sistema de certificacion.

La model card advierte explicitamente que las predicciones deben tomarse como ilustrativas y no como autoritativas, y que el modelo no debe usarse en contextos de alto riesgo como evaluacion oficial o decisiones migratorias, laborales o educativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoBERTa (encoder) con cabeza de clasificacion |
| Parametros totales | 125.989.638 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de PortBERT_base, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer tipo RoBERTa con una cabeza de clasificacion para asignar una de las etiquetas CEFR. Se inicializa desde PortBERT/PortBERT_base, un modelo de lenguaje enmascarado para portugues, y se afina de forma supervisada sobre la version UniversalCEFR del corpus COPLE2 (dataset `UniversalCEFR/cople2_pt`), que contiene redacciones de aprendices de portugues etiquetadas con su nivel CEFR.

El procedimiento de entrenamiento sigue el descrito en el paper "NLP4CALL 2024" (enlace en la seccion de enlaces). La model card no detalla el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un clasificador supervisado). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; se trata de un fine-tuning estandar de clasificacion.

## Capacidades

- Clasificacion de texto: asigna un nivel CEFR a redacciones de aprendices de portugues.
- Salida de etiqueta unica entre los niveles del marco CEFR (A1, A2, B1, B2, C1, C2; la model card no enumera explicitamente las clases, pero el objetivo es ese conjunto).
- Procesamiento de textos de aprendiz en portugues como segunda lengua.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto, solo etiquetas.
- Capacidades multilingues limitadas al portugues.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Demos pedagogicas de evaluacion de nivel: integrar el modelo en una interfaz web donde el estudiante pega una redaccion y obtiene una estimacion orientativa de su nivel CEFR, util para autoevaluacion.
- Herramientas de apoyo al profesorado: el docente puede usar la prediccion como primera senal para priorizar la revision manual de redacciones, nunca como sustituto de la evaluacion humana.
- Investigacion en SLA computacional: usar el modelo como baseline para estudiar como distintos factores (L1 del aprendiz, tema, longitud) afectan a la clasificacion automatica de niveles.
- Generacion de datos sinteticos etiquetados: emplear las predicciones como etiqueta debil en pipelines de aumento de datos para experimentos de investigacion, con las cautelas del caso.
- Prototipos de plataformas de aprendizaje de portugues: mostrar al alumno una barra de progreso aproximada basada en el nivel estimado de sus textos a lo largo del tiempo.
- Filtrado y triaje de corpus: clasificar grandes volumenes de redacciones de aprendices por nivel estimado para organizar bancos de textos en proyectos de corpus.
- Analisis de progresion longitudinal: aplicar el modelo a redacciones de un mismo estudiante recogidas en distintos momentos para observar tendencias, siempre con interpretacion cautelosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 (125 M de parametros), menos de 0,3 GB en fp16; el repo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso una T4 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM; tambien puede ejecutarse en CPU con latencias aceptables para textos cortos.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Embeddings Inference (el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TEI y endpoints de Hugging Face), y potencialmente ONNX si se exporta.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU y latencias de decenas de milisegundos por muestra en CPU para textos de hasta 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rimusa/por_CEFR-essay-classification | 125,99 M | no disponible | Clasificacion CEFR en portugues | GPL-3.0 | Hugging Face |
| PortBERT/PortBERT_base | no disponible | no disponible | MLM en portugues (modelo base) | no disponible | Hugging Face |
| Otros clasificadores CEFR del grupo Computational SLA | no disponible | no disponible | Clasificacion CEFR en otras lenguas | no disponible | Hugging Face (rimusa) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Predicciones ilustrativas: la model card indica explicitamente que no deben tomarse como autoritativas.
- No apto para contextos de alto riesgo: evaluacion oficial de lengua, decisiones migratorias, laborales o educativas.
- Rendimiento relativamente bajo para esos escenarios de alto riesgo, segun reconoce el propio autor.
- Sesgos potenciales por tema y formato: el dataset es heterogeneo y puede introducir sesgos en funcion del topico o el tipo de redaccion.
- Sesgos por lengua materna del aprendiz: el equipo esta estudiando el impacto de la L1 y actualizara la model card; actualmente es un factor no caracterizado.
- Limitacion de idioma: solo portugues.
- Limitacion de contexto: heredada de PortBERT_base (tipicamente 512 tokens); redacciones mas largas pueden truncarse.
- Licencia GPL-3.0: implica obligaciones de copyleft para obras derivadas distribuidas; conviene revisar compatibilidad antes de uso comercial.
- Sin garantias de calibracion: la model card no documenta calibracion de probabilidades ni metricas de evaluacion.
- Model card incompleta: el README conserva secciones TODO sin completar (evaluacion, hiperparametros, impacto ambiental), lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rimusa/por_CEFR-essay-classification
- Modelo base PortBERT: https://huggingface.co/PortBERT/PortBERT_base
- Dataset UniversalCEFR COPLE2 (pt): https://huggingface.co/datasets/UniversalCEFR/cople2_pt
- Paper de referencia (NLP4CALL 2024): https://aclanthology.org/2024.nlp4call-1.11/
- Grupo Computational SLA, Språkbanken Text: https://spraakbanken.gu.se/en/projects/computational-sla
- Språkbanken Text: https://spraakbanken.gu.se/en
- Perfil del autor: https://huggingface.co/rimusa
- Contacto: ricardo.munoz.sanchez@gu.se, elena.volodina@gu.se
