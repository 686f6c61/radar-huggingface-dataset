# SOTAagi2030/retail-review-sentinel-v2

## Resumen

Retail Review Sentinel v2 (candidato `cand_rbt384_s7`) es un encoder BERT-style de 82,5 millones de parametros afinado por SOTAagi2030 para el analisis de resenas de comercio minorista en ingles y espanol. Resuelve una tarea de clasificacion de texto con 8 etiquetas de salida orientadas a tres objetivos simultaneos: puntuar el sentimiento de la resena, extraer terminos de aspecto e intencion, y marcar contenido potencialmente toxico para colas de moderacion.

El modelo se presenta como un encoder compacto (no generativo) pensado para triage de resenas en produccion, con un pipeline de `text-classification` estandar de `transformers`. Su relevancia practica radica en que combina varias subtareas de analisis de opinion (sentimiento, aspectos, intencion, toxicidad) en un unico checkpoint pequeno, lo que facilita el despliegue en CPU o GPU de gama baja con latencia baja.

La informacion publicada es limitada: la model card no detalla la longitud de contexto, el dataset de entrenamiento ni el proceso de ajuste, y el repositorio aparece con un tamano de 0,0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder BERT-style (transformers, PyTorch) |
| Parametros totales | 82,5 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles y espanol (segun uso previsto declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio en `transformers`, tamano reportado 0,0 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de encoder tipo BERT con 82,5 millones de parametros y una cabeza de clasificacion de 8 etiquetas. El identificador del candidato (`cand_rbt384_s7`) sugiere una configuracion base de 384 dimensiones ocultas y 7 capas, aunque la model card no confirma explicitamente estos hiperparametros.

No se han publicado detalles sobre el corpus de entrenamiento (numero de tokens, composicion del dataset, proporciones por idioma), ni sobre el uso de tecnicas de ajuste como RLHF, DPO o destilacion. Tampoco se documenta ninguna innovacion tecnica especifica mas alla del ajuste supervisado para las tareas de clasificacion declaradas. El modelo se distribuye como checkpoint de `transformers` compatible con endpoints.

## Capacidades

- Clasificacion de sentimiento en resenas de producto (accuracy 0,851; macro-F1 0,844).
- Extraccion de aspectos (aspect extraction F1 0,812) y reconocimiento de entidades (NER F1 0,801).
- Clasificacion de intencion del usuario (accuracy 0,836; macro-F1 0,829).
- Deteccion de contenido toxico para moderacion (precision 0,818; recall 0,806).
- Soporte multilingue limitado a ingles y espanol (accuracy multilingue 0,784).
- Capacidad de generalizacion a recursos bajos (low-resource accuracy 0,779).
- No dispone de generacion de texto, razonamiento, codigo ni vision: es un encoder discriminativo.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- No se documenta modo de razonamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- Triage de resenas en un marketplace: el modelo clasifica cada resena entrante por sentimiento e intencion en una sola pasada, permitiendo priorizar las negativas para atencion al cliente sin procesar manualmente el volumen completo.
- Moderacion de contenido en colas de revision: con precision 0,818 y recall 0,806 en toxicidad, el modelo puede prefiltrar comentarios sospechosos y enviarlos a revision humana, reduciendo la carga del equipo de moderacion.
- Analisis de aspectos de producto: la extraccion de aspectos (F1 0,812) permite agregar quejas y elogios por caracteristica (envio, calidad, precio) para generar informes de producto automatizados.
- Clasificacion de intencion en formularios de soporte: la etiqueta de intencion (accuracy 0,836) puede enrutar tickets o consultas hacia el departamento adecuado en un flujo de atencion automatizada.
- Analisis de sentimiento en mercados hispanohablantes: al soportar espanol, el modelo se integra en pipelines de comercio electronico en Espana y Latinoamerica sin necesidad de un modelo separado por idioma.
- Deteccion de entidades en resenas: el NER (F1 0,801) permite extraer marcas, productos o ubicaciones mencionadas en las resenas para enlazarlas con el catalogo.
- Monitorizacion de reputacion de marca: el modelo puede procesar lotes de resenas de distintas fuentes y generar series temporales de sentimiento y toxicidad para cuadros de mando.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, evaluados sobre el split final reservado (todas las metricas son higher-is-better):

| Benchmark | Score |
|---|---:|
| sentiment_accuracy | 0,851 |
| sentiment_macro_f1 | 0,844 |
| aspect_extraction_f1 | 0,812 |
| intent_accuracy | 0,836 |
| intent_macro_f1 | 0,829 |
| ner_f1 | 0,801 |
| toxicity_precision | 0,818 |
| toxicity_recall | 0,806 |
| low_resource_accuracy | 0,779 |
| multilingual_accuracy | 0,784 |
| robustness_score | 0,798 |
| calibration_score | 0,787 |
| Media de benchmarks | 0,812 |

No se han publicado comparaciones directas con modelos de referencia en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,33 GB para los pesos (82,5 M de parametros), mas activaciones y buffers; en FP16 o BF16 se reduce a unos 0,17 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1660) e incluso en CPU para inferencia por lotes.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir multiples instancias; para desarrollo, cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: `transformers` con pipeline de `text-classification`, endpoints compatibles (tag `endpoints_compatible`), y exportacion a ONNX o TorchScript para optimizacion; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia de categoria, el modelo compite con encoders BERT-base afinados para analisis de sentimiento y moderacion (por ejemplo, variantes de BERT-base multilingual o XLM-R base), pero no se han aportado metricas de esos modelos en esta ficha para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Retail Review Sentinel v2 | 82,5 M | no disponible | Apache 2.0 | Hugging Face (98 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un encoder afinado sobre resenas de retail, puede heredar sesgos de dominio y de idioma del corpus de entrenamiento.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en resenas ambiguas o sarcasticas; la calibracion reportada es 0,787, lo que indica margen de mejora en la confianza de las predicciones.
- El soporte de idiomas se limita a ingles y espanol segun el uso previsto; el rendimiento en otros idiomas no esta garantizado (multilingual_accuracy 0,784 sugiere degradacion en escenarios multilingues).
- La longitud de contexto no esta especificada, por lo que resenas muy largas pueden truncarse; se recomienda validar el limite efectivo antes de produccion.
- Uso restringido: la model card indica explicitamente que no es apta para decisiones clinicas, legales o de seguridad critica.
- Licencia Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de notificacion de cambios.
- El repositorio aparece con tamano 0,0 GB y solo 98 descargas, lo que sugiere un modelo reciente o poco validado por la comunidad; se recomienda evaluacion propia antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SOTAagi2030/retail-review-sentinel-v2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
